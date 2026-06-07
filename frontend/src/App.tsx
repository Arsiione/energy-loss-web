import AutoAwesomeIcon from '@mui/icons-material/AutoAwesome'
import BoltIcon from '@mui/icons-material/Bolt'
import CalculateIcon from '@mui/icons-material/Calculate'
import ChatBubbleOutlineIcon from '@mui/icons-material/ChatBubbleOutline'
import InsightsIcon from '@mui/icons-material/Insights'
import SendIcon from '@mui/icons-material/Send'
import SpeedIcon from '@mui/icons-material/Speed'
import TrendingDownIcon from '@mui/icons-material/TrendingDown'
import {
  Alert,
  Box,
  Button,
  Chip,
  CircularProgress,
  Divider,
  IconButton,
  Paper,
  Stack,
  TextField,
  Tooltip,
  ToggleButton,
  ToggleButtonGroup,
  Typography,
} from '@mui/material'
import { useMemo, useState } from 'react'
import type { FormEvent, KeyboardEvent, ReactNode } from 'react'
import {
  CartesianGrid,
  Legend,
  Line,
  LineChart,
  ResponsiveContainer,
  Tooltip as ChartTooltip,
  XAxis,
  YAxis,
} from 'recharts'

type Language = 'ru' | 'tk'

type CalcParams = {
  current_min: number
  current_max: number
  pf_min: number
  pf_max: number
  reactor_mvar: number
  step_current: number
  step_pf: number
}

type ResultRow = {
  current: number
  power_factor: number
  voltage_kv: number
  active_power_mw: number
  reactive_power_mvar: number
  active_losses_mw: number
}

type CalcResponse = {
  status: string
  mean_loss: number
  min_loss: number
  max_loss: number
  results: ResultRow[]
}

type ChatMessage = {
  role: 'user' | 'assistant'
  content: string
}

type Metric = {
  label: string
  value: string
  caption: string
  icon: ReactNode
}

type ChartMode =
  | 'losses'
  | 'voltage'
  | 'activePower'
  | 'reactivePower'
  | 'powerFactor'

type CurrentChartMode = Exclude<ChartMode, 'powerFactor'>

type CurrentChartRow = {
  current: number
  losses: number
  voltage: number
  activePower: number
  reactivePower: number
}

type PowerFactorChartRow = {
  powerFactor: number
  activePower: number
  reactivePower: number
  voltage: number
  losses: number
}

type Translation = {
  appTitle: string
  pending: string
  calculated: string
  parameters: string
  currentMin: string
  currentMax: string
  currentStep: string
  pfMin: string
  pfMax: string
  pfStep: string
  reactor: string
  calculate: string
  aiExplanationButton: string
  runTooltip: string
  metricMean: string
  metricMin: string
  metricMax: string
  metricPoints: string
  pieces: string
  points: string
  rows: string
  chartTitles: Record<ChartMode, string>
  chartCaptions: Record<ChartMode, string>
  chartButtons: Record<ChartMode, string>
  series: Record<CurrentChartMode, string>
  activePowerSeries: string
  reactivePowerSeries: string
  noChartData: string
  aiAssistant: string
  aiSubtitle: string
  explanation: string
  explanationEmpty: string
  aiThinking: string
  chatInitial: string
  chatReady: string
  chatUser: string
  chatThinking: string
  chatPlaceholder: string
  sendTooltip: string
  tableTitle: string
  noData: string
  tableCurrent: string
  tableLosses: string
  firstRows: string
  errors: {
    backend: string
    calculate: string
    ai: string
    aiNotConfigured: string
    explain: string
    needCalculation: string
    emptyAi: string
    validation: string
  }
  explainPrompt: string
}

const API_URL = import.meta.env.VITE_API_URL ?? 'http://127.0.0.1:8000'

