from llm.gemma_client import analyze_with_gemma


def summarize_news(symbol, headlines):

    prompt = f"""
Anda adalah analis pasar saham profesional.

Berikut headline berita untuk saham {symbol}:

{chr(10).join(headlines)}

Buat analisis dalam format berikut:

## SENTIMEN
(Bullish / Bearish / Neutral + penjelasan singkat)

## TEMA UTAMA
1.
2.
3.

## RISIKO
1.
2.

## PELUANG
1.
2.

## DAMPAK
Analisis singkat dampak terhadap harga saham.
"""

    return analyze_with_gemma(prompt)