import time
from pynvml import *
import dearpygui.dearpygui as dpg
from psutil import cpu_percent

nvmlInit()
handle = nvmlDeviceGetHandleByIndex(0)

dpg.create_context()

with dpg.window(tag="ResourceWindow"):
    dpg.add_text("", tag="stats")

dpg.create_viewport(
    decorated=False,
    width=300,
    height=36,
    always_on_top=True
)

dpg.set_viewport_pos([810, 0])
dpg.setup_dearpygui()
dpg.show_viewport()
dpg.set_primary_window("ResourceWindow", True)
last_update = 0

while dpg.is_dearpygui_running():

    now = time.time()

    if now - last_update >= 5:
        cpu = cpu_percent(interval=None)
        temp = nvmlDeviceGetTemperature(handle, NVML_TEMPERATURE_GPU)
        memory = nvmlDeviceGetMemoryInfo(handle)

        dpg.set_value(
            "stats",
            f"[CPU: {cpu:.1f}% ] | [GPU: {memory.used / 1024**3:.1f}/{memory.total / 1024**3:.1f} GB | {temp}°C]"
        )

        last_update = now

    dpg.render_dearpygui_frame()

dpg.destroy_context()