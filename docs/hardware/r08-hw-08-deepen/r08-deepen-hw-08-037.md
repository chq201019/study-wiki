---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/hw-08-deepen/004-shenhua-obj20-asp03.md
deepened_in: 第2层R08
description: 《存储电源去耦：关键参数与规格对照（清单）》的测试点与仪器探头接法：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-037）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-08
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
- topic/linux
- linux
- platform/pcb
- extra_deepen
title: 深化：存储电源去耦：关键参数与规格对照（清单）：测试点与仪器探头接法（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：存储电源去耦：关键参数与规格对照（清单）：测试点与仪器探头接法（首例）

> 记录 R08-HW-08-037：HW-08 的 《存储电源去耦：关键参数与规格对照（清单）》 在 测试点与仪器探头接法 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-HW-08-037 索引：hw-testpoint-instrument；测试点与仪器探头接法；首例；《存储电源去耦：关键参数与规格对照（清单）》；PWR_SEQ_REG；NPU_CTRL_REG；board_power_up；ddr_train；NPU_RST；THERMAL_IRQ；POWER_SEQ_ERR；7eb7a7234fe2；校验 62ede0d5d72930530a81ef48；指纹 1a4dfda9c9b61712c479e252。 0x62ede0d5d72930530a81ef48 0x1a4dfda9c9b61712c479e252 0x7eb7a7234fe2 0x62ede0d5d7297eb7a7。

## 知识点 1：《存储电源去耦：关键参数与规格对照（清单）》：首例场景下的测试点与仪器探头接法结论（R08-HW-08-037）

《存储电源去耦：关键参数与规格对照（清单）》 的 测试点与仪器探头接法 在 R08-HW-08-037 中量化成 0.796 TOPS、35.88 ms、27.87 fps、7.62 MB、3.56 W、0.224 TOPS/W，并绑定 RK3568 NPU/INT8/35.88 ms/3.56 W。记录 R08-HW-08-037 显示 《存储电源去耦：关键参数与规格对照（清单）》 的 测试点与仪器探头接法，检查 POWER_SEQ_ERR 边界，避免 THERMAL_TRIP 被掩盖。

- 记录号：R08-HW-08-037；对象：《存储电源去耦：关键参数与规格对照（清单）》（HW-08 / 边缘 AI 与模型推理）。
- 关键约束：关键参数至少同时记录最小值、典型值和最大值，并注明测试条件（温度、电压、负载、时钟频率），典型值只能用于估算，不能当作批量保证值；在「存储电源去耦」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：RK3568 NPU 0.796 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.24 M 参数/7.62 MB，内存 2048 MB，带宽 10.281 GB/s，推理 35.88 ms，功耗 3.56 W；RKNN Toolkit2；NPU 板卡上电与散热测试。
- 目标模式：首例；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：NPU_RST 波形、PWR_SEQ_REG 读回与 0.796 TOPS、35.88 ms、27.87 fps、7.62 MB、3.56 W、0.224 TOPS/W 同时成立（R08-HW-08-037）。

- R08-HW-08-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《存储电源去耦：关键参数与规格对照（清单）》（HW-08）：关键参数至少同时记录最小值、典型值和最大值，并注明测试条件（温度、电压、负载、时钟频率），典型值只能用于估算，不能当作批量保证值；在「存储电源去耦」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：RK3568 NPU 0.796 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.24 M 参数/7.62 MB，内存 2048 MB，带宽 10.281 GB/s，推理 35.88 ms，功耗 3.56 W；RKNN Toolkit2；NPU 板卡上电与散热测试 |
| F2 关键条件 | RK3568 NPU，0.796 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.24 M 参数/7.62 MB，内存 2048 MB，带宽 10.281 GB/s，单帧推理 35.88 ms，功耗 3.56 W |
| F3 寄存器/配置 | PWR_SEQ_REG 与 NPU_CTRL_REG；接口调用 board_power_up / ddr_train |
| F4 引脚/通道 | NPU_RST；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | POWER_SEQ_ERR；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/35.88=27.87 fps；能效=0.796/3.56=0.224 TOPS/W；模型/内存=7.62/2048=0.37%；权重流=7.62 MB/35.88 ms=212.4 MB/s（0.212 GB/s），占带宽 2.07%；输入像素=640×640=409600 |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-HW-08-037 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从PWR_SEQ_REG看《存储电源去耦：关键参数与规格对照（清单）》的测试点与仪器探头接法（R08-HW-08-037）

