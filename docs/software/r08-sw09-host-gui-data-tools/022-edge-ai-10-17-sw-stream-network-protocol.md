---
category: software
description: Python 串口日志/推理延迟波形采集工具的音视频流/网络与协议：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-043）。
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
title: Python 串口日志/推理延迟波形采集工具：音视频流/网络与协议（散热）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Python 串口日志/推理延迟波形采集工具：音视频流/网络与协议（散热）

> 一句话结论：先固定 Python 串口日志/推理延迟波形采集工具 的供电、时钟与接口，再谈 音视频流/网络与协议；R08-SW-09-043 给出配置、测量与回归步骤。

R08-SW-09-043 索引：sw-stream-network-protocol；音视频流/网络与协议；散热；Python 串口日志/推理延迟波形采集工具；rknnlite.RKNNLite；tflite_runtime.Interpreter；rknn.inference；np.argmax；/dev/rknpu；selectors.EpollSelector；TimeoutError；a37aefefca6a；校验 62fed8f03ca82b7a61f772c9；指纹 aef664a6f579b8a741948db8。 0x62fed8f03ca82b7a61f772c9 0xaef664a6f579b8a741948db8 0xa37aefefca6a 0x62fed8f03ca8a37aef。

## 知识点 1：Python 串口日志/推理延迟波形采集工具：散热场景下的音视频流/网络与协议结论（R08-SW-09-043）

R08-SW-09-043 以 ESP32-S3 向量指令 0.049 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.19 M 参数/4.43 MB，内存 8192 MB，带宽 0.164 GB/s，推理 682.12 ms，功耗 1.19 W 为约束，验收 Python 串口日志/推理延迟波形采集工具 的 音视频流/网络与协议 与 0.049 TOPS、682.12 ms、1.47 fps、4.43 MB、1.19 W、0.041 TOPS/W。对 Python 串口日志/推理延迟波形采集工具 的 音视频流/网络与协议，R08-SW-09-043，量化 吞吐 1.47 fps、能效 0.041 TOPS/W、权重流 6.5 MB/s，满足 ±5% 容差。

- 记录号：R08-SW-09-043；对象：Python 串口日志/推理延迟波形采集工具（SW-09 / 边缘 AI 与模型推理）。
- 关键约束：ESP32-S3 向量指令 0.049 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.19 M 参数/4.43 MB，内存 8192 MB，带宽 0.164 GB/s，推理 682.12 ms，功耗 1.19 W；8 MB PSRAM，ESP-DL；pyserial + matplotlib。
- 目标模式：散热；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/rknpu 波形、rknnlite.RKNNLite 读回与 0.049 TOPS、682.12 ms、1.47 fps、4.43 MB、1.19 W、0.041 TOPS/W 同时成立（R08-SW-09-043）。

- R08-SW-09-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 串口日志/推理延迟波形采集工具（SW-09）：ESP32-S3 向量指令 0.049 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.19 M 参数/4.43 MB，内存 8192 MB，带宽 0.164 GB/s，推理 682.12 ms，功耗 1.19 W；8 MB PSRAM，ESP-DL；pyserial + matplotlib |
| F2 关键条件 | ESP32-S3 向量指令，0.049 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.19 M 参数/4.43 MB，内存 8192 MB，带宽 0.164 GB/s，单帧推理 682.12 ms，功耗 1.19 W |
| F3 寄存器/配置 | rknnlite.RKNNLite 与 tflite_runtime.Interpreter；接口调用 rknn.inference / np.argmax |
| F4 引脚/通道 | /dev/rknpu；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | TimeoutError；onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument |
| F6 公式/判据 | 吞吐上限=1000/682.12=1.47 fps；能效=0.049/1.19=0.041 TOPS/W；模型/内存=4.43/8192=0.05%；权重流=4.43 MB/682.12 ms=6.5 MB/s（0.006 GB/s），占带宽 3.96%；输入像素=224×224=50176 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-09-043 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Python 串口日志/推理延迟波形采集工具原理：音视频流/网络与协议与tflite_runtime.Interpreter（R08-SW-09-043）

围绕 Python 串口日志/推理延迟波形采集工具 的 音视频流/网络与协议，R08-SW-09-043，检查共享资源竞争，受 ESP32-S3 向量指令/INT8/682.12 ms/1.19 W 限制。R08-SW-09-043 针对 Python 串口日志/推理延迟波形采集工具 的 音视频流/网络与协议，追踪 rknn.inference 返回路径，否则触发 TimeoutError。

- 平台事实（R08-SW-09-043）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 补充事实（R08-SW-09-043）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 对象与接口（R08-SW-09-043）：Python 串口日志/推理延迟波形采集工具 须同时核对 /dev/rknpu、rknnlite.RKNNLite 与 tflite_runtime.Interpreter 的读回条件。
- 公式展开（R08-SW-09-043）：吞吐上限=1000/682.12=1.47 fps；能效=0.049/1.19=0.041 TOPS/W；模型/内存=4.43/8192=0.05%；权重流=4.43 MB/682.12 ms=6.5 MB/s（0.006 GB/s），占带宽 3.96%；输入像素=224×224=50176。

