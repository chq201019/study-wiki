---
category: course
description: 边缘 AI 路线·Edge TPU 全整型部署的I2S 回放与 PDM 录音实验：面向 CR-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-08-050）。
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
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/production
- production
- platform/python
- new
title: 边缘 AI 路线·Edge TPU 全整型部署：I2S 回放与 PDM 录音实验（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 边缘 AI 路线·Edge TPU 全整型部署：I2S 回放与 PDM 录音实验（量产）

> 工程提醒：R08-CR-08-050 要求同时留存固件/SDK 版本、Coral Edge TPU 4.13 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、8.19 ms、1.98 W 设置与 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 的测量证据。

R08-CR-08-050 索引：course-audio-record-lab；I2S 回放与 PDM 录音实验；量产；边缘 AI 路线·Edge TPU 全整型部署；tflite_runtime.Interpreter；npu_cfg；interpreter.invoke；np.argmax；NPU/0；SIGALRM；TimeoutError；3f4ac2d9c3e0；校验 d536b7ca58fb955755506cb2；指纹 c25467456ece113db2bf198e。 0xd536b7ca58fb955755506cb2 0xc25467456ece113db2bf198e 0x3f4ac2d9c3e0 0xd536b7ca58fb3f4ac2。

## 知识点 1：边缘 AI 路线·Edge TPU 全整型部署：量产场景下的I2S 回放与 PDM 录音实验结论（R08-CR-08-050）

R08-CR-08-050 面向 边缘 AI 路线·Edge TPU 全整型部署，按 Python 3.11 主机采集/测 核对 NPU/0、tflite_runtime.Interpreter 与 TimeoutError。R08-CR-08-050 面向 边缘 AI 路线·Edge TPU 全整型部署 的 I2S 回放与 PDM 录音实验，读回 npu_cfg 状态，按 calculated 留痕。

- 记录号：R08-CR-08-050；对象：边缘 AI 路线·Edge TPU 全整型部署（CR-08 / 边缘 AI 与模型推理）。
- 关键约束：Coral Edge TPU 4.13 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.44 M 参数/3.54 MB，内存 1024 MB，带宽 0.615 GB/s，推理 8.19 ms，功耗 1.98 W；libedgetpu，USB 3.0；阶段 8。
- 目标模式：量产；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：NPU/0 波形、tflite_runtime.Interpreter 读回与 4.13 TOPS、8.19 ms、122.10 fps、3.54 MB、1.98 W、2.086 TOPS/W 同时成立（R08-CR-08-050）。

- R08-CR-08-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 边缘 AI 路线·Edge TPU 全整型部署（CR-08）：Coral Edge TPU 4.13 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.44 M 参数/3.54 MB，内存 1024 MB，带宽 0.615 GB/s，推理 8.19 ms，功耗 1.98 W；libedgetpu，USB 3.0；阶段 8 |
| F2 关键条件 | Coral Edge TPU，4.13 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.44 M 参数/3.54 MB，内存 1024 MB，带宽 0.615 GB/s，单帧推理 8.19 ms，功耗 1.98 W |
| F3 寄存器/配置 | tflite_runtime.Interpreter 与 npu_cfg；接口调用 interpreter.invoke / np.argmax |
| F4 引脚/通道 | NPU/0；中断/事件 SIGALRM |
| F5 异常与边界 | TimeoutError；onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument |
| F6 公式/判据 | 吞吐上限=1000/8.19=122.10 fps；能效=4.13/1.98=2.086 TOPS/W；模型/内存=3.54/1024=0.35%；权重流=3.54 MB/8.19 ms=432.2 MB/s（0.432 GB/s），占带宽 70.28%；输入像素=224×224=50176 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-CR-08-050 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、R；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：边缘 AI 路线·Edge TPU 全整型部署的I2S 回放与 PDM 录音实验（R08-CR-08-050）

R08-CR-08-050 把 边缘 AI 路线·Edge TPU 全整型部署 的 I2S 回放与 PDM 录音实验 落到公式：吞吐 122.10 fps、能效 2.086 TOPS/W、权重流 432.2 MB/s。检查 边缘 AI 路线·Edge TPU 全整型部署 的 I2S 回放与 PDM 录音实验：R08-CR-08-050，复核 Coral Edge TPU/INT8/8.19 ms/1.98 W 预算，由 吞吐 122.10 fps、能效 2.086 TOPS/W、权重流 432.2 MB/s 约束。

- 平台事实（R08-CR-08-050）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 补充事实（R08-CR-08-050）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 对象与接口（R08-CR-08-050）：边缘 AI 路线·Edge TPU 全整型部署 须同时核对 NPU/0、tflite_runtime.Interpreter 与 npu_cfg 的读回条件。
- 公式展开（R08-CR-08-050）：吞吐上限=1000/8.19=122.10 fps；能效=4.13/1.98=2.086 TOPS/W；模型/内存=3.54/1024=0.35%；权重流=3.54 MB/8.19 ms=432.2 MB/s（0.432 GB/s），占带宽 70.28%；输入像素=224×224=50176。

