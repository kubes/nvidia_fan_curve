#!/usr/bin/env python3
import time
from pynvml import *

GPU_INDEX = 0
FAN_INDEX = 0          # if multiple fans exist, you can iterate or change this
SLEEP_BETWEEN = 2      # seconds between readbacks
STEP_SECONDS = 12      # duration for each step

STEPS = [30, 50, 65, 80, 100]

def safe_get(fn, default="N/A"):
    try:
        return fn()
    except Exception:
        return default

nvmlInit()
h = nvmlDeviceGetHandleByIndex(GPU_INDEX)

def set_fan(pct: int):
    nvmlDeviceSetFanSpeed_v2(h, FAN_INDEX, pct)

def read_status():
    temp = nvmlDeviceGetTemperature(h, NVML_TEMPERATURE_GPU)
    fan  = safe_get(lambda: nvmlDeviceGetFanSpeed(h))
    pwr  = safe_get(lambda: nvmlDeviceGetPowerUsage(h) / 1000.0)
    return temp, fan, pwr

print(f"GPU {GPU_INDEX} fan step test on fan index {FAN_INDEX}")
print("Use another terminal: watch -n1 nvidia-smi --query-gpu=temperature.gpu,fan.speed,power.draw --format=csv,noheader,nounits")

for pct in STEPS:
    print(f"\nSetting fan to {pct}% for {STEP_SECONDS}s")
    set_fan(pct)
    end = time.time() + STEP_SECONDS
    while time.time() < end:
        temp, fan, pwr = read_status()
        print(f"  temp={temp}C fan={fan}% power={pwr}W")
        time.sleep(SLEEP_BETWEEN)

# Reset to default curve (if supported on your stack)
print("\nResetting fan to default policy...")
try:
    nvmlDeviceSetDefaultFanSpeed_v2(h, FAN_INDEX)
    print("  reset: OK")
except Exception as e:
    print(f"  reset: FAILED ({e})")

nvmlShutdown()
print("Done.")