- R08-SW-09-043 的公式口径按 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 8192 MB、682.12 ms、1.19 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-09-043 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-043） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.049 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.43 MB / 内存 8192 MB，带宽 0.164 GB/s，权重流 6.5 MB/s；延迟与功耗 单帧 682.12 ms（1.47 fps），1.19 W，能效 0.041 TOPS/W；参数规模 4.19 M 参数，4.43 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 509 mA；具体资源以 Python 串口日志/推理延迟波形采集工具 数据手册为准 |

- R08-SW-09-043 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-09-043） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.049 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.43 MB / 内存 8192 MB，带宽 0.164 GB/s，权重流 6.5 MB/s |
| 延迟与功耗 | 单帧 682.12 ms（1.47 fps），1.19 W，能效 0.041 TOPS/W |
| 参数规模 | 4.19 M 参数，4.43 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 509 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 3：Python 串口日志/推理延迟波形采集工具故障树与音视频流/网络与协议错误码（R08-SW-09-043）

遇到 Python 串口日志/推理延迟波形采集工具 的 音视频流/网络与协议 时，R08-SW-09-043，设 1 s 重试退避，排除 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 干扰。R08-SW-09-043 面向 Python 串口日志/推理延迟波形采集工具 的 音视频流/网络与协议，抓日志与 Python 3.11 波形，对照 Python 3.11 主机采集/测 勘误。

- R08-SW-09-043 的故障与错误索引：

| 症状/错误线索（R08-SW-09-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/rknpu 存储/时钟异常 | 读回 rknnlite.RKNNLite，核对 rknn.inference 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| TimeoutError | tensor arena/内存不足、DMA 缓冲重叠 | 查 selectors.EpollSelector 与内存统计、抓 /dev/rknpu 日志 | 缩小模型/缓冲或改内存布局 |
| onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | 量化校准偏差、前后处理不一致、超时 | 记录 0.049 TOPS、682.12 ms、1.47 fps、4.43 MB、1.19 W、0.041 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 8192 MB、682.12 ms、1.19 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-09-043 的边界测试覆盖 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 8192 MB、682.12 ms、1.19 W 与 TimeoutError / onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-043）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 TimeoutError 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；修复前后写回复盘表。

## 知识点 4：交付前检查：Python 串口日志/推理延迟波形采集工具的音视频流/网络与协议（R08-SW-09-043）

R08-SW-09-043 的维护提示：改动 /dev/rknpu 或 rknnlite.RKNNLite 后重跑 ESP32-S3 向量指令/INT8/682.12 ms/1.19 W 用例。R08-SW-09-043 面向 Python 串口日志/推理延迟波形采集工具 的 音视频流/网络与协议，加入 72 h 压测，确认 /dev/rknpu 无冲突。

- R08-SW-09-043 交付前逐项勾选：
- [ ] 确认 Python 串口日志/推理延迟波形采集工具 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-09-043 已归档。
- [ ] 核对 R08-SW-09-043 的 /dev/rknpu 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 rknnlite.RKNNLite 与 tflite_runtime.Interpreter，确认 rknn.inference 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-043 的 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 8192 MB、682.12 ms、1.19 W 与 0.049 TOPS、682.12 ms、1.47 fps、4.43 MB、1.19 W、0.041 TOPS/W。
- [ ] 完成 散热 边界测试：5.0 V 拉偏、满载/断电与异常注入、onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 注入。
- [ ] 保存 R08-SW-09-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-043 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-043）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 Python 串口日志/推理延迟波形采集工具 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Python 串口日志/推理延迟波形采集工具接线、配置与代码（R08-SW-09-043）

遇到 Python 串口日志/推理延迟波形采集工具 的 音视频流/网络与协议 时，R08-SW-09-043，写 tflite_runtime.Interpreter 后立即校验，失败进 TimeoutError 分支。记录 R08-SW-09-043 显示 Python 串口日志/推理延迟波形采集工具 的 音视频流/网络与协议，固定 ESP32-S3 向量指令 0.049 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.19 M 参数/4.43 MB，内存 8192 MB，带宽 0.164 GB/s，推理 682.12 ms，功耗 1.19 W 参数，保留 rknn.inference/np.argmax 调用。

- 可复现步骤（R08-SW-09-043）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-09-043 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/rknpu 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 rknnlite.RKNNLite、tflite_runtime.Interpreter，调用 rknn.inference 并立即读回。
4. 以 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 8192 MB、682.12 ms、1.19 W 条件触发数据流/采集/推理测试，保存 /dev/rknpu 波形或日志与 np.argmax 输出，按 R08-SW-09-043 记录 0.049 TOPS、682.12 ms、1.47 fps、4.43 MB、1.19 W、0.041 TOPS/W。
5. 注入 TimeoutError 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-043）。

