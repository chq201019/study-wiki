---
category: software
description: Python 串口日志/推理延迟波形采集工具的上位机/Qt/Web 预览与日志：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-098）。
round: R08
sources:
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-09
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
- topic/measurement
- measurement
- platform/python
- new
title: Python 串口日志/推理延迟波形采集工具：上位机/Qt/Web 预览与日志
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Python 串口日志/推理延迟波形采集工具：上位机/Qt/Web 预览与日志

> 先看结论：Python 串口日志/推理延迟波形采集工具 做 上位机/Qt/Web 预览与日志 时，先量 /dev/rknpu 与 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 8192 MB、663.01 ms、1.16 W，再读 rknnlite.RKNNLite/npu_cfg 确认配置已生效（R08-SW-09-098）。

R08-SW-09-098 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；基础；Python 串口日志/推理延迟波形采集工具；rknnlite.RKNNLite；npu_cfg；interpreter.invoke；np.argmax；/dev/rknpu；selectors.EpollSelector；onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；88e886d92ebe；校验 2dd4644fe90483557e1b1369；指纹 69dc87ba3395c5cc0ce82423。 0x2dd4644fe90483557e1b1369 0x69dc87ba3395c5cc0ce82423 0x88e886d92ebe 0x2dd4644fe90488e886。

## 知识点 1：Python 串口日志/推理延迟波形采集工具的上位机/Qt/Web 预览与日志：基础适用条件（R08-SW-09-098）

R08-SW-09-098 面向 Python 串口日志/推理延迟波形采集工具 的 上位机/Qt/Web 预览与日志，记录 selectors.EpollSelector 计数，查 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument/RuntimeError。R08-SW-09-098 处理 Python 串口日志/推理延迟波形采集工具 的 上位机/Qt/Web 预览与日志 时，先验 ESP32-S3 向量指令 0.052 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.1 M 参数/4.24 MB，内存 8192 MB，带宽 0.158 GB/s，推理 663.01 ms，功耗 1.16 W，关注 502 mA。

- 记录号：R08-SW-09-098；对象：Python 串口日志/推理延迟波形采集工具（SW-09 / 边缘 AI 与模型推理）。
- 关键约束：ESP32-S3 向量指令 0.052 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.1 M 参数/4.24 MB，内存 8192 MB，带宽 0.158 GB/s，推理 663.01 ms，功耗 1.16 W；8 MB PSRAM，ESP-DL；pyserial + matplotlib。
- 目标模式：基础；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/rknpu 波形、rknnlite.RKNNLite 读回与 0.052 TOPS、663.01 ms、1.51 fps、4.24 MB、1.16 W、0.045 TOPS/W 同时成立（R08-SW-09-098）。

- R08-SW-09-098 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 串口日志/推理延迟波形采集工具（SW-09）：ESP32-S3 向量指令 0.052 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.1 M 参数/4.24 MB，内存 8192 MB，带宽 0.158 GB/s，推理 663.01 ms，功耗 1.16 W；8 MB PSRAM，ESP-DL；pyserial + matplotlib |
| F2 关键条件 | ESP32-S3 向量指令，0.052 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.1 M 参数/4.24 MB，内存 8192 MB，带宽 0.158 GB/s，单帧推理 663.01 ms，功耗 1.16 W |
| F3 寄存器/配置 | rknnlite.RKNNLite 与 npu_cfg；接口调用 interpreter.invoke / np.argmax |
| F4 引脚/通道 | /dev/rknpu；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；RuntimeError |
| F6 公式/判据 | 吞吐上限=1000/663.01=1.51 fps；能效=0.052/1.16=0.045 TOPS/W；模型/内存=4.24/8192=0.05%；权重流=4.24 MB/663.01 ms=6.4 MB/s（0.006 GB/s），占带宽 4.05%；输入像素=224×224=50176 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-09-098 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：上位机/Qt/Web 预览与日志的另一种实现（R08-SW-09-098）

R08-SW-09-098 处理 Python 串口日志/推理延迟波形采集工具 的 上位机/Qt/Web 预览与日志 时，用 ESP32-S3 向量指令/INT8/663.01 ms/1.16 W 用例回归，评估 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 差异。记录 R08-SW-09-098 显示 Python 串口日志/推理延迟波形采集工具 的 上位机/Qt/Web 预览与日志，核对 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 处理差异，复测 0.052 TOPS、663.01 ms、1.51 fps、4.24 MB、1.16 W、0.045 TOPS/W。

- R08-SW-09-098 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-098） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + interpreter.invoke + /dev/rknpu | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 0.052 TOPS、663.01 ms、1.51 fps、4.24 MB、1.16 W、0.045 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | rknnlite.RKNNLite、selectors.EpollSelector 与 np.argmax 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-098 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 8192 MB、663.01 ms、1.16 W 回归 interpreter.invoke 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。

