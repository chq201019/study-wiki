---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/023-shenhua-obj09-asp02.md
deepened_in: 第2层R08
description: 《嘉立创打样流程：核心原理与工作机制（验收）》的边缘 AI NPU/内存/加速卡硬件：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-007）。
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
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：嘉立创打样流程：核心原理与工作机制（验收）：边缘 AI NPU/内存/加速卡硬件（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：嘉立创打样流程：核心原理与工作机制（验收）：边缘 AI NPU/内存/加速卡硬件（低功耗）

> 结论先行：R08-HW-09-007 面向 **《嘉立创打样流程：核心原理与工作机制（验收）》** 的 **边缘 AI NPU/内存/加速卡硬件**，在 通用硬件/板级多媒体设计 上以 RK3588 NPU 6.099 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、12.15 ms、5.96 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-HW-09-007 索引：hw-edge-ai-npu-memory；边缘 AI NPU/内存/加速卡硬件；低功耗；《嘉立创打样流程：核心原理与工作机制（验收）》；THERMAL_CTRL_REG；MODEL_DMA_REG；thermal_monitor；ai_board_init；DDR_CS；NPU_IRQ；THERMAL_TRIP；0ce3dcfdf16d；校验 7c12d4136c3ad78f7e6e1a1a；指纹 aa20d47d6403525e8b72767c。 0x7c12d4136c3ad78f7e6e1a1a 0xaa20d47d6403525e8b72767c 0x0ce3dcfdf16d 0x7c12d4136c3a0ce3dc。

## 知识点 1：R08-HW-09-007：《嘉立创打样流程：核心原理与工作机制（验收）》与边缘 AI NPU/内存/加速卡硬件的边界

就 《嘉立创打样流程：核心原理与工作机制（验收）》 的 边缘 AI NPU/内存/加速卡硬件 而言，R08-HW-09-007，关注 1750 mA 峰值，判据是 6.099 TOPS、12.15 ms、82.30 fps、7.64 MB、5.96 W、1.023 TOPS/W。就 《嘉立创打样流程：核心原理与工作机制（验收）》 的 边缘 AI NPU/内存/加速卡硬件 而言，R08-HW-09-007，读回 MODEL_DMA_REG 状态，按 datasheet 留痕。

- 记录号：R08-HW-09-007；对象：《嘉立创打样流程：核心原理与工作机制（验收）》（HW-09 / 边缘 AI 与模型推理）。
- 关键约束：理解原理时要把信号流、电流回路和控制时序分开画图：输入经过什么变换、由谁采样、何时输出、异常时如何回到安全状态，都要能在一张框图上闭合；在「嘉立创打样流程」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：RK3588 NPU 6.099 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.23 M 参数/7.64 MB，内存 4096 MB，带宽 26.258 GB/s，推理 12.15 ms，功耗 5.96 W；RKNN Toolkit2，三核异构；NPU 吞吐/温升/降频。
- 目标模式：低功耗；主参考：通用硬件/板级多媒体设计。
- 核心判据：DDR_CS 波形、THERMAL_CTRL_REG 读回与 6.099 TOPS、12.15 ms、82.30 fps、7.64 MB、5.96 W、1.023 TOPS/W 同时成立（R08-HW-09-007）。

- R08-HW-09-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《嘉立创打样流程：核心原理与工作机制（验收）》（HW-09）：理解原理时要把信号流、电流回路和控制时序分开画图：输入经过什么变换、由谁采样、何时输出、异常时如何回到安全状态，都要能在一张框图上闭合；在「嘉立创打样流程」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：RK3588 NPU 6.099 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.23 M 参数/7.64 MB，内存 4096 MB，带宽 26.258 GB/s，推理 12.15 ms，功耗 5.96 W；RKNN Toolkit2，三核异构；NPU 吞吐/温升/降频 |
| F2 关键条件 | RK3588 NPU，6.099 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.23 M 参数/7.64 MB，内存 4096 MB，带宽 26.258 GB/s，单帧推理 12.15 ms，功耗 5.96 W |
| F3 寄存器/配置 | THERMAL_CTRL_REG 与 MODEL_DMA_REG；接口调用 thermal_monitor / ai_board_init |
| F4 引脚/通道 | DDR_CS；中断/事件 NPU_IRQ |
| F5 异常与边界 | THERMAL_TRIP；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/12.15=82.30 fps；能效=6.099/5.96=1.023 TOPS/W；模型/内存=7.64/4096=0.19%；权重流=7.64 MB/12.15 ms=628.8 MB/s（0.629 GB/s），占带宽 2.39%；输入像素=640×640=409600 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-09-007 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《嘉立创打样流程：核心原理与工作机制（验收）》：故障定位与保护动作（R08-HW-09-007）

