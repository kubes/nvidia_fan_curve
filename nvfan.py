#!/usr/bin/env python3

import time
from pynvml import *

# Define your fan curve targets (Temperature, Fan Speed %)
TARGETS = [
    (40, 35),
    (50, 50),
    (60, 65),
    (70, 75),
    (80, 90),
    (85, 100),
]

SLEEP = 5

def fan_for_temp(t):
    for temp, fan in TARGETS:
        if t < temp:
            return fan
    return 100

def main():
    nvmlInit()
    # Get the total number of GPUs in the system
    device_count = nvmlDeviceGetCount()
    
    # Pre-fetch handles for all GPUs
    handles = [nvmlDeviceGetHandleByIndex(i) for i in range(device_count)]

    print(f"Monitoring {device_count} GPUs...")

    try:
        while True:
            for i, h in enumerate(handles):
                temp = nvmlDeviceGetTemperature(h, NVML_TEMPERATURE_GPU)
                fan = fan_for_temp(temp)

                try:
                    # RTX 6000 Ada/Blackwell cards usually have one controllable fan index (0)
                    nvmlDeviceSetFanSpeed_v2(h, 0, fan)
                except NVMLError as e:
                    # Log errors if a specific GPU doesn't support manual fan control
                    pass

            time.sleep(SLEEP)
    except KeyboardInterrupt:
        print("Shutting down fan control...")
    finally:
        nvmlShutdown()

if __name__ == "__main__":
    main()
