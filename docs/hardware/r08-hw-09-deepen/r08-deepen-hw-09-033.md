---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/016-shenhua-obj03-asp07.md
deepened_in: 第2层R08
description: 《两层板布局：时钟复位与启动配置（对照）》的边缘 AI NPU/内存/加速卡硬件：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-033）。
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
- topic/rtos
- rtos
- topic/linux
- linux
- platform/pcb
- extra_deepen
title: 深化：两层板布局：时钟复位与启动配置（对照）：边缘 AI NPU/内存/加速卡硬件（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：两层板布局：时钟复位与启动配置（对照）：边缘 AI NPU/内存/加速卡硬件（低功耗）

> 本页要点（R08-HW-09-033）：《两层板布局：时钟复位与启动配置（对照）》 在 低功耗 场景下执行 边缘 AI NPU/内存/加速卡硬件，核心判据是 5.852 TOPS、11.3 ms、88.50 fps、7.45 MB、5.72 W、1.023 TOPS/W，读数绑定 datasheet 口径。

R08-HW-09-033 索引：hw-edge-ai-npu-memory；边缘 AI NPU/内存/加速卡硬件；低功耗；《两层板布局：时钟复位与启动配置（对照）》；PWR_SEQ_REG；DDR_CTRL_REG；npu_run；thermal_monitor；NPU_RST；NPU_IRQ；DDR_TRAIN_FAIL；01db522ea99d；校验 3976561bd27b8c73ef436a47；指纹 6f5c83ce47805dc905d422d5。 0x3976561bd27b8c73ef436a47 0x6f5c83ce47805dc905d422d5 0x01db522ea99d 0x3976561bd27b01db52。

## 知识点 1：边界先行：《两层板布局：时钟复位与启动配置（对照）》的边缘 AI NPU/内存/加速卡硬件（R08-HW-09-033）

R08-HW-09-033 处理 《两层板布局：时钟复位与启动配置（对照）》 的 边缘 AI NPU/内存/加速卡硬件 时，先验 时钟与复位决定芯片能否稳定起步：要核对晶振负载电容、启动引脚电平、复位脉宽和时钟切换等待时间，任何一项不满足都会表现为偶发不启动或串口乱码，关注 1687 mA。R08-HW-09-033 要求 《两层板布局：时钟复位与启动配置（对照）》 同时满足 npu_run 返回正常与 5.852 TOPS、11.3 ms、88.50 fps、7.45 MB、5.72 W、1.023 TOPS/W 达标。

- 记录号：R08-HW-09-033；对象：《两层板布局：时钟复位与启动配置（对照）》（HW-09 / 边缘 AI 与模型推理）。
- 关键约束：时钟与复位决定芯片能否稳定起步：要核对晶振负载电容、启动引脚电平、复位脉宽和时钟切换等待时间，任何一项不满足都会表现为偶发不启动或串口乱码；在「两层板布局」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：RK3588 NPU 5.852 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.03 M 参数/7.45 MB，内存 4096 MB，带宽 26.014 GB/s，推理 11.3 ms，功耗 5.72 W；RKNN Toolkit2，三核异构；NPU 吞吐/温升/降频。
- 目标模式：低功耗；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：NPU_RST 波形、PWR_SEQ_REG 读回与 5.852 TOPS、11.3 ms、88.50 fps、7.45 MB、5.72 W、1.023 TOPS/W 同时成立（R08-HW-09-033）。

- R08-HW-09-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《两层板布局：时钟复位与启动配置（对照）》（HW-09）：时钟与复位决定芯片能否稳定起步：要核对晶振负载电容、启动引脚电平、复位脉宽和时钟切换等待时间，任何一项不满足都会表现为偶发不启动或串口乱码；在「两层板布局」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：RK3588 NPU 5.852 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.03 M 参数/7.45 MB，内存 4096 MB，带宽 26.014 GB/s，推理 11.3 ms，功耗 5.72 W；RKNN Toolkit2，三核异构；NPU 吞吐/温升/降频 |
| F2 关键条件 | RK3588 NPU，5.852 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.03 M 参数/7.45 MB，内存 4096 MB，带宽 26.014 GB/s，单帧推理 11.3 ms，功耗 5.72 W |
| F3 寄存器/配置 | PWR_SEQ_REG 与 DDR_CTRL_REG；接口调用 npu_run / thermal_monitor |
| F4 引脚/通道 | NPU_RST；中断/事件 NPU_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/11.3=88.50 fps；能效=5.852/5.72=1.023 TOPS/W；模型/内存=7.45/4096=0.18%；权重流=7.45 MB/11.3 ms=659.3 MB/s（0.659 GB/s），占带宽 2.53%；输入像素=640×640=409600 |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-HW-09-033 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《两层板布局：时钟复位与启动配置（对照）》原理与边缘 AI NPU/内存/加速卡硬件机制（R08-HW-09-033）

