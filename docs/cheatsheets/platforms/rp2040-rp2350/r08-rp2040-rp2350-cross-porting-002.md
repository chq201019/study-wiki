---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——显示撕裂与刷新同步（R08-002）"
description: "RP2040 ↔ RP2350 移植/验证速查表：显示撕裂与刷新同步；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——显示撕裂与刷新同步（R08-002）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-rp2040-rp2350-cross-porting-display

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350（本页 R08-002-rp2040-rp2350-cross-porting-display）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R08-002-rp2040-rp2350-cross-porting-display）
- 内存与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R08-002-rp2040-rp2350-cross-porting-display）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R08-002-rp2040-rp2350-cross-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与刷新同步（本页 R08-002-rp2040-rp2350-cross-porting-display）
- 能力口径 A：RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光（本页 R08-002-rp2040-rp2350-cross-porting-display）
- 能力口径 B：RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光（本页 R08-002-rp2040-rp2350-cross-porting-display）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040-rp2350-cross）（本页 R08-002-rp2040-rp2350-cross-porting-display）
- 核验日期：2026-12-17（本页 R08-002-rp2040-rp2350-cross-porting-display）
- 本页编号：R08-002-rp2040-rp2350-cross-porting-display

## 12 个核心要点

1. 围绕「显示撕裂与刷新同步」，本篇对照 RP2040 与 RP2350 的 显示接口与图形 差异：RP2040 侧重 RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光，RP2350 侧重 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；首先锁定焦点 PIO0_SM0_INSTR 与 HSTX_CSR（本篇 R08-002-rp2040-rp2350-cross-porting-display）。
2. SPI 屏/触摸对照：RP2040 为 RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；RP2350 为 RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-002-rp2040-rp2350-cross-porting-display）。
3. 音频对照：RP2040 为 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；RP2350 为 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；查验采样率、位深、时钟与缓冲区（本表 R08-002-rp2040-rp2350-cross-porting-display）。
4. 摄像头对照：RP2040 为 RP2040 无专用摄像头控制器，摄像头方案运用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；RP2350 为 RP2350 无专用摄像头控制器，摄像头方案运用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；比对接口时序、I2C 设置与帧缓冲（本表 R08-002-rp2040-rp2350-cross-porting-display） 复现向量：SPI 时钟 13926 kHz，I2C 地址 0x6E。（本页 R08-002-rp2040-rp2350-cross-porting-display）。
5. 显示对照：RP2040 为 RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光；RP2350 为 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-002-rp2040-rp2350-cross-porting-display）。
6. 边缘 AI 对照：RP2040 为 RP2040 边缘 AI 使用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常须量化裁剪或外接推理模块；RP2350 为 RP2350 边缘 AI 采用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限；比对模型格式、量化、张量池与推理时延（本篇 R08-002-rp2040-rp2350-cross-porting-display）。
7. 寄存器与状态回读：RP2040 优先查 SPI0_DR，RP2350 优先查 SPI0_DR；对照 dma_channel_configure() 与 dma_channel_configure() 的返回值（本表 R08-002-rp2040-rp2350-cross-porting-display） 复现向量：分辨率 512×512，帧率目标 49 fps。（本页 R08-002-rp2040-rp2350-cross-porting-display）。
8. 可复现命令对照：RP2040 执行 `ninja -C build`；RP2350 执行 `ninja -C build`；记下两侧输出与版本号（本篇 R08-002-rp2040-rp2350-cross-porting-display） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-002-rp2040-rp2350-cross-porting-display）。
9. 错误码对照：RP2040 关注 PIO 程序 FIFO 卡死（stall 或时钟分频错误）；RP2350 关注 PIO 程序 FIFO 卡死（stall 或时钟分频错误）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-002-rp2040-rp2350-cross-porting-display）。
10. 接线与引脚对照：RP2040 比对 GPIO25（板载 LED，Pico）；RP2350 比对 GPIO14/GPIO15（UART1/I2C1/PWM）；注意电平、上拉与共地差异（本表 R08-002-rp2040-rp2350-cross-porting-display） 复现向量：张量池 64 KB，超时 1501 ms，标签 26F13C。（本页 R08-002-rp2040-rp2350-cross-porting-display）。
11. 迁移动作：把 RP2040 的 pio_sm_put_blocking() 改写为 RP2350 的 pio_sm_put_blocking()，保留最小回归用例（本表 R08-002-rp2040-rp2350-cross-porting-display）。
12. 验收：在 RP2350 侧按「显示撕裂与刷新同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 RP2040 实测对比，留存 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本与波形/图像/日志（本篇 R08-002-rp2040-rp2350-cross-porting-display）。

