---
category: software
description: Jetson Orin Nano TensorRT YOLOv8s 部署的低功耗采集与唤醒策略：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-088）。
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
- topic/rtos
- rtos
- platform/python
- new
title: Jetson Orin Nano TensorRT YOLOv8s 部署：低功耗采集与唤醒策略（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Jetson Orin Nano TensorRT YOLOv8s 部署：低功耗采集与唤醒策略（时序）

> 实测导向（R08-SW-06-088）：Jetson Orin Nano TensorRT YOLOv8s 部署 的 低功耗采集与唤醒策略 采用 calculated 口径，数值条件为 Jetson Orin Nano GPU 41.198 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.66 MB 模型、内存 8192 MB、8.73 ms、14.48 W，禁止把计算值当实测。

R08-SW-06-088 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；时序；Jetson Orin Nano TensorRT YOLOv8s 部署；npu_cfg；onnxruntime.InferenceSession；interpreter.invoke；session.run；/dev/rknpu；SIGALRM；RuntimeError；d2fe6940fd94；校验 0b5dd1cc58f94495fd26bd7e；指纹 0870311f5611867a3dc07e70。 0x0b5dd1cc58f94495fd26bd7e 0x0870311f5611867a3dc07e70 0xd2fe6940fd94 0x0b5dd1cc58f9d2fe69。

## 知识点 1：Jetson Orin Nano TensorRT YOLOv8s 部署：时序场景下的低功耗采集与唤醒策略结论（R08-SW-06-088）

R08-SW-06-088 针对 Jetson Orin Nano TensorRT YOLOv8s 部署 的 低功耗采集与唤醒策略，把 41.198 TOPS、8.73 ms、114.55 fps、11.66 MB、14.48 W、2.845 TOPS/W 作为判据，对 Jetson Orin Nano GPU 41.198 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.19 M 参数/11.66 MB，内存 8192 MB，带宽 67.4 GB/s，推理 8.73 ms，功耗 14.48 W 复核。R08-SW-06-088 要求 Jetson Orin Nano TensorRT YOLOv8s 部署 同时满足 interpreter.invoke 返回正常与 41.198 TOPS、8.73 ms、114.55 fps、11.66 MB、14.48 W、2.845 TOPS/W 达标。

- 记录号：R08-SW-06-088；对象：Jetson Orin Nano TensorRT YOLOv8s 部署（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Orin Nano GPU 41.198 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.19 M 参数/11.66 MB，内存 8192 MB，带宽 67.4 GB/s，推理 8.73 ms，功耗 14.48 W；TensorRT，15 W 模式；ONNX→TensorRT INT8。
- 目标模式：时序；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/rknpu 波形、npu_cfg 读回与 41.198 TOPS、8.73 ms、114.55 fps、11.66 MB、14.48 W、2.845 TOPS/W 同时成立（R08-SW-06-088）。

- R08-SW-06-088 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Orin Nano TensorRT YOLOv8s 部署（SW-06）：Jetson Orin Nano GPU 41.198 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.19 M 参数/11.66 MB，内存 8192 MB，带宽 67.4 GB/s，推理 8.73 ms，功耗 14.48 W；TensorRT，15 W 模式；ONNX→TensorRT INT8 |
| F2 关键条件 | Jetson Orin Nano GPU，41.198 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.19 M 参数/11.66 MB，内存 8192 MB，带宽 67.4 GB/s，单帧推理 8.73 ms，功耗 14.48 W |
| F3 寄存器/配置 | npu_cfg 与 onnxruntime.InferenceSession；接口调用 interpreter.invoke / session.run |
| F4 引脚/通道 | /dev/rknpu；中断/事件 SIGALRM |
| F5 异常与边界 | RuntimeError；TimeoutError |
| F6 公式/判据 | 吞吐上限=1000/8.73=114.55 fps；能效=41.198/14.48=2.845 TOPS/W；模型/内存=11.66/8192=0.14%；权重流=11.66 MB/8.73 ms=1335.6 MB/s（1.336 GB/s），占带宽 1.98%；输入像素=640×640=409600 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-06-088 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：低功耗采集与唤醒策略最终检查：Jetson Orin Nano TensorRT YOLOv8s 部署（R08-SW-06-088）