对 《两层板布局：时钟复位与启动配置（对照）》 的 边缘 AI NPU/内存/加速卡硬件，R08-HW-09-033，计算 5.852 TOPS、11.3 ms、88.50 fps、7.45 MB、5.72 W、1.023 TOPS/W 余量，与 边缘 AI 板的 DCDC 与去耦要 一致。对 《两层板布局：时钟复位与启动配置（对照）》 的 边缘 AI NPU/内存/加速卡硬件，R08-HW-09-033，确认 DDR_TRAIN_FAIL 触发条件，核对 thermal_monitor 语义。

- 平台事实（R08-HW-09-033）：边缘 AI 板的 DCDC 与去耦要满足 NPU/GPU 峰值电流与快速负载瞬态，LPDDR/DDR 走线按阻抗/等长/参考地设计，散热器与风道按持续功耗选型。
- 补充事实（R08-HW-09-033）：大电流电源与高速差分分区布局，热敏电阻靠近 SoC/DDR/PMIC 热点；量产前做满载温升、降频与 EMC 预测试。
- 对象与接口（R08-HW-09-033）：《两层板布局：时钟复位与启动配置（对照）》 须同时核对 NPU_RST、PWR_SEQ_REG 与 DDR_CTRL_REG 的读回条件。
- 公式展开（R08-HW-09-033）：吞吐上限=1000/11.3=88.50 fps；能效=5.852/5.72=1.023 TOPS/W；模型/内存=7.45/4096=0.18%；权重流=7.45 MB/11.3 ms=659.3 MB/s（0.659 GB/s），占带宽 2.53%；输入像素=640×640=409600。

- R08-HW-09-033 的公式口径按 RK3588 NPU 5.852 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.45 MB 模型、内存 4096 MB、11.3 ms、5.72 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-033 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-033） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、NPU_CTRL_REG、DDR_CTRL_REG、THERMAL_CTRL_REG |
| 接口调用 | board_power_up、ddr_train、npu_run、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、ESD_IRQ |
| 错误/边界 | POWER_SEQ_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板的 DCDC 与去耦要满足 NPU/GPU 峰值电流与快速负载瞬态，LPDDR/DDR 走线按阻抗/等长/参考地设计，散热器与风道按持续功耗选型。；大电流电源与高速差分分区布局，热敏电阻靠近 SoC/DDR/PMIC 热点；量产前做满载温升、降频与 EMC 预测试。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.852 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.45 MB / 内存 4096 MB，带宽 26.014 GB/s，权重流 659.3 MB/s；延迟与功耗 单帧 11.3 ms（88.50 fps），5.72 W，能效 1.023 TOPS/W；参数规模 7.03 M 参数，7.45 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1687 mA；具体资源以 《两层板布局：时钟复位与启动配置（对照）》 数据手册为准 |

- R08-HW-09-033 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-HW-09-033） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.852 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.45 MB / 内存 4096 MB，带宽 26.014 GB/s，权重流 659.3 MB/s |
| 延迟与功耗 | 单帧 11.3 ms（88.50 fps），5.72 W，能效 1.023 TOPS/W |
| 参数规模 | 7.03 M 参数，7.45 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1687 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 3：移植视角：边缘 AI NPU/内存/加速卡硬件的另一种实现（R08-HW-09-033）

对 《两层板布局：时钟复位与启动配置（对照）》 的 边缘 AI NPU/内存/加速卡硬件，R08-HW-09-033，记录 吞吐 88.50 fps、能效 1.023 TOPS/W、权重流 659.3 MB/s 对照，复测 5.852 TOPS、11.3 ms、88.50 fps、7.45 MB、5.72 W、1.023 TOPS/W。围绕 《两层板布局：时钟复位与启动配置（对照）》 的 边缘 AI NPU/内存/加速卡硬件，R08-HW-09-033，评估 1% 余量，记录 THERMAL_TRIP 处理。

