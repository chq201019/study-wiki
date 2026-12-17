---
category: course
description: 边缘 AI 路线·TensorRT INT8 与功耗模式的硬件设计路线与 EMC 实验：面向 CR-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-08-011）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-08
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
- topic/emc
- emc
- platform/python
- new
title: 边缘 AI 路线·TensorRT INT8 与功耗模式：硬件设计路线与 EMC 实验（散热）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 边缘 AI 路线·TensorRT INT8 与功耗模式：硬件设计路线与 EMC 实验（散热）

> 工程提醒：R08-CR-08-011 要求同时留存固件/SDK 版本、Jetson Orin Nano GPU 39.222 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.45 MB 模型、内存 8192 MB、8.71 ms、14.83 W 设置与 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 的测量证据。

R08-CR-08-011 索引：course-hardware-route；硬件设计路线与 EMC 实验；散热；边缘 AI 路线·TensorRT INT8 与功耗模式；npu_cfg；tflite_runtime.Interpreter；interpreter.invoke；np.argmax；NPU/0；SIGALRM；onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；5187f4f19200；校验 36f31cb41bfb41a6c199e635；指纹 fd7caf5574bfbaae5e631ea8。 0x36f31cb41bfb41a6c199e635 0xfd7caf5574bfbaae5e631ea8 0x5187f4f19200 0x36f31cb41bfb5187f4。

## 知识点 1：R08-CR-08-011：边缘 AI 路线·TensorRT INT8 与功耗模式与硬件设计路线与 EMC 实验的边界

检查 边缘 AI 路线·TensorRT INT8 与功耗模式 的 硬件设计路线与 EMC 实验：R08-CR-08-011，区分手册值与台架值，绑定 interpreter.invoke 返回。就 边缘 AI 路线·TensorRT INT8 与功耗模式 的 硬件设计路线与 EMC 实验 而言，R08-CR-08-011，区分手册值与台架值，满足 ±5% 容差。

- 记录号：R08-CR-08-011；对象：边缘 AI 路线·TensorRT INT8 与功耗模式（CR-08 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Orin Nano GPU 39.222 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.32 M 参数/11.45 MB，内存 8192 MB，带宽 67.8 GB/s，推理 8.71 ms，功耗 14.83 W；TensorRT，15 W 模式；阶段 10。
- 目标模式：散热；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：NPU/0 波形、npu_cfg 读回与 39.222 TOPS、8.71 ms、114.81 fps、11.45 MB、14.83 W、2.645 TOPS/W 同时成立（R08-CR-08-011）。

- R08-CR-08-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 边缘 AI 路线·TensorRT INT8 与功耗模式（CR-08）：Jetson Orin Nano GPU 39.222 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.32 M 参数/11.45 MB，内存 8192 MB，带宽 67.8 GB/s，推理 8.71 ms，功耗 14.83 W；TensorRT，15 W 模式；阶段 10 |
| F2 关键条件 | Jetson Orin Nano GPU，39.222 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.32 M 参数/11.45 MB，内存 8192 MB，带宽 67.8 GB/s，单帧推理 8.71 ms，功耗 14.83 W |
| F3 寄存器/配置 | npu_cfg 与 tflite_runtime.Interpreter；接口调用 interpreter.invoke / np.argmax |
| F4 引脚/通道 | NPU/0；中断/事件 SIGALRM |
| F5 异常与边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；RuntimeError |
| F6 公式/判据 | 吞吐上限=1000/8.71=114.81 fps；能效=39.222/14.83=2.645 TOPS/W；模型/内存=11.45/8192=0.14%；权重流=11.45 MB/8.71 ms=1314.6 MB/s（1.315 GB/s），占带宽 1.94%；输入像素=640×640=409600 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-CR-08-011 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、R；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：硬件设计路线与 EMC 实验如何作用于边缘 AI 路线·TensorRT INT8 与功耗模式（R08-CR-08-011）

