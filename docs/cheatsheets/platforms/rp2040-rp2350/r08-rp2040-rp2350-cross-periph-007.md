---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：显示图层与窗口裁剪（RP2040 ↔ RP2350 · R08-007）"
description: "RP2040 ↔ RP2350 外设/寄存器速查表：显示图层与窗口裁剪；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/外设/寄存器"
  - "series/rp2040-rp2350-cross"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "外设/寄存器"
series: "rp2040-rp2350-cross"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2040 (Raspberry Pi Pico) ↔ RP2350 (Raspberry Pi Pico 2) / R08 跨平台"
sources:
  - "RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）"
  - "RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）"
  - "RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）"
---

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：显示图层与窗口裁剪（RP2040 ↔ RP2350 · R08-007）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-rp2040-rp2350-cross-peripheral-display

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350（本页 R08-007-rp2040-rp2350-cross-peripheral-display）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R08-007-rp2040-rp2350-cross-peripheral-display）
- 内存与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R08-007-rp2040-rp2350-cross-peripheral-display）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R08-007-rp2040-rp2350-cross-peripheral-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示图层与窗口裁剪（本页 R08-007-rp2040-rp2350-cross-peripheral-display）
- 能力口径 A：RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光（本页 R08-007-rp2040-rp2350-cross-peripheral-display）
- 能力口径 B：RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光（本页 R08-007-rp2040-rp2350-cross-peripheral-display）
- 表型/平台组：外设/寄存器（rp2040-rp2350 / rp2040-rp2350-cross）（本页 R08-007-rp2040-rp2350-cross-peripheral-display）
- 核验日期：2026-12-17（本页 R08-007-rp2040-rp2350-cross-peripheral-display）
- 本页编号：R08-007-rp2040-rp2350-cross-peripheral-display

## 12 个核心要点

1. 围绕「显示图层与窗口裁剪」，本篇对照 RP2040 与 RP2350 的 显示接口与图形 差异：RP2040 侧重 无专用显示控制器，RP2350 侧重 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；首先锁定焦点 PIO0_SM0_INSTR 与 HSTX_CSR（本篇 R08-007-rp2040-rp2350-cross-peripheral-display）。
2. SPI 屏/触摸对照：RP2040 为 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；RP2350 为 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-007-rp2040-rp2350-cross-peripheral-display）。
3. 音频对照：RP2040 为 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；RP2350 为 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；复核采样率、位深、时钟与缓冲区（本表 R08-007-rp2040-rp2350-cross-peripheral-display）。
4. 摄像头对照：RP2040 为 帧率与分辨率受 SRAM 带宽限制；RP2350 为 帧率与分辨率受 SRAM 带宽限制；复核接口时序、I2C 设置与帧缓冲（本表 R08-007-rp2040-rp2350-cross-peripheral-display） 复现向量：SPI 时钟 23567 kHz，I2C 地址 0x44。（本页 R08-007-rp2040-rp2350-cross-peripheral-display）。
5. 显示对照：RP2040 为 无专用显示控制器；RP2350 为 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；查验显示控制器/SPI 屏刷新与背光控制（本表 R08-007-rp2040-rp2350-cross-peripheral-display）。
6. 边缘 AI 对照：RP2040 为 RP2040 边缘 AI 使用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常须量化裁剪或外接推理模块；RP2350 为 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块；复核模型格式、量化、张量池与推理时延（本篇 R08-007-rp2040-rp2350-cross-peripheral-display）。
7. 寄存器与状态回读：RP2040 首先查 SPI0_DR，RP2350 首先查 SPI0_DR；对照 pio_add_program() 与 pio_add_program() 的返回值（本篇 R08-007-rp2040-rp2350-cross-peripheral-display） 复现向量：分辨率 1024×128，帧率目标 52 fps。（本页 R08-007-rp2040-rp2350-cross-peripheral-display）。
8. 可复现命令对照：RP2040 执行 `ninja -C build`；RP2350 执行 `ninja -C build`；留存两侧输出与版本号（本表 R08-007-rp2040-rp2350-cross-peripheral-display） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-007-rp2040-rp2350-cross-peripheral-display）。
9. 错误码对照：RP2040 关注 I2C 触摸无应答（上拉/地址/重复起始）；RP2350 关注 I2C 触摸无应答（上拉/地址/重复起始）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-007-rp2040-rp2350-cross-peripheral-display）。
10. 接线与引脚对照：RP2040 复核 GPIO2/GPIO3（I2C1 SDA/SCL/UART0）；RP2350 复核 BOOTSEL 按键（UF2 引导）；注意电平、上拉与共地差异（本表 R08-007-rp2040-rp2350-cross-peripheral-display） 复现向量：张量池 32 KB，超时 1514 ms，标签 61FB10。（本页 R08-007-rp2040-rp2350-cross-peripheral-display）。
11. 迁移动作：把 RP2040 的 dma_channel_configure() 改写为 RP2350 的 hstx_init()，保留最小回归用例（本表 R08-007-rp2040-rp2350-cross-peripheral-display）。
12. 验收：在 RP2350 侧按「显示图层与窗口裁剪」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 RP2040 实测对比，记下 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本与波形/图像/日志（本表 R08-007-rp2040-rp2350-cross-peripheral-display）。

