# GPU Fan Control for RTX 6000 Pro Blackwell Multi-Device Systems

This repository provides tools for managing fan curves on NVIDIA RTX 6000 Pro Blackwell multi-device systems. It allows you to set custom temperature-based fan curves and reset fan speeds to default when necessary.

## Features

- **Automatic fan curve management**: Monitors GPU temperatures and adjusts fan speeds based on configurable temperature thresholds
- **Multi-GPU support**: Automatically detects and manages all GPUs in the system
- **Manual fan control**: Set specific fan speeds for individual GPUs
- **Reset to defaults**: Restore default fan behavior for all GPUs
- **Systemd service**: Run fan control as a background service

## Requirements

- Python 3.x
- NVIDIA GPU with RTX 6000 Pro Blackwell or compatible
- NVIDIA drivers with NVML support
- `pynvml` Python package

## Installation

1. Install the required Python package:
   ```bash
   pip install pynvml
   ```

2. Make the scripts executable:
   ```bash
   chmod +x nvfan.py gpu_set_fan.py gpu_fan_step_test.py nvfan-reset.py
   ```

3. (Optional) Install as a systemd service:
   ```bash
   sudo cp nvfan.py /usr/local/bin/
   sudo cp nvfan.service /etc/systemd/system/
   sudo systemctl daemon-reload
   sudo systemctl enable nvfan.service
   sudo systemctl start nvfan.service
   ```

## Usage

### Automatic Fan Curve Control

Run the main fan control script to automatically manage fan speeds based on temperature:

```bash
./nvfan.py
```

The script monitors all GPUs and adjusts fan speeds according to the following default curve:
- 40°C → 35% fan speed
- 50°C → 50% fan speed
- 60°C → 65% fan speed
- 70°C → 75% fan speed
- 80°C → 90% fan speed
- 85°C → 100% fan speed

You can customize the fan curve by editing the `TARGETS` list in `nvfan.py`.

### Manual Fan Speed Control

Set a specific fan speed percentage for a GPU:

```bash
./gpu_set_fan.py <percent> [gpu_index]
```

Examples:
```bash
# Set GPU 0 to 50% fan speed
./gpu_set_fan.py 50

# Set GPU 1 to 75% fan speed
./gpu_set_fan.py 75 1
```

### Reset to Default Fan Speeds

Reset all GPUs to their default fan control policy:

```bash
./nvfan-reset.py
```

This will restore automatic fan control managed by the NVIDIA driver.

### Testing Fan Control

Test fan control by stepping through different fan speeds:

```bash
./gpu_fan_step_test.py
```

This script cycles through fan speeds (30%, 50%, 65%, 80%, 100%) and displays temperature, fan speed, and power consumption readings. You can monitor the results in real-time using:

```bash
watch -n1 nvidia-smi --query-gpu=temperature.gpu,fan.speed,power.draw --format=csv,noheader,nounits
```

## Files

- **nvfan.py**: Main fan control script with temperature-based fan curve
- **gpu_set_fan.py**: Utility to manually set fan speed for a specific GPU
- **gpu_fan_step_test.py**: Testing script for fan control functionality
- **nvfan-reset.py**: Script to reset all GPUs to default fan speeds
- **nvfan.service**: Systemd service file for running fan control as a background service

## Customization

### Adjusting the Fan Curve

Edit the `TARGETS` list in `nvfan.py` to customize the temperature-to-fan-speed mapping:

```python
TARGETS = [
    (40, 35),   # At 40°C, set fan to 35%
    (50, 50),   # At 50°C, set fan to 50%
    # Add more temperature thresholds as needed
]
```

### Changing Update Interval

Modify the `SLEEP` variable in `nvfan.py` to change how often the script checks and updates fan speeds (default: 5 seconds).

## Troubleshooting

- **Permission errors**: Ensure you have root privileges or proper permissions to control GPU fans
- **Fan control not working**: Verify that your GPU supports manual fan control via NVML
- **Service not starting**: Check systemd logs with `sudo journalctl -u nvfan.service`

## Notes

- RTX 6000 Pro Blackwell cards typically use fan index 0 for manual control
- The scripts handle multiple GPUs automatically
- Fan control requires appropriate hardware and driver support
- Running as a systemd service ensures fan control persists across reboots

## License

This project is provided as-is for managing GPU fan curves on RTX 6000 Pro Blackwell systems.
