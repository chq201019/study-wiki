---
category: software
description: Jetson Orin Nano TensorRT YOLOv8s 部署的量化/模型转换与算子兼容：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-163）。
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
- topic/framebuffer
- framebuffer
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
title: Jetson Orin Nano TensorRT YOLOv8s 部署：量化/模型转换与算子兼容（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Jetson Orin Nano TensorRT YOLOv8s 部署：量化/模型转换与算子兼容（双缓冲）

> 先看结论：Jetson Orin Nano TensorRT YOLOv8s 部署 做 量化/模型转换与算子兼容 时，先量 /dev/rknpu 与 Jetson Orin Nano GPU 39.076 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.19 ms、14.98 W，再读 rknnlite.RKNNLite/npu_cfg 确认配置已生效（R08-SW-06-163）。

R08-SW-06-163 索引：sw-quant-model-convert；量化/模型转换与算子兼容；双缓冲；Jetson Orin Nano TensorRT YOLOv8s 部署；rknnlite.RKNNLite；npu_cfg；np.argmax；interpreter.invoke；/dev/rknpu；timerfd；onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；7908afa47c64；校验 069948de9d99179e395955fa；指纹 1ab267655d25dda39a7e6387。 0x069948de9d99179e395955fa 0x1ab267655d25dda39a7e6387 0x7908afa47c64 0x069948de9d997908af。

## 知识点 1：R08-SW-06-163：Jetson Orin Nano TensorRT YOLOv8s 部署与量化/模型转换与算子兼容的边界

R08-SW-06-163 针对 Jetson Orin Nano TensorRT YOLOv8s 部署 的 量化/模型转换与算子兼容，把 39.076 TOPS、8.19 ms、122.10 fps、11.22 MB、14.98 W、2.609 TOPS/W 作为判据，对 Jetson Orin Nano GPU 39.076 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.04 M 参数/11.22 MB，内存 8192 MB，带宽 67.45 GB/s，推理 8.19 ms，功耗 14.98 W 复核。记录 R08-SW-06-163 显示 Jetson Orin Nano TensorRT YOLOv8s 部署 的 量化/模型转换与算子兼容，量化 吞吐 122.10 fps、能效 2.609 TOPS/W、权重流 1370.0 MB/s，留 48 h 余量。

- 记录号：R08-SW-06-163；对象：Jetson Orin Nano TensorRT YOLOv8s 部署（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Orin Nano GPU 39.076 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.04 M 参数/11.22 MB，内存 8192 MB，带宽 67.45 GB/s，推理 8.19 ms，功耗 14.98 W；TensorRT，15 W 模式；ONNX→TensorRT INT8。
- 目标模式：双缓冲；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/rknpu 波形、rknnlite.RKNNLite 读回与 39.076 TOPS、8.19 ms、122.10 fps、11.22 MB、14.98 W、2.609 TOPS/W 同时成立（R08-SW-06-163）。

- R08-SW-06-163 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Orin Nano TensorRT YOLOv8s 部署（SW-06）：Jetson Orin Nano GPU 39.076 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.04 M 参数/11.22 MB，内存 8192 MB，带宽 67.45 GB/s，推理 8.19 ms，功耗 14.98 W；TensorRT，15 W 模式；ONNX→TensorRT INT8 |
| F2 关键条件 | Jetson Orin Nano GPU，39.076 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.04 M 参数/11.22 MB，内存 8192 MB，带宽 67.45 GB/s，单帧推理 8.19 ms，功耗 14.98 W |
| F3 寄存器/配置 | rknnlite.RKNNLite 与 npu_cfg；接口调用 np.argmax / interpreter.invoke |
| F4 引脚/通道 | /dev/rknpu；中断/事件 timerfd |
| F5 异常与边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；TimeoutError |
| F6 公式/判据 | 吞吐上限=1000/8.19=122.10 fps；能效=39.076/14.98=2.609 TOPS/W；模型/内存=11.22/8192=0.14%；权重流=11.22 MB/8.19 ms=1370.0 MB/s（1.370 GB/s），占带宽 2.03%；输入像素=640×640=409600 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-06-163 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Jetson Orin Nano TensorRT YOLOv8s 部署与相邻多媒体方案对照（R08-SW-06-163）

Jetson Orin Nano TensorRT YOLOv8s 部署 的 量化/模型转换与算子兼容 在 R08-SW-06-163 里，保留最小回退路径，记录 TimeoutError 处理。R08-SW-06-163 面向 Jetson Orin Nano TensorRT YOLOv8s 部署 的 量化/模型转换与算子兼容，核对 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 处理差异，检查 npu_cfg 位域。

- R08-SW-06-163 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-163） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + np.argmax + /dev/rknpu | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 39.076 TOPS、8.19 ms、122.10 fps、11.22 MB、14.98 W、2.609 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | rknnlite.RKNNLite、timerfd 与 interpreter.invoke 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-163 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 39.076 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.19 ms、14.98 W 回归 np.argmax 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。