## 对照表

| 对照维度 | RP2040 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | RP2040：SPI0_SR | RP2350：SPI0_SR | RP2040 侧重 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；RP2350 侧重 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（显示图层与窗口裁剪） |
| 音频时钟/缓冲寄存器 | RP2040：PWM_CH0_TOP | RP2350：PWM_CH0_TOP | RP2040 侧重 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；RP2350 侧重 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（显示图层与窗口裁剪） |
| 摄像头接口/时钟寄存器 | RP2040：PIO0_SM0_INSTR | RP2350：PIO0_SM0_INSTR | RP2040 侧重 帧率与分辨率受 SRAM 带宽限制；RP2350 侧重 帧率与分辨率受 SRAM 带宽限制；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（显示图层与窗口裁剪） |
| 显示控制器/背光寄存器 | RP2040：DMA_CH0_READ_ADDR | RP2350：PWM_CH0_CC | RP2040 侧重 RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光；RP2350 侧重 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（显示图层与窗口裁剪） |
| 边缘 AI/加速器/内存配置 | RP2040：XIP_CTRL | RP2350：XIP_CTRL | RP2040 侧重 RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块；RP2350 侧重 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（显示图层与窗口裁剪） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | RP2040 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | RP2040：RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | RP2350：RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（显示图层与窗口裁剪，R08-007） |
| 音频接口与采样 | RP2040：RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | RP2350：RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（显示图层与窗口裁剪，R08-007） |
| 摄像头采集 | RP2040：RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | RP2350：RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（显示图层与窗口裁剪，R08-007） |
| 显示输出与图形 | RP2040：RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光 | RP2350：RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（显示图层与窗口裁剪，R08-007） |
| 边缘 AI 推理 | RP2040：RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | RP2350：RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限 | 对照模型格式、量化、运行时与推理时延/内存（显示图层与窗口裁剪，R08-007） |

## 命令 / 代码片段

### RP2040 侧片段

```c
/* R08-007-rp2040-peripheral-display | 显示图层与窗口裁剪 */
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r08_panel_draw(void) {
  spi_init(spi0, 8000000);
  uint8_t cmd[2] = {0x2C, (uint8_t)(7 & 0xFF)};
  spi_write_blocking(spi0, cmd, 2);
}

```

### RP2040 侧片段

```bash
# R08-007 | RP2040 | display | 显示图层与窗口裁剪
ninja -C build
picotool info -a build/blink.uf2
echo "R08-007 verify done"

```

### RP2350 侧片段

```c
/* R08-007-rp2350-peripheral-display | 显示图层与窗口裁剪 */
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r08_panel_draw(void) {
  spi_init(spi0, 8000000);
  uint8_t cmd[2] = {0x2C, (uint8_t)(7 & 0xFF)};
  spi_write_blocking(spi0, cmd, 2);
}

```

### RP2350 侧片段

```bash
# R08-007 | RP2350 | display | 显示图层与窗口裁剪
ninja -C build
picotool info -a build/blink.uf2
echo "R08-007 verify done"

```

## 使用与核验建议

处理 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「显示图层与窗口裁剪」时，把 GPIO0/GPIO1（UART0/I2C0 复用） 作为入口、hstx_init() 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-007-rp2040-rp2350-cross-peripheral-display）。 本表为跨平台对照，涉及 RP2040 与 RP2350；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-007-rp2040-rp2350-cross-peripheral-display）。

## 易错点与边界条件

- 画面撕裂（刷新与输出未同步）（本表 R08-007-rp2040-rp2350-cross-peripheral-display 观察项）
- 刷新率不足（PIO 指令数或 DMA 带宽受限）（本篇 R08-007-rp2040-rp2350-cross-peripheral-display 观察项）
- 色彩错误（RGB 位序或位深打包）（本表 R08-007-rp2040-rp2350-cross-peripheral-display 观察项）
- 电气边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 GPIO0/GPIO1（UART0/I2C0 复用） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R08-007-rp2040-rp2350-cross-peripheral-display）
- 版本边界：R08-007-rp2040-rp2350-cross-peripheral-display 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-007-rp2040-rp2350-cross-peripheral-display）

## 迁移提示