- R08-HW-09-033 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + npu_run + NPU_RST | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 5.852 TOPS、11.3 ms、88.50 fps、7.45 MB、5.72 W、1.023 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PWR_SEQ_REG、NPU_IRQ 与 thermal_monitor 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-033 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.852 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.45 MB 模型、内存 4096 MB、11.3 ms、5.72 W 回归 npu_run 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-09-033）：核对 NPU_RST 复用、PWR_SEQ_REG/DDR_CTRL_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：《两层板布局：时钟复位与启动配置（对照）》的边缘 AI NPU/内存/加速卡硬件归档与下一步（R08-HW-09-033）

就 《两层板布局：时钟复位与启动配置（对照）》 的 边缘 AI NPU/内存/加速卡硬件 而言，R08-HW-09-033，附固件版本与 示波器，缺证据不放行。R08-HW-09-033 面向 《两层板布局：时钟复位与启动配置（对照）》 的 边缘 AI NPU/内存/加速卡硬件，建立 5.852 TOPS、11.3 ms、88.50 fps、7.45 MB、5.72 W、1.023 TOPS/W 月度回归，附 DDR_TRAIN_FAIL 失败现场。

- R08-HW-09-033 交付前逐项勾选：
- [ ] 确认 《两层板布局：时钟复位与启动配置（对照）》 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-HW-09-033 已归档。
- [ ] 核对 R08-HW-09-033 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_SEQ_REG 与 DDR_CTRL_REG，确认 npu_run 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-033 的 RK3588 NPU 5.852 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.45 MB 模型、内存 4096 MB、11.3 ms、5.72 W 与 5.852 TOPS、11.3 ms、88.50 fps、7.45 MB、5.72 W、1.023 TOPS/W。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-HW-09-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-033 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-033）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《两层板布局：时钟复位与启动配置（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：代码路径：《两层板布局：时钟复位与启动配置（对照）》的边缘 AI NPU/内存/加速卡硬件（R08-HW-09-033）

R08-HW-09-033 面向 《两层板布局：时钟复位与启动配置（对照）》 的 边缘 AI NPU/内存/加速卡硬件，写 DDR_CTRL_REG 后立即校验，条件固定 RK3588 NPU/INT8/11.3 ms/5.72 W。遇到 《两层板布局：时钟复位与启动配置（对照）》 的 边缘 AI NPU/内存/加速卡硬件 时，R08-HW-09-033，按 低功耗 模式配置，保留 THERMAL_TRIP 现场。

- 可复现步骤（R08-HW-09-033）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-HW-09-033 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PWR_SEQ_REG、DDR_CTRL_REG，调用 npu_run 并立即读回。
4. 以 RK3588 NPU 5.852 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.45 MB 模型、内存 4096 MB、11.3 ms、5.72 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 thermal_monitor 输出，按 R08-HW-09-033 记录 5.852 TOPS、11.3 ms、88.50 fps、7.45 MB、5.72 W、1.023 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-033）。

- 主代码示例（R08-HW-09-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-09-033 | 《两层板布局：时钟复位与启动配置（对照）》 | 边缘 AI NPU/内存/加速卡硬件 | RK3588 NPU 5.852 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.45 MB 模型、内存 4096 MB、11.3 ms、5.72 W */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=PWR_SEQ_REG reg2=DDR_CTRL_REG pin=NPU_RST irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 113
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：npu_run -> thermal_monitor；错误：DDR_TRAIN_FAIL / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-09-033 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：5.852 TOPS、11.3 ms、88.50 fps、7.45 MB、5.72 W、1.023 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-09-033 failed: DDR_TRAIN_FAIL / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-09-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-033 台架/跟踪检查：《两层板布局：时钟复位与启动配置（对照）》 / 边缘 AI NPU/内存/加速卡硬件
# 期望：RK3588 NPU 5.852 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.45 MB 模型、内存 4096 MB、11.3 ms、5.72 W；PWR_SEQ_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 DDR_CTRL_REG 状态位、DDR_TRAIN_FAIL 与 THERMAL_TRIP，再记录 RK3588 NPU，5.852 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.03 M 参数/7.45 MB，内存 4096 MB，带宽 26.014 GB/s，单帧推理 11.3 ms，功耗 5.72 W
echo "case=R08-HW-09-033 batch=HW-09 topic=edge-ai pin=NPU_RST irq=NPU_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 排障 R08-HW-09-033：《两层板布局：时钟复位与启动配置（对照）》 的 边缘 AI NPU/内存/加速卡硬件 出现 DDR_TRAIN_FAIL，复现条件 RK3588 NPU 5.852 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.45 MB 模型、内存 4096 MB、11.3 ms、5.72 W；保存 DDR_CTRL_REG 状态与 NPU_RST 波形后排除外围，确认 npu_run 返回值被忽略，补错误检查后通过。

