#!/usr/bin/env python3

import sys
from pynvml import *

if len(sys.argv) < 2:
    print(f"Usage: {sys.argv[0]} <percent> [gpu_index]")
    sys.exit(1)

percent = int(sys.argv[1])
gpu_index = int(sys.argv[2]) if len(sys.argv) > 2 else 0

if percent < 0 or percent > 100:
    raise SystemExit("percent must be 0..100")

nvmlInit()
h = nvmlDeviceGetHandleByIndex(gpu_index)

# Many GPUs have 1 fan, some have >1. We’ll attempt indices 0..7 and ignore failures.
for fan_idx in range(8):
    try:
        nvmlDeviceSetFanSpeed_v2(h, fan_idx, percent)
        print(f"GPU {gpu_index} fan {fan_idx}: set to {percent}%")
    except NVMLError as e:
        # Stop once we hit invalid fan index; for other errors, still stop with context.
        if e.value == NVML_ERROR_INVALID_ARGUMENT:
            break
        print(f"GPU {gpu_index} fan {fan_idx}: error {str(e)}")
        break

# Read back overall fan speed (percent). Some platforms report only aggregate.
try:
    cur = nvmlDeviceGetFanSpeed(h)
    temp = nvmlDeviceGetTemperature(h, NVML_TEMPERATURE_GPU)
    print(f"Readback: temp={temp}C fan={cur}%")
except NVMLError:
    pass

nvmlShutdown()