const translations: Record<Language, Translation> = {
  ru: {
    appTitle: 'Расчет потерь энергии в линии электропередачи',
    pending: 'Ожидает расчета',
    calculated: 'Расчет выполнен',
    parameters: 'Параметры',
    currentMin: 'Ток min, A',
    currentMax: 'Ток max, A',
    currentStep: 'Шаг тока',
    pfMin: 'cos φ min',
    pfMax: 'cos φ max',
    pfStep: 'Шаг cos φ',
    reactor: 'Реактор, MVAR',
    calculate: 'Рассчитать',
    aiExplanationButton: 'AI объяснение',
    runTooltip: 'Запустить расчет на backend',
    metricMean: 'Средние потери',
    metricMin: 'Минимум',
    metricMax: 'Максимум',
    metricPoints: 'Точек расчета',
    pieces: 'шт.',
    points: 'точек',
    rows: 'строк',
    chartTitles: {
      losses: 'Потери от тока',
      voltage: 'Напряжение от тока',
      activePower: 'Активная мощность',
      reactivePower: 'Реактивная мощность',
      powerFactor: 'Сравнение по cos φ',
    },
    chartCaptions: {
      losses: 'Pпотерь, MW',
      voltage: 'U, kV',
      activePower: 'P, MW',
      reactivePower: 'Q, MVAR',
      powerFactor: 'при максимальном токе',
    },
    chartButtons: {
      losses: 'Потери',
      voltage: 'U',
      activePower: 'P',
      reactivePower: 'Q',
      powerFactor: 'cos φ',
    },
    series: {
      losses: 'Потери, MW',
      voltage: 'Напряжение, kV',
      activePower: 'Активная мощность, MW',
      reactivePower: 'Реактивная мощность, MVAR',
    },
    activePowerSeries: 'P, MW',
    reactivePowerSeries: 'Q, MVAR',
    noChartData: 'Данные появятся после расчета',
    aiAssistant: 'AI помощник',
    aiSubtitle: 'Вопросы по текущему расчету',
    explanation: 'Объяснение',
    explanationEmpty: 'После расчета здесь появится краткое объяснение потерь.',
    aiThinking: 'AI анализирует результаты...',
    chatInitial:
      'Сначала выполните расчет, а потом спросите меня о потерях, токе, cos φ или реакторе.',
    chatReady:
      'Расчет готов. Можете спросить, почему растут потери, какой режим лучше или как влияет cos φ.',
    chatUser: 'Вы',
    chatThinking: 'Думаю над ответом...',
    chatPlaceholder: 'Например: почему максимальные потери такие большие?',
    sendTooltip: 'Отправить вопрос',
    tableTitle: 'Все значения',
    noData: 'Нет данных',
    tableCurrent: 'Ток, A',
    tableLosses: 'Потери, MW',
    firstRows: 'Первые значения',
    errors: {
      backend: 'Backend вернул ошибку расчета',
      calculate: 'Не удалось выполнить расчет',
      ai: 'AI не смог ответить',
      aiNotConfigured:
        'AI помощник не настроен. Расчет работает, но для ответов нужно задать GOOGLE_API_KEY на backend.',
      explain: 'Не удалось получить AI-объяснение',
      needCalculation: 'Сначала выполните расчет, чтобы у AI были данные.',
      emptyAi: 'AI вернул пустой ответ',
      validation: 'Проверьте параметры расчета',
    },
    explainPrompt:
      'Коротко объясни итоги расчета в 4 пунктах: средние потери, максимум, влияние тока и что улучшить.',
  },
  tk: {
    appTitle: 'Elektrik geçiriji liniýasynda energiýa ýitgilerini hasaplamak',
    pending: 'Hasaplama garaşylýar',
    calculated: 'Hasaplama ýerine ýetirildi',
    parameters: 'Parametrler',
    currentMin: 'Tok min, A',
    currentMax: 'Tok max, A',
    currentStep: 'Tok ädimi',
    pfMin: 'cos φ min',
    pfMax: 'cos φ max',
    pfStep: 'cos φ ädimi',
    reactor: 'Reaktor, MVAR',
    calculate: 'Hasapla',
    aiExplanationButton: 'AI düşündiriş',
    runTooltip: 'Hasaplamany backend-de başlat',
    metricMean: 'Ortaça ýitgi',
    metricMin: 'Minimum',
    metricMax: 'Maksimum',
    metricPoints: 'Hasap nokatlary',
    pieces: 'sany',
    points: 'nokat',
    rows: 'setir',
    chartTitles: {
      losses: 'Ýitgileriň tokdan baglylygy',
      voltage: 'Naprýaženiýäniň tokdan baglylygy',
      activePower: 'Aktiw kuwwat',
      reactivePower: 'Reaktiw kuwwat',
      powerFactor: 'cos φ boýunça deňeşdirme',
    },
    chartCaptions: {
      losses: 'Pýitgi, MW',
      voltage: 'U, kV',
      activePower: 'P, MW',
      reactivePower: 'Q, MVAR',
      powerFactor: 'maksimal tokda',
    },
    chartButtons: {
      losses: 'Ýitgi',
      voltage: 'U',
      activePower: 'P',
      reactivePower: 'Q',
      powerFactor: 'cos φ',
    },
    series: {
      losses: 'Ýitgi, MW',
      voltage: 'Naprýaženiýe, kV',
      activePower: 'Aktiw kuwwat, MW',
      reactivePower: 'Reaktiw kuwwat, MVAR',
    },
    activePowerSeries: 'P, MW',
    reactivePowerSeries: 'Q, MVAR',
    noChartData: 'Maglumatlar hasaplamadan soň peýda bolar',
    aiAssistant: 'AI kömekçi',
    aiSubtitle: 'Häzirki hasaplama boýunça soraglar',
    explanation: 'Düşündiriş',
    explanationEmpty: 'Hasaplamadan soň bu ýerde ýitgiler barada gysga düşündiriş bolar.',
    aiThinking: 'AI netijeleri seljerýär...',
    chatInitial:
      'Ilki hasaplamany ýerine ýetiriň, soň ýitgiler, tok, cos φ ýa-da reaktor barada soraň.',
    chatReady:
      'Hasaplama taýýar. Ýitgileriň näme üçin artýandygyny, haýsy režimiň gowudygyny ýa-da cos φ täsirini sorap bilersiňiz.',
    chatUser: 'Siz',
    chatThinking: 'Jogap taýýarlanýar...',
    chatPlaceholder: 'Meselem: näme üçin maksimal ýitgiler şeýle uly?',
    sendTooltip: 'Soragy iber',
    tableTitle: 'Ähli bahalar',
    noData: 'Maglumat ýok',
    tableCurrent: 'Tok, A',
    tableLosses: 'Ýitgi, MW',
    firstRows: 'Ilkinji bahalar',
    errors: {
      backend: 'Backend hasaplama ýalňyşlygyny gaýtardy',
      calculate: 'Hasaplamany ýerine ýetirip bolmady',
      ai: 'AI jogap berip bilmedi',
      aiNotConfigured:
        'AI kömekçi sazlanmady. Hasaplama işleýär, jogaplar üçin backend-de GOOGLE_API_KEY gerek.',
      explain: 'AI düşündirişini alyp bolmady',
      needCalculation: 'AI üçin maglumat bolmagy üçin ilki hasaplamany ýerine ýetiriň.',
      emptyAi: 'AI boş jogap gaýtardy',
      validation: 'Hasaplama parametrlerini barlaň',
    },
    explainPrompt:
      'Hasaplama netijelerini 4 gysga punktda düşündir: ortaça ýitgi, maksimum, tokuň täsiri we näme gowulandyrmaly.',
  },
}

