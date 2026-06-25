import json


def save_market_report(
    report_data,
    filename
):

    stock_html = ""

    chart_scripts = ""

    for stock in report_data[
        "stocks"
    ]:

        symbol = stock[
            "symbol"
        ]

        headlines = "".join(
            [
                f"<li>{x}</li>"
                for x in stock[
                    "headlines"
                ][:5]
            ]
        )

        stock_html += f"""

<div class="card">

<h2>{symbol}</h2>

<div class="metrics">

<div>
<h3>Price</h3>
<p>${stock['price']}</p>
</div>

<div>
<h3>Change</h3>
<p>{stock['change_pct']}%</p>
</div>

<div>
<h3>RSI</h3>
<p>{stock['rsi']}</p>
</div>

<div>
<h3>Trend</h3>
<p>{stock['trend']}</p>
</div>

</div>

<h3>Price vs SMA</h3>

<canvas
id="price_{symbol}"
></canvas>

<h3>RSI Trend</h3>

<canvas
id="rsi_{symbol}"
></canvas>

<h3>Top Headlines</h3>

<ul>
{headlines}
</ul>

<h3>AI Analysis</h3>

<div class="analysis">
{stock['summary']}
</div>

</div>

"""

        chart_scripts += f"""

new Chart(
document.getElementById(
'price_{symbol}'
),
{{
type:'line',

data:{{
labels:
{json.dumps(stock['date_history'])},

datasets:[
{{
label:'Price',
data:
{json.dumps(stock['price_history'])}
}},
{{
label:'SMA20',
data:
{json.dumps(stock['sma20_history'])}
}},
{{
label:'SMA50',
data:
{json.dumps(stock['sma50_history'])}
}}
]
}}
}});

new Chart(
document.getElementById(
'rsi_{symbol}'
),
{{
type:'line',

data:{{
labels:
{json.dumps(stock['date_history'])},

datasets:[
{{
label:'RSI',
data:
{json.dumps(stock['rsi_history'])}
}}
]
}}
}});

"""

    html = f"""

<!DOCTYPE html>

<html>

<head>

<meta charset="UTF-8">

<title>
US Market Report
</title>

<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

<style>

body {{
font-family: Arial;
background:#f4f6f9;
padding:30px;
}}

.card {{
background:white;
padding:25px;
margin-bottom:30px;
border-radius:12px;
box-shadow:0 2px 8px rgba(0,0,0,0.1);
}}

.metrics {{
display:flex;
gap:40px;
margin-bottom:20px;
}}

.analysis {{
background:#fafafa;
padding:15px;
border-radius:8px;
white-space:pre-wrap;
}}

canvas {{
margin-top:20px;
margin-bottom:20px;
}}

</style>

</head>

<body>

<h1>
US Stock Market Report
</h1>

<p>
Date:
{report_data['date']}
</p>

{stock_html}

<script>

{chart_scripts}

</script>

</body>

</html>

"""

    with open(
        filename,
        "w",
        encoding="utf-8"
    ) as f:

        f.write(
            html
        )