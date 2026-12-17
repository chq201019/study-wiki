---
category: software
description: Jetson Nano MobileNetV2 FP16 推理的TFLite Micro/ONNX/NCNN 推理：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-165）。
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
title: Jetson Nano MobileNetV2 FP16 推理：TFLite Micro/ONNX/NCNN 推理（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Jetson Nano MobileNetV2 FP16 推理：TFLite Micro/ONNX/NCNN 推理（故障）

> 记录 R08-SW-06-165：SW-06 的 Jetson Nano MobileNetV2 FP16 推理 在 TFLite Micro/ONNX/NCNN 推理 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-SW-06-165 索引：sw-edge-inference-runtime；TFLite Micro/ONNX/NCNN 推理；故障；Jetson Nano MobileNetV2 FP16 推理；tflite_runtime.Interpreter；rknnlite.RKNNLite；interpreter.invoke；rknn.inference；NPU/0；selectors.EpollSelector；RuntimeError；834e5f9f7982；校验 4bfffb6661faf18b4f7a15c2；指纹 91a2dd6167cf54f0fe4e8dcb。 0x4bfffb6661faf18b4f7a15c2 0x91a2dd6167cf54f0fe4e8dcb 0x834e5f9f7982 0x4bfffb6661fa834e5f。

## 知识点 1：边界先行：Jetson Nano MobileNetV2 FP16 推理的TFLite Micro/ONNX/NCNN 推理（R08-SW-06-165）

R08-SW-06-165 提醒：Jetson Nano MobileNetV2 FP16 推理 的 TFLite Micro/ONNX/NCNN 推理 区分手册值、公式值与台架基线。R08-SW-06-165 以 Jetson Nano GPU 0.459 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.54 M 参数/7.07 MB，内存 4096 MB，带宽 25.548 GB/s，推理 18.57 ms，功耗 4.97 W 为约束，验收 Jetson Nano MobileNetV2 FP16 推理 的 TFLite Micro/ONNX/NCNN 推理 与 0.459 TOPS、18.57 ms、53.85 fps、7.07 MB、4.97 W、0.092 TOPS/W。

- 记录号：R08-SW-06-165；对象：Jetson Nano MobileNetV2 FP16 推理（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Nano GPU 0.459 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.54 M 参数/7.07 MB，内存 4096 MB，带宽 25.548 GB/s，推理 18.57 ms，功耗 4.97 W；TensorRT；TensorRT + 功耗模式。
- 目标模式：故障；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：NPU/0 波形、tflite_runtime.Interpreter 读回与 0.459 TOPS、18.57 ms、53.85 fps、7.07 MB、4.97 W、0.092 TOPS/W 同时成立（R08-SW-06-165）。

- R08-SW-06-165 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Nano MobileNetV2 FP16 推理（SW-06）：Jetson Nano GPU 0.459 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.54 M 参数/7.07 MB，内存 4096 MB，带宽 25.548 GB/s，推理 18.57 ms，功耗 4.97 W；TensorRT；TensorRT + 功耗模式 |
| F2 关键条件 | Jetson Nano GPU，0.459 TOPS（FP16），模型 MobileNetV2 224×224，输入 224×224，3.54 M 参数/7.07 MB，内存 4096 MB，带宽 25.548 GB/s，单帧推理 18.57 ms，功耗 4.97 W |
| F3 寄存器/配置 | tflite_runtime.Interpreter 与 rknnlite.RKNNLite；接口调用 interpreter.invoke / rknn.inference |
| F4 引脚/通道 | NPU/0；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | RuntimeError；TimeoutError |
| F6 公式/判据 | 吞吐上限=1000/18.57=53.85 fps；能效=0.459/4.97=0.092 TOPS/W；模型/内存=7.07/4096=0.17%；权重流=7.07 MB/18.57 ms=380.7 MB/s（0.381 GB/s），占带宽 1.49%；输入像素=224×224=50176 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-06-165 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：Jetson Nano MobileNetV2 FP16 推理的TFLite Micro/ONNX/NCNN 推理（R08-SW-06-165）