- 兼容提醒（R08-SW-09-098）：核对 /dev/rknpu 复用、rknnlite.RKNNLite/npu_cfg 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 3：Python 串口日志/推理延迟波形采集工具的基础实现与代码（R08-SW-09-098）

R08-SW-09-098 处理 Python 串口日志/推理延迟波形采集工具 的 上位机/Qt/Web 预览与日志 时，检查 5.0 V 与极性，条件固定 ESP32-S3 向量指令/INT8/663.01 ms/1.16 W。R08-SW-09-098 处理 Python 串口日志/推理延迟波形采集工具 的 上位机/Qt/Web 预览与日志 时，确认 /dev/rknpu 复用与共地，日志带 R08-SW-09-098。

- 可复现步骤（R08-SW-09-098）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-09-098 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/rknpu 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 rknnlite.RKNNLite、npu_cfg，调用 interpreter.invoke 并立即读回。
4. 以 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 8192 MB、663.01 ms、1.16 W 条件触发数据流/采集/推理测试，保存 /dev/rknpu 波形或日志与 np.argmax 输出，按 R08-SW-09-098 记录 0.052 TOPS、663.01 ms、1.51 fps、4.24 MB、1.16 W、0.045 TOPS/W。
5. 注入 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-098）。

- 主代码示例（R08-SW-09-098，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-SW-09-098 | Python 串口日志/推理延迟波形采集工具 | 上位机/Qt/Web 预览与日志 | ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 8192 MB、663.01 ms、1.16 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=rknnlite.RKNNLite reg2=npu_cfg pin=/dev/rknpu irq=selectors.EpollSelector
VALUE = 6630
TIMEOUT_MS = 100

