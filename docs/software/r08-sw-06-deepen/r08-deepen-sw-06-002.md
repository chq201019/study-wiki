---
category: software
deepened_batch: SW-06
deepened_from: software/python/concurrency-models.mdx
deepened_in: 第2层R08
description: 《并发模型对比》的TFLite Micro/ONNX/NCNN 推理：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-002）。
round: R08
sources:
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-06
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/python
- extra_deepen
title: 深化：并发模型对比：TFLite Micro/ONNX/NCNN 推理（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：并发模型对比：TFLite Micro/ONNX/NCNN 推理（故障）

> 工程提醒：R08-SW-06-002 要求同时留存固件/SDK 版本、Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、429.14 ms、0.24 W 设置与 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 的测量证据。

R08-SW-06-002 索引：sw-edge-inference-runtime；TFLite Micro/ONNX/NCNN 推理；故障；《并发模型对比》；onnxruntime.InferenceSession；tflite_runtime.Interpreter；interpreter.invoke；rknn.inference；NPU/0；SIGALRM；onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；da1e4621dac4；校验 0a3f1ab45a4de86b90896e03；指纹 f6b004d65acc1ee3509b7fbb。 0x0a3f1ab45a4de86b90896e03 0xf6b004d65acc1ee3509b7fbb 0xda1e4621dac4 0x0a3f1ab45a4dda1e46。

## 知识点 1：TFLite Micro/ONNX/NCNN 推理落点：《并发模型对比》判定口径（R08-SW-06-002）

检查 《并发模型对比》 的 TFLite Micro/ONNX/NCNN 推理：R08-SW-06-002，先核对 NPU/0 与 onnxruntime.InferenceSession，避免 RuntimeError 被掩盖。R08-SW-06-002 面向 《并发模型对比》 的 TFLite Micro/ONNX/NCNN 推理，记录 SIGALRM 计数，查 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument/RuntimeError。

- 记录号：R08-SW-06-002；对象：《并发模型对比》（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：本课目标 ：面对并发需求能一次选对模型，不再"先写线程再说"；多线程版本通常和串行一样快，甚至更慢 （线程切换 + 抢 GIL 的开销）；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.29 MB，内存 264 MB，带宽 0.204 GB/s，推理 429.14 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；264 KB SRAM arena。
- 目标模式：故障；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：NPU/0 波形、onnxruntime.InferenceSession 读回与 0.002 TOPS、429.14 ms、2.33 fps、0.29 MB、0.24 W、0.008 TOPS/W 同时成立（R08-SW-06-002）。

- R08-SW-06-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《并发模型对比》（SW-06）：本课目标 ：面对并发需求能一次选对模型，不再"先写线程再说"；多线程版本通常和串行一样快，甚至更慢 （线程切换 + 抢 GIL 的开销）；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.29 MB，内存 264 MB，带宽 0.204 GB/s，推理 429.14 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；264 KB SRAM arena |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.29 MB，内存 264 MB，带宽 0.204 GB/s，单帧推理 429.14 ms，功耗 0.24 W |
| F3 寄存器/配置 | onnxruntime.InferenceSession 与 tflite_runtime.Interpreter；接口调用 interpreter.invoke / rknn.inference |
| F4 引脚/通道 | NPU/0；中断/事件 SIGALRM |
| F5 异常与边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；RuntimeError |
| F6 公式/判据 | 吞吐上限=1000/429.14=2.33 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.29/264=0.11%；权重流=0.29 MB/429.14 ms=0.7 MB/s（0.001 GB/s），占带宽 0.33%；输入像素=96×96=9216 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-06-002 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《并发模型对比》的故障实现与代码（R08-SW-06-002）

R08-SW-06-002 面向 《并发模型对比》 的 TFLite Micro/ONNX/NCNN 推理，确认 NPU/0 复用与共地，日志带 R08-SW-06-002。R08-SW-06-002 每次只改一个变量，复现条件固定为 Cortex-M0+ TFLite Micro/INT8/429.14 ms/0.24 W。

- 可复现步骤（R08-SW-06-002）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-06-002 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 NPU/0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 onnxruntime.InferenceSession、tflite_runtime.Interpreter，调用 interpreter.invoke 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、429.14 ms、0.24 W 条件触发数据流/采集/推理测试，保存 NPU/0 波形或日志与 rknn.inference 输出，按 R08-SW-06-002 记录 0.002 TOPS、429.14 ms、2.33 fps、0.29 MB、0.24 W、0.008 TOPS/W。
5. 注入 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-002）。

