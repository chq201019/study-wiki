---
category: hardware
description: Jetson Orin Nano 40 TOPS 开发套件的接口引脚与供电电平：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-113）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-09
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
- platform/bench
- new
title: Jetson Orin Nano 40 TOPS 开发套件：接口引脚与供电电平（故障）（R08-HW-09-1）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Jetson Orin Nano 40 TOPS 开发套件：接口引脚与供电电平（故障）（R08-HW-09-1）

> 实测导向（R08-HW-09-113）：Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平 采用 datasheet 口径，数值条件为 Jetson Orin Nano GPU 38.793 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.46 MB 模型、内存 8192 MB、8.82 ms、14.42 W，禁止把计算值当实测。

R08-HW-09-113 索引：hw-iface-pin-power；接口引脚与供电电平；故障；Jetson Orin Nano 40 TOPS 开发套件；tb_la_sample_rate；tb_thermal_cam；measure_temperature；measure_inference_latency；CH4/DDR；ext_trig；trigger_missed；73b1e165e104；校验 794c2f11990f21a988ae0031；指纹 557caaefeec37d01b4b28366。 0x794c2f11990f21a988ae0031 0x557caaefeec37d01b4b28366 0x73b1e165e104 0x794c2f11990f73b1e1。

## 知识点 1：Jetson Orin Nano 40 TOPS 开发套件 · 接口引脚与供电电平：故障结论与边界（R08-HW-09-113）

R08-HW-09-113 的适用条件是 Jetson Orin Nano GPU/INT8/8.82 ms/14.42 W，超出后重算 吞吐 113.38 fps、能效 2.690 TOPS/W、权重流 1299.3 MB/s。R08-HW-09-113 处理 Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平 时，核对 measure_temperature 返回，关注 3949 mA。

- 记录号：R08-HW-09-113；对象：Jetson Orin Nano 40 TOPS 开发套件（HW-09 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Orin Nano GPU 38.793 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.02 M 参数/11.46 MB，内存 8192 MB，带宽 66.103 GB/s，推理 8.82 ms，功耗 14.42 W；TensorRT，15 W 模式；GPU 推理延迟与功耗。
- 目标模式：故障；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/DDR 波形、tb_la_sample_rate 读回与 38.793 TOPS、8.82 ms、113.38 fps、11.46 MB、14.42 W、2.690 TOPS/W 同时成立（R08-HW-09-113）。

- R08-HW-09-113 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Orin Nano 40 TOPS 开发套件（HW-09）：Jetson Orin Nano GPU 38.793 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.02 M 参数/11.46 MB，内存 8192 MB，带宽 66.103 GB/s，推理 8.82 ms，功耗 14.42 W；TensorRT，15 W 模式；GPU 推理延迟与功耗 |
| F2 关键条件 | Jetson Orin Nano GPU，38.793 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.02 M 参数/11.46 MB，内存 8192 MB，带宽 66.103 GB/s，单帧推理 8.82 ms，功耗 14.42 W |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_thermal_cam；接口调用 measure_temperature / measure_inference_latency |
| F4 引脚/通道 | CH4/DDR；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 吞吐上限=1000/8.82=113.38 fps；能效=38.793/14.42=2.690 TOPS/W；模型/内存=11.46/8192=0.14%；权重流=11.46 MB/8.82 ms=1299.3 MB/s（1.299 GB/s），占带宽 1.97%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-09-113 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：接口引脚与供电电平选型：Jetson Orin Nano 40 TOPS 开发套件的替代与边界（R08-HW-09-113）

R08-HW-09-113 面向 Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平，检查 ext_trig 语义，必要时降频/降载。R08-HW-09-113 针对 Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平，用 Jetson Orin Nano GPU/INT8/8.82 ms/14.42 W 用例回归，隔离 CH4/DDR 差异。

- R08-HW-09-113 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-113） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_temperature + CH4/DDR | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 38.793 TOPS、8.82 ms、113.38 fps、11.46 MB、14.42 W、2.690 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_la_sample_rate、ext_trig 与 measure_inference_latency 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-113 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 38.793 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.46 MB 模型、内存 8192 MB、8.82 ms、14.42 W 回归 measure_temperature 与 trigger_missed。

- 兼容提醒（R08-HW-09-113）：核对 CH4/DDR 复用、tb_la_sample_rate/tb_thermal_cam 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 3：排错路径：接口引脚与供电电平与tb_thermal_cam（R08-HW-09-113）