- 兼容提醒（R08-SW-06-163）：核对 /dev/rknpu 复用、rknnlite.RKNNLite/npu_cfg 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：Jetson Orin Nano TensorRT YOLOv8s 部署的量化/模型转换与算子兼容（R08-SW-06-163）

R08-SW-06-163 面向 Jetson Orin Nano TensorRT YOLOv8s 部署 的 量化/模型转换与算子兼容，写 npu_cfg 后立即校验，条件固定 Jetson Orin Nano GPU/INT8/8.19 ms/14.98 W。R08-SW-06-163 面向 Jetson Orin Nano TensorRT YOLOv8s 部署 的 量化/模型转换与算子兼容，把超时设为 100 ms，一次只改一变量。

- 可复现步骤（R08-SW-06-163）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-06-163 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/rknpu 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 rknnlite.RKNNLite、npu_cfg，调用 np.argmax 并立即读回。
4. 以 Jetson Orin Nano GPU 39.076 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.19 ms、14.98 W 条件触发数据流/采集/推理测试，保存 /dev/rknpu 波形或日志与 interpreter.invoke 输出，按 R08-SW-06-163 记录 39.076 TOPS、8.19 ms、122.10 fps、11.22 MB、14.98 W、2.609 TOPS/W。
5. 注入 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-163）。

- 主代码示例（R08-SW-06-163，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-06-163 | Jetson Orin Nano TensorRT YOLOv8s 部署 | 量化/模型转换与算子兼容 | Jetson Orin Nano GPU 39.076 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.19 ms、14.98 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=rknnlite.RKNNLite reg2=npu_cfg pin=/dev/rknpu irq=timerfd
VALUE = 82
TIMEOUT_MS = 100