Jetson Nano MobileNetV2 FP16 推理 的 TFLite Micro/ONNX/NCNN 推理 在 R08-SW-06-165 里，按 interpreter.invoke 顺序初始化，保存 Python 3.11 输出。对 Jetson Nano MobileNetV2 FP16 推理 的 TFLite Micro/ONNX/NCNN 推理，R08-SW-06-165，固定 Jetson Nano GPU 0.459 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.54 M 参数/7.07 MB，内存 4096 MB，带宽 25.548 GB/s，推理 18.57 ms，功耗 4.97 W 参数，失败进 RuntimeError 分支。

- 可复现步骤（R08-SW-06-165）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-06-165 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 NPU/0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tflite_runtime.Interpreter、rknnlite.RKNNLite，调用 interpreter.invoke 并立即读回。
4. 以 Jetson Nano GPU 0.459 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.07 MB 模型、内存 4096 MB、18.57 ms、4.97 W 条件触发数据流/采集/推理测试，保存 NPU/0 波形或日志与 rknn.inference 输出，按 R08-SW-06-165 记录 0.459 TOPS、18.57 ms、53.85 fps、7.07 MB、4.97 W、0.092 TOPS/W。
5. 注入 RuntimeError 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-165）。

- 主代码示例（R08-SW-06-165，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-06-165 | Jetson Nano MobileNetV2 FP16 推理 | TFLite Micro/ONNX/NCNN 推理 | Jetson Nano GPU 0.459 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.07 MB 模型、内存 4096 MB、18.57 ms、4.97 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=tflite_runtime.Interpreter reg2=rknnlite.RKNNLite pin=NPU/0 irq=selectors.EpollSelector
VALUE = 186
TIMEOUT_MS = 100

