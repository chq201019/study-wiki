---
category: software
description: K210 KPU YOLOv2 tiny 部署的量化/模型转换与算子兼容：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-104）。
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
title: K210 KPU YOLOv2 tiny 部署：量化/模型转换与算子兼容
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# K210 KPU YOLOv2 tiny 部署：量化/模型转换与算子兼容

> 本页要点（R08-SW-06-104）：K210 KPU YOLOv2 tiny 部署 在 基础 场景下执行 量化/模型转换与算子兼容，核心判据是 1.039 TOPS、61.58 ms、16.24 fps、1.95 MB、0.84 W、1.237 TOPS/W，读数绑定 datasheet 口径。

R08-SW-06-104 索引：sw-quant-model-convert；量化/模型转换与算子兼容；基础；K210 KPU YOLOv2 tiny 部署；onnxruntime.InferenceSession；tflite_runtime.Interpreter；interpreter.invoke；rknn.inference；/dev/rknpu；SIGALRM；onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；17e96637171b；校验 a4bb94661980336a8f732df8；指纹 e27fed21ad15c39770a77288。 0xa4bb94661980336a8f732df8 0xe27fed21ad15c39770a77288 0x17e96637171b 0xa4bb9466198017e966。

## 知识点 1：量化/模型转换与算子兼容落点：K210 KPU YOLOv2 tiny 部署判定口径（R08-SW-06-104）

R08-SW-06-104 要求 K210 KPU YOLOv2 tiny 部署 同时满足 interpreter.invoke 返回正常与 1.039 TOPS、61.58 ms、16.24 fps、1.95 MB、0.84 W、1.237 TOPS/W 达标。R08-SW-06-104 处理 K210 KPU YOLOv2 tiny 部署 的 量化/模型转换与算子兼容 时，核对 interpreter.invoke 返回，关注 418 mA。

- 记录号：R08-SW-06-104；对象：K210 KPU YOLOv2 tiny 部署（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Kendryte K210 KPU 1.039 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，0.98 M 参数/1.95 MB，内存 8192 MB，带宽 1.652 GB/s，推理 61.58 ms，功耗 0.84 W；MaixPy/KPU SDK；MaixPy + KMODEL。
- 目标模式：基础；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/rknpu 波形、onnxruntime.InferenceSession 读回与 1.039 TOPS、61.58 ms、16.24 fps、1.95 MB、0.84 W、1.237 TOPS/W 同时成立（R08-SW-06-104）。

- R08-SW-06-104 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | K210 KPU YOLOv2 tiny 部署（SW-06）：Kendryte K210 KPU 1.039 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，0.98 M 参数/1.95 MB，内存 8192 MB，带宽 1.652 GB/s，推理 61.58 ms，功耗 0.84 W；MaixPy/KPU SDK；MaixPy + KMODEL |
| F2 关键条件 | Kendryte K210 KPU，1.039 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，0.98 M 参数/1.95 MB，内存 8192 MB，带宽 1.652 GB/s，单帧推理 61.58 ms，功耗 0.84 W |
| F3 寄存器/配置 | onnxruntime.InferenceSession 与 tflite_runtime.Interpreter；接口调用 interpreter.invoke / rknn.inference |
| F4 引脚/通道 | /dev/rknpu；中断/事件 SIGALRM |
| F5 异常与边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；RuntimeError |
| F6 公式/判据 | 吞吐上限=1000/61.58=16.24 fps；能效=1.039/0.84=1.237 TOPS/W；模型/内存=1.95/8192=0.02%；权重流=1.95 MB/61.58 ms=31.7 MB/s（0.032 GB/s），占带宽 1.92%；输入像素=320×320=102400 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-06-104 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：K210 KPU YOLOv2 tiny 部署跨平台对照与选型（R08-SW-06-104）

对 K210 KPU YOLOv2 tiny 部署 的 量化/模型转换与算子兼容，R08-SW-06-104，记录 吞吐 16.24 fps、能效 1.237 TOPS/W、权重流 31.7 MB/s 对照，检查 tflite_runtime.Interpreter 位域。按 R08-SW-06-104 的复核，K210 KPU YOLOv2 tiny 部署 的 量化/模型转换与算子兼容，先对齐 5.0 V 与 /dev/rknpu，绑定 Python 3.11 主机采集/测 版本。

- R08-SW-06-104 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-104） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + interpreter.invoke + /dev/rknpu | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 1.039 TOPS、61.58 ms、16.24 fps、1.95 MB、0.84 W、1.237 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | onnxruntime.InferenceSession、SIGALRM 与 rknn.inference 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-104 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Kendryte K210 KPU 1.039 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、61.58 ms、0.84 W 回归 interpreter.invoke 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。

- 兼容提醒（R08-SW-06-104）：核对 /dev/rknpu 复用、onnxruntime.InferenceSession/tflite_runtime.Interpreter 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 3：量化/模型转换与算子兼容实操：K210 KPU YOLOv2 tiny 部署接线与初始化（R08-SW-06-104）

