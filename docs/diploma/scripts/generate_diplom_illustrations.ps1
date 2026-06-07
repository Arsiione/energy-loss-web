$ErrorActionPreference = "Stop"
Add-Type -AssemblyName System.Drawing

$outDir = Join-Path $PSScriptRoot "illustrations"
New-Item -ItemType Directory -Force -Path $outDir | Out-Null

function New-Font($size, [System.Drawing.FontStyle]$style = [System.Drawing.FontStyle]::Regular) {
    return New-Object System.Drawing.Font("Arial", $size, $style, [System.Drawing.GraphicsUnit]::Pixel)
}

function New-Brush($hex) {
    return New-Object System.Drawing.SolidBrush([System.Drawing.ColorTranslator]::FromHtml($hex))
}

function New-Pen($hex, $width = 3) {
    return New-Object System.Drawing.Pen([System.Drawing.ColorTranslator]::FromHtml($hex), $width)
}

function Draw-Text($g, $text, $x, $y, $w, $h, $font, $color = "#111827", $align = "Center") {
    $brush = New-Brush $color
    $format = New-Object System.Drawing.StringFormat
    $format.Alignment = [System.Drawing.StringAlignment]::$align
    $format.LineAlignment = [System.Drawing.StringAlignment]::Center
    $format.Trimming = [System.Drawing.StringTrimming]::Word
    $rect = New-Object System.Drawing.RectangleF($x, $y, $w, $h)
    $g.DrawString($text, $font, $brush, $rect, $format)
    $brush.Dispose()
    $format.Dispose()
}

function Draw-Box($g, $x, $y, $w, $h, $fill, $stroke, $text, $font, $textColor = "#111827") {
    $fillBrush = New-Brush $fill
    $strokePen = New-Pen $stroke 3
    $rect = New-Object System.Drawing.Rectangle($x, $y, $w, $h)
    $g.FillRectangle($fillBrush, $rect)
    $g.DrawRectangle($strokePen, $rect)
    Draw-Text $g $text ($x + 14) ($y + 8) ($w - 28) ($h - 16) $font $textColor "Center"
    $fillBrush.Dispose()
    $strokePen.Dispose()
}

function Draw-Arrow($g, $x1, $y1, $x2, $y2, $color = "#0f766e", $width = 5) {
    $pen = New-Pen $color $width
    $cap = New-Object System.Drawing.Drawing2D.AdjustableArrowCap(7, 9, $true)
    $pen.CustomEndCap = $cap
    $g.DrawLine($pen, $x1, $y1, $x2, $y2)
    $cap.Dispose()
    $pen.Dispose()
}

function Save-Canvas($filename, [scriptblock]$draw) {
    $bmp = New-Object System.Drawing.Bitmap(1600, 900)
    $g = [System.Drawing.Graphics]::FromImage($bmp)
    $g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
    $g.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::ClearTypeGridFit
    $g.Clear([System.Drawing.Color]::White)
    & $draw $g
    $path = Join-Path $outDir $filename
    $bmp.Save($path, [System.Drawing.Imaging.ImageFormat]::Png)
    $g.Dispose()
    $bmp.Dispose()
    Write-Output $path
}

$titleFont = New-Font 36 ([System.Drawing.FontStyle]::Bold)
$headFont = New-Font 28 ([System.Drawing.FontStyle]::Bold)
$bodyFont = New-Font 24
$smallFont = New-Font 21
$formulaFont = New-Font 27 ([System.Drawing.FontStyle]::Bold)

Save-Canvas "bolum1_1_energiya_yitgileri.png" {
    param($g)
    Draw-Text $g "Elektrik energiýasynyň geçirilişinde ýitgileriň döreýşi" 80 35 1440 70 $titleFont "#0f172a"

    Draw-Box $g 90 320 300 170 "#ecfeff" "#0891b2" "Elektrik stansiýasy`nP öndürilýär" $headFont
    Draw-Box $g 650 310 300 190 "#f8fafc" "#475569" "Geçiriji liniýa`nR, I, U" $headFont
    Draw-Box $g 1210 320 300 170 "#f0fdf4" "#16a34a" "Sarp ediji`nP peýdaly" $headFont

    Draw-Arrow $g 390 405 650 405 "#0f766e" 6
    Draw-Arrow $g 950 405 1210 405 "#0f766e" 6

    $lossPen = New-Pen "#dc2626" 5
    $lossBrush = New-Brush "#dc2626"
    for ($i = 0; $i -lt 7; $i++) {
        $x = 690 + $i * 35
        $g.DrawLine($lossPen, $x, 505, ($x + 20), 570)
    }
    Draw-Text $g "Ýylylyk ýitgileri" 610 590 380 42 $bodyFont "#dc2626"
    Draw-Text $g "Pýitgi = I² · R" 600 665 420 54 $formulaFont "#b91c1c"
    Draw-Text $g "Tok artanda geçirijidäki aktiw ýitgiler kwadrat kanun boýunça ýokarlanýar." 180 760 1240 70 $bodyFont "#334155"

    $lossPen.Dispose()
    $lossBrush.Dispose()
}

