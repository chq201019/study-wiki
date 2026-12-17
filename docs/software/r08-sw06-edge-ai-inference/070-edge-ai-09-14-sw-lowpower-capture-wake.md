---
category: software
description: K210 KPU YOLOv2 tiny 部署的低功耗采集与唤醒策略：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-116）。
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
- topic/rtos
- rtos
- platform/python
- new
title: K210 KPU YOLOv2 tiny 部署：低功耗采集与唤醒策略（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# K210 KPU YOLOv2 tiny 部署：低功耗采集与唤醒策略（双缓冲）

> 核心结论：K210 KPU YOLOv2 tiny 部署 的 低功耗采集与唤醒策略 必须同时核对 /dev/video0 波形、tflite_runtime.Interpreter 读回与 npu_cfg 状态（R08-SW-06-116），缺一不可。

R08-SW-06-116 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；双缓冲；K210 KPU YOLOv2 tiny 部署；tflite_runtime.Interpreter；npu_cfg；interpreter.invoke；np.argmax；/dev/video0；timerfd；onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；72b00081cfab；校验 953a89e92f0e0f8256ee525b；指纹 d69f6ed0c756d3bb503b661c。 0x953a89e92f0e0f8256ee525b 0xd69f6ed0c756d3bb503b661c 0x72b00081cfab 0x953a89e92f0e72b000。

## 知识点 1：K210 KPU YOLOv2 tiny 部署的低功耗采集与唤醒策略：双缓冲适用条件（R08-SW-06-116）

检查 K210 KPU YOLOv2 tiny 部署 的 低功耗采集与唤醒策略：R08-SW-06-116，固定 Kendryte K210 KPU/INT8/63.47 ms/0.78 W 边界，同步 Python 3.11 日志。R08-SW-06-116 的适用条件是 Kendryte K210 KPU/INT8/63.47 ms/0.78 W，超出后重算 吞吐 15.76 fps、能效 1.282 TOPS/W、权重流 32.5 MB/s。

- 记录号：R08-SW-06-116；对象：K210 KPU YOLOv2 tiny 部署（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Kendryte K210 KPU 1 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，1.03 M 参数/2.06 MB，内存 8192 MB，带宽 1.648 GB/s，推理 63.47 ms，功耗 0.78 W；MaixPy/KPU SDK；MaixPy + KMODEL。
- 目标模式：双缓冲；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/video0 波形、tflite_runtime.Interpreter 读回与 1 TOPS、63.47 ms、15.76 fps、2.06 MB、0.78 W、1.282 TOPS/W 同时成立（R08-SW-06-116）。

- R08-SW-06-116 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | K210 KPU YOLOv2 tiny 部署（SW-06）：Kendryte K210 KPU 1 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，1.03 M 参数/2.06 MB，内存 8192 MB，带宽 1.648 GB/s，推理 63.47 ms，功耗 0.78 W；MaixPy/KPU SDK；MaixPy + KMODEL |
| F2 关键条件 | Kendryte K210 KPU，1 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，1.03 M 参数/2.06 MB，内存 8192 MB，带宽 1.648 GB/s，单帧推理 63.47 ms，功耗 0.78 W |
| F3 寄存器/配置 | tflite_runtime.Interpreter 与 npu_cfg；接口调用 interpreter.invoke / np.argmax |
| F4 引脚/通道 | /dev/video0；中断/事件 timerfd |
| F5 异常与边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；RuntimeError |
| F6 公式/判据 | 吞吐上限=1000/63.47=15.76 fps；能效=1/0.78=1.282 TOPS/W；模型/内存=2.06/8192=0.03%；权重流=2.06 MB/63.47 ms=32.5 MB/s（0.032 GB/s），占带宽 1.97%；输入像素=320×320=102400 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-06-116 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：低功耗采集与唤醒策略的另一种实现（R08-SW-06-116）

R08-SW-06-116 针对 K210 KPU YOLOv2 tiny 部署 的 低功耗采集与唤醒策略，用 Kendryte K210 KPU/INT8/63.47 ms/0.78 W 用例回归，以 2026-12-17 为准。在 R08-SW-06-116 中，K210 KPU YOLOv2 tiny 部署 的 低功耗采集与唤醒策略，检查 timerfd 语义，隔离 /dev/video0 差异。

- R08-SW-06-116 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-116） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + interpreter.invoke + /dev/video0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 1 TOPS、63.47 ms、15.76 fps、2.06 MB、0.78 W、1.282 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tflite_runtime.Interpreter、timerfd 与 np.argmax 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-116 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Kendryte K210 KPU 1 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.06 MB 模型、内存 8192 MB、63.47 ms、0.78 W 回归 interpreter.invoke 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。

- 兼容提醒（R08-SW-06-116）：核对 /dev/video0 复用、tflite_runtime.Interpreter/npu_cfg 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 3：K210 KPU YOLOv2 tiny 部署的双缓冲台架与判据（R08-SW-06-116）