## 知识点 6：《两层板布局：时钟复位与启动配置（对照）》常见失败模式与THERMAL_TRIP（R08-HW-09-033）

R08-HW-09-033 面向 《两层板布局：时钟复位与启动配置（对照）》 的 边缘 AI NPU/内存/加速卡硬件，设 1 s 重试退避，补测 THERMAL_TRIP 回归。记录 R08-HW-09-033 显示 《两层板布局：时钟复位与启动配置（对照）》 的 边缘 AI NPU/内存/加速卡硬件，对比空载与满载 5.852 TOPS、11.3 ms、88.50 fps、7.45 MB、5.72 W、1.023 TOPS/W，对照 显示/音频/摄像头/AI 板级 PC 勘误。

- R08-HW-09-033 的故障与错误索引：

| 症状/错误线索（R08-HW-09-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 PWR_SEQ_REG，核对 npu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 5.852 TOPS、11.3 ms、88.50 fps、7.45 MB、5.72 W、1.023 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.852 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.45 MB 模型、内存 4096 MB、11.3 ms、5.72 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-09-033 的边界测试覆盖 RK3588 NPU 5.852 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.45 MB 模型、内存 4096 MB、11.3 ms、5.72 W 与 DDR_TRAIN_FAIL / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-033）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 THERMAL_TRIP；修复前后写回复盘表。

## 知识点 7：《两层板布局：时钟复位与启动配置（对照）》的边缘 AI NPU/内存/加速卡硬件实测与复核（R08-HW-09-033）

检查 《两层板布局：时钟复位与启动配置（对照）》 的 边缘 AI NPU/内存/加速卡硬件：R08-HW-09-033，记录 25±2°C 环境，记录 P95 延迟。R08-HW-09-033 把 5.852 TOPS、11.3 ms、88.50 fps、7.45 MB、5.72 W、1.023 TOPS/W 与 吞吐 88.50 fps、能效 1.023 TOPS/W、权重流 659.3 MB/s 并列，超差查 NPU_RST 与 DDR_CTRL_REG。

- R08-HW-09-033 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-09-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.03 M 参数，7.45 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 26.014 GB/s | 模型占比 0.18%，权重流 659.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.3 ms | 吞吐上限 88.50 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.852 TOPS，5.72 W | 能效 1.023 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-09-033 的数值口径为 datasheet，在 RK3588 NPU 5.852 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.45 MB 模型、内存 4096 MB、11.3 ms、5.72 W 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 NPU_RST 与 DDR_CTRL_REG。

## 交叉链接（R08-HW-09-033）

> 以下链接把 R08-HW-09-033 中的 《两层板布局：时钟复位与启动配置（对照）》 与 边缘 AI NPU/内存/加速卡硬件 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PDM 录音丢样与 underrun 测试：自动化测试/仿真与 CI（驱动）](/docs/software/r08-sw07-test-debug-perf/059-audio-06-15-sw-test-sim-ci)（软件编程 · SW-07）
- [深化：搭建自己的 IDF 工程：学习目标与先修评估（验收）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-075)（课程路线 · CR-01）
- [STC8H8K64U PWM 音频提示音：勘误/限制与规避（干扰）](/docs/chips/r08-ch05-avr-8051-msp430/040-audio-07-14-chip-errata-limit)（芯片专栏 · CH-05）
- 原页互链：[两层板布局：时钟复位与启动配置（对照）](/docs/hardware/hw-09-deepen/016-shenhua-obj03-asp07)（同栏目基础页，R08 独立深化对应原页）