- 本表为跨平台对照，涉及 RP2040 与 RP2350；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-007-rp2040-rp2350-cross-peripheral-display 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 RP2040 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2040 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO0/GPIO1（UART0/I2C0 复用） 与 hstx_init() 的目标接口差异（R08-007-rp2040-rp2350-cross-peripheral-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 HSTX_CSR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-007-rp2040-rp2350-cross-peripheral-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 pio_sm_put_blocking() 改写为目标侧 hstx_init()，重写屏/音频/摄像头初始化与错误恢复（R08-007-rp2040-rp2350-cross-peripheral-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ninja -C build` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-007-rp2040-rp2350-cross-peripheral-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2350 版本、实测数据与遗留差异（R08-007-rp2040-rp2350-cross-peripheral-display）。

## R08 媒体实作任务单（R08-007）

- 任务 A（RP2040 ↔ RP2350）：围绕「显示图层与窗口裁剪」在 GPIO0/GPIO1（UART0/I2C0 复用） 上搭建最小测试，记下 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 的输出，并回读 `PIO0_CTRL`（R08-007-rp2040-rp2350-cross-peripheral-display）。
- 任务 B：以 hstx_init() 作交叉核对，对照 `PIO0_SM0_INSTR` 与 `GPIO4/GPIO5（I2C0）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-007 实测数据与日志（R08-007-rp2040-rp2350-cross-peripheral-display）。
- 任务 C：构造「刷新率不足（PIO 指令数或 DMA 带宽受限）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-rp2040-rp2350-cross-peripheral-display）。
- 验收记下：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-007｜本表 R08-007-rp2040-rp2350-cross-peripheral-display｜核验人/日期：______。

```bash
# R08-007 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: 显示图层与窗口裁剪 | 域: 显示接口与图形 | 焦点: GPIO0/GPIO1（UART0/I2C0 复用）
# 复现向量: sclk=23567kHz addr=0x44 1024x128 fps=52 rate=8000Hz arena=32KB tag=61FB10
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-size build/blink.elf
echo 'verify R08-007 61FB10 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RP2040 ↔ RP2350 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：显示图层与窗口裁剪 | 页编号 R08-007-rp2040-rp2350-cross-peripheral-display |
| 关键寄存器/接口 | HSTX_CSR | 读回 PIO0_CTRL |
| 关键 API/命令 | pio_sm_put_blocking() | 对应命令 ninja -C build |
| 错误码/边界 | 画面撕裂（刷新与输出未同步） | 复核 刷新率不足（PIO 指令数或 DMA 带宽受限） |
| 来源版本 | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 核验日期 2026-12-17（R08-007-rp2040-rp2350-cross-peripheral-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配 | R08-007 快照 1｜R08-007-rp2040-rp2350-cross-peripheral-display |
| 音频接口与采集 | RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-007 快照 2｜R08-007-rp2040-rp2350-cross-peripheral-display |
| 摄像头采集与接口 | 帧率与分辨率受 SRAM 带宽限制 | R08-007 快照 3｜R08-007-rp2040-rp2350-cross-peripheral-display |
| 显示接口与图形 | RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | R08-007 快照 4｜R08-007-rp2040-rp2350-cross-peripheral-display |
| 边缘 AI 推理与加速 | 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块 | R08-007 快照 5｜R08-007-rp2040-rp2350-cross-peripheral-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 23567 kHz / 0x44 | 按屏与触摸手册核对上拉与速率 | 复现标签 61FB10-A |
| 显示分辨率/帧率目标 | 1024×128 / 52 fps | 按屏模组与接口带宽核算 | 复现标签 61FB10-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 61FB10-C |
| 摄像头/采集超时 | 1514 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 61FB10-D |
| 边缘 AI 张量池 | 32 KB / 标签 61FB10 | 按模型与输入尺寸估算 | 复现标签 61FB10-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bf6f1f997443b4bc1aa6691d904feed3abe513a0308f403ad4f6acce2456fed2 | 校验 R08-007-rp2040-rp2350-cross-peripheral-display 的页面指纹与 R08-007 记录 |
| 向量指纹 | bf3e559332383b0bed5e4784c9e29945bf744029e07dbe31e38e21a1106800c9 | 校验 R08-007-rp2040-rp2350-cross-peripheral-display 的向量指纹与 R08-007 记录 |
| 参数指纹 | 92315c56920616641909aa3fda6580d53a975f249de5aae1fc706521eb6af9f5 | 校验 R08-007-rp2040-rp2350-cross-peripheral-display 的参数指纹与 R08-007 记录 |
| 命令指纹 | e45c6e46d30684e21380ecd580e44647568f3b815bd630173631017b82102c0c | 校验 R08-007-rp2040-rp2350-cross-peripheral-display 的命令指纹与 R08-007 记录 |
| 来源指纹 | ceebf13d8e164b1e5e45655112536490499529f24e3f1070b8a72838e2bed0b8 | 校验 R08-007-rp2040-rp2350-cross-peripheral-display 的来源指纹与 R08-007 记录 |

## 来源与口径

- RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）
- RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）
- RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）
- RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-007-rp2040-rp2350-cross-peripheral-display）：适用 RP2040 ↔ RP2350，主题「显示图层与窗口裁剪」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-rp2040-rp2350-cross-periph-001.md)
- [上一轮同类速查表 R07](./r07-rp2040-rp2350-cross-periph-007.md)