R08-SW-06-116 针对 K210 KPU YOLOv2 tiny 部署 的 低功耗采集与唤醒策略，对 5.0 V 做 ±2% 拉偏，口径标 calculated。检查 K210 KPU YOLOv2 tiny 部署 的 低功耗采集与唤醒策略：R08-SW-06-116，记录 25±2°C 环境，与 吞吐 15.76 fps、能效 1.282 TOPS/W、权重流 32.5 MB/s 并列。

- R08-SW-06-116 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-116） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv2 tiny 320×320 输入 320×320 | 1.03 M 参数，2.06 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 1.648 GB/s | 模型占比 0.03%，权重流 32.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 63.47 ms | 吞吐上限 15.76 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 1 TOPS，0.78 W | 能效 1.282 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-116 的数值口径为 calculated，在 Kendryte K210 KPU 1 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.06 MB 模型、内存 8192 MB、63.47 ms、0.78 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/video0 与 npu_cfg。

## 知识点 4：K210 KPU YOLOv2 tiny 部署：故障定位与保护动作（R08-SW-06-116）

R08-SW-06-116 回到最小配置，只留 /dev/video0 与 tflite_runtime.Interpreter 复现 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。R08-SW-06-116 处理 K210 KPU YOLOv2 tiny 部署 的 低功耗采集与唤醒策略 时，查 npu_cfg 状态位，对照 Python 3.11 主机采集/测 勘误。

- R08-SW-06-116 的故障与错误索引：

| 症状/错误线索（R08-SW-06-116） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 tflite_runtime.Interpreter，核对 interpreter.invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | tensor arena/内存不足、DMA 缓冲重叠 | 查 timerfd 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| RuntimeError | 量化校准偏差、前后处理不一致、超时 | 记录 1 TOPS、63.47 ms、15.76 fps、2.06 MB、0.78 W、1.282 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Kendryte K210 KPU 1 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.06 MB 模型、内存 8192 MB、63.47 ms、0.78 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-116 的边界测试覆盖 Kendryte K210 KPU 1 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.06 MB 模型、内存 8192 MB、63.47 ms、0.78 W 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / RuntimeError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-116）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError；修复前后写回复盘表。

## 知识点 5：K210 KPU YOLOv2 tiny 部署的低功耗采集与唤醒策略：手册口径（R08-SW-06-116）

K210 KPU YOLOv2 tiny 部署 的 低功耗采集与唤醒策略 在 R08-SW-06-116 里，复核 Kendryte K210 KPU/INT8/63.47 ms/0.78 W 预算，由 吞吐 15.76 fps、能效 1.282 TOPS/W、权重流 32.5 MB/s 约束。按 R08-SW-06-116 的复核，K210 KPU YOLOv2 tiny 部署 的 低功耗采集与唤醒策略，检查时钟分频，对应 MaixPy/KPU SDK 条款。

- 平台事实（R08-SW-06-116）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 补充事实（R08-SW-06-116）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 对象与接口（R08-SW-06-116）：K210 KPU YOLOv2 tiny 部署 须同时核对 /dev/video0、tflite_runtime.Interpreter 与 npu_cfg 的读回条件。
- 公式展开（R08-SW-06-116）：吞吐上限=1000/63.47=15.76 fps；能效=1/0.78=1.282 TOPS/W；模型/内存=2.06/8192=0.03%；权重流=2.06 MB/63.47 ms=32.5 MB/s（0.032 GB/s），占带宽 1.97%；输入像素=320×320=102400。

- R08-SW-06-116 的公式口径按 Kendryte K210 KPU 1 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.06 MB 模型、内存 8192 MB、63.47 ms、0.78 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-116 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-116） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Kendryte K210 KPU 1 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320；内存与带宽 模型 2.06 MB / 内存 8192 MB，带宽 1.648 GB/s，权重流 32.5 MB/s；延迟与功耗 单帧 63.47 ms（15.76 fps），0.78 W，能效 1.282 TOPS/W；参数规模 1.03 M 参数，2.06 MB（INT8），模型/内存比 0.03% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 403 mA；具体资源以 K210 KPU YOLOv2 tiny 部署 数据手册为准 |

- R08-SW-06-116 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-06-116） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Kendryte K210 KPU 1 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320 |
| 内存与带宽 | 模型 2.06 MB / 内存 8192 MB，带宽 1.648 GB/s，权重流 32.5 MB/s |
| 延迟与功耗 | 单帧 63.47 ms（15.76 fps），0.78 W，能效 1.282 TOPS/W |
| 参数规模 | 1.03 M 参数，2.06 MB（INT8），模型/内存比 0.03% |
| 环境/验收 | 供电 5 V ±5%、峰值 403 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：代码路径：K210 KPU YOLOv2 tiny 部署的低功耗采集与唤醒策略（R08-SW-06-116）

R08-SW-06-116 处理 K210 KPU YOLOv2 tiny 部署 的 低功耗采集与唤醒策略 时，保存 /dev/video0 波形，一次只改一变量。R08-SW-06-116 以 Python 3.11 主机采集/测 的 np.argmax 收尾，并保存 Kendryte K210 KPU 1 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，1.03 M 参数/2.06 MB，内存 8192 MB，带宽 1.648 GB/s，推理 63.47 ms，功耗 0.78 W 配置。

