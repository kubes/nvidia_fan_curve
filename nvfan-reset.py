#!/usr/bin/env python3

from pynvml import *

nvmlInit()
num_gpus = nvmlDeviceGetCount()

for i in range(num_gpus):
    h = nvmlDeviceGetHandleByIndex(i)
    try:
        nvmlDeviceSetDefaultFanSpeed_v2(h, 0)
    except:
        pass

nvmlShutdown()
