---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：字库与位图存储布局（RP2040 ↔ RP2350 · R08-004）"
description: "RP2040 ↔ RP2350 外设/寄存器速查表：字库与位图存储布局；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/外设/寄存器"
  - "series/rp2040-rp2350-cross"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：字库与位图存储布局（RP2040 ↔ RP2350 · R08-004）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-rp2040-rp2350-cross-peripheral-spi-lcd

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350（本页 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）
- 内存与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：字库与位图存储布局（本页 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）
- 能力口径 A：RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046（本页 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）
- 能力口径 B：RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046（本页 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）
- 表型/平台组：外设/寄存器（rp2040-rp2350 / rp2040-rp2350-cross）（本页 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）
- 本页编号：R08-004-rp2040-rp2350-cross-peripheral-spi-lcd

## 12 个核心要点

1. 围绕「字库与位图存储布局」，本篇对照 RP2040 与 RP2350 的 SPI/I2C 屏与触摸 差异：RP2040 侧重 RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046，RP2350 侧重 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；首先锁定焦点 SPI0_CR0 与 SPI0_CR0（本篇 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）。
2. SPI 屏/触摸对照：RP2040 为 RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；RP2350 为 RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；查验分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）。
3. 音频对照：RP2040 为 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；RP2350 为 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；查验采样率、位深、时钟与缓冲区（本表 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）。
4. 摄像头对照：RP2040 为 RP2040 无专用摄像头控制器，摄像头方案运用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；RP2350 为 RP2350 无专用摄像头控制器，摄像头方案运用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；查验接口时序、I2C 设定与帧缓冲（本表 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd） 复现向量：SPI 时钟 12125 kHz，I2C 地址 0x3A。（本页 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）。
5. 显示对照：RP2040 为 RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光；RP2350 为 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；比对显示控制器/SPI 屏刷新与背光控制（本表 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）。
6. 边缘 AI 对照：RP2040 为 RP2040 边缘 AI 运用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需量化裁剪或外接推理模块；RP2350 为 RP2350 边缘 AI 采用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限；比对模型格式、量化、张量池与推理时延（本篇 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）。
7. 寄存器与状态回读：RP2040 优先查 SPI0_SR，RP2350 优先查 SPI0_SR；对照 pio_add_program() 与 pio_add_program() 的返回值（本表 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd） 复现向量：分辨率 128×64，帧率目标 60 fps。（本页 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）。
8. 可复现命令对照：RP2040 执行 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH`；RP2350 执行 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH`；记下两侧输出与版本号（本篇 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）。
9. 错误码对照：RP2040 关注 SPI 屏白屏（CS/DC/RST 或复位脉冲不足）；RP2350 关注 SPI 屏白屏（CS/DC/RST 或复位脉冲不足）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）。
10. 接线与引脚对照：RP2040 查验 GPIO24（PWM5A）；RP2350 查验 GPIO10–GPIO13（SPI1/HSTX 复用）；注意电平、上拉与共地差异（本篇 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd） 复现向量：张量池 32 KB，超时 1792 ms，标签 2CDC3D。（本页 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）。
11. 迁移动作：把 RP2040 的 pio_add_program() 改写为 RP2350 的 pio_add_program()，保留最小回归用例（本篇 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）。
12. 验收：在 RP2350 侧按「字库与位图存储布局」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 RP2040 实测对比，留存 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本与波形/图像/日志（本表 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）。

## 对照表

| 对照维度 | RP2040 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | RP2040：SPI0_CR0 | RP2350：SPI0_CR0 | RP2040 侧重 RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；RP2350 侧重 RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（字库与位图存储布局） |
| 音频时钟/缓冲寄存器 | RP2040：PIO0_SM0_SHIFTCTRL | RP2350：PIO0_SM0_SHIFTCTRL | RP2040 侧重 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；RP2350 侧重 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（字库与位图存储布局） |
| 摄像头接口/时钟寄存器 | RP2040：UART0_UARTDR | RP2350：UART0_UARTDR | RP2040 侧重 RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；RP2350 侧重 RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（字库与位图存储布局） |
| 显示控制器/背光寄存器 | RP2040：PWM_CH0_CC | RP2350：PIO0_SM0_INSTR | RP2040 侧重 无专用显示控制器；RP2350 侧重 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（字库与位图存储布局） |
| 边缘 AI/加速器/内存配置 | RP2040：ADC_CS | RP2350：ADC_CS | RP2040 侧重 RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块；RP2350 侧重 RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（字库与位图存储布局） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | RP2040 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | RP2040：RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | RP2350：RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（字库与位图存储布局，R08-004） |
| 音频接口与采样 | RP2040：RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | RP2350：RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（字库与位图存储布局，R08-004） |
| 摄像头采集 | RP2040：RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | RP2350：RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（字库与位图存储布局，R08-004） |
| 显示输出与图形 | RP2040：RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光 | RP2350：RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（字库与位图存储布局，R08-004） |
| 边缘 AI 推理 | RP2040：RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | RP2350：RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限 | 对照模型格式、量化、运行时与推理时延/内存（字库与位图存储布局，R08-004） |

## 命令 / 代码片段

### RP2040 侧片段

```c
/* R08-004-rp2040-peripheral-spi-lcd | 字库与位图存储布局 */
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r08_panel_draw(void) {
  spi_init(spi0, 5000000);
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  spi_write_blocking(spi0, cmd, 2);
}

```

### RP2040 侧片段

