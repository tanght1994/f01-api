import os
import socket
from typing import Annotated

from fastapi import FastAPI, Query
from fastapi.responses import PlainTextResponse

app = FastAPI(title="f01 BMI 计算器")


# 只给 K8s 探针直接访问 Pod 用，不经过 Ingress，所以不放在 /api 下
@app.get("/healthz")
def healthz():
    return {"status": "ok"}


@app.get("/api/info")
def info():
    return {"product": "f01 BMI 计算器", "env": os.environ.get("APP_ENV", "local"), "pod": socket.gethostname()}


@app.get("/api/bmi")
def bmi(
    height_cm: Annotated[float, Query(gt=50, lt=260)],
    weight_kg: Annotated[float, Query(gt=10, lt=400)],
):
    value = weight_kg / (height_cm / 100) ** 2
    if value < 18.5:
        level = "偏瘦"
    elif value < 24:
        level = "正常"
    elif value < 28:
        level = "超重"
    else:
        level = "肥胖"
    return {"bmi": round(value, 1), "level": level}


@app.get("/api/complex_call", response_class=PlainTextResponse)
def complex_call():
    return "i-am-f01-call-[]"