Save-Canvas "bolum1_2_parametr_tasiri.png" {
    param($g)
    Draw-Text $g "Tok güýji we cos φ bahasynyň ýitgilere täsiri" 80 35 1440 70 $titleFont "#0f172a"

    $axisPen = New-Pen "#111827" 4
    $gridPen = New-Pen "#d1d5db" 2
    for ($i = 0; $i -le 5; $i++) {
        $x = 210 + $i * 220
        $g.DrawLine($gridPen, $x, 170, $x, 690)
        $y = 690 - $i * 104
        $g.DrawLine($gridPen, 210, $y, 1310, $y)
    }
    $g.DrawLine($axisPen, 210, 690, 1340, 690)
    $g.DrawLine($axisPen, 210, 690, 210, 145)
    Draw-Text $g "Tok güýji, I" 1080 720 260 42 $bodyFont "#111827"
    Draw-Text $g "Ýitgiler, Pýitgi" 40 370 160 70 $bodyFont "#111827"

    $curve1 = New-Pen "#dc2626" 6
    $curve2 = New-Pen "#2563eb" 6
    $pts1 = New-Object 'System.Drawing.PointF[]' 6
    $pts2 = New-Object 'System.Drawing.PointF[]' 6
    for ($i = 0; $i -lt 6; $i++) {
        $x = 240 + $i * 205
        $pts1[$i] = New-Object System.Drawing.PointF($x, (670 - [Math]::Pow($i + 0.2, 2) * 18))
        $pts2[$i] = New-Object System.Drawing.PointF($x, (680 - [Math]::Pow($i + 0.1, 2) * 11))
    }
    $g.DrawCurve($curve1, $pts1)
    $g.DrawCurve($curve2, $pts2)

    Draw-Box $g 920 170 380 140 "#fff7ed" "#ea580c" "cos φ pes`nreaktiw kuwwat köp`nýitgi ýokary" $smallFont
    Draw-Box $g 920 340 380 120 "#eff6ff" "#2563eb" "cos φ ýokary`ntok az`nýitgi pes" $smallFont
    Draw-Text $g "Pýitgi ~ I² · R" 455 210 360 56 $formulaFont "#b91c1c"
    Draw-Text $g "Netije: tok güýji we kuwwat koeffisiýenti ýitgileriň esasy täsirli parametrleridir." 170 790 1260 58 $bodyFont "#334155"

    $axisPen.Dispose()
    $gridPen.Dispose()
    $curve1.Dispose()
    $curve2.Dispose()
}

Save-Canvas "bolum2_1_arhitektura.png" {
    param($g)
    Draw-Text $g "Web-programmanyň müşderi-serwer arhitekturasy" 80 35 1440 70 $titleFont "#0f172a"

    Draw-Box $g 90 245 310 190 "#f0f9ff" "#0284c7" "Brauzer`nReact + TypeScript`nUlanyjy interfeýsi" $smallFont
    Draw-Box $g 645 245 310 190 "#f8fafc" "#475569" "REST API`nPOST /calculate`nPOST /chat" $smallFont
    Draw-Box $g 1200 245 310 190 "#fefce8" "#ca8a04" "Backend`nPython + FastAPI`nHasaplama logikasy" $smallFont

    Draw-Arrow $g 400 340 645 340 "#0f766e" 6
    Draw-Arrow $g 955 340 1200 340 "#0f766e" 6
    Draw-Arrow $g 1200 395 955 520 "#2563eb" 5
    Draw-Arrow $g 645 520 400 395 "#2563eb" 5

    Draw-Box $g 525 575 550 130 "#f0fdf4" "#16a34a" "JSON maglumatlary`nGiriş parametrleri → Netijeler" $headFont
    Draw-Text $g "Frontend hasaplamany görkezýär, backend bolsa algoritmi ýerine ýetirýär we jogaby strukturalaşdyrylan görnüşde gaýtarýar." 150 765 1300 72 $bodyFont "#334155"
}

Save-Canvas "bolum2_2_maglumat_akymy.png" {
    param($g)
    Draw-Text $g "Hasaplama maglumatlarynyň programma boýunça hereketi" 80 35 1440 70 $titleFont "#0f172a"

    Draw-Box $g 70 275 250 145 "#ecfeff" "#0891b2" "1. Parametrler`nI, cos φ, Q, ädim" $smallFont
    Draw-Box $g 380 275 250 145 "#f8fafc" "#475569" "2. JSON soragy`nFrontend → API" $smallFont
    Draw-Box $g 690 275 250 145 "#fefce8" "#ca8a04" "3. Algoritm`nKombinasiýalar`nhasaplanýar" $smallFont
    Draw-Box $g 1000 275 250 145 "#f0fdf4" "#16a34a" "4. JSON jogaby`nNokatlar + jem" $smallFont
    Draw-Box $g 1310 275 220 145 "#fff1f2" "#e11d48" "5. Wizual`nGrafik + tablisa" $smallFont

    Draw-Arrow $g 320 347 380 347 "#0f766e" 5
    Draw-Arrow $g 630 347 690 347 "#0f766e" 5
    Draw-Arrow $g 940 347 1000 347 "#0f766e" 5
    Draw-Arrow $g 1250 347 1310 347 "#0f766e" 5

    Draw-Box $g 550 545 500 115 "#eef2ff" "#4f46e5" "AI kömekçi`nNetijeleri düşündirýär we soraglara jogap berýär" $smallFont
    Draw-Arrow $g 1420 420 1030 545 "#4f46e5" 5
    Draw-Arrow $g 800 545 800 420 "#4f46e5" 5

    Draw-Text $g "Bu akym ulanyjynyň girizen maglumatlaryny hasaplama algoritmine geçirýär we netijeleri düşündirilen görnüşde yzyna berýär." 140 765 1320 72 $bodyFont "#334155"
}

$titleFont.Dispose()
$headFont.Dispose()
$bodyFont.Dispose()
$smallFont.Dispose()
$formulaFont.Dispose()
