src = open("air_quality_app.py", encoding="utf-8").read()

# Replace wrong typo CHỆ -> CHỈ
src = src.replace("CH\u1ec6 S\u1ed0 AQI D\u1ef0 \u0110O\u00c1N", "CH\u1ec6 S\u1ed0 AQI D\u1ef0 \u0110O\u00c1N")
src = src.replace('title="CH\u1ec6 S\u1ed0 AQI"', 'title="CH\u1ec6 S\u1ed0 AQI"')
src = src.replace('"CH\u1ec6 S\u1ed0 AQI")', '"CH\u1ec6 S\u1ed0 AQI")')
src = src.replace('"CH\u1ec6 S\u1ed0 AQI D\u1ef0 \u0110O\u00c1N")', '"CH\u1ec6 S\u1ed0 AQI D\u1ef0 \u0110O\u00c1N")')

open("air_quality_app.py", "w", encoding="utf-8").write(src)
print("done")

import ast
ast.parse(src)
print("syntax ok")