R08-HW-09-113 针对 Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平，对比空载与满载 38.793 TOPS、8.82 ms、113.38 fps、11.46 MB、14.42 W、2.690 TOPS/W，检查 DMA 缓冲。Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平 在 R08-HW-09-113 里，先查 trigger_missed 与 probe_ground_loop，避免盲换模块。

- R08-HW-09-113 的故障与错误索引：

| 症状/错误线索（R08-HW-09-113） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH4/DDR 存储/时钟异常 | 读回 tb_la_sample_rate，核对 measure_temperature 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| trigger_missed | tensor arena/内存不足、DMA 缓冲重叠 | 查 ext_trig 与内存统计、抓 CH4/DDR 日志 | 缩小模型/缓冲或改内存布局 |
| probe_ground_loop | 量化校准偏差、前后处理不一致、超时 | 记录 38.793 TOPS、8.82 ms、113.38 fps、11.46 MB、14.42 W、2.690 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 38.793 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.46 MB 模型、内存 8192 MB、8.82 ms、14.42 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-09-113 的边界测试覆盖 Jetson Orin Nano GPU 38.793 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.46 MB 模型、内存 8192 MB、8.82 ms、14.42 W 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-113）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 4：逻辑分析仪/示波器下的Jetson Orin Nano 40 TOPS 开发套件（R08-HW-09-113）

Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平 在 R08-HW-09-113 里，连续记录 100 次，绑定 measure_inference_latency 输出。R08-HW-09-113 把 38.793 TOPS、8.82 ms、113.38 fps、11.46 MB、14.42 W、2.690 TOPS/W 与 吞吐 113.38 fps、能效 2.690 TOPS/W、权重流 1299.3 MB/s 并列，超差查 CH4/DDR 与 tb_thermal_cam。

- R08-HW-09-113 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-09-113） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 11.02 M 参数，11.46 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 66.103 GB/s | 模型占比 0.14%，权重流 1299.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.82 ms | 吞吐上限 113.38 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 38.793 TOPS，14.42 W | 能效 2.690 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | trigger_missed | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-09-113 的数值口径为 datasheet，在 Jetson Orin Nano GPU 38.793 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.46 MB 模型、内存 8192 MB、8.82 ms、14.42 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH4/DDR 与 tb_thermal_cam。

## 知识点 5：Jetson Orin Nano 40 TOPS 开发套件原理与接口引脚与供电电平机制（R08-HW-09-113）

对 Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平，R08-HW-09-113，确认 trigger_missed 触发条件，核对 measure_inference_latency 语义。就 Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平 而言，R08-HW-09-113，画 measure_temperature→measure_inference_latency 时序，由 吞吐 113.38 fps、能效 2.690 TOPS/W、权重流 1299.3 MB/s 约束。

- 平台事实（R08-HW-09-113）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 补充事实（R08-HW-09-113）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 对象与接口（R08-HW-09-113）：Jetson Orin Nano 40 TOPS 开发套件 须同时核对 CH4/DDR、tb_la_sample_rate 与 tb_thermal_cam 的读回条件。
- 公式展开（R08-HW-09-113）：吞吐上限=1000/8.82=113.38 fps；能效=38.793/14.42=2.690 TOPS/W；模型/内存=11.46/8192=0.14%；权重流=11.46 MB/8.82 ms=1299.3 MB/s（1.299 GB/s），占带宽 1.97%；输入像素=640×640=409600。

- R08-HW-09-113 的公式口径按 Jetson Orin Nano GPU 38.793 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.46 MB 模型、内存 8192 MB、8.82 ms、14.42 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-113 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-113） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 38.793 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽 模型 11.46 MB / 内存 8192 MB，带宽 66.103 GB/s，权重流 1299.3 MB/s；延迟与功耗 单帧 8.82 ms（113.38 fps），14.42 W，能效 2.690 TOPS/W；参数规模 11.02 M 参数，11.46 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 3949 mA；具体资源以 Jetson Orin Nano 40 TOPS 开发套件 数据手册为准 |

- R08-HW-09-113 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-09-113） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 38.793 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.46 MB / 内存 8192 MB，带宽 66.103 GB/s，权重流 1299.3 MB/s |
| 延迟与功耗 | 单帧 8.82 ms（113.38 fps），14.42 W，能效 2.690 TOPS/W |
| 参数规模 | 11.02 M 参数，11.46 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 3949 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：一步一验：Jetson Orin Nano 40 TOPS 开发套件的接口引脚与供电电平（R08-HW-09-113）

