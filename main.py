from fastapi import FastAPI, Body
import time
import psutil

app = FastAPI()

@app.get("/api/status")
def get_status():
    return {"status": "API is running"}


@app.get("/api/pc")
def get_pc_status():
    cpu_percent = psutil.cpu_percent(interval=None)
    mem = psutil.virtual_memory()
    disk = psutil.disk_usage('/')

    GB = 1024 ** 3

    return {
        "cpu_percent": cpu_percent,
        "memory": {
            "total_gb": round(mem.total / GB, 2),
            "available_gb": round(mem.available / GB, 2),
            "percent": mem.percent
        },
        "disk": {
            "total_gb": round(disk.total / GB, 2),
            "used_gb": round(disk.used / GB, 2),
            "free_gb": round(disk.free / GB, 2),
            "percent": disk.percent
        }
    }


@app.get("/api/random-number")
def get_random_number():
    pseudo_random = int(time.time() * 1000000) % 100 + 1
    return {"random_number": pseudo_random}

@app.get("/api/sayhello")
def say_hello(name: str):
    return {"message": f"Привет, {name}"}