def media_step():
    # interpreter.invoke / rknn.inference；错误：RuntimeError / TimeoutError；判据：0.459 TOPS、18.57 ms、53.85 fps、7.07 MB、4.97 W、0.092 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("RuntimeError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-06-165", "value", v, "timeout", TIMEOUT_MS, "pin", "NPU/0")
    except RuntimeError as e:
        print("R08-SW-06-165", "failed", e, "TimeoutError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-06-165，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-165 台架/跟踪检查：Jetson Nano MobileNetV2 FP16 推理 / TFLite Micro/ONNX/NCNN 推理
# 期望：Jetson Nano GPU 0.459 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.07 MB 模型、内存 4096 MB、18.57 ms、4.97 W；tflite_runtime.Interpreter 读回与写入一致，NPU/0 波形/电平正常
# 若失败：先查 rknnlite.RKNNLite 状态位、RuntimeError 与 TimeoutError，再记录 Jetson Nano GPU，0.459 TOPS（FP16），模型 MobileNetV2 224×224，输入 224×224，3.54 M 参数/7.07 MB，内存 4096 MB，带宽 25.548 GB/s，单帧推理 18.57 ms，功耗 4.97 W
echo "case=R08-SW-06-165 batch=SW-06 topic=edge-ai pin=NPU/0 irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 案例 R08-SW-06-165：故障 验证中 Jetson Nano MobileNetV2 FP16 推理 触发“RuntimeError”；现场先量 5.0 V 与 NPU/0，再用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 观察 selectors.EpollSelector 与日志，读回 tflite_runtime.Interpreter 发现配置位未生效，修正后恢复 Jetson Nano GPU 0.459 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.07 MB 模型、内存 4096 MB、18.57 ms、4.97 W。

## 知识点 3：Jetson Nano MobileNetV2 FP16 推理的TFLite Micro/ONNX/NCNN 推理：手册口径（R08-SW-06-165）

在 R08-SW-06-165 中，Jetson Nano MobileNetV2 FP16 推理 的 TFLite Micro/ONNX/NCNN 推理，按 吞吐 53.85 fps、能效 0.092 TOPS/W、权重流 380.7 MB/s 估算，追踪 interpreter.invoke 路径。Jetson Nano MobileNetV2 FP16 推理 的 TFLite Micro/ONNX/NCNN 推理 在 R08-SW-06-165 里，区分典型值与保证值，对应 TensorRT 条款。

- 平台事实（R08-SW-06-165）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 补充事实（R08-SW-06-165）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 对象与接口（R08-SW-06-165）：Jetson Nano MobileNetV2 FP16 推理 须同时核对 NPU/0、tflite_runtime.Interpreter 与 rknnlite.RKNNLite 的读回条件。
- 公式展开（R08-SW-06-165）：吞吐上限=1000/18.57=53.85 fps；能效=0.459/4.97=0.092 TOPS/W；模型/内存=7.07/4096=0.17%；权重流=7.07 MB/18.57 ms=380.7 MB/s（0.381 GB/s），占带宽 1.49%；输入像素=224×224=50176。

- R08-SW-06-165 的公式口径按 Jetson Nano GPU 0.459 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.07 MB 模型、内存 4096 MB、18.57 ms、4.97 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-165 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-165） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Jetson Nano GPU 0.459 TOPS（FP16），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 7.07 MB / 内存 4096 MB，带宽 25.548 GB/s，权重流 380.7 MB/s；延迟与功耗 单帧 18.57 ms（53.85 fps），4.97 W，能效 0.092 TOPS/W；参数规模 3.54 M 参数，7.07 MB（FP16），模型/内存比 0.17% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1492 mA；具体资源以 Jetson Nano MobileNetV2 FP16 推理 数据手册为准 |

- R08-SW-06-165 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-06-165） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Nano GPU 0.459 TOPS（FP16），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 7.07 MB / 内存 4096 MB，带宽 25.548 GB/s，权重流 380.7 MB/s |
| 延迟与功耗 | 单帧 18.57 ms（53.85 fps），4.97 W，能效 0.092 TOPS/W |
| 参数规模 | 3.54 M 参数，7.07 MB（FP16），模型/内存比 0.17% |
| 环境/验收 | 供电 5 V ±5%、峰值 1492 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 4：Jetson Nano MobileNetV2 FP16 推理的故障台架与判据（R08-SW-06-165）

R08-SW-06-165 的台架记录含 Python 3.11 带宽、采样率与 Jetson Nano GPU/FP16/18.57 ms/4.97 W。复核 R08-SW-06-165 时保存 NPU/0 波形、tflite_runtime.Interpreter 读回与 CSV。

- R08-SW-06-165 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-165） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.54 M 参数，7.07 MB，FP16 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.548 GB/s | 模型占比 0.17%，权重流 380.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 18.57 ms | 吞吐上限 53.85 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.459 TOPS，4.97 W | 能效 0.092 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | RuntimeError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-165 的数值口径为 calculated，在 Jetson Nano GPU 0.459 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.07 MB 模型、内存 4096 MB、18.57 ms、4.97 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 NPU/0 与 rknnlite.RKNNLite。

## 知识点 5：排错路径：TFLite Micro/ONNX/NCNN 推理与rknnlite.RKNNLite（R08-SW-06-165）

R08-SW-06-165 先设 1 s 退避，避免重试掩盖 RuntimeError。R08-SW-06-165 面向 Jetson Nano MobileNetV2 FP16 推理 的 TFLite Micro/ONNX/NCNN 推理，设 1 s 重试退避，补测 TimeoutError 回归。

- R08-SW-06-165 的故障与错误索引：

| 症状/错误线索（R08-SW-06-165） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU/0 存储/时钟异常 | 读回 tflite_runtime.Interpreter，核对 interpreter.invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| RuntimeError | tensor arena/内存不足、DMA 缓冲重叠 | 查 selectors.EpollSelector 与内存统计、抓 NPU/0 日志 | 缩小模型/缓冲或改内存布局 |
| TimeoutError | 量化校准偏差、前后处理不一致、超时 | 记录 0.459 TOPS、18.57 ms、53.85 fps、7.07 MB、4.97 W、0.092 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Nano GPU 0.459 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.07 MB 模型、内存 4096 MB、18.57 ms、4.97 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-165 的边界测试覆盖 Jetson Nano GPU 0.459 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.07 MB 模型、内存 4096 MB、18.57 ms、4.97 W 与 RuntimeError / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-165）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 RuntimeError 与 TimeoutError；修复前后写回复盘表。

## 知识点 6：Jetson Nano MobileNetV2 FP16 推理的TFLite Micro/ONNX/NCNN 推理归档与下一步（R08-SW-06-165）

检查 Jetson Nano MobileNetV2 FP16 推理 的 TFLite Micro/ONNX/NCNN 推理：R08-SW-06-165，核对 2026-12-17 日期，保留 72 h 记录。遇到 Jetson Nano MobileNetV2 FP16 推理 的 TFLite Micro/ONNX/NCNN 推理 时，R08-SW-06-165，写明 tflite_runtime.Interpreter 敏感位，完成 R08-SW-06-165 归档。

- R08-SW-06-165 交付前逐项勾选：
- [ ] 确认 Jetson Nano MobileNetV2 FP16 推理 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-06-165 已归档。
- [ ] 核对 R08-SW-06-165 的 NPU/0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tflite_runtime.Interpreter 与 rknnlite.RKNNLite，确认 interpreter.invoke 调用成功且无 RuntimeError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-165 的 Jetson Nano GPU 0.459 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.07 MB 模型、内存 4096 MB、18.57 ms、4.97 W 与 0.459 TOPS、18.57 ms、53.85 fps、7.07 MB、4.97 W、0.092 TOPS/W。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、TimeoutError 注入。
- [ ] 保存 R08-SW-06-165 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-165 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-165）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 Jetson Nano MobileNetV2 FP16 推理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Jetson Nano MobileNetV2 FP16 推理的故障版本差异与兼容（R08-SW-06-165）

按 R08-SW-06-165 的复核，Jetson Nano MobileNetV2 FP16 推理 的 TFLite Micro/ONNX/NCNN 推理，核对 rknn.inference 返回码，复测 0.459 TOPS、18.57 ms、53.85 fps、7.07 MB、4.97 W、0.092 TOPS/W。围绕 Jetson Nano MobileNetV2 FP16 推理 的 TFLite Micro/ONNX/NCNN 推理，R08-SW-06-165，评估 0.5% 余量，记录 TimeoutError 处理。

- R08-SW-06-165 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-165） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + interpreter.invoke + NPU/0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 0.459 TOPS、18.57 ms、53.85 fps、7.07 MB、4.97 W、0.092 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tflite_runtime.Interpreter、selectors.EpollSelector 与 rknn.inference 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-165 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Nano GPU 0.459 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.07 MB 模型、内存 4096 MB、18.57 ms、4.97 W 回归 interpreter.invoke 与 RuntimeError。

- 兼容提醒（R08-SW-06-165）：核对 NPU/0 复用、tflite_runtime.Interpreter/rknnlite.RKNNLite 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-SW-06-165）：把 Jetson Nano MobileNetV2 FP16 推理 的 TFLite Micro/ONNX/NCNN 推理 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R08-SW-06-165）：在 Jetson Nano MobileNetV2 FP16 推理 的 故障 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 3（R08-SW-06-165）：对 Jetson Nano MobileNetV2 FP16 推理 的 TFLite Micro/ONNX/NCNN 推理 再做一次交叉验证，同时记录 NPU/0 波形、tflite_runtime.Interpreter 读回、selectors.EpollSelector 计数与 0.459 TOPS、18.57 ms、53.85 fps、7.07 MB、4.97 W、0.092 TOPS/W。

- 复核补充 4（R08-SW-06-165）：把 Jetson Nano MobileNetV2 FP16 推理 放到 故障 场景按 Jetson Nano GPU/FP16/18.57 ms/4.97 W 拉偏，观察 RuntimeError 是否出现并记录恢复时间。

- 复核补充 5（R08-SW-06-165）：核对 Jetson Nano MobileNetV2 FP16 推理 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 tflite_runtime.Interpreter 位域在手中修订版一致。

- 复核补充 6（R08-SW-06-165）：为 Jetson Nano MobileNetV2 FP16 推理 建立最小复现台架，只保留 NPU/0、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 7（R08-SW-06-165）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 0.459 TOPS、18.57 ms、53.85 fps、7.07 MB、4.97 W、0.092 TOPS/W 可重复。

## 交叉链接（R08-SW-06-165）

> 以下链接把 R08-SW-06-165 中的 Jetson Nano MobileNetV2 FP16 推理 与 TFLite Micro/ONNX/NCNN 推理 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Coral USB Accelerator（Edge TPU）：测试点与仪器探头接法（接线）](/docs/hardware/r08-hw07-emc-si-protection/020-edge-ai-15-15-hw-testpoint-instrument)（硬件开发 · HW-07）
- [l6·RK3588 三核 NPU 边缘盒子：学习计划与复盘节奏（接线）](/docs/course/r08-cr03-level-guides/010-edge-ai-28-17-course-study-plan-review)（课程路线 · CR-03）
- [深化：RK3399：时钟树与RCC配置（复盘）：供电/去耦与热设计（量产）](/docs/chips/r08-ch-07-deepen/r08-deepen-ch-07-004)（芯片专栏 · CH-07）