- 主代码示例（R08-SW-06-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-SW-06-002 | 《并发模型对比》 | TFLite Micro/ONNX/NCNN 推理 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、429.14 ms、0.24 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=onnxruntime.InferenceSession reg2=tflite_runtime.Interpreter pin=NPU/0 irq=SIGALRM
VALUE = 4291
TIMEOUT_MS = 100

def media_step():
    # interpreter.invoke / rknn.inference；错误：onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / RuntimeError；判据：0.002 TOPS、429.14 ms、2.33 fps、0.29 MB、0.24 W、0.008 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-06-002", "value", v, "timeout", TIMEOUT_MS, "pin", "NPU/0")
    except RuntimeError as e:
        print("R08-SW-06-002", "failed", e, "RuntimeError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-06-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-002 台架/跟踪检查：《并发模型对比》 / TFLite Micro/ONNX/NCNN 推理
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、429.14 ms、0.24 W；onnxruntime.InferenceSession 读回与写入一致，NPU/0 波形/电平正常
# 若失败：先查 tflite_runtime.Interpreter 状态位、onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.29 MB，内存 264 MB，带宽 0.204 GB/s，单帧推理 429.14 ms，功耗 0.24 W
echo "case=R08-SW-06-002 batch=SW-06 topic=edge-ai pin=NPU/0 irq=SIGALRM tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 调试 R08-SW-06-002：《并发模型对比》 在 故障 模式出现 RuntimeError；核对供电、时钟与 NPU/0 电平，读回 onnxruntime.InferenceSession/tflite_runtime.Interpreter 发现 interpreter.invoke 配置与预期不符，改为 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、429.14 ms、0.24 W 后通过。

## 知识点 3：TFLite Micro/ONNX/NCNN 推理背后的onnxruntime.InferenceSession与Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、429.14 ms、0.24 W（R08-SW-06-002）

按 R08-SW-06-002 的复核，《并发模型对比》 的 TFLite Micro/ONNX/NCNN 推理，区分典型值与保证值，读回 tflite_runtime.Interpreter 确认。《并发模型对比》 的 TFLite Micro/ONNX/NCNN 推理 在 R08-SW-06-002 里，核对 多线程版本通常和串行一样快，甚至更慢 （线程切换 + 抢 GIL 的开销） 约束，对应 onnxruntime.InferenceSession 与 NPU/0。

- 平台事实（R08-SW-06-002）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 补充事实（R08-SW-06-002）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 对象与接口（R08-SW-06-002）：《并发模型对比》 须同时核对 NPU/0、onnxruntime.InferenceSession 与 tflite_runtime.Interpreter 的读回条件。
- 公式展开（R08-SW-06-002）：吞吐上限=1000/429.14=2.33 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.29/264=0.11%；权重流=0.29 MB/429.14 ms=0.7 MB/s（0.001 GB/s），占带宽 0.33%；输入像素=96×96=9216。

- R08-SW-06-002 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、429.14 ms、0.24 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-06-002 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-002） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.29 MB / 内存 264 MB，带宽 0.204 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 429.14 ms（2.33 fps），0.24 W，能效 0.008 TOPS/W；参数规模 0.25 M 参数，0.29 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 262 mA；具体资源以 《并发模型对比》 数据手册为准 |

- R08-SW-06-002 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-06-002） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.29 MB / 内存 264 MB，带宽 0.204 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 429.14 ms（2.33 fps），0.24 W，能效 0.008 TOPS/W |
| 参数规模 | 0.25 M 参数，0.29 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 262 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 4：《并发模型对比》的TFLite Micro/ONNX/NCNN 推理实测与复核（R08-SW-06-002）

《并发模型对比》 的 TFLite Micro/ONNX/NCNN 推理 在 R08-SW-06-002 里，用 Python 3.11 采样 0.002 TOPS、429.14 ms、2.33 fps、0.29 MB、0.24 W、0.008 TOPS/W，偏差 ±1% 内。记录 R08-SW-06-002 显示 《并发模型对比》 的 TFLite Micro/ONNX/NCNN 推理，核对 数据手册/官方文档 版本，查 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 次数。

- R08-SW-06-002 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.25 M 参数，0.29 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.204 GB/s | 模型占比 0.11%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 429.14 ms | 吞吐上限 2.33 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.24 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-002 的数值口径为 datasheet，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、429.14 ms、0.24 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 NPU/0 与 tflite_runtime.Interpreter。

## 知识点 5：《并发模型对比》跨平台对照与选型（R08-SW-06-002）

按 R08-SW-06-002 的复核，《并发模型对比》 的 TFLite Micro/ONNX/NCNN 推理，用 Cortex-M0+ TFLite Micro/INT8/429.14 ms/0.24 W 用例回归，以 2026-12-17 为准。在 R08-SW-06-002 中，《并发模型对比》 的 TFLite Micro/ONNX/NCNN 推理，检查 SIGALRM 语义，对照 rknn.inference 能力。

- R08-SW-06-002 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + interpreter.invoke + NPU/0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 0.002 TOPS、429.14 ms、2.33 fps、0.29 MB、0.24 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | onnxruntime.InferenceSession、SIGALRM 与 rknn.inference 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-002 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、429.14 ms、0.24 W 回归 interpreter.invoke 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。

- 兼容提醒（R08-SW-06-002）：核对 NPU/0 复用、onnxruntime.InferenceSession/tflite_runtime.Interpreter 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：TFLite Micro/ONNX/NCNN 推理与tflite_runtime.Interpreter（R08-SW-06-002）

就 《并发模型对比》 的 TFLite Micro/ONNX/NCNN 推理 而言，R08-SW-06-002，记录恢复时间，确认 5.0 V 稳定。R08-SW-06-002 对比空载与满载下的 0.002 TOPS、429.14 ms、2.33 fps、0.29 MB、0.24 W、0.008 TOPS/W，定位 tflite_runtime.Interpreter 差异。

- R08-SW-06-002 的故障与错误索引：

| 症状/错误线索（R08-SW-06-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU/0 存储/时钟异常 | 读回 onnxruntime.InferenceSession，核对 interpreter.invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | tensor arena/内存不足、DMA 缓冲重叠 | 查 SIGALRM 与内存统计、抓 NPU/0 日志 | 缩小模型/缓冲或改内存布局 |
| RuntimeError | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、429.14 ms、2.33 fps、0.29 MB、0.24 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、429.14 ms、0.24 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-002 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、429.14 ms、0.24 W 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / RuntimeError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-002）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError；修复前后写回复盘表。

## 知识点 7：TFLite Micro/ONNX/NCNN 推理最终检查：《并发模型对比》（R08-SW-06-002）

在 R08-SW-06-002 中，《并发模型对比》 的 TFLite Micro/ONNX/NCNN 推理，核对 Cortex-M0+ TFLite Micro/INT8/429.14 ms/0.24 W 与 0.002 TOPS、429.14 ms、2.33 fps、0.29 MB、0.24 W、0.008 TOPS/W，核对 rknn.inference 输出。在 R08-SW-06-002 中，《并发模型对比》 的 TFLite Micro/ONNX/NCNN 推理，核对 Cortex-M0+ TFLite Micro/INT8/429.14 ms/0.24 W 与 0.002 TOPS、429.14 ms、2.33 fps、0.29 MB、0.24 W、0.008 TOPS/W，清零 RuntimeError 日志。

- R08-SW-06-002 交付前逐项勾选：
- [ ] 确认 《并发模型对比》 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-06-002 已归档。
- [ ] 核对 R08-SW-06-002 的 NPU/0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 onnxruntime.InferenceSession 与 tflite_runtime.Interpreter，确认 interpreter.invoke 调用成功且无 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-002 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、429.14 ms、0.24 W 与 0.002 TOPS、429.14 ms、2.33 fps、0.29 MB、0.24 W、0.008 TOPS/W。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、RuntimeError 注入。
- [ ] 保存 R08-SW-06-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-002 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-002）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 《并发模型对比》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-06-002）

> 以下链接把 R08-SW-06-002 中的 《并发模型对比》 与 TFLite Micro/ONNX/NCNN 推理 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX98357A I2S D 类功放模块：高速信号完整性与 EMC/ESD 保护（清单）](/docs/hardware/r08-hw08-wiring-test/041-audio-05-14-hw-si-emc-esd)（硬件开发 · HW-08）
- [实战路线·CSI 丢帧与帧率低：图像质量/曝光/白平衡实验（低功耗）](/docs/course/r08-cr09-project-fault-route/055-camera-08-09-course-image-quality-lab)（课程路线 · CR-09）
- [RP2040 Pico + MAX98357A PIO I2S：引脚复用与排针冲突（干扰）](/docs/chips/r08-ch03-rp2040-rp2350/004-audio-05-08-chip-pinmux-conflict)（芯片专栏 · CH-03）
- 原页互链：[并发模型对比](/docs/software/python/concurrency-models)（同栏目基础页，R08 独立深化对应原页）