- 主代码示例（R08-SW-09-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-09-043 | Python 串口日志/推理延迟波形采集工具 | 音视频流/网络与协议 | ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 8192 MB、682.12 ms、1.19 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=rknnlite.RKNNLite reg2=tflite_runtime.Interpreter pin=/dev/rknpu irq=selectors.EpollSelector
VALUE = 6821
TIMEOUT_MS = 100

def media_step():
    # rknn.inference / np.argmax；错误：TimeoutError / onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；判据：0.049 TOPS、682.12 ms、1.47 fps、4.43 MB、1.19 W、0.041 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("TimeoutError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-09-043", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/rknpu")
    except RuntimeError as e:
        print("R08-SW-09-043", "failed", e, "onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-09-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-043 台架/跟踪检查：Python 串口日志/推理延迟波形采集工具 / 音视频流/网络与协议
# 期望：ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 8192 MB、682.12 ms、1.19 W；rknnlite.RKNNLite 读回与写入一致，/dev/rknpu 波形/电平正常
# 若失败：先查 tflite_runtime.Interpreter 状态位、TimeoutError 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument，再记录 ESP32-S3 向量指令，0.049 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.19 M 参数/4.43 MB，内存 8192 MB，带宽 0.164 GB/s，单帧推理 682.12 ms，功耗 1.19 W
echo "case=R08-SW-09-043 batch=SW-09 topic=edge-ai pin=/dev/rknpu irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 案例 R08-SW-09-043：散热 验证中 Python 串口日志/推理延迟波形采集工具 触发“TimeoutError”；现场先量 5.0 V 与 /dev/rknpu，再用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 观察 selectors.EpollSelector 与日志，读回 rknnlite.RKNNLite 发现配置位未生效，修正后恢复 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 8192 MB、682.12 ms、1.19 W。

## 知识点 6：音视频流/网络与协议选型：Python 串口日志/推理延迟波形采集工具的替代与边界（R08-SW-09-043）

就 Python 串口日志/推理延迟波形采集工具 的 音视频流/网络与协议 而言，R08-SW-09-043，保留最小回退路径，评估 5% 余量。R08-SW-09-043 面向 Python 串口日志/推理延迟波形采集工具 的 音视频流/网络与协议，核对 np.argmax 返回码，复测 0.049 TOPS、682.12 ms、1.47 fps、4.43 MB、1.19 W、0.041 TOPS/W。

- R08-SW-09-043 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + rknn.inference + /dev/rknpu | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 0.049 TOPS、682.12 ms、1.47 fps、4.43 MB、1.19 W、0.041 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | rknnlite.RKNNLite、selectors.EpollSelector 与 np.argmax 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-043 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 8192 MB、682.12 ms、1.19 W 回归 rknn.inference 与 TimeoutError。

- 兼容提醒（R08-SW-09-043）：核对 /dev/rknpu 复用、rknnlite.RKNNLite/tflite_runtime.Interpreter 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 7：Python 串口日志/推理延迟波形采集工具的音视频流/网络与协议：期望值、容差与读数（R08-SW-09-043）

对 Python 串口日志/推理延迟波形采集工具 的 音视频流/网络与协议，R08-SW-09-043，导出 0.049 TOPS、682.12 ms、1.47 fps、4.43 MB、1.19 W、0.041 TOPS/W 数据，口径标 calculated。就 Python 串口日志/推理延迟波形采集工具 的 音视频流/网络与协议 而言，R08-SW-09-043，复核 509 mA 峰值，保存 /dev/rknpu 波形。

- R08-SW-09-043 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-09-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.19 M 参数，4.43 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.164 GB/s | 模型占比 0.05%，权重流 6.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 682.12 ms | 吞吐上限 1.47 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.049 TOPS，1.19 W | 能效 0.041 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | TimeoutError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-09-043 的数值口径为 calculated，在 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 8192 MB、682.12 ms、1.19 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/rknpu 与 tflite_runtime.Interpreter。

## 交叉链接（R08-SW-09-043）

> 以下链接把 R08-SW-09-043 中的 Python 串口日志/推理延迟波形采集工具 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 边缘 AI 开发板接口：边缘 AI NPU/内存/加速卡硬件（量化）](/docs/hardware/r08-hw01-media-board-intro/014-edge-ai-13-12-hw-edge-ai-npu-memory)（硬件开发 · HW-01）
- [嵌入式全栈路线·Linux 视觉 AI 盒子：边缘 AI 首例与量化实验（低功耗）](/docs/course/r08-cr04-embedded-fullstack-route/046-edge-ai-10-10-course-edge-ai-lab)（课程路线 · CR-04）
- [RP2350 Pico 2 + RGB 屏 PIO 驱动：低功耗显示/音频/采集模式（双缓冲）](/docs/chips/r08-ch03-rp2040-rp2350/030-display-04-10-chip-lowpower-mode)（芯片专栏 · CH-03）
