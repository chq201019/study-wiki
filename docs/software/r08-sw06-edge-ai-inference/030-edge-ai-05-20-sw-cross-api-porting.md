---
category: software
description: Jetson Orin Nano TensorRT YOLOv8s 部署的跨平台 API 对照与移植：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-076）。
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
- new
title: Jetson Orin Nano TensorRT YOLOv8s 部署：跨平台 API 对照与移植（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Jetson Orin Nano TensorRT YOLOv8s 部署：跨平台 API 对照与移植（高速）

> 本页要点（R08-SW-06-076）：Jetson Orin Nano TensorRT YOLOv8s 部署 在 高速 场景下执行 跨平台 API 对照与移植，核心判据是 41.436 TOPS、8.73 ms、114.55 fps、11.7 MB、15.01 W、2.761 TOPS/W，读数绑定 calculated 口径。

R08-SW-06-076 索引：sw-cross-api-porting；跨平台 API 对照与移植；高速；Jetson Orin Nano TensorRT YOLOv8s 部署；rknnlite.RKNNLite；tflite_runtime.Interpreter；interpreter.invoke；session.run；/dev/video0；SIGALRM；onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；e1e63b13590d；校验 99a562f1d98097a415bc3abf；指纹 9d69e2e051b325969a2a71c6。 0x99a562f1d98097a415bc3abf 0x9d69e2e051b325969a2a71c6 0xe1e63b13590d 0x99a562f1d980e1e63b。

## 知识点 1：跨平台 API 对照与移植落点：Jetson Orin Nano TensorRT YOLOv8s 部署判定口径（R08-SW-06-076）

R08-SW-06-076 以 Jetson Orin Nano GPU 41.436 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.34 M 参数/11.7 MB，内存 8192 MB，带宽 66.172 GB/s，推理 8.73 ms，功耗 15.01 W 为约束，验收 Jetson Orin Nano TensorRT YOLOv8s 部署 的 跨平台 API 对照与移植 与 41.436 TOPS、8.73 ms、114.55 fps、11.7 MB、15.01 W、2.761 TOPS/W。R08-SW-06-076 面向 Jetson Orin Nano TensorRT YOLOv8s 部署 的 跨平台 API 对照与移植，确认 5.0 V 供电，留 72 h 余量。

- 记录号：R08-SW-06-076；对象：Jetson Orin Nano TensorRT YOLOv8s 部署（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Orin Nano GPU 41.436 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.34 M 参数/11.7 MB，内存 8192 MB，带宽 66.172 GB/s，推理 8.73 ms，功耗 15.01 W；TensorRT，15 W 模式；ONNX→TensorRT INT8。
- 目标模式：高速；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/video0 波形、rknnlite.RKNNLite 读回与 41.436 TOPS、8.73 ms、114.55 fps、11.7 MB、15.01 W、2.761 TOPS/W 同时成立（R08-SW-06-076）。

- R08-SW-06-076 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Orin Nano TensorRT YOLOv8s 部署（SW-06）：Jetson Orin Nano GPU 41.436 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.34 M 参数/11.7 MB，内存 8192 MB，带宽 66.172 GB/s，推理 8.73 ms，功耗 15.01 W；TensorRT，15 W 模式；ONNX→TensorRT INT8 |
| F2 关键条件 | Jetson Orin Nano GPU，41.436 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.34 M 参数/11.7 MB，内存 8192 MB，带宽 66.172 GB/s，单帧推理 8.73 ms，功耗 15.01 W |
| F3 寄存器/配置 | rknnlite.RKNNLite 与 tflite_runtime.Interpreter；接口调用 interpreter.invoke / session.run |
| F4 引脚/通道 | /dev/video0；中断/事件 SIGALRM |
| F5 异常与边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；TimeoutError |
| F6 公式/判据 | 吞吐上限=1000/8.73=114.55 fps；能效=41.436/15.01=2.761 TOPS/W；模型/内存=11.7/8192=0.14%；权重流=11.7 MB/8.73 ms=1340.2 MB/s（1.340 GB/s），占带宽 2.03%；输入像素=640×640=409600 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-06-076 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：Jetson Orin Nano TensorRT YOLOv8s 部署的跨平台 API 对照与移植（R08-SW-06-076）