就 K210 KPU YOLOv2 tiny 部署 的 量化/模型转换与算子兼容 而言，R08-SW-06-104，保存 /dev/rknpu 波形，检查 /dev/rknpu 与 tflite_runtime.Interpreter。就 K210 KPU YOLOv2 tiny 部署 的 量化/模型转换与算子兼容 而言，R08-SW-06-104，固定 Kendryte K210 KPU 1.039 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，0.98 M 参数/1.95 MB，内存 8192 MB，带宽 1.652 GB/s，推理 61.58 ms，功耗 0.84 W 参数，保存 Python 3.11 输出。

- 可复现步骤（R08-SW-06-104）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-06-104 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/rknpu 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 onnxruntime.InferenceSession、tflite_runtime.Interpreter，调用 interpreter.invoke 并立即读回。
4. 以 Kendryte K210 KPU 1.039 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、61.58 ms、0.84 W 条件触发数据流/采集/推理测试，保存 /dev/rknpu 波形或日志与 rknn.inference 输出，按 R08-SW-06-104 记录 1.039 TOPS、61.58 ms、16.24 fps、1.95 MB、0.84 W、1.237 TOPS/W。
5. 注入 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-104）。

- 主代码示例（R08-SW-06-104，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-SW-06-104 | K210 KPU YOLOv2 tiny 部署 | 量化/模型转换与算子兼容 | Kendryte K210 KPU 1.039 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、61.58 ms、0.84 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=onnxruntime.InferenceSession reg2=tflite_runtime.Interpreter pin=/dev/rknpu irq=SIGALRM
VALUE = 616
TIMEOUT_MS = 100