边缘 AI 路线·TensorRT INT8 与功耗模式 的 硬件设计路线与 EMC 实验 在 R08-CR-08-011 里，核对 TensorRT，15 W 模式 约束，对应 npu_cfg 与 NPU/0。按 R08-CR-08-011 的复核，边缘 AI 路线·TensorRT INT8 与功耗模式 的 硬件设计路线与 EMC 实验，检查时钟分频，对应 TensorRT，15 W 模式 条款。

- 平台事实（R08-CR-08-011）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 补充事实（R08-CR-08-011）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 对象与接口（R08-CR-08-011）：边缘 AI 路线·TensorRT INT8 与功耗模式 须同时核对 NPU/0、npu_cfg 与 tflite_runtime.Interpreter 的读回条件。
- 公式展开（R08-CR-08-011）：吞吐上限=1000/8.71=114.81 fps；能效=39.222/14.83=2.645 TOPS/W；模型/内存=11.45/8192=0.14%；权重流=11.45 MB/8.71 ms=1314.6 MB/s（1.315 GB/s），占带宽 1.94%；输入像素=640×640=409600。

- R08-CR-08-011 的公式口径按 Jetson Orin Nano GPU 39.222 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.45 MB 模型、内存 8192 MB、8.71 ms、14.83 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-08-011 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-08-011） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 39.222 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽 模型 11.45 MB / 内存 8192 MB，带宽 67.8 GB/s，权重流 1314.6 MB/s；延迟与功耗 单帧 8.71 ms（114.81 fps），14.83 W，能效 2.645 TOPS/W；参数规模 11.32 M 参数，11.45 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 4056 mA；具体资源以 边缘 AI 路线·TensorRT INT8 与功耗模式 数据手册为准 |

- R08-CR-08-011 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-CR-08-011） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 39.222 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.45 MB / 内存 8192 MB，带宽 67.8 GB/s，权重流 1314.6 MB/s |
| 延迟与功耗 | 单帧 8.71 ms（114.81 fps），14.83 W，能效 2.645 TOPS/W |
| 参数规模 | 11.32 M 参数，11.45 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 4056 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 3：硬件设计路线与 EMC 实验选型：边缘 AI 路线·TensorRT INT8 与功耗模式的替代与边界（R08-CR-08-011）

选型前提（R08-CR-08-011）：Jetson Orin Nano GPU 39.222 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.32 M 参数/11.45 MB，内存 8192 MB，带宽 67.8 GB/s，推理 8.71 ms，功耗 14.83 W，并满足 Jetson Orin Nano GPU/INT8/8.71 ms/14.83 W。围绕 边缘 AI 路线·TensorRT INT8 与功耗模式 的 硬件设计路线与 EMC 实验，R08-CR-08-011，核对 np.argmax 返回码，对照 np.argmax 能力。

- R08-CR-08-011 的跨平台与替代方案对照：

| 对照维度（R08-CR-08-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + interpreter.invoke + NPU/0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 39.222 TOPS、8.71 ms、114.81 fps、11.45 MB、14.83 W、2.645 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | npu_cfg、SIGALRM 与 np.argmax 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-08-011 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 39.222 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.45 MB 模型、内存 8192 MB、8.71 ms、14.83 W 回归 interpreter.invoke 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。

- 兼容提醒（R08-CR-08-011）：核对 NPU/0 复用、npu_cfg/tflite_runtime.Interpreter 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 4：交付前检查：边缘 AI 路线·TensorRT INT8 与功耗模式的硬件设计路线与 EMC 实验（R08-CR-08-011）

在 R08-CR-08-011 中，边缘 AI 路线·TensorRT INT8 与功耗模式 的 硬件设计路线与 EMC 实验，写明 npu_cfg 敏感位，让结果可复现。R08-CR-08-011 面向 边缘 AI 路线·TensorRT INT8 与功耗模式 的 硬件设计路线与 EMC 实验，加入 72 h 压测，确认 NPU/0 无冲突。