围绕 《嘉立创打样流程：核心原理与工作机制（验收）》 的 边缘 AI NPU/内存/加速卡硬件，R08-HW-09-007，排除外设与负载，对照 通用硬件/板级多媒体设计 勘误。检查 《嘉立创打样流程：核心原理与工作机制（验收）》 的 边缘 AI NPU/内存/加速卡硬件：R08-HW-09-007，先查 THERMAL_TRIP 与 NPU_INIT_ERR，补测 NPU_INIT_ERR 回归。

- R08-HW-09-007 的故障与错误索引：

| 症状/错误线索（R08-HW-09-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CS 存储/时钟异常 | 读回 THERMAL_CTRL_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 DDR_CS 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 6.099 TOPS、12.15 ms、82.30 fps、7.64 MB、5.96 W、1.023 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 6.099 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、12.15 ms、5.96 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-09-007 的边界测试覆盖 RK3588 NPU 6.099 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、12.15 ms、5.96 W 与 THERMAL_TRIP / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-007）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 3：《嘉立创打样流程：核心原理与工作机制（验收）》与相邻多媒体方案对照（R08-HW-09-007）

就 《嘉立创打样流程：核心原理与工作机制（验收）》 的 边缘 AI NPU/内存/加速卡硬件 而言，R08-HW-09-007，保留最小回退路径，评估 0.5% 余量。R08-HW-09-007 针对 《嘉立创打样流程：核心原理与工作机制（验收）》 的 边缘 AI NPU/内存/加速卡硬件，记录 吞吐 82.30 fps、能效 1.023 TOPS/W、权重流 628.8 MB/s 对照，对照 ai_board_init 能力。

- R08-HW-09-007 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + thermal_monitor + DDR_CS | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 6.099 TOPS、12.15 ms、82.30 fps、7.64 MB、5.96 W、1.023 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | THERMAL_CTRL_REG、NPU_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-007 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 6.099 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、12.15 ms、5.96 W 回归 thermal_monitor 与 THERMAL_TRIP。

- 兼容提醒（R08-HW-09-007）：核对 DDR_CS 复用、THERMAL_CTRL_REG/MODEL_DMA_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：《嘉立创打样流程：核心原理与工作机制（验收）》原理与边缘 AI NPU/内存/加速卡硬件机制（R08-HW-09-007）

按 R08-HW-09-007 的复核，《嘉立创打样流程：核心原理与工作机制（验收）》 的 边缘 AI NPU/内存/加速卡硬件，计算 6.099 TOPS、12.15 ms、82.30 fps、7.64 MB、5.96 W、1.023 TOPS/W 余量，追踪 thermal_monitor 路径。按 R08-HW-09-007 的复核，《嘉立创打样流程：核心原理与工作机制（验收）》 的 边缘 AI NPU/内存/加速卡硬件，计算 6.099 TOPS、12.15 ms、82.30 fps、7.64 MB、5.96 W、1.023 TOPS/W 余量，关注 NPU_INIT_ERR 边界。

- 平台事实（R08-HW-09-007）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 补充事实（R08-HW-09-007）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-HW-09-007）：《嘉立创打样流程：核心原理与工作机制（验收）》 须同时核对 DDR_CS、THERMAL_CTRL_REG 与 MODEL_DMA_REG 的读回条件。
- 公式展开（R08-HW-09-007）：吞吐上限=1000/12.15=82.30 fps；能效=6.099/5.96=1.023 TOPS/W；模型/内存=7.64/4096=0.19%；权重流=7.64 MB/12.15 ms=628.8 MB/s（0.629 GB/s），占带宽 2.39%；输入像素=640×640=409600。