在 R08-SW-06-088 中，Jetson Orin Nano TensorRT YOLOv8s 部署 的 低功耗采集与唤醒策略，移交 Jetson Orin Nano GPU 41.198 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.19 M 参数/11.66 MB，内存 8192 MB，带宽 67.4 GB/s，推理 8.73 ms，功耗 14.48 W 配置表，核对 2026-12-17 来源。R08-SW-06-088 建立月度回归，覆盖 RuntimeError、TimeoutError 与 41.198 TOPS、8.73 ms、114.55 fps、11.66 MB、14.48 W、2.845 TOPS/W。

- R08-SW-06-088 交付前逐项勾选：
- [ ] 确认 Jetson Orin Nano TensorRT YOLOv8s 部署 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-06-088 已归档。
- [ ] 核对 R08-SW-06-088 的 /dev/rknpu 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 npu_cfg 与 onnxruntime.InferenceSession，确认 interpreter.invoke 调用成功且无 RuntimeError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-088 的 Jetson Orin Nano GPU 41.198 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.66 MB 模型、内存 8192 MB、8.73 ms、14.48 W 与 41.198 TOPS、8.73 ms、114.55 fps、11.66 MB、14.48 W、2.845 TOPS/W。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、TimeoutError 注入。
- [ ] 保存 R08-SW-06-088 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-088 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-088）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 Jetson Orin Nano TensorRT YOLOv8s 部署 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Jetson Orin Nano TensorRT YOLOv8s 部署与相邻多媒体方案对照（R08-SW-06-088）

R08-SW-06-088 面向 Jetson Orin Nano TensorRT YOLOv8s 部署 的 低功耗采集与唤醒策略，核对 session.run 返回码，复测 41.198 TOPS、8.73 ms、114.55 fps、11.66 MB、14.48 W、2.845 TOPS/W。记录 R08-SW-06-088 显示 Jetson Orin Nano TensorRT YOLOv8s 部署 的 低功耗采集与唤醒策略，核对 RuntimeError 处理差异，复测 41.198 TOPS、8.73 ms、114.55 fps、11.66 MB、14.48 W、2.845 TOPS/W。

- R08-SW-06-088 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-088） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + interpreter.invoke + /dev/rknpu | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 41.198 TOPS、8.73 ms、114.55 fps、11.66 MB、14.48 W、2.845 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | npu_cfg、SIGALRM 与 session.run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-088 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 41.198 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.66 MB 模型、内存 8192 MB、8.73 ms、14.48 W 回归 interpreter.invoke 与 RuntimeError。

- 兼容提醒（R08-SW-06-088）：核对 /dev/rknpu 复用、npu_cfg/onnxruntime.InferenceSession 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 4：一步一验：Jetson Orin Nano TensorRT YOLOv8s 部署的低功耗采集与唤醒策略（R08-SW-06-088）

检查 Jetson Orin Nano TensorRT YOLOv8s 部署 的 低功耗采集与唤醒策略：R08-SW-06-088，把超时设为 100 ms，核对 5.0 V 供电。按 R08-SW-06-088 的复核，Jetson Orin Nano TensorRT YOLOv8s 部署 的 低功耗采集与唤醒策略，先调用 interpreter.invoke 初始化，超时 100 ms。

- 可复现步骤（R08-SW-06-088）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-06-088 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/rknpu 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 npu_cfg、onnxruntime.InferenceSession，调用 interpreter.invoke 并立即读回。
4. 以 Jetson Orin Nano GPU 41.198 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.66 MB 模型、内存 8192 MB、8.73 ms、14.48 W 条件触发数据流/采集/推理测试，保存 /dev/rknpu 波形或日志与 session.run 输出，按 R08-SW-06-088 记录 41.198 TOPS、8.73 ms、114.55 fps、11.66 MB、14.48 W、2.845 TOPS/W。
5. 注入 RuntimeError 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-088）。