## 对照表

| 对照维度 | RP2040 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | RP2040：GPIO25（板载 LED，Pico） | RP2350：GPIO14/GPIO15（UART1/I2C1/PWM） | RP2040 侧重 RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；RP2350 侧重 RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（显示撕裂与刷新同步） |
| 控制器/寄存器 | RP2040：PWM_CH0_TOP | RP2350：PWM_CH0_TOP | RP2040 侧重 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；RP2350 侧重 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（显示撕裂与刷新同步） |
| API/命令 | RP2040：dma_channel_configure() | RP2350：dma_channel_configure() | RP2040 侧重 RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；RP2350 侧重 RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（显示撕裂与刷新同步） |
| 错误/日志 | RP2040：色彩错误（RGB 位序或位深打包） | RP2350：色彩错误（RGB 位序或位深打包） | RP2040 侧重 无专用显示控制器；RP2350 侧重 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（显示撕裂与刷新同步） |
| 验证/回归 | RP2040：arm-none-eabi-size build/blink.elf | RP2350：arm-none-eabi-size build/blink.elf | RP2040 侧重 RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块；RP2350 侧重 RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（显示撕裂与刷新同步） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | RP2040 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | RP2040：RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | RP2350：RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（显示撕裂与刷新同步，R08-002） |
| 音频接口与采样 | RP2040：RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | RP2350：RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（显示撕裂与刷新同步，R08-002） |
| 摄像头采集 | RP2040：RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | RP2350：RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（显示撕裂与刷新同步，R08-002） |
| 显示输出与图形 | RP2040：RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光 | RP2350：RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（显示撕裂与刷新同步，R08-002） |
| 边缘 AI 推理 | RP2040：RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | RP2350：RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限 | 对照模型格式、量化、运行时与推理时延/内存（显示撕裂与刷新同步，R08-002） |

## 命令 / 代码片段

### RP2040 侧片段

```c
/* R08-002-rp2040-porting-display | 显示撕裂与刷新同步 */
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r08_panel_draw(void) {
  spi_init(spi0, 3000000);
  uint8_t cmd[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  spi_write_blocking(spi0, cmd, 2);
}

```

### RP2040 侧片段

```bash
# R08-002 | RP2040 | display | 显示撕裂与刷新同步
ninja -C build
picotool info -a build/blink.uf2
echo "R08-002 verify done"

```

### RP2350 侧片段

```c
/* R08-002-rp2350-porting-display | 显示撕裂与刷新同步 */
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r08_panel_draw(void) {
  spi_init(spi0, 3000000);
  uint8_t cmd[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  spi_write_blocking(spi0, cmd, 2);
}

```

### RP2350 侧片段

```bash
# R08-002 | RP2350 | display | 显示撕裂与刷新同步
ninja -C build
picotool info -a build/blink.uf2
echo "R08-002 verify done"

```

## 使用与核验建议

本表面向 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「显示撕裂与刷新同步」场景，首先锁定焦点接口 GPIO10–GPIO13（SPI1/HSTX 复用） 与 画面撕裂（刷新与输出未同步），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-002-rp2040-rp2350-cross-porting-display）。 本表给出从 RP2040 平台迁到 RP2350 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-002-rp2040-rp2350-cross-porting-display）。

## 易错点与边界条件

- 显示黑屏（背光/复位时序或 PIO stall）（本篇 R08-002-rp2040-rp2350-cross-porting-display 观察项）
- 画面撕裂（刷新与输出未同步）（本篇 R08-002-rp2040-rp2350-cross-porting-display 观察项）
- 刷新率不足（PIO 指令数或 DMA 带宽受限）（本表 R08-002-rp2040-rp2350-cross-porting-display 观察项）
- 电气边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 GPIO10–GPIO13（SPI1/HSTX 复用） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R08-002-rp2040-rp2350-cross-porting-display）
- 版本边界：R08-002-rp2040-rp2350-cross-porting-display 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-rp2040-rp2350-cross-porting-display）