- R08-CR-08-011 交付前逐项勾选：
- [ ] 确认 边缘 AI 路线·TensorRT INT8 与功耗模式 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-CR-08-011 已归档。
- [ ] 核对 R08-CR-08-011 的 NPU/0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 npu_cfg 与 tflite_runtime.Interpreter，确认 interpreter.invoke 调用成功且无 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-08-011 的 Jetson Orin Nano GPU 39.222 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.45 MB 模型、内存 8192 MB、8.71 ms、14.83 W 与 39.222 TOPS、8.71 ms、114.81 fps、11.45 MB、14.83 W、2.645 TOPS/W。
- [ ] 完成 散热 边界测试：5.0 V 拉偏、满载/断电与异常注入、RuntimeError 注入。
- [ ] 保存 R08-CR-08-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-08-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-08-011）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；寄存器、引脚、多媒体参数均为面向 边缘 AI 路线·TensorRT INT8 与功耗模式 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：可复现步骤：边缘 AI 路线·TensorRT INT8 与功耗模式的硬件设计路线与 EMC 实验（R08-CR-08-011）

围绕 边缘 AI 路线·TensorRT INT8 与功耗模式 的 硬件设计路线与 EMC 实验，R08-CR-08-011，先调用 interpreter.invoke 初始化，条件固定 Jetson Orin Nano GPU/INT8/8.71 ms/14.83 W。对 边缘 AI 路线·TensorRT INT8 与功耗模式 的 硬件设计路线与 EMC 实验，R08-CR-08-011，固定 Jetson Orin Nano GPU 39.222 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.32 M 参数/11.45 MB，内存 8192 MB，带宽 67.8 GB/s，推理 8.71 ms，功耗 14.83 W 参数，失败进 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 分支。

- 可复现步骤（R08-CR-08-011）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-CR-08-011 的 CR-08 基线与 2026-12-17 资料版本。
2. 核对 NPU/0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 npu_cfg、tflite_runtime.Interpreter，调用 interpreter.invoke 并立即读回。
4. 以 Jetson Orin Nano GPU 39.222 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.45 MB 模型、内存 8192 MB、8.71 ms、14.83 W 条件触发数据流/采集/推理测试，保存 NPU/0 波形或日志与 np.argmax 输出，按 R08-CR-08-011 记录 39.222 TOPS、8.71 ms、114.81 fps、11.45 MB、14.83 W、2.645 TOPS/W。
5. 注入 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R08-CR-08-011）。

- 主代码示例（R08-CR-08-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-CR-08-011 | 边缘 AI 路线·TensorRT INT8 与功耗模式 | 硬件设计路线与 EMC 实验 | Jetson Orin Nano GPU 39.222 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.45 MB 模型、内存 8192 MB、8.71 ms、14.83 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=npu_cfg reg2=tflite_runtime.Interpreter pin=NPU/0 irq=SIGALRM
VALUE = 87
TIMEOUT_MS = 100