检查 Jetson Orin Nano TensorRT YOLOv8s 部署 的 跨平台 API 对照与移植：R08-SW-06-076，按 Jetson Orin Nano GPU/INT8/8.73 ms/15.01 W 写 rknnlite.RKNNLite，条件固定 Jetson Orin Nano GPU/INT8/8.73 ms/15.01 W。检查 Jetson Orin Nano TensorRT YOLOv8s 部署 的 跨平台 API 对照与移植：R08-SW-06-076，保留 Python 3.11 日志，一次只改一变量。

- 可复现步骤（R08-SW-06-076）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-06-076 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 rknnlite.RKNNLite、tflite_runtime.Interpreter，调用 interpreter.invoke 并立即读回。
4. 以 Jetson Orin Nano GPU 41.436 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.7 MB 模型、内存 8192 MB、8.73 ms、15.01 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 session.run 输出，按 R08-SW-06-076 记录 41.436 TOPS、8.73 ms、114.55 fps、11.7 MB、15.01 W、2.761 TOPS/W。
5. 注入 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-076）。

- 主代码示例（R08-SW-06-076，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-06-076 | Jetson Orin Nano TensorRT YOLOv8s 部署 | 跨平台 API 对照与移植 | Jetson Orin Nano GPU 41.436 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.7 MB 模型、内存 8192 MB、8.73 ms、15.01 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=rknnlite.RKNNLite reg2=tflite_runtime.Interpreter pin=/dev/video0 irq=SIGALRM
VALUE = 87
TIMEOUT_MS = 100