const initialParams: CalcParams = {
  current_min: 1,
  current_max: 200,
  pf_min: 0.8,
  pf_max: 1,
  reactor_mvar: 155,
  step_current: 10,
  step_pf: 0.05,
}

const formatNumber = (value: number, language: Language, digits = 3) =>
  new Intl.NumberFormat(language === 'ru' ? 'ru-RU' : 'tk-TM', {
    maximumFractionDigits: digits,
    minimumFractionDigits: 0,
  }).format(value)

const buildSummary = (calculation: CalcResponse) => ({
  mean_loss: calculation.mean_loss,
  min_loss: calculation.min_loss,
  max_loss: calculation.max_loss,
})

const getInitialChat = (language: Language): ChatMessage[] => [
  {
    role: 'assistant',
    content: translations[language].chatInitial,
  },
]

const isRecord = (value: unknown): value is Record<string, unknown> =>
  typeof value === 'object' && value !== null

const extractErrorDetail = (payload: unknown) => {
  if (!isRecord(payload) || !('detail' in payload)) {
    return ''
  }

  const { detail } = payload
  if (typeof detail === 'string') {
    return detail
  }

  if (!Array.isArray(detail)) {
    return ''
  }

  return detail
    .map((item) => {
      if (!isRecord(item)) {
        return ''
      }

      const location = Array.isArray(item.loc)
        ? item.loc.filter((part) => typeof part === 'string').slice(1).join('.')
        : ''
      const message = typeof item.msg === 'string' ? item.msg : ''

      return [location, message].filter(Boolean).join(': ')
    })
    .filter(Boolean)
    .join('; ')
}