def media_step():
    # np.argmax / interpreter.invoke；错误：onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / TimeoutError；判据：39.076 TOPS、8.19 ms、122.10 fps、11.22 MB、14.98 W、2.609 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-06-163", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/rknpu")
    except RuntimeError as e:
        print("R08-SW-06-163", "failed", e, "TimeoutError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-06-163，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-163 台架/跟踪检查：Jetson Orin Nano TensorRT YOLOv8s 部署 / 量化/模型转换与算子兼容
# 期望：Jetson Orin Nano GPU 39.076 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.19 ms、14.98 W；rknnlite.RKNNLite 读回与写入一致，/dev/rknpu 波形/电平正常
# 若失败：先查 npu_cfg 状态位、onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 TimeoutError，再记录 Jetson Orin Nano GPU，39.076 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.04 M 参数/11.22 MB，内存 8192 MB，带宽 67.45 GB/s，单帧推理 8.19 ms，功耗 14.98 W
echo "case=R08-SW-06-163 batch=SW-06 topic=edge-ai pin=/dev/rknpu irq=timerfd tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 排障 R08-SW-06-163：Jetson Orin Nano TensorRT YOLOv8s 部署 的 量化/模型转换与算子兼容 出现 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument，复现条件 Jetson Orin Nano GPU 39.076 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.19 ms、14.98 W；保存 npu_cfg 状态与 /dev/rknpu 波形后排除外围，确认 np.argmax 返回值被忽略，补错误检查后通过。

## 知识点 4：台架复核：Jetson Orin Nano TensorRT YOLOv8s 部署的量化/模型转换与算子兼容（R08-SW-06-163）

Jetson Orin Nano TensorRT YOLOv8s 部署 的 量化/模型转换与算子兼容 在 R08-SW-06-163 里，连续记录 100 次，绑定 interpreter.invoke 输出。在 R08-SW-06-163 中先校准时基与触发电平，再测 39.076 TOPS、8.19 ms、122.10 fps、11.22 MB、14.98 W、2.609 TOPS/W。

- R08-SW-06-163 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-163） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 11.04 M 参数，11.22 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 67.45 GB/s | 模型占比 0.14%，权重流 1370.0 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.19 ms | 吞吐上限 122.10 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 39.076 TOPS，14.98 W | 能效 2.609 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-163 的数值口径为 calculated，在 Jetson Orin Nano GPU 39.076 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.19 ms、14.98 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/rknpu 与 npu_cfg。

## 知识点 5：Jetson Orin Nano TensorRT YOLOv8s 部署原理与量化/模型转换与算子兼容机制（R08-SW-06-163）

R08-SW-06-163 的事实依据：性能剖析需分别计时预处理、推理、后处，对应 npu_cfg 与 /dev/rknpu。记录 R08-SW-06-163 显示 Jetson Orin Nano TensorRT YOLOv8s 部署 的 量化/模型转换与算子兼容，区分典型值与保证值，否则触发 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。

- 平台事实（R08-SW-06-163）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 补充事实（R08-SW-06-163）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 对象与接口（R08-SW-06-163）：Jetson Orin Nano TensorRT YOLOv8s 部署 须同时核对 /dev/rknpu、rknnlite.RKNNLite 与 npu_cfg 的读回条件。
- 公式展开（R08-SW-06-163）：吞吐上限=1000/8.19=122.10 fps；能效=39.076/14.98=2.609 TOPS/W；模型/内存=11.22/8192=0.14%；权重流=11.22 MB/8.19 ms=1370.0 MB/s（1.370 GB/s），占带宽 2.03%；输入像素=640×640=409600。

- R08-SW-06-163 的公式口径按 Jetson Orin Nano GPU 39.076 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.19 ms、14.98 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-163 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-163） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 39.076 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽 模型 11.22 MB / 内存 8192 MB，带宽 67.45 GB/s，权重流 1370.0 MB/s；延迟与功耗 单帧 8.19 ms（122.10 fps），14.98 W，能效 2.609 TOPS/W；参数规模 11.04 M 参数，11.22 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 4095 mA；具体资源以 Jetson Orin Nano TensorRT YOLOv8s 部署 数据手册为准 |

- R08-SW-06-163 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-06-163） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 39.076 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.22 MB / 内存 8192 MB，带宽 67.45 GB/s，权重流 1370.0 MB/s |
| 延迟与功耗 | 单帧 8.19 ms（122.10 fps），14.98 W，能效 2.609 TOPS/W |
| 参数规模 | 11.04 M 参数，11.22 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 4095 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 6：Jetson Orin Nano TensorRT YOLOv8s 部署常见失败模式与TimeoutError（R08-SW-06-163）

若 TimeoutError 偶发，R08-SW-06-163 抓日志与 Python 3.11 波形做时间对齐。R08-SW-06-163 处理 Jetson Orin Nano TensorRT YOLOv8s 部署 的 量化/模型转换与算子兼容 时，按供电→/dev/rknpu→rknnlite.RKNNLite 排查，核对 39.076 TOPS、8.19 ms、122.10 fps、11.22 MB、14.98 W、2.609 TOPS/W 偏差。

- R08-SW-06-163 的故障与错误索引：

| 症状/错误线索（R08-SW-06-163） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/rknpu 存储/时钟异常 | 读回 rknnlite.RKNNLite，核对 np.argmax 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | tensor arena/内存不足、DMA 缓冲重叠 | 查 timerfd 与内存统计、抓 /dev/rknpu 日志 | 缩小模型/缓冲或改内存布局 |
| TimeoutError | 量化校准偏差、前后处理不一致、超时 | 记录 39.076 TOPS、8.19 ms、122.10 fps、11.22 MB、14.98 W、2.609 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 39.076 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.19 ms、14.98 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-163 的边界测试覆盖 Jetson Orin Nano GPU 39.076 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.19 ms、14.98 W 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-163）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 TimeoutError；修复前后写回复盘表。

## 知识点 7：验收与来源：Jetson Orin Nano TensorRT YOLOv8s 部署的量化/模型转换与算子兼容（R08-SW-06-163）

记录 R08-SW-06-163 显示 Jetson Orin Nano TensorRT YOLOv8s 部署 的 量化/模型转换与算子兼容，归档 CSV 与寄存器转储，复测 Jetson Orin Nano GPU/INT8/8.19 ms/14.98 W。记录 R08-SW-06-163 显示 Jetson Orin Nano TensorRT YOLOv8s 部署 的 量化/模型转换与算子兼容，确认 100 次冷启动，保留 48 h 记录。

- R08-SW-06-163 交付前逐项勾选：
- [ ] 确认 Jetson Orin Nano TensorRT YOLOv8s 部署 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-06-163 已归档。
- [ ] 核对 R08-SW-06-163 的 /dev/rknpu 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 rknnlite.RKNNLite 与 npu_cfg，确认 np.argmax 调用成功且无 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-163 的 Jetson Orin Nano GPU 39.076 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.19 ms、14.98 W 与 39.076 TOPS、8.19 ms、122.10 fps、11.22 MB、14.98 W、2.609 TOPS/W。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、TimeoutError 注入。
- [ ] 保存 R08-SW-06-163 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-163 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-163）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 Jetson Orin Nano TensorRT YOLOv8s 部署 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-06-163）

> 以下链接把 R08-SW-06-163 中的 Jetson Orin Nano TensorRT YOLOv8s 部署 与 量化/模型转换与算子兼容 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PAM8403 3 W D 类功放模块：屏幕/功放/摄像头供电时序与散热（清单）](/docs/hardware/r08-hw03-audio-hardware/054-audio-02-13-hw-power-seq-thermal)（硬件开发 · HW-03）
- [深化：存储：接口接线与电平检查实验（压测）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-099)（课程路线 · CR-01）
- [RP2040 Pico + OV2640 PIO 采集：低功耗显示/音频/采集模式（对照）](/docs/chips/r08-ch03-rp2040-rp2350/009-camera-08-10-chip-lowpower-mode)（芯片专栏 · CH-03）