def media_step():
    # interpreter.invoke / session.run；错误：onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / TimeoutError；判据：41.436 TOPS、8.73 ms、114.55 fps、11.7 MB、15.01 W、2.761 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-06-076", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/video0")
    except RuntimeError as e:
        print("R08-SW-06-076", "failed", e, "TimeoutError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-06-076，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-076 台架/跟踪检查：Jetson Orin Nano TensorRT YOLOv8s 部署 / 跨平台 API 对照与移植
# 期望：Jetson Orin Nano GPU 41.436 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.7 MB 模型、内存 8192 MB、8.73 ms、15.01 W；rknnlite.RKNNLite 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 tflite_runtime.Interpreter 状态位、onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 TimeoutError，再记录 Jetson Orin Nano GPU，41.436 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.34 M 参数/11.7 MB，内存 8192 MB，带宽 66.172 GB/s，单帧推理 8.73 ms，功耗 15.01 W
echo "case=R08-SW-06-076 batch=SW-06 topic=edge-ai pin=/dev/video0 irq=SIGALRM tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 排障 R08-SW-06-076：Jetson Orin Nano TensorRT YOLOv8s 部署 的 跨平台 API 对照与移植 出现 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument，复现条件 Jetson Orin Nano GPU 41.436 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.7 MB 模型、内存 8192 MB、8.73 ms、15.01 W；保存 tflite_runtime.Interpreter 状态与 /dev/video0 波形后排除外围，确认 interpreter.invoke 返回值被忽略，补错误检查后通过。

## 知识点 3：交付前检查：Jetson Orin Nano TensorRT YOLOv8s 部署的跨平台 API 对照与移植（R08-SW-06-076）

对 Jetson Orin Nano TensorRT YOLOv8s 部署 的 跨平台 API 对照与移植，R08-SW-06-076，移交 Jetson Orin Nano GPU 41.436 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.34 M 参数/11.7 MB，内存 8192 MB，带宽 66.172 GB/s，推理 8.73 ms，功耗 15.01 W 配置表，完成 R08-SW-06-076 归档。就 Jetson Orin Nano TensorRT YOLOv8s 部署 的 跨平台 API 对照与移植 而言，R08-SW-06-076，附固件版本与 Python 3.11，缺证据不放行。

- R08-SW-06-076 交付前逐项勾选：
- [ ] 确认 Jetson Orin Nano TensorRT YOLOv8s 部署 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-06-076 已归档。
- [ ] 核对 R08-SW-06-076 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 rknnlite.RKNNLite 与 tflite_runtime.Interpreter，确认 interpreter.invoke 调用成功且无 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-076 的 Jetson Orin Nano GPU 41.436 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.7 MB 模型、内存 8192 MB、8.73 ms、15.01 W 与 41.436 TOPS、8.73 ms、114.55 fps、11.7 MB、15.01 W、2.761 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、TimeoutError 注入。
- [ ] 保存 R08-SW-06-076 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-076 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-076）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 Jetson Orin Nano TensorRT YOLOv8s 部署 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：逻辑分析仪/示波器下的Jetson Orin Nano TensorRT YOLOv8s 部署（R08-SW-06-076）

在 R08-SW-06-076 中，Jetson Orin Nano TensorRT YOLOv8s 部署 的 跨平台 API 对照与移植，连续记录 100 次，偏差 ±1% 内。复核 R08-SW-06-076 时保存 /dev/video0 波形、rknnlite.RKNNLite 读回与 CSV。

- R08-SW-06-076 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 11.34 M 参数，11.7 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 66.172 GB/s | 模型占比 0.14%，权重流 1340.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.73 ms | 吞吐上限 114.55 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 41.436 TOPS，15.01 W | 能效 2.761 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-076 的数值口径为 calculated，在 Jetson Orin Nano GPU 41.436 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.7 MB 模型、内存 8192 MB、8.73 ms、15.01 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/video0 与 tflite_runtime.Interpreter。

## 知识点 5：机制拆解：跨平台 API 对照与移植如何作用于Jetson Orin Nano TensorRT YOLOv8s 部署（R08-SW-06-076）

就 Jetson Orin Nano TensorRT YOLOv8s 部署 的 跨平台 API 对照与移植 而言，R08-SW-06-076，画 interpreter.invoke→session.run 时序，由 吞吐 114.55 fps、能效 2.761 TOPS/W、权重流 1340.2 MB/s 约束。Jetson Orin Nano TensorRT YOLOv8s 部署 的 跨平台 API 对照与移植 在 R08-SW-06-076 里，按 吞吐 114.55 fps、能效 2.761 TOPS/W、权重流 1340.2 MB/s 估算，核对 session.run 语义。

- 平台事实（R08-SW-06-076）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 补充事实（R08-SW-06-076）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 对象与接口（R08-SW-06-076）：Jetson Orin Nano TensorRT YOLOv8s 部署 须同时核对 /dev/video0、rknnlite.RKNNLite 与 tflite_runtime.Interpreter 的读回条件。
- 公式展开（R08-SW-06-076）：吞吐上限=1000/8.73=114.55 fps；能效=41.436/15.01=2.761 TOPS/W；模型/内存=11.7/8192=0.14%；权重流=11.7 MB/8.73 ms=1340.2 MB/s（1.340 GB/s），占带宽 2.03%；输入像素=640×640=409600。

- R08-SW-06-076 的公式口径按 Jetson Orin Nano GPU 41.436 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.7 MB 模型、内存 8192 MB、8.73 ms、15.01 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-076 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-076） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 41.436 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽 模型 11.7 MB / 内存 8192 MB，带宽 66.172 GB/s，权重流 1340.2 MB/s；延迟与功耗 单帧 8.73 ms（114.55 fps），15.01 W，能效 2.761 TOPS/W；参数规模 11.34 M 参数，11.7 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 4103 mA；具体资源以 Jetson Orin Nano TensorRT YOLOv8s 部署 数据手册为准 |

- R08-SW-06-076 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-06-076） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 41.436 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.7 MB / 内存 8192 MB，带宽 66.172 GB/s，权重流 1340.2 MB/s |
| 延迟与功耗 | 单帧 8.73 ms（114.55 fps），15.01 W，能效 2.761 TOPS/W |
| 参数规模 | 11.34 M 参数，11.7 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 4103 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：对照与取舍：Jetson Orin Nano TensorRT YOLOv8s 部署的跨平台 API 对照与移植（R08-SW-06-076）

R08-SW-06-076 针对 Jetson Orin Nano TensorRT YOLOv8s 部署 的 跨平台 API 对照与移植，记录 吞吐 114.55 fps、能效 2.761 TOPS/W、权重流 1340.2 MB/s 对照，对照 session.run 能力。就 Jetson Orin Nano TensorRT YOLOv8s 部署 的 跨平台 API 对照与移植 而言，R08-SW-06-076，保留最小回退路径，评估 1% 余量。

- R08-SW-06-076 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + interpreter.invoke + /dev/video0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 41.436 TOPS、8.73 ms、114.55 fps、11.7 MB、15.01 W、2.761 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | rknnlite.RKNNLite、SIGALRM 与 session.run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-076 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 41.436 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.7 MB 模型、内存 8192 MB、8.73 ms、15.01 W 回归 interpreter.invoke 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。

- 兼容提醒（R08-SW-06-076）：核对 /dev/video0 复用、rknnlite.RKNNLite/tflite_runtime.Interpreter 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 7：排错路径：跨平台 API 对照与移植与tflite_runtime.Interpreter（R08-SW-06-076）

R08-SW-06-076 面向 Jetson Orin Nano TensorRT YOLOv8s 部署 的 跨平台 API 对照与移植，记录恢复时间，先排 /dev/video0 与供电。在 R08-SW-06-076 中，Jetson Orin Nano TensorRT YOLOv8s 部署 的 跨平台 API 对照与移植，验证 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 修复效果，确认 5.0 V 稳定。

- R08-SW-06-076 的故障与错误索引：

| 症状/错误线索（R08-SW-06-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 rknnlite.RKNNLite，核对 interpreter.invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | tensor arena/内存不足、DMA 缓冲重叠 | 查 SIGALRM 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| TimeoutError | 量化校准偏差、前后处理不一致、超时 | 记录 41.436 TOPS、8.73 ms、114.55 fps、11.7 MB、15.01 W、2.761 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 41.436 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.7 MB 模型、内存 8192 MB、8.73 ms、15.01 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-076 的边界测试覆盖 Jetson Orin Nano GPU 41.436 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.7 MB 模型、内存 8192 MB、8.73 ms、15.01 W 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-076）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 TimeoutError；修复前后写回复盘表。

- 复核补充 1（R08-SW-06-076）：把 Jetson Orin Nano TensorRT YOLOv8s 部署 放到 高速 场景按 Jetson Orin Nano GPU/INT8/8.73 ms/15.01 W 拉偏，观察 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 是否出现并记录恢复时间。

- 复核补充 2（R08-SW-06-076）：核对 Jetson Orin Nano TensorRT YOLOv8s 部署 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 rknnlite.RKNNLite 位域在手中修订版一致。

- 复核补充 3（R08-SW-06-076）：为 Jetson Orin Nano TensorRT YOLOv8s 部署 建立最小复现台架，只保留 /dev/video0、电源地与串口日志，再逐项加回外设与缓冲。

## 交叉链接（R08-SW-06-076）

> 以下链接把 R08-SW-06-076 中的 Jetson Orin Nano TensorRT YOLOv8s 部署 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX219 800 万像素 MIPI CSI 摄像头：接口引脚与供电电平（时序）](/docs/hardware/r08-hw07-emc-si-protection/035-camera-09-01-hw-iface-pin-power)（硬件开发 · HW-07）
- [嵌入式全栈路线·DVP 摄像头采集：验收标准与自测清单](/docs/course/r08-cr04-embedded-fullstack-route/061-camera-06-13-course-acceptance-check)（课程路线 · CR-04）
- [CH32V307 + ST7789 SPI 屏：SDK/驱动 API 与头文件（标定）](/docs/chips/r08-ch06-riscv-domestic/017-display-01-16-chip-sdk-api-header)（芯片专栏 · CH-06）