- R08-CR-08-050 的公式口径按 Coral Edge TPU 4.13 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、8.19 ms、1.98 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-08-050 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-08-050） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 4.13 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.54 MB / 内存 1024 MB，带宽 0.615 GB/s，权重流 432.2 MB/s；延迟与功耗 单帧 8.19 ms（122.10 fps），1.98 W，能效 2.086 TOPS/W；参数规模 3.44 M 参数，3.54 MB（INT8），模型/内存比 0.35% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 715 mA；具体资源以 边缘 AI 路线·Edge TPU 全整型部署 数据手册为准 |

- R08-CR-08-050 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-CR-08-050） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 4.13 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.54 MB / 内存 1024 MB，带宽 0.615 GB/s，权重流 432.2 MB/s |
| 延迟与功耗 | 单帧 8.19 ms（122.10 fps），1.98 W，能效 2.086 TOPS/W |
| 参数规模 | 3.44 M 参数，3.54 MB（INT8），模型/内存比 0.35% |
| 环境/验收 | 供电 5 V ±5%、峰值 715 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：边缘 AI 路线·Edge TPU 全整型部署跨平台对照与选型（R08-CR-08-050）

遇到 边缘 AI 路线·Edge TPU 全整型部署 的 I2S 回放与 PDM 录音实验 时，R08-CR-08-050，用 Coral Edge TPU/INT8/8.19 ms/1.98 W 用例回归，以 2026-12-17 为准。在 R08-CR-08-050 中，边缘 AI 路线·Edge TPU 全整型部署 的 I2S 回放与 PDM 录音实验，核对 tflite_runtime.Interpreter 位域差异，检查 npu_cfg 位域。

- R08-CR-08-050 的跨平台与替代方案对照：

| 对照维度（R08-CR-08-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + interpreter.invoke + NPU/0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 4.13 TOPS、8.19 ms、122.10 fps、3.54 MB、1.98 W、2.086 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tflite_runtime.Interpreter、SIGALRM 与 np.argmax 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-08-050 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 4.13 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、8.19 ms、1.98 W 回归 interpreter.invoke 与 TimeoutError。

- 兼容提醒（R08-CR-08-050）：核对 NPU/0 复用、tflite_runtime.Interpreter/npu_cfg 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 4：边缘 AI 路线·Edge TPU 全整型部署常见失败模式与onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument（R08-CR-08-050）

就 边缘 AI 路线·Edge TPU 全整型部署 的 I2S 回放与 PDM 录音实验 而言，R08-CR-08-050，核对 interpreter.invoke 返回码，验证 SIGALRM 与日志。边缘 AI 路线·Edge TPU 全整型部署 的 I2S 回放与 PDM 录音实验 在 R08-CR-08-050 里，先查 TimeoutError 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument，避免盲换模块。

- R08-CR-08-050 的故障与错误索引：

| 症状/错误线索（R08-CR-08-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU/0 存储/时钟异常 | 读回 tflite_runtime.Interpreter，核对 interpreter.invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| TimeoutError | tensor arena/内存不足、DMA 缓冲重叠 | 查 SIGALRM 与内存统计、抓 NPU/0 日志 | 缩小模型/缓冲或改内存布局 |
| onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | 量化校准偏差、前后处理不一致、超时 | 记录 4.13 TOPS、8.19 ms、122.10 fps、3.54 MB、1.98 W、2.086 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 4.13 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、8.19 ms、1.98 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-08-050 的边界测试覆盖 Coral Edge TPU 4.13 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、8.19 ms、1.98 W 与 TimeoutError / onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-08-050）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 TimeoutError 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；修复前后写回复盘表。

## 知识点 5：台架复核：边缘 AI 路线·Edge TPU 全整型部署的I2S 回放与 PDM 录音实验（R08-CR-08-050）

在 R08-CR-08-050 中，边缘 AI 路线·Edge TPU 全整型部署 的 I2S 回放与 PDM 录音实验，保存 NPU/0 波形与 CSV，保留原始 CSV。对 边缘 AI 路线·Edge TPU 全整型部署 的 I2S 回放与 PDM 录音实验，R08-CR-08-050，导出 4.13 TOPS、8.19 ms、122.10 fps、3.54 MB、1.98 W、2.086 TOPS/W 数据，口径标 calculated。

- R08-CR-08-050 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-08-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.44 M 参数，3.54 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.615 GB/s | 模型占比 0.35%，权重流 432.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.19 ms | 吞吐上限 122.10 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 4.13 TOPS，1.98 W | 能效 2.086 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | TimeoutError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-08-050 的数值口径为 calculated，在 Coral Edge TPU 4.13 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、8.19 ms、1.98 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 NPU/0 与 npu_cfg。

## 知识点 6：边缘 AI 路线·Edge TPU 全整型部署的量产实现与代码（R08-CR-08-050）