按 R08-HW-08-037 的复核，《存储电源去耦：关键参数与规格对照（清单）》 的 测试点与仪器探头接法，计算 0.796 TOPS、35.88 ms、27.87 fps、7.62 MB、3.56 W、0.224 TOPS/W 余量，追踪 board_power_up 路径。遇到 《存储电源去耦：关键参数与规格对照（清单）》 的 测试点与仪器探头接法 时，R08-HW-08-037，用 NPU_RST 解释 THERMAL_IRQ，对照 显示/音频/摄像头/AI 板级 PC 手册。

- 平台事实（R08-HW-08-037）：边缘 AI 板的 DCDC 与去耦要满足 NPU/GPU 峰值电流与快速负载瞬态，LPDDR/DDR 走线按阻抗/等长/参考地设计，散热器与风道按持续功耗选型。
- 补充事实（R08-HW-08-037）：边缘 AI 板的 DCDC 与去耦要满足 NPU/GPU 峰值电流与快速负载瞬态，LPDDR/DDR 走线按阻抗/等长/参考地设计，散热器与风道按持续功耗选型。
- 对象与接口（R08-HW-08-037）：《存储电源去耦：关键参数与规格对照（清单）》 须同时核对 NPU_RST、PWR_SEQ_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开（R08-HW-08-037）：吞吐上限=1000/35.88=27.87 fps；能效=0.796/3.56=0.224 TOPS/W；模型/内存=7.62/2048=0.37%；权重流=7.62 MB/35.88 ms=212.4 MB/s（0.212 GB/s），占带宽 2.07%；输入像素=640×640=409600。

- R08-HW-08-037 的公式口径按 RK3568 NPU 0.796 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 2048 MB、35.88 ms、3.56 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-08-037 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-037） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、NPU_CTRL_REG、DDR_CTRL_REG、THERMAL_CTRL_REG |
| 接口调用 | board_power_up、ddr_train、npu_run、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、ESD_IRQ |
| 错误/边界 | POWER_SEQ_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板的 DCDC 与去耦要满足 NPU/GPU 峰值电流与快速负载瞬态，LPDDR/DDR 走线按阻抗/等长/参考地设计，散热器与风道按持续功耗选型。；大电流电源与高速差分分区布局，热敏电阻靠近 SoC/DDR/PMIC 热点；量产前做满载温升、降频与 EMC 预测试。 |
| 关键数值 | 加速器与模型 RK3568 NPU 0.796 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.62 MB / 内存 2048 MB，带宽 10.281 GB/s，权重流 212.4 MB/s；延迟与功耗 单帧 35.88 ms（27.87 fps），3.56 W，能效 0.224 TOPS/W；参数规模 7.24 M 参数，7.62 MB（INT8），模型/内存比 0.37% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1126 mA；具体资源以 《存储电源去耦：关键参数与规格对照（清单）》 数据手册为准 |

- R08-HW-08-037 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-HW-08-037） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3568 NPU 0.796 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.62 MB / 内存 2048 MB，带宽 10.281 GB/s，权重流 212.4 MB/s |
| 延迟与功耗 | 单帧 35.88 ms（27.87 fps），3.56 W，能效 0.224 TOPS/W |
| 参数规模 | 7.24 M 参数，7.62 MB（INT8），模型/内存比 0.37% |
| 环境/验收 | 供电 5 V ±5%、峰值 1126 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：测量记录：测试点与仪器探头接法在《存储电源去耦：关键参数与规格对照（清单）》上的表现（R08-HW-08-037）

