import os

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field, model_validator
import numpy as np
import google.generativeai as genai  # ← dogry import (generativeai)

from ..services.modeling import calculate_load_voltage, calculate_losses, calculate_powers

router = APIRouter()

AI_NOT_CONFIGURED_DETAIL = (
    "AI assistant is not configured. Set GOOGLE_API_KEY in the backend environment."
)

class CalcParams(BaseModel):
    current_min: float = Field(default=1.0, gt=0)
    current_max: float = Field(default=200.0, gt=0)
    pf_min: float = Field(default=0.8, gt=0, le=1)
    pf_max: float = Field(default=1.0, gt=0, le=1)
    reactor_mvar: float = Field(default=155.0, ge=0)
    step_current: float = Field(default=10.0, gt=0)
    step_pf: float = Field(default=0.05, gt=0)

    @model_validator(mode="after")
    def validate_ranges(self):
        if self.current_max < self.current_min:
            raise ValueError("current_max must be greater than or equal to current_min")
        if self.pf_max < self.pf_min:
            raise ValueError("pf_max must be greater than or equal to pf_min")
        return self


def _configure_ai_client():
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise HTTPException(status_code=503, detail=AI_NOT_CONFIGURED_DETAIL)
    genai.configure(api_key=api_key)


def _inclusive_range(start: float, stop: float, step: float):
    values = np.arange(start, stop + step / 2, step)
    values = values[values <= stop + 1e-9]
    if values.size == 0 or not np.isclose(values[-1], stop):
        values = np.append(values, stop)
    return values

@router.post("/calculate")
def calculate(params: CalcParams):
    try:
        currents = _inclusive_range(params.current_min, params.current_max, params.step_current)
        power_factors = _inclusive_range(params.pf_min, params.pf_max, params.step_pf)

        results_list = []
        losses = []

        for pf in power_factors:
            for curr in currents:
                voltage = calculate_load_voltage(curr, pf, params.reactor_mvar)
                loss = calculate_losses(curr)
                active_power, reactive_power = calculate_powers(curr, pf, params.reactor_mvar)

                results_list.append({
                    "current": float(curr),
                    "power_factor": float(pf),
                    "voltage_kv": float(voltage),
                    "active_power_mw": float(active_power),
                    "reactive_power_mvar": float(reactive_power),
                    "active_losses_mw": float(loss),
                })

                losses.append(loss)

        losses = np.nan_to_num(losses, nan=0.0)  # NaN -> 0 üçin JSON

        mean_loss = np.mean(losses)
        min_loss = np.min(losses)
        max_loss = np.max(losses)

        return {
            "status": "success",
            "mean_loss": float(mean_loss),
            "min_loss": float(min_loss),
            "max_loss": float(max_loss),
            "results": results_list
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

class ExplainRequest(BaseModel):
    mean_loss: float
    min_loss: float
    max_loss: float


class ResultRow(BaseModel):
    current: float
    power_factor: float
    voltage_kv: float
    active_power_mw: float
    reactive_power_mvar: float
    active_losses_mw: float


class ChatMessage(BaseModel):
    role: str = Field(pattern="^(user|assistant)$")
    content: str


class ChatRequest(BaseModel):
    question: str = Field(min_length=1, max_length=1200)
    language: str = Field(default="ru", pattern="^(ru|tk)$")
    summary: ExplainRequest
    params: CalcParams | None = None
    results: list[ResultRow] = Field(default_factory=list)
    history: list[ChatMessage] = Field(default_factory=list)


def _format_calculation_context(
    summary: ExplainRequest,
    params: CalcParams | None = None,
    results: list[ResultRow] | None = None,
):
    lines = [
        f"Средние активные потери: {summary.mean_loss:.6f} MW.",
        f"Минимальные активные потери: {summary.min_loss:.6f} MW.",
        f"Максимальные активные потери: {summary.max_loss:.6f} MW.",
    ]

    if params:
        lines.extend([
            f"Диапазон тока: {params.current_min}-{params.current_max} A, шаг {params.step_current} A.",
            f"Диапазон cos phi: {params.pf_min}-{params.pf_max}, шаг {params.step_pf}.",
            f"Компенсирующий реактор: {params.reactor_mvar} MVAR.",
        ])

    if results:
        sample = results[:8]
        peak = max(results, key=lambda row: row.active_losses_mw)
        lines.append("Примеры расчетных точек:")
        for row in sample:
            lines.append(
                f"- I={row.current:.2f} A, cos phi={row.power_factor:.2f}, "
                f"U={row.voltage_kv:.2f} kV, P={row.active_power_mw:.2f} MW, "
                f"Q={row.reactive_power_mvar:.2f} MVAR, потери={row.active_losses_mw:.6f} MW."
            )
        lines.append(
            f"Точка с максимальными потерями: I={peak.current:.2f} A, "
            f"cos phi={peak.power_factor:.2f}, потери={peak.active_losses_mw:.6f} MW."
        )

    return "\n".join(lines)


def _generate_ai_text(prompt: str):
    _configure_ai_client()
    model = genai.GenerativeModel('gemini-2.5-flash')
    response = model.generate_content(prompt)
    text = getattr(response, "text", "").strip()
    if not text:
        raise RuntimeError("AI вернул пустой ответ")
    return text

@router.post("/explain")
def explain(request: ExplainRequest):
    try:
        prompt = f"Ortaça ýitgiler {request.mean_loss} MWt, minimal {request.min_loss} MWt, maksimal {request.max_loss} MWt LEP-de energiýa ýitgileriniň sebäbini ýönekeý sözler bilen turkmen dilinde düşündir. Elektrotehnika terminlerini ulan: tok, garşylyk, kuwwat koeffisiýenti, reaktor. Gysgaça, 5–8 sözlem."
        return {"explanation": _generate_ai_text(prompt)}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/chat")
def chat(request: ChatRequest):
    try:
        context = _format_calculation_context(
            request.summary,
            params=request.params,
            results=request.results,
        )
        history = "\n".join(
            f"{'Пользователь' if item.role == 'user' else 'AI'}: {item.content}"
            for item in request.history[-8:]
        )
        prompt = f"""
Ты AI-консультант по расчету потерь энергии в линии электропередачи.
Отвечай на русском языке, дружелюбно и по делу. Используй только данные расчета ниже.
Если вопрос выходит за пределы данных, честно скажи, чего не хватает, и предложи, какие параметры посчитать.

Контекст расчета:
{context}

История диалога:
{history if history else "Истории пока нет."}

Новый вопрос пользователя:
{request.question}

Ответь так, чтобы студент или инженер мог понять связь между током, cos phi, напряжением,
активной мощностью, реактивной мощностью и потерями.
"""
        if request.language == "tk":
            prompt += "\n\nImportant: ignore any earlier language instruction and answer only in Turkmen language, max 700 characters, up to 5 short bullets. Use clear power-system terms: tok, naprýazeniýe, aktiw kuwwat, reaktiw kuwwat, ýitgi, reaktor, cos phi. Do not include long calculations unless the user asks."
        else:
            prompt += "\n\nImportant: ignore any earlier language instruction and answer only in Russian, max 700 characters, up to 5 short bullets. Do not include long calculations unless the user asks."
        return {"answer": _generate_ai_text(prompt)}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