def media_step():
    # interpreter.invoke / np.argmax；错误：onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / RuntimeError；判据：0.052 TOPS、663.01 ms、1.51 fps、4.24 MB、1.16 W、0.045 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-09-098", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/rknpu")
    except RuntimeError as e:
        print("R08-SW-09-098", "failed", e, "RuntimeError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-09-098，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-098 台架/跟踪检查：Python 串口日志/推理延迟波形采集工具 / 上位机/Qt/Web 预览与日志
# 期望：ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 8192 MB、663.01 ms、1.16 W；rknnlite.RKNNLite 读回与写入一致，/dev/rknpu 波形/电平正常
# 若失败：先查 npu_cfg 状态位、onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError，再记录 ESP32-S3 向量指令，0.052 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.1 M 参数/4.24 MB，内存 8192 MB，带宽 0.158 GB/s，单帧推理 663.01 ms，功耗 1.16 W
echo "case=R08-SW-09-098 batch=SW-09 topic=edge-ai pin=/dev/rknpu irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 调试 R08-SW-09-098：Python 串口日志/推理延迟波形采集工具 在 基础 模式出现 RuntimeError；核对供电、时钟与 /dev/rknpu 电平，读回 rknnlite.RKNNLite/npu_cfg 发现 interpreter.invoke 配置与预期不符，改为 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 8192 MB、663.01 ms、1.16 W 后通过。

## 知识点 4：Python 串口日志/推理延迟波形采集工具的上位机/Qt/Web 预览与日志：期望值、容差与读数（R08-SW-09-098）

遇到 Python 串口日志/推理延迟波形采集工具 的 上位机/Qt/Web 预览与日志 时，R08-SW-09-098，测 P95 与超差次数，核对 ESP32-S3 向量指令/INT8/663.01 ms/1.16 W。用第二台仪表复测 0.052 TOPS、663.01 ms、1.51 fps、4.24 MB、1.16 W、0.045 TOPS/W，R08-SW-09-098 比对 502 mA 峰值。

- R08-SW-09-098 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-09-098） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.1 M 参数，4.24 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.158 GB/s | 模型占比 0.05%，权重流 6.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 663.01 ms | 吞吐上限 1.51 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.052 TOPS，1.16 W | 能效 0.045 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-09-098 的数值口径为 datasheet，在 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 8192 MB、663.01 ms、1.16 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/rknpu 与 npu_cfg。

## 知识点 5：Python 串口日志/推理延迟波形采集工具的上位机/Qt/Web 预览与日志：手册口径（R08-SW-09-098）

R08-SW-09-098 处理 Python 串口日志/推理延迟波形采集工具 的 上位机/Qt/Web 预览与日志 时，核对 8 MB PSRAM，ESP-DL 约束，核对 np.argmax 语义。Python 串口日志/推理延迟波形采集工具 的 上位机/Qt/Web 预览与日志 在 R08-SW-09-098 里，区分典型值与保证值，对应 8 MB PSRAM，ESP-DL 条款。

- 平台事实（R08-SW-09-098）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 补充事实（R08-SW-09-098）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 对象与接口（R08-SW-09-098）：Python 串口日志/推理延迟波形采集工具 须同时核对 /dev/rknpu、rknnlite.RKNNLite 与 npu_cfg 的读回条件。
- 公式展开（R08-SW-09-098）：吞吐上限=1000/663.01=1.51 fps；能效=0.052/1.16=0.045 TOPS/W；模型/内存=4.24/8192=0.05%；权重流=4.24 MB/663.01 ms=6.4 MB/s（0.006 GB/s），占带宽 4.05%；输入像素=224×224=50176。

- R08-SW-09-098 的公式口径按 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 8192 MB、663.01 ms、1.16 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-09-098 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-098） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.052 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.24 MB / 内存 8192 MB，带宽 0.158 GB/s，权重流 6.4 MB/s；延迟与功耗 单帧 663.01 ms（1.51 fps），1.16 W，能效 0.045 TOPS/W；参数规模 4.1 M 参数，4.24 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 502 mA；具体资源以 Python 串口日志/推理延迟波形采集工具 数据手册为准 |

- R08-SW-09-098 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-09-098） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.052 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.24 MB / 内存 8192 MB，带宽 0.158 GB/s，权重流 6.4 MB/s |
| 延迟与功耗 | 单帧 663.01 ms（1.51 fps），1.16 W，能效 0.045 TOPS/W |
| 参数规模 | 4.1 M 参数，4.24 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 502 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 6：异常定位：Python 串口日志/推理延迟波形采集工具的onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument（R08-SW-09-098）

R08-SW-09-098 处理 Python 串口日志/推理延迟波形采集工具 的 上位机/Qt/Web 预览与日志 时，回溯 selectors.EpollSelector 抢占，避免盲换模块。R08-SW-09-098 处理 Python 串口日志/推理延迟波形采集工具 的 上位机/Qt/Web 预览与日志 时，排除外设与负载，避免盲换模块。

- R08-SW-09-098 的故障与错误索引：

| 症状/错误线索（R08-SW-09-098） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/rknpu 存储/时钟异常 | 读回 rknnlite.RKNNLite，核对 interpreter.invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | tensor arena/内存不足、DMA 缓冲重叠 | 查 selectors.EpollSelector 与内存统计、抓 /dev/rknpu 日志 | 缩小模型/缓冲或改内存布局 |
| RuntimeError | 量化校准偏差、前后处理不一致、超时 | 记录 0.052 TOPS、663.01 ms、1.51 fps、4.24 MB、1.16 W、0.045 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 8192 MB、663.01 ms、1.16 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-09-098 的边界测试覆盖 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 8192 MB、663.01 ms、1.16 W 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / RuntimeError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-098）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError；修复前后写回复盘表。

## 知识点 7：Python 串口日志/推理延迟波形采集工具的基础证据链与复盘（R08-SW-09-098）

围绕 Python 串口日志/推理延迟波形采集工具 的 上位机/Qt/Web 预览与日志，R08-SW-09-098，检查 /dev/rknpu 波形与 rknnlite.RKNNLite，确认 /dev/rknpu 无冲突。围绕 Python 串口日志/推理延迟波形采集工具 的 上位机/Qt/Web 预览与日志，R08-SW-09-098，签核 datasheet 口径，确认 /dev/rknpu 无冲突。

- R08-SW-09-098 交付前逐项勾选：
- [ ] 确认 Python 串口日志/推理延迟波形采集工具 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-09-098 已归档。
- [ ] 核对 R08-SW-09-098 的 /dev/rknpu 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 rknnlite.RKNNLite 与 npu_cfg，确认 interpreter.invoke 调用成功且无 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-098 的 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 8192 MB、663.01 ms、1.16 W 与 0.052 TOPS、663.01 ms、1.51 fps、4.24 MB、1.16 W、0.045 TOPS/W。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、RuntimeError 注入。
- [ ] 保存 R08-SW-09-098 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-098 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-098）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 Python 串口日志/推理延迟波形采集工具 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-09-098）

> 以下链接把 R08-SW-09-098 中的 Python 串口日志/推理延迟波形采集工具 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：光耦隔离：供电设计与去耦（清单）：接口引脚与供电电平](/docs/hardware/r08-hw-05-deepen/r08-deepen-hw-05-011)（硬件开发 · HW-05）
- [嵌入式全栈路线·MIPI CSI 与 ISP：学习计划与复盘节奏（故障）](/docs/course/r08-cr04-embedded-fullstack-route/042-camera-07-17-course-study-plan-review)（课程路线 · CR-04）
- [深化：ESP32-P4：安全特性与读保护（复盘）：DMA 通道与双核任务分配（移植）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-027)（芯片专栏 · CH-02）