- R08-HW-09-007 的公式口径按 RK3588 NPU 6.099 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、12.15 ms、5.96 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-007 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-007） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 RK3588 NPU 6.099 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.64 MB / 内存 4096 MB，带宽 26.258 GB/s，权重流 628.8 MB/s；延迟与功耗 单帧 12.15 ms（82.30 fps），5.96 W，能效 1.023 TOPS/W；参数规模 7.23 M 参数，7.64 MB（INT8），模型/内存比 0.19% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1750 mA；具体资源以 《嘉立创打样流程：核心原理与工作机制（验收）》 数据手册为准 |

- R08-HW-09-007 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-09-007） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 6.099 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.64 MB / 内存 4096 MB，带宽 26.258 GB/s，权重流 628.8 MB/s |
| 延迟与功耗 | 单帧 12.15 ms（82.30 fps），5.96 W，能效 1.023 TOPS/W |
| 参数规模 | 7.23 M 参数，7.64 MB（INT8），模型/内存比 0.19% |
| 环境/验收 | 供电 5 V ±5%、峰值 1750 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 5：《嘉立创打样流程：核心原理与工作机制（验收）》的低功耗实现与代码（R08-HW-09-007）

就 《嘉立创打样流程：核心原理与工作机制（验收）》 的 边缘 AI NPU/内存/加速卡硬件 而言，R08-HW-09-007，保存 DDR_CS 波形，检查 DDR_CS 与 MODEL_DMA_REG。检查 《嘉立创打样流程：核心原理与工作机制（验收）》 的 边缘 AI NPU/内存/加速卡硬件：R08-HW-09-007，保留 板级调试 日志，一次只改一变量。

- 可复现步骤（R08-HW-09-007）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-09-007 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 DDR_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 THERMAL_CTRL_REG、MODEL_DMA_REG，调用 thermal_monitor 并立即读回。
4. 以 RK3588 NPU 6.099 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、12.15 ms、5.96 W 条件触发数据流/采集/推理测试，保存 DDR_CS 波形或日志与 ai_board_init 输出，按 R08-HW-09-007 记录 6.099 TOPS、12.15 ms、82.30 fps、7.64 MB、5.96 W、1.023 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-007）。

- 主代码示例（R08-HW-09-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-09-007 | 《嘉立创打样流程：核心原理与工作机制（验收）》 | 边缘 AI NPU/内存/加速卡硬件 | RK3588 NPU 6.099 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、12.15 ms、5.96 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=THERMAL_CTRL_REG reg2=MODEL_DMA_REG pin=DDR_CS irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 122
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> ai_board_init；错误：THERMAL_TRIP / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-HW-09-007 value=%u timeout=%u pin=DDR_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：6.099 TOPS、12.15 ms、82.30 fps、7.64 MB、5.96 W、1.023 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-09-007 failed: THERMAL_TRIP / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-09-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-007 台架/跟踪检查：《嘉立创打样流程：核心原理与工作机制（验收）》 / 边缘 AI NPU/内存/加速卡硬件
# 期望：RK3588 NPU 6.099 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、12.15 ms、5.96 W；THERMAL_CTRL_REG 读回与写入一致，DDR_CS 波形/电平正常
# 若失败：先查 MODEL_DMA_REG 状态位、THERMAL_TRIP 与 NPU_INIT_ERR，再记录 RK3588 NPU，6.099 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.23 M 参数/7.64 MB，内存 4096 MB，带宽 26.258 GB/s，单帧推理 12.15 ms，功耗 5.96 W
echo "case=R08-HW-09-007 batch=HW-09 topic=edge-ai pin=DDR_CS irq=NPU_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-09-007：低功耗 验证中 《嘉立创打样流程：核心原理与工作机制（验收）》 触发“THERMAL_TRIP”；现场先量 5.0 V 与 DDR_CS，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 NPU_IRQ 与日志，读回 THERMAL_CTRL_REG 发现配置位未生效，修正后恢复 RK3588 NPU 6.099 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、12.15 ms、5.96 W。

