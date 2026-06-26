import json

with open("nobel_prizes.json", encoding="utf-8") as f:
    data = json.load(f)

html = [
"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Nobel Prizes</title>
<style>
body{
    font-family:Arial,sans-serif;
    background:#f0f0f0;
    margin:40px;
}
.card{
    background:white;
    margin-bottom:20px;
    padding:20px;
    border-radius:10px;
    box-shadow:0 2px 8px rgba(0,0,0,.15);
}
h2{
    margin-top:0;
}
ul{
    margin-top:10px;
}
</style>
</head>
<body>
<h1>Nobel Prizes</h1>
"""
]

for prize in data["nobelPrizes"]:
    year = prize["awardYear"]
    category = prize["category"]["en"]

    html.append(f"<div class='card'>")
    html.append(f"<h2>{year} – {category}</h2>")
    html.append("<ul>")

    for laureate in prize.get("laureates", []):

        name = (
        laureate.get("knownName", {}).get("en")
        or laureate.get("fullName", {}).get("en")
        or laureate.get("orgName", {}).get("en")
        or "Unknown"
)
        motivation = laureate.get("motivation", {}).get("en", "")
        portion = laureate.get("portion", "")

        html.append(
            f"<li><b>{name}</b> ({portion})<br>{motivation}</li>"
        )

    html.append("</ul></div>")

html.append("</body></html>")

with open("nobel_prizes.html", "w", encoding="utf-8") as f:
    f.write("\n".join(html))