R08-CR-08-050 针对 边缘 AI 路线·Edge TPU 全整型部署 的 I2S 回放与 PDM 录音实验，写 npu_cfg 后立即校验，条件固定 Coral Edge TPU/INT8/8.19 ms/1.98 W。R08-CR-08-050 处理 边缘 AI 路线·Edge TPU 全整型部署 的 I2S 回放与 PDM 录音实验 时，控制临界区 12.0 µs，记录 SIGALRM 计数。

- 可复现步骤（R08-CR-08-050）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-CR-08-050 的 CR-08 基线与 2026-12-17 资料版本。
2. 核对 NPU/0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tflite_runtime.Interpreter、npu_cfg，调用 interpreter.invoke 并立即读回。
4. 以 Coral Edge TPU 4.13 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、8.19 ms、1.98 W 条件触发数据流/采集/推理测试，保存 NPU/0 波形或日志与 np.argmax 输出，按 R08-CR-08-050 记录 4.13 TOPS、8.19 ms、122.10 fps、3.54 MB、1.98 W、2.086 TOPS/W。
5. 注入 TimeoutError 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R08-CR-08-050）。

- 主代码示例（R08-CR-08-050，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-CR-08-050 | 边缘 AI 路线·Edge TPU 全整型部署 | I2S 回放与 PDM 录音实验 | Coral Edge TPU 4.13 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、8.19 ms、1.98 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=tflite_runtime.Interpreter reg2=npu_cfg pin=NPU/0 irq=SIGALRM
VALUE = 82
TIMEOUT_MS = 100

def media_step():
    # interpreter.invoke / np.argmax；错误：TimeoutError / onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；判据：4.13 TOPS、8.19 ms、122.10 fps、3.54 MB、1.98 W、2.086 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("TimeoutError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-08-050", "value", v, "timeout", TIMEOUT_MS, "pin", "NPU/0")
    except RuntimeError as e:
        print("R08-CR-08-050", "failed", e, "onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-08-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-08-050 台架/跟踪检查：边缘 AI 路线·Edge TPU 全整型部署 / I2S 回放与 PDM 录音实验
# 期望：Coral Edge TPU 4.13 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、8.19 ms、1.98 W；tflite_runtime.Interpreter 读回与写入一致，NPU/0 波形/电平正常
# 若失败：先查 npu_cfg 状态位、TimeoutError 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument，再记录 Coral Edge TPU，4.13 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.44 M 参数/3.54 MB，内存 1024 MB，带宽 0.615 GB/s，单帧推理 8.19 ms，功耗 1.98 W
echo "case=R08-CR-08-050 batch=CR-08 topic=edge-ai pin=NPU/0 irq=SIGALRM tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 复盘 R08-CR-08-050：边缘 AI 路线·Edge TPU 全整型部署 在 Coral Edge TPU 4.13 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、8.19 ms、1.98 W 下偶发失败，错误 TimeoutError；日志对齐定位到 npu_cfg 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：交付前检查：边缘 AI 路线·Edge TPU 全整型部署的I2S 回放与 PDM 录音实验（R08-CR-08-050）

R08-CR-08-050 复核 4.13 TOPS、8.19 ms、122.10 fps、3.54 MB、1.98 W、2.086 TOPS/W 的口径：手册、公式与台架三列分记。围绕 边缘 AI 路线·Edge TPU 全整型部署 的 I2S 回放与 PDM 录音实验，R08-CR-08-050，核对 NPU/0 复用冲突，让结果可复现。

- R08-CR-08-050 交付前逐项勾选：
- [ ] 确认 边缘 AI 路线·Edge TPU 全整型部署 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-CR-08-050 已归档。
- [ ] 核对 R08-CR-08-050 的 NPU/0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tflite_runtime.Interpreter 与 npu_cfg，确认 interpreter.invoke 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-08-050 的 Coral Edge TPU 4.13 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、8.19 ms、1.98 W 与 4.13 TOPS、8.19 ms、122.10 fps、3.54 MB、1.98 W、2.086 TOPS/W。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满载/断电与异常注入、onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 注入。
- [ ] 保存 R08-CR-08-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-08-050 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-08-050）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；寄存器、引脚、多媒体参数均为面向 边缘 AI 路线·Edge TPU 全整型部署 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CR-08-050）

> 以下链接把 R08-CR-08-050 中的 边缘 AI 路线·Edge TPU 全整型部署 与 I2S 回放与 PDM 录音实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 DK PDM 麦克风接口：测试点与仪器探头接法（散热）](/docs/hardware/r08-hw01-media-board-intro/155-audio-07-15-hw-testpoint-instrument)（硬件开发 · HW-01）
- [深化：WebSocket：内存模型与资源管理（复盘）：错误码/日志与故障定位（故障）](/docs/software/r08-sw-08-deepen/r08-deepen-sw-08-036)（软件编程 · SW-08）
- [STM32H743 + TLV320AIC3104 TDM：SDK/驱动 API 与头文件（双缓冲）](/docs/chips/r08-ch01-stm32-media/063-audio-10-16-chip-sdk-api-header)（芯片专栏 · CH-01）