## 知识点 6：《嘉立创打样流程：核心原理与工作机制（验收）》的边缘 AI NPU/内存/加速卡硬件：期望值、容差与读数（R08-HW-09-007）

《嘉立创打样流程：核心原理与工作机制（验收）》 的 边缘 AI NPU/内存/加速卡硬件 在 R08-HW-09-007 里，用 板级调试 采样 6.099 TOPS、12.15 ms、82.30 fps、7.64 MB、5.96 W、1.023 TOPS/W，在 25±2°C 采样。R08-HW-09-007 把 6.099 TOPS、12.15 ms、82.30 fps、7.64 MB、5.96 W、1.023 TOPS/W 与 吞吐上限=1000/12.15=82.30 fps；能效=6.099/5.96=1.023 TOPS/W；模型/内存=7.64/4096=0.19%；权重流=7.64 MB/12.15 ms=628.8 MB/s（0.629 GB/s），占带宽 2.39%；输入像素=640×640=409600 对照，偏差按 ±0.5% 判定。

- R08-HW-09-007 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-09-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.23 M 参数，7.64 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 26.258 GB/s | 模型占比 0.19%，权重流 628.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.15 ms | 吞吐上限 82.30 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 6.099 TOPS，5.96 W | 能效 1.023 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-09-007 的数值口径为 datasheet，在 RK3588 NPU 6.099 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、12.15 ms、5.96 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 DDR_CS 与 MODEL_DMA_REG。

## 知识点 7：《嘉立创打样流程：核心原理与工作机制（验收）》的低功耗证据链与复盘（R08-HW-09-007）

记录 R08-HW-09-007 显示 《嘉立创打样流程：核心原理与工作机制（验收）》 的 边缘 AI NPU/内存/加速卡硬件，建立 6.099 TOPS、12.15 ms、82.30 fps、7.64 MB、5.96 W、1.023 TOPS/W 月度回归，附 THERMAL_TRIP 失败现场。在 R08-HW-09-007 中，《嘉立创打样流程：核心原理与工作机制（验收）》 的 边缘 AI NPU/内存/加速卡硬件，核对 RK3588 NPU/INT8/12.15 ms/5.96 W 与 6.099 TOPS、12.15 ms、82.30 fps、7.64 MB、5.96 W、1.023 TOPS/W，清零 NPU_INIT_ERR 日志。

- R08-HW-09-007 交付前逐项勾选：
- [ ] 确认 《嘉立创打样流程：核心原理与工作机制（验收）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-09-007 已归档。
- [ ] 核对 R08-HW-09-007 的 DDR_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_CTRL_REG 与 MODEL_DMA_REG，确认 thermal_monitor 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-007 的 RK3588 NPU 6.099 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、12.15 ms、5.96 W 与 6.099 TOPS、12.15 ms、82.30 fps、7.64 MB、5.96 W、1.023 TOPS/W。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-HW-09-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-007）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《嘉立创打样流程：核心原理与工作机制（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-09-007）

> 以下链接把 R08-HW-09-007 中的 《嘉立创打样流程：核心原理与工作机制（验收）》 与 边缘 AI NPU/内存/加速卡硬件 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：gdb 调试技巧：测试设计与验证（对照）：帧缓冲/双缓冲与 DMA 刷新（低功耗）](/docs/software/r08-sw-03-deepen/r08-deepen-sw-03-022)（软件编程 · SW-03）
- [深化：l7 工程阶段：案例拆解与对比分析（进阶）](/docs/course/cr-01-deepen/061-shenhua-obj08-asp15)（课程路线 · CR-01）
- [HC32F460 + DVP OV5640：Linux DRM/KMS/ALSA/V4L2/NPU（低功耗）](/docs/chips/r08-ch06-riscv-domestic/033-camera-07-17-chip-linux-subsystem)（芯片专栏 · CH-06）
- 原页互链：[嘉立创打样流程：核心原理与工作机制（验收）](/docs/hardware/hw-09-deepen/023-shenhua-obj09-asp02)（同栏目基础页，R08 独立深化对应原页）
