# sys-widget

Always-on-top HUD displaying CPU usage, GPU VRAM, and GPU temperature. Refreshes every 5 seconds.

```
[CPU: 14.2% ] | [GPU: 5.1/8.0 GB | 68°C]
```

## Dependencies

```bash
pip install dearpygui pynvml psutil
```

## Usage

```bash
python widget.py
```
> [!WARNING]
> Requires an NVIDIA GPU.