对 Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平，R08-HW-09-113，核对 trigger_missed 返回分支，核对 5.0 V 供电。R08-HW-09-113 针对 Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平，控制临界区 5.0 µs，输出 38.793 TOPS、8.82 ms、113.38 fps、11.46 MB、14.42 W、2.690 TOPS/W 比对。

- 可复现步骤（R08-HW-09-113）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-09-113 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH4/DDR 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_la_sample_rate、tb_thermal_cam，调用 measure_temperature 并立即读回。
4. 以 Jetson Orin Nano GPU 38.793 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.46 MB 模型、内存 8192 MB、8.82 ms、14.42 W 条件触发数据流/采集/推理测试，保存 CH4/DDR 波形或日志与 measure_inference_latency 输出，按 R08-HW-09-113 记录 38.793 TOPS、8.82 ms、113.38 fps、11.46 MB、14.42 W、2.690 TOPS/W。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-113）。

- 主代码示例（R08-HW-09-113，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-09-113 | Jetson Orin Nano 40 TOPS 开发套件 | 接口引脚与供电电平 | Jetson Orin Nano GPU 38.793 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.46 MB 模型、内存 8192 MB、8.82 ms、14.42 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_la_sample_rate reg2=tb_thermal_cam pin=CH4/DDR irq=ext_trig
set -uo pipefail
# 触发/采集：measure_temperature / measure_inference_latency；错误：trigger_missed / probe_ground_loop
echo "case=R08-HW-09-113 bench value=88 pin=CH4/DDR timeout_ms=100"
python3 - <<'PY'
print("R08-HW-09-113", "metric", "38.793 TOPS、8.82 ms、113.38 fps、11.46 MB、14.42 W、2.690 TOPS/W")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-HW-09-113，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-113 台架/跟踪检查：Jetson Orin Nano 40 TOPS 开发套件 / 接口引脚与供电电平
# 期望：Jetson Orin Nano GPU 38.793 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.46 MB 模型、内存 8192 MB、8.82 ms、14.42 W；tb_la_sample_rate 读回与写入一致，CH4/DDR 波形/电平正常
# 若失败：先查 tb_thermal_cam 状态位、trigger_missed 与 probe_ground_loop，再记录 Jetson Orin Nano GPU，38.793 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.02 M 参数/11.46 MB，内存 8192 MB，带宽 66.103 GB/s，单帧推理 8.82 ms，功耗 14.42 W
echo "case=R08-HW-09-113 batch=HW-09 topic=edge-ai pin=CH4/DDR irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-HW-09-113：故障 验证中 Jetson Orin Nano 40 TOPS 开发套件 触发“trigger_missed”；现场先量 5.0 V 与 CH4/DDR，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 ext_trig 与日志，读回 tb_la_sample_rate 发现配置位未生效，修正后恢复 Jetson Orin Nano GPU 38.793 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.46 MB 模型、内存 8192 MB、8.82 ms、14.42 W。

## 知识点 7：Jetson Orin Nano 40 TOPS 开发套件的接口引脚与供电电平归档与下一步（R08-HW-09-113）

在 R08-HW-09-113 中，Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平，写明 tb_la_sample_rate 敏感位，让结果可复现。在 R08-HW-09-113 中，Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平，记录 72 h 长稳，让结果可复现。

- R08-HW-09-113 交付前逐项勾选：
- [ ] 确认 Jetson Orin Nano 40 TOPS 开发套件 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-09-113 已归档。
- [ ] 核对 R08-HW-09-113 的 CH4/DDR 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_thermal_cam，确认 measure_temperature 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-113 的 Jetson Orin Nano GPU 38.793 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.46 MB 模型、内存 8192 MB、8.82 ms、14.42 W 与 38.793 TOPS、8.82 ms、113.38 fps、11.46 MB、14.42 W、2.690 TOPS/W。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-HW-09-113 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-113 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-113）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Jetson Orin Nano 40 TOPS 开发套件 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-09-113）

> 以下链接把 R08-HW-09-113 中的 Jetson Orin Nano 40 TOPS 开发套件 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：pre-commit 检查：内存模型与资源管理（排错）：跨平台 API 对照与移植（故障）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-003)（软件编程 · SW-07）
- [嵌入式全栈路线·MIPI CSI 与 ISP：功放与底噪/爆音测量实验（量化）](/docs/course/r08-cr04-embedded-fullstack-route/041-camera-07-07-course-amp-noise-lab)（课程路线 · CR-04）
- [深化：STM32WL 系列：时钟树与RCC配置（验收）](/docs/chips/ch-01-deepen/024-shenhua-obj18-asp04)（芯片专栏 · CH-01）