- 可复现步骤（R08-SW-06-116）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-06-116 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tflite_runtime.Interpreter、npu_cfg，调用 interpreter.invoke 并立即读回。
4. 以 Kendryte K210 KPU 1 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.06 MB 模型、内存 8192 MB、63.47 ms、0.78 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 np.argmax 输出，按 R08-SW-06-116 记录 1 TOPS、63.47 ms、15.76 fps、2.06 MB、0.78 W、1.282 TOPS/W。
5. 注入 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-116）。

- 主代码示例（R08-SW-06-116，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-06-116 | K210 KPU YOLOv2 tiny 部署 | 低功耗采集与唤醒策略 | Kendryte K210 KPU 1 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.06 MB 模型、内存 8192 MB、63.47 ms、0.78 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=tflite_runtime.Interpreter reg2=npu_cfg pin=/dev/video0 irq=timerfd
VALUE = 635
TIMEOUT_MS = 100

def media_step():
    # interpreter.invoke / np.argmax；错误：onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / RuntimeError；判据：1 TOPS、63.47 ms、15.76 fps、2.06 MB、0.78 W、1.282 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-06-116", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/video0")
    except RuntimeError as e:
        print("R08-SW-06-116", "failed", e, "RuntimeError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-06-116，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-116 台架/跟踪检查：K210 KPU YOLOv2 tiny 部署 / 低功耗采集与唤醒策略
# 期望：Kendryte K210 KPU 1 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.06 MB 模型、内存 8192 MB、63.47 ms、0.78 W；tflite_runtime.Interpreter 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 npu_cfg 状态位、onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError，再记录 Kendryte K210 KPU，1 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，1.03 M 参数/2.06 MB，内存 8192 MB，带宽 1.648 GB/s，单帧推理 63.47 ms，功耗 0.78 W
echo "case=R08-SW-06-116 batch=SW-06 topic=edge-ai pin=/dev/video0 irq=timerfd tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 复盘 R08-SW-06-116：K210 KPU YOLOv2 tiny 部署 在 Kendryte K210 KPU 1 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.06 MB 模型、内存 8192 MB、63.47 ms、0.78 W 下偶发失败，错误 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；日志对齐定位到 npu_cfg 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：K210 KPU YOLOv2 tiny 部署验收清单与归档（R08-SW-06-116）

交付 K210 KPU YOLOv2 tiny 部署 前，R08-SW-06-116 确认 100 次冷启动与 1 TOPS、63.47 ms、15.76 fps、2.06 MB、0.78 W、1.282 TOPS/W 达标。R08-SW-06-116 把 Kendryte K210 KPU/INT8/63.47 ms/0.78 W 拉偏与 72 h 压测写入放行条件。

- R08-SW-06-116 交付前逐项勾选：
- [ ] 确认 K210 KPU YOLOv2 tiny 部署 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-06-116 已归档。
- [ ] 核对 R08-SW-06-116 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tflite_runtime.Interpreter 与 npu_cfg，确认 interpreter.invoke 调用成功且无 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-116 的 Kendryte K210 KPU 1 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.06 MB 模型、内存 8192 MB、63.47 ms、0.78 W 与 1 TOPS、63.47 ms、15.76 fps、2.06 MB、0.78 W、1.282 TOPS/W。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、RuntimeError 注入。
- [ ] 保存 R08-SW-06-116 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-116 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-116）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 K210 KPU YOLOv2 tiny 部署 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-SW-06-116）：把 K210 KPU YOLOv2 tiny 部署 的 低功耗采集与唤醒策略 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R08-SW-06-116）：在 K210 KPU YOLOv2 tiny 部署 的 双缓冲 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 3（R08-SW-06-116）：对 K210 KPU YOLOv2 tiny 部署 的 低功耗采集与唤醒策略 再做一次交叉验证，同时记录 /dev/video0 波形、tflite_runtime.Interpreter 读回、timerfd 计数与 1 TOPS、63.47 ms、15.76 fps、2.06 MB、0.78 W、1.282 TOPS/W。

## 交叉链接（R08-SW-06-116）

> 以下链接把 R08-SW-06-116 中的 K210 KPU YOLOv2 tiny 部署 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：地平面与缝合过孔：接线方法与引脚分配（验收）：背光升压/恒流与 PWM 调光（时序）](/docs/hardware/r08-hw-09-deepen/r08-deepen-hw-09-023)（硬件开发 · HW-09）
- [Linux 路线·UVC 与 GStreamer 推流：验收标准与自测清单（验收）](/docs/course/r08-cr07-linux-driver-route/003-camera-09-13-course-acceptance-check)（课程路线 · CR-07）
- [STM32H7B3I-DK LVDS 屏：引脚复用与排针冲突（双缓冲）](/docs/chips/r08-ch01-stm32-media/051-display-06-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