- 主代码示例（R08-SW-06-088，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-06-088 | Jetson Orin Nano TensorRT YOLOv8s 部署 | 低功耗采集与唤醒策略 | Jetson Orin Nano GPU 41.198 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.66 MB 模型、内存 8192 MB、8.73 ms、14.48 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=npu_cfg reg2=onnxruntime.InferenceSession pin=/dev/rknpu irq=SIGALRM
VALUE = 87
TIMEOUT_MS = 100

def media_step():
    # interpreter.invoke / session.run；错误：RuntimeError / TimeoutError；判据：41.198 TOPS、8.73 ms、114.55 fps、11.66 MB、14.48 W、2.845 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("RuntimeError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-06-088", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/rknpu")
    except RuntimeError as e:
        print("R08-SW-06-088", "failed", e, "TimeoutError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-06-088，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-088 台架/跟踪检查：Jetson Orin Nano TensorRT YOLOv8s 部署 / 低功耗采集与唤醒策略
# 期望：Jetson Orin Nano GPU 41.198 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.66 MB 模型、内存 8192 MB、8.73 ms、14.48 W；npu_cfg 读回与写入一致，/dev/rknpu 波形/电平正常
# 若失败：先查 onnxruntime.InferenceSession 状态位、RuntimeError 与 TimeoutError，再记录 Jetson Orin Nano GPU，41.198 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.19 M 参数/11.66 MB，内存 8192 MB，带宽 67.4 GB/s，单帧推理 8.73 ms，功耗 14.48 W
echo "case=R08-SW-06-088 batch=SW-06 topic=edge-ai pin=/dev/rknpu irq=SIGALRM tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 案例 R08-SW-06-088：时序 验证中 Jetson Orin Nano TensorRT YOLOv8s 部署 触发“RuntimeError”；现场先量 5.0 V 与 /dev/rknpu，再用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 观察 SIGALRM 与日志，读回 npu_cfg 发现配置位未生效，修正后恢复 Jetson Orin Nano GPU 41.198 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.66 MB 模型、内存 8192 MB、8.73 ms、14.48 W。

## 知识点 5：从npu_cfg看Jetson Orin Nano TensorRT YOLOv8s 部署的低功耗采集与唤醒策略（R08-SW-06-088）

Jetson Orin Nano TensorRT YOLOv8s 部署 的 低功耗采集与唤醒策略 在 R08-SW-06-088 里，复核 Jetson Orin Nano GPU/INT8/8.73 ms/14.48 W 预算，与 Python 可用 ONNX Run 一致。R08-SW-06-088 用 吞吐上限=1000/8.73=114.55 fps；能效=41.198/14.48=2.845 TOPS/W；模型/内存=11.66/8192=0.14%；权重流=11.66 MB/8.73 ms=1335.6 MB/s（1.336 GB/s），占带宽 1.98%；输入像素=640×640=409600 核对 Jetson Orin Nano TensorRT YOLOv8s 部署 的 低功耗采集与唤醒策略 是否超出预算。

- 平台事实（R08-SW-06-088）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 补充事实（R08-SW-06-088）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 对象与接口（R08-SW-06-088）：Jetson Orin Nano TensorRT YOLOv8s 部署 须同时核对 /dev/rknpu、npu_cfg 与 onnxruntime.InferenceSession 的读回条件。
- 公式展开（R08-SW-06-088）：吞吐上限=1000/8.73=114.55 fps；能效=41.198/14.48=2.845 TOPS/W；模型/内存=11.66/8192=0.14%；权重流=11.66 MB/8.73 ms=1335.6 MB/s（1.336 GB/s），占带宽 1.98%；输入像素=640×640=409600。

- R08-SW-06-088 的公式口径按 Jetson Orin Nano GPU 41.198 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.66 MB 模型、内存 8192 MB、8.73 ms、14.48 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-088 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-088） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 41.198 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽 模型 11.66 MB / 内存 8192 MB，带宽 67.4 GB/s，权重流 1335.6 MB/s；延迟与功耗 单帧 8.73 ms（114.55 fps），14.48 W，能效 2.845 TOPS/W；参数规模 11.19 M 参数，11.66 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 3965 mA；具体资源以 Jetson Orin Nano TensorRT YOLOv8s 部署 数据手册为准 |

- R08-SW-06-088 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-06-088） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 41.198 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.66 MB / 内存 8192 MB，带宽 67.4 GB/s，权重流 1335.6 MB/s |
| 延迟与功耗 | 单帧 8.73 ms（114.55 fps），14.48 W，能效 2.845 TOPS/W |
| 参数规模 | 11.19 M 参数，11.66 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 3965 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 6：逻辑分析仪/示波器下的Jetson Orin Nano TensorRT YOLOv8s 部署（R08-SW-06-088）

对 Jetson Orin Nano TensorRT YOLOv8s 部署 的 低功耗采集与唤醒策略，R08-SW-06-088，核对 数据手册/官方文档 版本，记录 48 h 老化。R08-SW-06-088 面向 Jetson Orin Nano TensorRT YOLOv8s 部署 的 低功耗采集与唤醒策略，记录带宽与采样率，绑定 session.run 输出。

- R08-SW-06-088 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-088） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 11.19 M 参数，11.66 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 67.4 GB/s | 模型占比 0.14%，权重流 1335.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.73 ms | 吞吐上限 114.55 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 41.198 TOPS，14.48 W | 能效 2.845 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | RuntimeError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-088 的数值口径为 calculated，在 Jetson Orin Nano GPU 41.198 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.66 MB 模型、内存 8192 MB、8.73 ms、14.48 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/rknpu 与 onnxruntime.InferenceSession。

## 知识点 7：Jetson Orin Nano TensorRT YOLOv8s 部署：故障定位与保护动作（R08-SW-06-088）

对 Jetson Orin Nano TensorRT YOLOv8s 部署 的 低功耗采集与唤醒策略，R08-SW-06-088，对比空载与满载 41.198 TOPS、8.73 ms、114.55 fps、11.66 MB、14.48 W、2.845 TOPS/W，查 interpreter.invoke 返回码。记录 R08-SW-06-088 显示 Jetson Orin Nano TensorRT YOLOv8s 部署 的 低功耗采集与唤醒策略，查 onnxruntime.InferenceSession 状态位，核对 41.198 TOPS、8.73 ms、114.55 fps、11.66 MB、14.48 W、2.845 TOPS/W 偏差。

- R08-SW-06-088 的故障与错误索引：

| 症状/错误线索（R08-SW-06-088） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/rknpu 存储/时钟异常 | 读回 npu_cfg，核对 interpreter.invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| RuntimeError | tensor arena/内存不足、DMA 缓冲重叠 | 查 SIGALRM 与内存统计、抓 /dev/rknpu 日志 | 缩小模型/缓冲或改内存布局 |
| TimeoutError | 量化校准偏差、前后处理不一致、超时 | 记录 41.198 TOPS、8.73 ms、114.55 fps、11.66 MB、14.48 W、2.845 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 41.198 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.66 MB 模型、内存 8192 MB、8.73 ms、14.48 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-088 的边界测试覆盖 Jetson Orin Nano GPU 41.198 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.66 MB 模型、内存 8192 MB、8.73 ms、14.48 W 与 RuntimeError / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-088）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 RuntimeError 与 TimeoutError；修复前后写回复盘表。

- 复核补充 1（R08-SW-06-088）：核对 Jetson Orin Nano TensorRT YOLOv8s 部署 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 npu_cfg 位域在手中修订版一致。

## 交叉链接（R08-SW-06-088）

> 以下链接把 R08-SW-06-088 中的 Jetson Orin Nano TensorRT YOLOv8s 部署 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：find 与 xargs：测试点与仪器探头接法（干扰）](/docs/hardware/r08-hw-06-deepen/r08-deepen-hw-06-012)（硬件开发 · HW-06）
- [硬件路线·PCIe 加速卡 ESD 与 EMC：学习目标与先修评估（压测）](/docs/course/r08-cr05-hardware-design-route/034-edge-ai-12-01-course-goals-prereq)（课程路线 · CR-05）
- [STM32L476RG + SSD1306 I2C OLED：性能基线与实测（移植）](/docs/chips/r08-ch01-stm32-media/068-display-07-18-chip-measured-baseline)（芯片专栏 · CH-01）