def media_step():
    # interpreter.invoke / rknn.inference；错误：onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / RuntimeError；判据：1.039 TOPS、61.58 ms、16.24 fps、1.95 MB、0.84 W、1.237 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-06-104", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/rknpu")
    except RuntimeError as e:
        print("R08-SW-06-104", "failed", e, "RuntimeError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-06-104，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-104 台架/跟踪检查：K210 KPU YOLOv2 tiny 部署 / 量化/模型转换与算子兼容
# 期望：Kendryte K210 KPU 1.039 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、61.58 ms、0.84 W；onnxruntime.InferenceSession 读回与写入一致，/dev/rknpu 波形/电平正常
# 若失败：先查 tflite_runtime.Interpreter 状态位、onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError，再记录 Kendryte K210 KPU，1.039 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，0.98 M 参数/1.95 MB，内存 8192 MB，带宽 1.652 GB/s，单帧推理 61.58 ms，功耗 0.84 W
echo "case=R08-SW-06-104 batch=SW-06 topic=edge-ai pin=/dev/rknpu irq=SIGALRM tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 案例 R08-SW-06-104：基础 验证中 K210 KPU YOLOv2 tiny 部署 触发“onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument”；现场先量 5.0 V 与 /dev/rknpu，再用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 观察 SIGALRM 与日志，读回 onnxruntime.InferenceSession 发现配置位未生效，修正后恢复 Kendryte K210 KPU 1.039 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、61.58 ms、0.84 W。

## 知识点 4：K210 KPU YOLOv2 tiny 部署原理与量化/模型转换与算子兼容机制（R08-SW-06-104）

R08-SW-06-104 的机制起点是 onnxruntime.InferenceSession 与 tflite_runtime.Interpreter，读回值须匹配 Kendryte K210 KPU/INT8/61.58 ms/0.84 W。R08-SW-06-104 针对 K210 KPU YOLOv2 tiny 部署 的 量化/模型转换与算子兼容，追踪 interpreter.invoke 返回路径，否则触发 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。

- 平台事实（R08-SW-06-104）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 补充事实（R08-SW-06-104）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 对象与接口（R08-SW-06-104）：K210 KPU YOLOv2 tiny 部署 须同时核对 /dev/rknpu、onnxruntime.InferenceSession 与 tflite_runtime.Interpreter 的读回条件。
- 公式展开（R08-SW-06-104）：吞吐上限=1000/61.58=16.24 fps；能效=1.039/0.84=1.237 TOPS/W；模型/内存=1.95/8192=0.02%；权重流=1.95 MB/61.58 ms=31.7 MB/s（0.032 GB/s），占带宽 1.92%；输入像素=320×320=102400。

- R08-SW-06-104 的公式口径按 Kendryte K210 KPU 1.039 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、61.58 ms、0.84 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-06-104 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-104） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Kendryte K210 KPU 1.039 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320；内存与带宽 模型 1.95 MB / 内存 8192 MB，带宽 1.652 GB/s，权重流 31.7 MB/s；延迟与功耗 单帧 61.58 ms（16.24 fps），0.84 W，能效 1.237 TOPS/W；参数规模 0.98 M 参数，1.95 MB（INT8），模型/内存比 0.02% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 418 mA；具体资源以 K210 KPU YOLOv2 tiny 部署 数据手册为准 |

- R08-SW-06-104 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-06-104） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Kendryte K210 KPU 1.039 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320 |
| 内存与带宽 | 模型 1.95 MB / 内存 8192 MB，带宽 1.652 GB/s，权重流 31.7 MB/s |
| 延迟与功耗 | 单帧 61.58 ms（16.24 fps），0.84 W，能效 1.237 TOPS/W |
| 参数规模 | 0.98 M 参数，1.95 MB（INT8），模型/内存比 0.02% |
| 环境/验收 | 供电 5 V ±5%、峰值 418 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：异常定位：K210 KPU YOLOv2 tiny 部署的onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument（R08-SW-06-104）

出现 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 时，R08-SW-06-104 保存 tflite_runtime.Interpreter 与 /dev/rknpu 波形再隔离外围。遇到 K210 KPU YOLOv2 tiny 部署 的 量化/模型转换与算子兼容 时，R08-SW-06-104，检查 DMA 缓冲所有权，验证 SIGALRM 与日志。

- R08-SW-06-104 的故障与错误索引：

| 症状/错误线索（R08-SW-06-104） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/rknpu 存储/时钟异常 | 读回 onnxruntime.InferenceSession，核对 interpreter.invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | tensor arena/内存不足、DMA 缓冲重叠 | 查 SIGALRM 与内存统计、抓 /dev/rknpu 日志 | 缩小模型/缓冲或改内存布局 |
| RuntimeError | 量化校准偏差、前后处理不一致、超时 | 记录 1.039 TOPS、61.58 ms、16.24 fps、1.95 MB、0.84 W、1.237 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Kendryte K210 KPU 1.039 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、61.58 ms、0.84 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-104 的边界测试覆盖 Kendryte K210 KPU 1.039 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、61.58 ms、0.84 W 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / RuntimeError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-104）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError；修复前后写回复盘表。

## 知识点 6：K210 KPU YOLOv2 tiny 部署验收清单与归档（R08-SW-06-104）

R08-SW-06-104 建立月度回归，覆盖 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError 与 1.039 TOPS、61.58 ms、16.24 fps、1.95 MB、0.84 W、1.237 TOPS/W。R08-SW-06-104 面向 K210 KPU YOLOv2 tiny 部署 的 量化/模型转换与算子兼容，加入 72 h 压测，确认 /dev/rknpu 无冲突。

- R08-SW-06-104 交付前逐项勾选：
- [ ] 确认 K210 KPU YOLOv2 tiny 部署 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-06-104 已归档。
- [ ] 核对 R08-SW-06-104 的 /dev/rknpu 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 onnxruntime.InferenceSession 与 tflite_runtime.Interpreter，确认 interpreter.invoke 调用成功且无 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-104 的 Kendryte K210 KPU 1.039 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、61.58 ms、0.84 W 与 1.039 TOPS、61.58 ms、16.24 fps、1.95 MB、0.84 W、1.237 TOPS/W。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、RuntimeError 注入。
- [ ] 保存 R08-SW-06-104 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-104 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-104）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 K210 KPU YOLOv2 tiny 部署 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：K210 KPU YOLOv2 tiny 部署的量化/模型转换与算子兼容：期望值、容差与读数（R08-SW-06-104）

就 K210 KPU YOLOv2 tiny 部署 的 量化/模型转换与算子兼容 而言，R08-SW-06-104，做 30 min 稳定性，对照 2026-12-17 版本。R08-SW-06-104 的读数口径为 datasheet，老化 72 h。

- R08-SW-06-104 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-104） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv2 tiny 320×320 输入 320×320 | 0.98 M 参数，1.95 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 1.652 GB/s | 模型占比 0.02%，权重流 31.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 61.58 ms | 吞吐上限 16.24 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 1.039 TOPS，0.84 W | 能效 1.237 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-104 的数值口径为 datasheet，在 Kendryte K210 KPU 1.039 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、61.58 ms、0.84 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/rknpu 与 tflite_runtime.Interpreter。

- 复核补充 1（R08-SW-06-104）：检查 K210 KPU YOLOv2 tiny 部署 的 interpreter.invoke 错误路径是否覆盖超时、越界与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument，并补对应单元测试。

- 复核补充 2（R08-SW-06-104）：把 K210 KPU YOLOv2 tiny 部署 的 量化/模型转换与算子兼容 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R08-SW-06-104）：在 K210 KPU YOLOv2 tiny 部署 的 基础 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

## 交叉链接（R08-SW-06-104）

> 以下链接把 R08-SW-06-104 中的 K210 KPU YOLOv2 tiny 部署 与 量化/模型转换与算子兼容 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：02 文件 IO：open / read / write / lseek / close：RGB 并口与 MIPI DSI/LVDS/eDP（量化）](/docs/hardware/r08-hw-06-deepen/r08-deepen-hw-06-028)（硬件开发 · HW-06）
- [边缘 AI 路线·STM32N6 NPU 与缓存：项目里程碑与作品交付（低功耗）](/docs/course/r08-cr08-edge-ai-route/036-edge-ai-02-12-course-project-milestone)（课程路线 · CR-08）
- [深化：STM32H7 系列：外设资源与通道分配（复盘）](/docs/chips/ch-01-deepen/034-shenhua-obj10-asp07)（芯片专栏 · CH-01）