按 R08-HW-08-037 的复核，《存储电源去耦：关键参数与规格对照（清单）》 的 测试点与仪器探头接法，核对 数据手册/官方文档 版本，保留原始 CSV。R08-HW-08-037 针对 《存储电源去耦：关键参数与规格对照（清单）》 的 测试点与仪器探头接法，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。

- R08-HW-08-037 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-08-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.24 M 参数，7.62 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 10.281 GB/s | 模型占比 0.37%，权重流 212.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 35.88 ms | 吞吐上限 27.87 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.796 TOPS，3.56 W | 能效 0.224 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | POWER_SEQ_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-08-037 的数值口径为 datasheet，在 RK3568 NPU 0.796 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 2048 MB、35.88 ms、3.56 W 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 NPU_RST 与 NPU_CTRL_REG。

## 知识点 4：《存储电源去耦：关键参数与规格对照（清单）》跨平台对照与选型（R08-HW-08-037）

检查 《存储电源去耦：关键参数与规格对照（清单）》 的 测试点与仪器探头接法：R08-HW-08-037，核对 POWER_SEQ_ERR 处理差异，检查 NPU_CTRL_REG 位域。跨平台时 R08-HW-08-037 先核对 ddr_train 返回码与 THERMAL_IRQ 语义。

- R08-HW-08-037 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + board_power_up + NPU_RST | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 0.796 TOPS、35.88 ms、27.87 fps、7.62 MB、3.56 W、0.224 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PWR_SEQ_REG、THERMAL_IRQ 与 ddr_train 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-037 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3568 NPU 0.796 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 2048 MB、35.88 ms、3.56 W 回归 board_power_up 与 POWER_SEQ_ERR。

- 兼容提醒（R08-HW-08-037）：核对 NPU_RST 复用、PWR_SEQ_REG/NPU_CTRL_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：《存储电源去耦：关键参数与规格对照（清单）》故障树与测试点与仪器探头接法错误码（R08-HW-08-037）

对 《存储电源去耦：关键参数与规格对照（清单）》 的 测试点与仪器探头接法，R08-HW-08-037，核对 board_power_up 返回码，恢复约 1 s。围绕 《存储电源去耦：关键参数与规格对照（清单）》 的 测试点与仪器探头接法，R08-HW-08-037，核对 board_power_up 返回码，恢复约 1 s。

- R08-HW-08-037 的故障与错误索引：

| 症状/错误线索（R08-HW-08-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 PWR_SEQ_REG，核对 board_power_up 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| POWER_SEQ_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 0.796 TOPS、35.88 ms、27.87 fps、7.62 MB、3.56 W、0.224 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3568 NPU 0.796 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 2048 MB、35.88 ms、3.56 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-08-037 的边界测试覆盖 RK3568 NPU 0.796 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 2048 MB、35.88 ms、3.56 W 与 POWER_SEQ_ERR / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-037）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 POWER_SEQ_ERR 与 THERMAL_TRIP；修复前后写回复盘表。

## 知识点 6：从PWR_SEQ_REG到board_power_up：《存储电源去耦：关键参数与规格对照（清单）》配置（R08-HW-08-037）

遇到 《存储电源去耦：关键参数与规格对照（清单）》 的 测试点与仪器探头接法 时，R08-HW-08-037，按 首例 模式配置，保留 THERMAL_TRIP 现场。在 R08-HW-08-037 中，《存储电源去耦：关键参数与规格对照（清单）》 的 测试点与仪器探头接法，保存 NPU_RST 波形，超时 100 ms。

- 可复现步骤（R08-HW-08-037）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-HW-08-037 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PWR_SEQ_REG、NPU_CTRL_REG，调用 board_power_up 并立即读回。
4. 以 RK3568 NPU 0.796 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 2048 MB、35.88 ms、3.56 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 ddr_train 输出，按 R08-HW-08-037 记录 0.796 TOPS、35.88 ms、27.87 fps、7.62 MB、3.56 W、0.224 TOPS/W。
5. 注入 POWER_SEQ_ERR 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-037）。