const getApiErrorMessage = (
  response: Response,
  payload: unknown,
  fallback: string,
  t: Translation,
) => {
  if (response.status === 503) {
    return t.errors.aiNotConfigured
  }

  const detail = extractErrorDetail(payload)
  if (response.status === 422 && detail) {
    return `${t.errors.validation}: ${detail}`
  }

  return detail || fallback
}

function App() {
  const [language, setLanguage] = useState<Language>('ru')
  const t = translations[language]

  const [params, setParams] = useState<CalcParams>(initialParams)
  const [data, setData] = useState<CalcResponse | null>(null)
  const [error, setError] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const [aiExplanation, setAiExplanation] = useState('')
  const [aiError, setAiError] = useState('')
  const [isExplaining, setIsExplaining] = useState(false)
  const [chatMessages, setChatMessages] = useState<ChatMessage[]>(
    getInitialChat('ru'),
  )
  const [question, setQuestion] = useState('')
  const [isChatLoading, setIsChatLoading] = useState(false)
  const [chartMode, setChartMode] = useState<ChartMode>('losses')

  const metrics = useMemo<Metric[]>(() => {
    const metricValues = data
      ? [
          formatNumber(data.mean_loss, language),
          formatNumber(data.min_loss, language),
          formatNumber(data.max_loss, language),
          formatNumber(data.results.length, language, 0),
        ]
      : ['-', '-', '-', '-']

    return [
      {
        label: t.metricMean,
        value: metricValues[0],
        caption: 'MW',
        icon: <InsightsIcon />,
      },
      {
        label: t.metricMin,
        value: metricValues[1],
        caption: 'MW',
        icon: <TrendingDownIcon />,
      },
      {
        label: t.metricMax,
        value: metricValues[2],
        caption: 'MW',
        icon: <BoltIcon />,
      },
      {
        label: t.metricPoints,
        value: metricValues[3],
        caption: t.pieces,
        icon: <SpeedIcon />,
      },
    ]
  }, [data, language, t.metricMax, t.metricMean, t.metricMin, t.metricPoints, t.pieces])

  const currentChartData = useMemo<CurrentChartRow[]>(() => {
    if (!data) {
      return []
    }

    return data.results
      .filter((row) => Math.abs(row.power_factor - params.pf_min) < 0.000001)
      .map((row) => ({
        current: row.current,
        losses: Number(row.active_losses_mw.toFixed(5)),
        voltage: Number(row.voltage_kv.toFixed(2)),
        activePower: Number(row.active_power_mw.toFixed(2)),
        reactivePower: Number(row.reactive_power_mvar.toFixed(2)),
      }))
  }, [data, params.pf_min])

  const powerFactorChartData = useMemo<PowerFactorChartRow[]>(() => {
    if (!data) {
      return []
    }

    const grouped = new Map<number, ResultRow>()

    for (const row of data.results) {
      const currentRow = grouped.get(row.power_factor)
      if (!currentRow || row.current > currentRow.current) {
        grouped.set(row.power_factor, row)
      }
    }

    return Array.from(grouped.values())
      .sort((left, right) => left.power_factor - right.power_factor)
      .map((row) => ({
        powerFactor: Number(row.power_factor.toFixed(3)),
        activePower: Number(row.active_power_mw.toFixed(2)),
        reactivePower: Number(row.reactive_power_mvar.toFixed(2)),
        voltage: Number(row.voltage_kv.toFixed(2)),
        losses: Number(row.active_losses_mw.toFixed(5)),
      }))
  }, [data])

  const currentSeries: Record<
    CurrentChartMode,
    {
      dataKey: keyof CurrentChartRow
      name: string
      stroke: string
      unit: string
    }
  > = {
    losses: {
      dataKey: 'losses',
      name: t.series.losses,
      stroke: '#0f766e',
      unit: ' MW',
    },
    voltage: {
      dataKey: 'voltage',
      name: t.series.voltage,
      stroke: '#2563eb',
      unit: ' kV',
    },
    activePower: {
      dataKey: 'activePower',
      name: t.series.activePower,
      stroke: '#b45309',
      unit: ' MW',
    },
    reactivePower: {
      dataKey: 'reactivePower',
      name: t.series.reactivePower,
      stroke: '#7c3aed',
      unit: ' MVAR',
    },
  }

  const chartPointCount =
    chartMode === 'powerFactor'
      ? powerFactorChartData.length
      : currentChartData.length

  const selectedCurrentSeries =
    chartMode === 'powerFactor' ? currentSeries.losses : currentSeries[chartMode]

  const visibleRows = data?.results ?? []

  const updateParam = (field: keyof CalcParams, value: string) => {
    const numericValue = Number(value)
    setParams((current) => ({
      ...current,
      [field]: Number.isFinite(numericValue) ? numericValue : 0,
    }))
  }

  const changeLanguage = (nextLanguage: Language | null) => {
    if (!nextLanguage || nextLanguage === language) {
      return
    }

    setLanguage(nextLanguage)
    setError('')
    setAiError('')
    setQuestion('')
    setAiExplanation('')
    setChatMessages(getInitialChat(nextLanguage))
  }

  const requestAiAnswer = async (
    calculation: CalcResponse,
    nextQuestion: string,
    history: ChatMessage[] = [],
  ) => {
    const response = await fetch(`${API_URL}/chat`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        question: nextQuestion,
        language,
        summary: buildSummary(calculation),
        params,
        results: calculation.results.slice(0, 80),
        history,
      }),
    })

    if (!response.ok) {
      const payload = await response.json().catch(() => null)
      throw new Error(getApiErrorMessage(response, payload, t.errors.ai, t))
    }

    const payload = (await response.json()) as { answer: string }
    return payload.answer || t.errors.emptyAi
  }

  const explainCalculation = async (calculation = data) => {
    if (!calculation) {
      setAiError(t.errors.needCalculation)
      return
    }

    setIsExplaining(true)
    setAiError('')

    try {
      const answer = await requestAiAnswer(calculation, t.explainPrompt)
      setAiExplanation(answer)
    } catch (caughtError) {
      const message =
        caughtError instanceof Error ? caughtError.message : t.errors.explain
      setAiError(message)
    } finally {
      setIsExplaining(false)
    }
  }

  const calculate = async () => {
    setIsLoading(true)
    setError('')
    setAiError('')
    setAiExplanation('')

    try {
      const response = await fetch(`${API_URL}/calculate`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(params),
      })

      if (!response.ok) {
        const payload = await response.json().catch(() => null)
        throw new Error(
          getApiErrorMessage(response, payload, t.errors.backend, t),
        )
      }

      const payload = (await response.json()) as CalcResponse
      setData(payload)
      setChatMessages([
        {
          role: 'assistant',
          content: t.chatReady,
        },
      ])
      void explainCalculation(payload)
    } catch (caughtError) {
      const message =
        caughtError instanceof Error ? caughtError.message : t.errors.calculate
      setError(message)
    } finally {
      setIsLoading(false)
    }
  }

  const sendMessage = async () => {
    const nextQuestion = question.trim()
    if (!nextQuestion) {
      return
    }

    if (!data) {
      setAiError(t.errors.needCalculation)
      return
    }

    const userMessage: ChatMessage = {
      role: 'user',
      content: nextQuestion,
    }
    const nextMessages = [...chatMessages, userMessage]
    setChatMessages(nextMessages)
    setQuestion('')
    setIsChatLoading(true)
    setAiError('')

    try {
      const answer = await requestAiAnswer(data, nextQuestion, chatMessages)
      setChatMessages([
        ...nextMessages,
        {
          role: 'assistant',
          content: answer,
        },
      ])
    } catch (caughtError) {
      const message =
        caughtError instanceof Error ? caughtError.message : t.errors.ai
      setChatMessages([
        ...nextMessages,
        {
          role: 'assistant',
          content: message,
        },
      ])
      setAiError(message)
    } finally {
      setIsChatLoading(false)
    }
  }

  const handleChatSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault()
    void sendMessage()
  }

  const handleQuestionKeyDown = (event: KeyboardEvent<HTMLDivElement>) => {
    if (event.key === 'Enter' && !event.shiftKey) {
      event.preventDefault()
      void sendMessage()
    }
  }

  return (
    <Box className="app-shell">
      <Box component="header" className="app-header">
        <Stack spacing={1}>
          <Chip
            className="status-chip"
            color="primary"
            label="Energy Loss Analyzer"
            size="small"
          />
          <Typography component="h1" variant="h1">
            {t.appTitle}
          </Typography>
        </Stack>
        <Stack alignItems="flex-end" spacing={1}>
          <ToggleButtonGroup
            exclusive
            className="language-toggle"
            size="small"
            value={language}
            onChange={(_, nextLanguage: Language | null) =>
              changeLanguage(nextLanguage)
            }
          >
            <ToggleButton value="ru">Русский</ToggleButton>
            <ToggleButton value="tk">Türkmençe</ToggleButton>
          </ToggleButtonGroup>
          <Chip
            color={data ? 'success' : 'default'}
            label={data ? t.calculated : t.pending}
            size="small"
            variant={data ? 'filled' : 'outlined'}
          />
        </Stack>
      </Box>

      <Box className="workspace">
        <Paper className="control-panel" elevation={0}>
          <Stack spacing={2.25}>
            <Box>
              <Typography component="h2" variant="h2">
                {t.parameters}
              </Typography>
            </Box>

            <Box className="input-grid">
              <TextField
                label={t.currentMin}
                type="number"
                value={params.current_min}
                onChange={(event) =>
                  updateParam('current_min', event.target.value)
                }
              />
              <TextField
                label={t.currentMax}
                type="number"
                value={params.current_max}
                onChange={(event) =>
                  updateParam('current_max', event.target.value)
                }
              />
              <TextField
                label={t.currentStep}
                type="number"
                value={params.step_current}
                onChange={(event) =>
                  updateParam('step_current', event.target.value)
                }
              />
              <TextField
                label={t.pfMin}
                type="number"
                value={params.pf_min}
                onChange={(event) => updateParam('pf_min', event.target.value)}
              />
              <TextField
                label={t.pfMax}
                type="number"
                value={params.pf_max}
                onChange={(event) => updateParam('pf_max', event.target.value)}
              />
              <TextField
                label={t.pfStep}
                type="number"
                value={params.step_pf}
                onChange={(event) => updateParam('step_pf', event.target.value)}
              />
              <TextField
                className="wide-input"
                label={t.reactor}
                type="number"
                value={params.reactor_mvar}
                onChange={(event) =>
                  updateParam('reactor_mvar', event.target.value)
                }
              />
            </Box>

            <Tooltip title={t.runTooltip}>
              <span>
                <Button
                  fullWidth
                  disabled={isLoading}
                  size="large"
                  startIcon={
                    isLoading ? (
                      <CircularProgress color="inherit" size={18} />
                    ) : (
                      <CalculateIcon />
                    )
                  }
                  variant="contained"
                  onClick={calculate}
                >
                  {t.calculate}
                </Button>
              </span>
            </Tooltip>

            <Button
              fullWidth
              disabled={!data || isExplaining}
              startIcon={
                isExplaining ? (
                  <CircularProgress color="inherit" size={18} />
                ) : (
                  <AutoAwesomeIcon />
                )
              }
              variant="outlined"
              onClick={() => void explainCalculation()}
            >
              {t.aiExplanationButton}
            </Button>

            {error ? <Alert severity="error">{error}</Alert> : null}
            {aiError ? <Alert severity="warning">{aiError}</Alert> : null}
          </Stack>
        </Paper>

        <Stack className="results-area" spacing={2.5}>
          <Box className="metric-grid">
            {metrics.map((metric) => (
              <Paper className="metric-card" elevation={0} key={metric.label}>
                <Box className="metric-icon">{metric.icon}</Box>
                <Typography color="text.secondary" variant="body2">
                  {metric.label}
                </Typography>
                <Stack alignItems="baseline" direction="row" spacing={1}>
                  <Typography component="strong" className="metric-value">
                    {metric.value}
                  </Typography>
                  <Typography color="text.secondary" variant="caption">
                    {metric.caption}
                  </Typography>
                </Stack>
              </Paper>
            ))}
          </Box>

          <Box className="analysis-grid">
            <Paper className="chart-panel" elevation={0}>
              <Stack
                alignItems="flex-start"
                className="chart-header"
                direction="row"
                justifyContent="space-between"
                spacing={2}
              >
                <Box>
                  <Typography component="h2" variant="h2">
                    {t.chartTitles[chartMode]}
                  </Typography>
                  <Typography color="text.secondary" variant="body2">
                    {chartMode === 'powerFactor'
                      ? t.chartCaptions[chartMode]
                      : `cos φ = ${params.pf_min}, ${t.chartCaptions[chartMode]}`}
                  </Typography>
                </Box>
                <Chip
                  label={`${formatNumber(chartPointCount, language, 0)} ${
                    t.points
                  }`}
                  size="small"
                  variant="outlined"
                />
              </Stack>

              <ToggleButtonGroup
                exclusive
                className="chart-toggle"
                size="small"
                value={chartMode}
                onChange={(_, nextMode: ChartMode | null) => {
                  if (nextMode) {
                    setChartMode(nextMode)
                  }
                }}
              >
                <ToggleButton value="losses">
                  {t.chartButtons.losses}
                </ToggleButton>
                <ToggleButton value="voltage">
                  {t.chartButtons.voltage}
                </ToggleButton>
                <ToggleButton value="activePower">
                  {t.chartButtons.activePower}
                </ToggleButton>
                <ToggleButton value="reactivePower">
                  {t.chartButtons.reactivePower}
                </ToggleButton>
                <ToggleButton value="powerFactor">
                  {t.chartButtons.powerFactor}
                </ToggleButton>
              </ToggleButtonGroup>

              <Box className="chart-box">
                {chartPointCount > 0 ? (
                  <ResponsiveContainer height="100%" width="100%">
                    {chartMode === 'powerFactor' ? (
                      <LineChart
                        data={powerFactorChartData}
                        margin={{ bottom: 8, left: 6, right: 18, top: 18 }}
                      >
                        <CartesianGrid stroke="#e2e8f0" strokeDasharray="4 4" />
                        <XAxis
                          dataKey="powerFactor"
                          stroke="#64748b"
                          tickLine={false}
                        />
                        <YAxis
                          stroke="#64748b"
                          tickLine={false}
                          yAxisId="active"
                        />
                        <YAxis
                          orientation="right"
                          stroke="#64748b"
                          tickLine={false}
                          yAxisId="reactive"
                        />
                        <ChartTooltip />
                        <Legend />
                        <Line
                          dataKey="activePower"
                          dot={false}
                          name={t.activePowerSeries}
                          stroke="#b45309"
                          strokeWidth={3}
                          type="monotone"
                          yAxisId="active"
                        />
                        <Line
                          dataKey="reactivePower"
                          dot={false}
                          name={t.reactivePowerSeries}
                          stroke="#7c3aed"
                          strokeWidth={3}
                          type="monotone"
                          yAxisId="reactive"
                        />
                      </LineChart>
                    ) : (
                      <LineChart
                        data={currentChartData}
                        margin={{ bottom: 8, left: 6, right: 18, top: 18 }}
                      >
                        <CartesianGrid stroke="#e2e8f0" strokeDasharray="4 4" />
                        <XAxis
                          dataKey="current"
                          stroke="#64748b"
                          tickLine={false}
                          unit=" A"
                        />
                        <YAxis stroke="#64748b" tickLine={false} />
                        <ChartTooltip />
                        <Legend />
                        <Line
                          dataKey={selectedCurrentSeries.dataKey}
                          dot={false}
                          name={selectedCurrentSeries.name}
                          stroke={selectedCurrentSeries.stroke}
                          strokeWidth={3}
                          type="monotone"
                          unit={selectedCurrentSeries.unit}
                        />
                      </LineChart>
                    )}
                  </ResponsiveContainer>
                ) : (
                  <Box className="empty-state">
                    <SpeedIcon />
                    <Typography color="text.secondary">
                      {t.noChartData}
                    </Typography>
                  </Box>
                )}
              </Box>
            </Paper>

            <Paper className="ai-panel" elevation={0}>
              <Stack spacing={2}>
                <Stack
                  alignItems="center"
                  direction="row"
                  justifyContent="space-between"
                  spacing={2}
                >
                  <Box>
                    <Typography component="h2" variant="h2">
                      {t.aiAssistant}
                    </Typography>
                    <Typography color="text.secondary" variant="body2">
                      {t.aiSubtitle}
                    </Typography>
                  </Box>
                  <ChatBubbleOutlineIcon color="primary" />
                </Stack>

                <Box className="explanation-box">
                  <Stack alignItems="center" direction="row" spacing={1}>
                    <AutoAwesomeIcon color="primary" fontSize="small" />
                    <Typography fontWeight={800} variant="body2">
                      {t.explanation}
                    </Typography>
                  </Stack>
                  <Typography className="ai-text" color="text.secondary">
                    {isExplaining
                      ? t.aiThinking
                      : aiExplanation || t.explanationEmpty}
                  </Typography>
                </Box>

                <Divider />

                <Box className="chat-messages">
                  {chatMessages.map((message, index) => (
                    <Box
                      className={`chat-message ${message.role}`}
                      key={`${message.role}-${index}-${message.content.slice(0, 12)}`}
                    >
                      <Typography className="chat-author" variant="caption">
                        {message.role === 'user' ? t.chatUser : 'AI'}
                      </Typography>
                      <Typography className="chat-text">
                        {message.content}
                      </Typography>
                    </Box>
                  ))}
                  {isChatLoading ? (
                    <Box className="chat-message assistant">
                      <Typography className="chat-author" variant="caption">
                        AI
                      </Typography>
                      <Typography className="chat-text">
                        {t.chatThinking}
                      </Typography>
                    </Box>
                  ) : null}
                </Box>

                <Box
                  className="chat-form"
                  component="form"
                  onSubmit={handleChatSubmit}
                >
                  <TextField
                    fullWidth
                    multiline
                    maxRows={4}
                    minRows={2}
                    placeholder={t.chatPlaceholder}
                    value={question}
                    onChange={(event) => setQuestion(event.target.value)}
                    onKeyDown={handleQuestionKeyDown}
                  />
                  <Tooltip title={t.sendTooltip}>
                    <span>
                      <IconButton
                        color="primary"
                        disabled={!data || isChatLoading || !question.trim()}
                        type="submit"
                      >
                        <SendIcon />
                      </IconButton>
                    </span>
                  </Tooltip>
                </Box>
              </Stack>
            </Paper>
          </Box>

          <Paper className="table-panel" elevation={0}>
            <Stack
              alignItems="center"
              direction="row"
              justifyContent="space-between"
              spacing={2}
            >
              <Typography component="h2" variant="h2">
                {t.tableTitle}
              </Typography>
              <Typography color="text.secondary" variant="body2">
                {data
                  ? `${formatNumber(data.results.length, language, 0)} ${t.rows}`
                  : `0 ${t.rows}`}
              </Typography>
            </Stack>
            <Divider />
            <Box className="table-scroll">
              <table>
                <thead>
                  <tr>
                    <th>{t.tableCurrent}</th>
                    <th>cos φ</th>
                    <th>U, kV</th>
                    <th>P, MW</th>
                    <th>Q, MVAR</th>
                    <th>{t.tableLosses}</th>
                  </tr>
                </thead>
                <tbody>
                  {visibleRows.length > 0 ? (
                    visibleRows.map((row) => (
                      <tr
                        key={`${row.current}-${row.power_factor}-${row.voltage_kv}`}
                      >
                        <td>{formatNumber(row.current, language, 2)}</td>
                        <td>{formatNumber(row.power_factor, language, 2)}</td>
                        <td>{formatNumber(row.voltage_kv, language, 2)}</td>
                        <td>{formatNumber(row.active_power_mw, language, 2)}</td>
                        <td>
                          {formatNumber(row.reactive_power_mvar, language, 2)}
                        </td>
                        <td>
                          {formatNumber(row.active_losses_mw, language)}
                        </td>
                      </tr>
                    ))
                  ) : (
                    <tr>
                      <td colSpan={6}>{t.noData}</td>
                    </tr>
                  )}
                </tbody>
              </table>
            </Box>
          </Paper>
        </Stack>
      </Box>
    </Box>
  )
}

export default App