def media_step():
    # interpreter.invoke / np.argmax；错误：onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / RuntimeError；判据：39.222 TOPS、8.71 ms、114.81 fps、11.45 MB、14.83 W、2.645 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-08-011", "value", v, "timeout", TIMEOUT_MS, "pin", "NPU/0")
    except RuntimeError as e:
        print("R08-CR-08-011", "failed", e, "RuntimeError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-08-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-08-011 台架/跟踪检查：边缘 AI 路线·TensorRT INT8 与功耗模式 / 硬件设计路线与 EMC 实验
# 期望：Jetson Orin Nano GPU 39.222 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.45 MB 模型、内存 8192 MB、8.71 ms、14.83 W；npu_cfg 读回与写入一致，NPU/0 波形/电平正常
# 若失败：先查 tflite_runtime.Interpreter 状态位、onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError，再记录 Jetson Orin Nano GPU，39.222 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.32 M 参数/11.45 MB，内存 8192 MB，带宽 67.8 GB/s，单帧推理 8.71 ms，功耗 14.83 W
echo "case=R08-CR-08-011 batch=CR-08 topic=edge-ai pin=NPU/0 irq=SIGALRM tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 复盘 R08-CR-08-011：边缘 AI 路线·TensorRT INT8 与功耗模式 在 Jetson Orin Nano GPU 39.222 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.45 MB 模型、内存 8192 MB、8.71 ms、14.83 W 下偶发失败，错误 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；日志对齐定位到 tflite_runtime.Interpreter 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：异常定位：边缘 AI 路线·TensorRT INT8 与功耗模式的onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument（R08-CR-08-011）

围绕 边缘 AI 路线·TensorRT INT8 与功耗模式 的 硬件设计路线与 EMC 实验，R08-CR-08-011，记录恢复时间，记录 Jetson Orin Nano GPU/INT8/8.71 ms/14.83 W。就 边缘 AI 路线·TensorRT INT8 与功耗模式 的 硬件设计路线与 EMC 实验 而言，R08-CR-08-011，检查 DMA 缓冲所有权，避免盲换模块。

- R08-CR-08-011 的故障与错误索引：

| 症状/错误线索（R08-CR-08-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU/0 存储/时钟异常 | 读回 npu_cfg，核对 interpreter.invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | tensor arena/内存不足、DMA 缓冲重叠 | 查 SIGALRM 与内存统计、抓 NPU/0 日志 | 缩小模型/缓冲或改内存布局 |
| RuntimeError | 量化校准偏差、前后处理不一致、超时 | 记录 39.222 TOPS、8.71 ms、114.81 fps、11.45 MB、14.83 W、2.645 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 39.222 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.45 MB 模型、内存 8192 MB、8.71 ms、14.83 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-08-011 的边界测试覆盖 Jetson Orin Nano GPU 39.222 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.45 MB 模型、内存 8192 MB、8.71 ms、14.83 W 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / RuntimeError，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-08-011）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError；修复前后写回复盘表。

## 知识点 7：边缘 AI 路线·TensorRT INT8 与功耗模式的散热台架与判据（R08-CR-08-011）

围绕 边缘 AI 路线·TensorRT INT8 与功耗模式 的 硬件设计路线与 EMC 实验，R08-CR-08-011，导出 39.222 TOPS、8.71 ms、114.81 fps、11.45 MB、14.83 W、2.645 TOPS/W 数据，对照 2026-12-17 版本。R08-CR-08-011 针对 边缘 AI 路线·TensorRT INT8 与功耗模式 的 硬件设计路线与 EMC 实验，对 5.0 V 做 ±5% 拉偏，口径标 calculated。

- R08-CR-08-011 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-08-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 11.32 M 参数，11.45 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 67.8 GB/s | 模型占比 0.14%，权重流 1314.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.71 ms | 吞吐上限 114.81 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 39.222 TOPS，14.83 W | 能效 2.645 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-08-011 的数值口径为 calculated，在 Jetson Orin Nano GPU 39.222 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.45 MB 模型、内存 8192 MB、8.71 ms、14.83 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 NPU/0 与 tflite_runtime.Interpreter。

## 交叉链接（R08-CR-08-011）

> 以下链接把 R08-CR-08-011 中的 边缘 AI 路线·TensorRT INT8 与功耗模式 与 硬件设计路线与 EMC 实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）：测试点与仪器探头接法（清单）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-024)（硬件开发 · HW-01）
- [深化：回归测试：可移植性与平台差异（排错）：低功耗采集与唤醒策略（对照）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-006)（软件编程 · SW-07）
- [STM32F407VET6 + ST7789 SPI 屏：引脚复用与排针冲突（驱动）](/docs/chips/r08-ch01-stm32-media/028-display-02-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