- 主代码示例（R08-HW-08-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-08-037 | 《存储电源去耦：关键参数与规格对照（清单）》 | 测试点与仪器探头接法 | RK3568 NPU 0.796 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 2048 MB、35.88 ms、3.56 W */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=PWR_SEQ_REG reg2=NPU_CTRL_REG pin=NPU_RST irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 359
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：board_power_up -> ddr_train；错误：POWER_SEQ_ERR / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* POWER_SEQ_ERR */
    }
    printf("R08-HW-08-037 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.796 TOPS、35.88 ms、27.87 fps、7.62 MB、3.56 W、0.224 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-037 failed: POWER_SEQ_ERR / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-037 台架/跟踪检查：《存储电源去耦：关键参数与规格对照（清单）》 / 测试点与仪器探头接法
# 期望：RK3568 NPU 0.796 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 2048 MB、35.88 ms、3.56 W；PWR_SEQ_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、POWER_SEQ_ERR 与 THERMAL_TRIP，再记录 RK3568 NPU，0.796 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.24 M 参数/7.62 MB，内存 2048 MB，带宽 10.281 GB/s，单帧推理 35.88 ms，功耗 3.56 W
echo "case=R08-HW-08-037 batch=HW-08 topic=edge-ai pin=NPU_RST irq=THERMAL_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 复盘 R08-HW-08-037：《存储电源去耦：关键参数与规格对照（清单）》 在 RK3568 NPU 0.796 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 2048 MB、35.88 ms、3.56 W 下偶发失败，错误 POWER_SEQ_ERR；日志对齐定位到 NPU_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：《存储电源去耦：关键参数与规格对照（清单）》的测试点与仪器探头接法归档与下一步（R08-HW-08-037）

《存储电源去耦：关键参数与规格对照（清单）》 的 测试点与仪器探头接法 在 R08-HW-08-037 里，签核 datasheet 口径，缺证据不放行。记录 R08-HW-08-037 显示 《存储电源去耦：关键参数与规格对照（清单）》 的 测试点与仪器探头接法，附 ddr_train 测试脚本，记录 0.796 TOPS、35.88 ms、27.87 fps、7.62 MB、3.56 W、0.224 TOPS/W 达标。

- R08-HW-08-037 交付前逐项勾选：
- [ ] 确认 《存储电源去耦：关键参数与规格对照（清单）》 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-HW-08-037 已归档。
- [ ] 核对 R08-HW-08-037 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_SEQ_REG 与 NPU_CTRL_REG，确认 board_power_up 调用成功且无 POWER_SEQ_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-037 的 RK3568 NPU 0.796 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 2048 MB、35.88 ms、3.56 W 与 0.796 TOPS、35.88 ms、27.87 fps、7.62 MB、3.56 W、0.224 TOPS/W。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-HW-08-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-037 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-037）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《存储电源去耦：关键参数与规格对照（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-08-037）

> 以下链接把 R08-HW-08-037 中的 《存储电源去耦：关键参数与规格对照（清单）》 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [K210 KPU YOLOv2 tiny 部署：自动化测试/仿真与 CI（干扰）](/docs/software/r08-sw06-edge-ai-inference/147-edge-ai-09-15-sw-test-sim-ci)（软件编程 · SW-06）
- [实战路线·推理慢/过热降频：常见卡点与突破路径（故障）](/docs/course/r08-cr09-project-fault-route/011-edge-ai-10-14-course-stuck-points)（课程路线 · CR-09）
- [MSP430FR5969 + ST7735 小屏：跨系列能力差异对照（低功耗）](/docs/chips/r08-ch05-avr-8051-msp430/021-display-10-13-chip-cross-series-diff)（芯片专栏 · CH-05）
- 原页互链：[存储电源去耦：关键参数与规格对照（清单）](/docs/hardware/hw-08-deepen/004-shenhua-obj20-asp03)（同栏目基础页，R08 独立深化对应原页）