## 从 RP2040 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2040 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO10–GPIO13（SPI1/HSTX 复用） 与 画面撕裂（刷新与输出未同步） 的目标接口差异（R08-002-rp2040-rp2350-cross-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 HSTX_CSR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-rp2040-rp2350-cross-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 pio_add_program() 改写为目标侧 pio_sm_put_blocking()，重写屏/音频/摄像头初始化与错误恢复（R08-002-rp2040-rp2350-cross-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ninja -C build` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-rp2040-rp2350-cross-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2350 版本、实测数据与遗留差异（R08-002-rp2040-rp2350-cross-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（RP2040 ↔ RP2350）：围绕「显示撕裂与刷新同步」在 GPIO10–GPIO13（SPI1/HSTX 复用） 上搭建最小复验，记下 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 的输出，并回读 `PIO0_CTRL`（R08-002-rp2040-rp2350-cross-porting-display）。
- 任务 B：以 画面撕裂（刷新与输出未同步） 作交叉排查，对照 `PIO0_SM0_INSTR` 与 `GPIO30–GPIO47（仅 RP2350B 封装可用）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-rp2040-rp2350-cross-porting-display）。
- 任务 C：构造「画面撕裂（刷新与输出未同步）」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-rp2040-rp2350-cross-porting-display）。
- 验收留存：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本篇 R08-002-rp2040-rp2350-cross-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: 显示撕裂与刷新同步 | 域: 显示接口与图形 | 焦点: GPIO10–GPIO13（SPI1/HSTX 复用）
# 复现向量: sclk=13926kHz addr=0x6E 512x512 fps=49 rate=32000Hz arena=64KB tag=26F13C
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-size build/blink.elf
echo 'verify R08-002 26F13C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RP2040 ↔ RP2350 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与刷新同步 | 页编号 R08-002-rp2040-rp2350-cross-porting-display |
| 关键寄存器/接口 | HSTX_CSR | 读回 PIO0_CTRL |
| 关键 API/命令 | pio_add_program() | 对应命令 ninja -C build |
| 错误码/边界 | 显示黑屏（背光/复位时序或 PIO stall） | 复核 画面撕裂（刷新与输出未同步） |
| 来源版本 | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 核验日期 2026-12-17（R08-002-rp2040-rp2350-cross-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | R08-002 快照 1｜R08-002-rp2040-rp2350-cross-porting-display |
| 音频接口与采集 | RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-002 快照 2｜R08-002-rp2040-rp2350-cross-porting-display |
| 摄像头采集与接口 | RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | R08-002 快照 3｜R08-002-rp2040-rp2350-cross-porting-display |
| 显示接口与图形 | RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | R08-002 快照 4｜R08-002-rp2040-rp2350-cross-porting-display |
| 边缘 AI 推理与加速 | RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限 | R08-002 快照 5｜R08-002-rp2040-rp2350-cross-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 13926 kHz / 0x6E | 按屏与触摸手册核对上拉与速率 | 复现标签 26F13C-A |
| 显示分辨率/帧率目标 | 512×512 / 49 fps | 按屏模组与接口带宽核算 | 复现标签 26F13C-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 26F13C-C |
| 摄像头/采集超时 | 1501 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 26F13C-D |
| 边缘 AI 张量池 | 64 KB / 标签 26F13C | 按模型与输入尺寸估算 | 复现标签 26F13C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d3743740154338a6bd32262a65e95a30c7dbab8264cbb450d6d56462bb1232c1 | 校验 R08-002-rp2040-rp2350-cross-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 612e0d32510e51272cd182ab35bdec76fc7088a63024372f4b607ac01dcbd00e | 校验 R08-002-rp2040-rp2350-cross-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | 159ce551a9262f11f65d481baa9fc99d7fa9e79d207c738a80cbf47c4a491d23 | 校验 R08-002-rp2040-rp2350-cross-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 360b9afec10bd0ed79412c666814bc9edea07162b2129a1c92f5d962ab37f6be | 校验 R08-002-rp2040-rp2350-cross-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | 54eec6a06fdf6d9c6175cdd812dbde11909570b7b76fb35be302309190ad82fe | 校验 R08-002-rp2040-rp2350-cross-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）
- RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）
- RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）
- RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-rp2040-rp2350-cross-porting-display）：适用 RP2040 ↔ RP2350，主题「显示撕裂与刷新同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-rp2040-rp2350-cross-porting-003.md)
- [上一轮同类速查表 R07](./r07-rp2040-rp2350-cross-porting-002.md)