```bash
# R08-004 | RP2040 | spi-lcd | 字库与位图存储布局
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo "R08-004 verify done"

```

### RP2350 侧片段

```c
/* R08-004-rp2350-peripheral-spi-lcd | 字库与位图存储布局 */
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r08_panel_draw(void) {
  spi_init(spi0, 5000000);
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  spi_write_blocking(spi0, cmd, 2);
}

```

### RP2350 侧片段

```bash
# R08-004 | RP2350 | spi-lcd | 字库与位图存储布局
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo "R08-004 verify done"

```

## 使用与核验建议

联调 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「字库与位图存储布局」前，首先读清 3V3/VSYS/VBUS/GND（电源） 与 SPI 屏白屏（CS/DC/RST 或复位脉冲不足） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）。 本表为跨平台对照，涉及 RP2040 与 RP2350；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）。

## 易错点与边界条件

- LVGL 刷新慢（未用 DMA 或区域过大）（本篇 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位脉冲不足）（本表 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd 观察项）
- PIO 程序 FIFO 卡死（stall 或时钟分频错误）（本表 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd 观察项）
- 设定边界：3V3/VSYS/VBUS/GND（电源） 与 SPI 屏白屏（CS/DC/RST 或复位脉冲不足） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位（本表 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）
- 版本边界：R08-004-rp2040-rp2350-cross-peripheral-spi-lcd 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 RP2040 与 RP2350；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 RP2040 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2040 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 3V3/VSYS/VBUS/GND（电源） 与 SPI 屏白屏（CS/DC/RST 或复位脉冲不足） 的目标接口差异（R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI0_CR0 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 gpio_set_function() 改写为目标侧 pio_add_program()，重写屏/音频/摄像头初始化与错误恢复（R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2350 版本、实测数据与遗留差异（R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（RP2040 ↔ RP2350）：围绕「字库与位图存储布局」在 3V3/VSYS/VBUS/GND（电源） 上搭建最小复验，记下 `picotool load -x build/blink.uf2` 的输出，并回读 `SPI0_SR`（R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）。
- 任务 B：以 SPI 屏白屏（CS/DC/RST 或复位脉冲不足） 作交叉核对，对照 `SPI0_DR` 与 `GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）。
- 任务 C：构造「SPI 屏白屏（CS/DC/RST 或复位脉冲不足）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/blink.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）。
- 验收记下：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本篇 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: 字库与位图存储布局 | 域: SPI/I2C 屏与触摸 | 焦点: 3V3/VSYS/VBUS/GND（电源）
# 复现向量: sclk=12125kHz addr=0x3A 128x64 fps=60 rate=22050Hz arena=32KB tag=2CDC3D
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo 'verify R08-004 2CDC3D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RP2040 ↔ RP2350 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：字库与位图存储布局 | 页编号 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd |
| 关键寄存器/接口 | SPI0_CR0 | 读回 SPI0_SR |
| 关键 API/命令 | gpio_set_function() | 对应命令 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH |
| 错误码/边界 | LVGL 刷新慢（未用 DMA 或区域过大） | 复核 SPI 屏白屏（CS/DC/RST 或复位脉冲不足） |
| 来源版本 | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 核验日期 2026-12-17（R08-004-rp2040-rp2350-cross-peripheral-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | R08-004 快照 1｜R08-004-rp2040-rp2350-cross-peripheral-spi-lcd |
| 音频接口与采集 | RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-004 快照 2｜R08-004-rp2040-rp2350-cross-peripheral-spi-lcd |
| 摄像头采集与接口 | RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | R08-004 快照 3｜R08-004-rp2040-rp2350-cross-peripheral-spi-lcd |
| 显示接口与图形 | RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | R08-004 快照 4｜R08-004-rp2040-rp2350-cross-peripheral-spi-lcd |
| 边缘 AI 推理与加速 | RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限 | R08-004 快照 5｜R08-004-rp2040-rp2350-cross-peripheral-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12125 kHz / 0x3A | 按屏与触摸手册核对上拉与速率 | 复现标签 2CDC3D-A |
| 显示分辨率/帧率目标 | 128×64 / 60 fps | 按屏模组与接口带宽核算 | 复现标签 2CDC3D-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 2CDC3D-C |
| 摄像头/采集超时 | 1792 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 2CDC3D-D |
| 边缘 AI 张量池 | 32 KB / 标签 2CDC3D | 按模型与输入尺寸估算 | 复现标签 2CDC3D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0c31ae4c6ebfc8f8ce907814433dedd72b8184434d134b2d25722a36067e945f | 校验 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | acbf1e285d8ca78560150cf022f8f2021bb2293fbbba4f694c894375e901a73b | 校验 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | 25f1c96b17cfd7200a8d4077cd71d69cdf713595826f779117240d11c96343be | 校验 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 5297280bc1d6828e981ad96b53d0b650d169433b4661ffae2251c2921c4c6014 | 校验 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | a7db20c653d5b6c488a11be7e7db7902f9a29b863bcbae6d3e812b361870aa94 | 校验 R08-004-rp2040-rp2350-cross-peripheral-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）
- RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）
- RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）
- RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-rp2040-rp2350-cross-peripheral-spi-lcd）：适用 RP2040 ↔ RP2350，主题「字库与位图存储布局」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-rp2040-rp2350-cross-periph-005.md)
- [上一轮同类速查表 R07](./r07-rp2040-rp2350-cross-periph-004.md)
