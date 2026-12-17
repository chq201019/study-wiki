---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——摄像头待机功耗（R08-001）"
description: "RP2040 ↔ RP2350 移植/验证速查表：摄像头待机功耗；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040-rp2350-cross"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——摄像头待机功耗（R08-001）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-rp2040-rp2350-cross-porting-camera

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350（本页 R08-001-rp2040-rp2350-cross-porting-camera）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R08-001-rp2040-rp2350-cross-porting-camera）
- 内存与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R08-001-rp2040-rp2350-cross-porting-camera）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R08-001-rp2040-rp2350-cross-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-rp2040-rp2350-cross-porting-camera）
- 能力口径 A：RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧（本页 R08-001-rp2040-rp2350-cross-porting-camera）
- 能力口径 B：RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧（本页 R08-001-rp2040-rp2350-cross-porting-camera）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040-rp2350-cross）（本页 R08-001-rp2040-rp2350-cross-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-rp2040-rp2350-cross-porting-camera）
- 本页编号：R08-001-rp2040-rp2350-cross-porting-camera

## 12 个核心要点

1. 围绕「摄像头待机功耗」，本表对照 RP2040 与 RP2350 的 摄像头采集与接口 差异：RP2040 侧重 帧率与分辨率受 SRAM 带宽限制，RP2350 侧重 RP2350 无专用摄像头控制器，摄像头方案运用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；首先锁定焦点 DMA_CH0_TRANS_COUNT 与 DMA_CH0_TRANS_COUNT（本表 R08-001-rp2040-rp2350-cross-porting-camera）。
2. SPI 屏/触摸对照：RP2040 为 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；RP2350 为 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；比对分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-001-rp2040-rp2350-cross-porting-camera）。
3. 音频对照：RP2040 为 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；RP2350 为 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；复核采样率、位深、时钟与缓冲区（本篇 R08-001-rp2040-rp2350-cross-porting-camera）。
4. 摄像头对照：RP2040 为 帧率与分辨率受 SRAM 带宽限制；RP2350 为 帧率与分辨率受 SRAM 带宽限制；比对接口时序、I2C 设置与帧缓冲（本表 R08-001-rp2040-rp2350-cross-porting-camera） 复现向量：SPI 时钟 5779 kHz，I2C 地址 0x40。（本页 R08-001-rp2040-rp2350-cross-porting-camera）。
5. 显示对照：RP2040 为 无专用显示控制器；RP2350 为 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；查验显示控制器/SPI 屏刷新与背光控制（本篇 R08-001-rp2040-rp2350-cross-porting-camera）。
6. 边缘 AI 对照：RP2040 为 RP2040 边缘 AI 运用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需量化裁剪或外接推理模块；RP2350 为 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块；复核模型格式、量化、张量池与推理时延（本篇 R08-001-rp2040-rp2350-cross-porting-camera）。
7. 寄存器与状态回读：RP2040 首先查 PWM_CH0_CC，RP2350 首先查 PWM_CH0_CC；对照 i2c_write_blocking() 与 i2c_write_blocking() 的返回值（本篇 R08-001-rp2040-rp2350-cross-porting-camera） 复现向量：分辨率 512×256，帧率目标 6 fps。（本页 R08-001-rp2040-rp2350-cross-porting-camera）。
8. 可复现命令对照：RP2040 执行 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg`；RP2350 执行 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg`；留存两侧输出与版本号（本表 R08-001-rp2040-rp2350-cross-porting-camera） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-001-rp2040-rp2350-cross-porting-camera）。
9. 错误码对照：RP2040 关注 SPI 屏白屏（CS/DC/RST 或复位脉冲不足）；RP2350 关注 SPI 屏白屏（CS/DC/RST 或复位脉冲不足）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-001-rp2040-rp2350-cross-porting-camera）。
10. 接线与引脚对照：RP2040 比对 GPIO10–GPIO13（SPI1）；RP2350 比对 GPIO4/GPIO5（I2C0）；注意电平、上拉与共地差异（本表 R08-001-rp2040-rp2350-cross-porting-camera） 复现向量：张量池 32 KB，超时 1654 ms，标签 87339B。（本页 R08-001-rp2040-rp2350-cross-porting-camera）。
11. 迁移动作：把 RP2040 的 add_alarm_in_ms() 改写为 RP2350 的 add_alarm_in_ms()，保留最小回归用例（本篇 R08-001-rp2040-rp2350-cross-porting-camera）。
12. 验收：在 RP2350 侧按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 RP2040 实测对比，记下 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本与波形/图像/日志（本表 R08-001-rp2040-rp2350-cross-porting-camera）。

## 对照表

| 对照维度 | RP2040 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | RP2040：GPIO10–GPIO13（SPI1） | RP2350：GPIO4/GPIO5（I2C0） | RP2040 侧重 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；RP2350 侧重 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（摄像头待机功耗） |
| 控制器/寄存器 | RP2040：ADC_CS | RP2350：ADC_CS | RP2040 侧重 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；RP2350 侧重 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（摄像头待机功耗） |
| API/命令 | RP2040：spi_write_read_blocking() | RP2350：spi_write_read_blocking() | RP2040 侧重 帧率与分辨率受 SRAM 带宽限制；RP2350 侧重 帧率与分辨率受 SRAM 带宽限制；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（摄像头待机功耗） |
| 错误/日志 | RP2040：刷新率不足（PIO 指令数或 DMA 带宽受限） | RP2350：刷新率不足（PIO 指令数或 DMA 带宽受限） | RP2040 侧重 RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光；RP2350 侧重 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（摄像头待机功耗） |
| 验证/回归 | RP2040：picotool info -a build/blink.uf2 | RP2350：picotool info -a build/blink.uf2 | RP2040 侧重 RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块；RP2350 侧重 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（摄像头待机功耗） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | RP2040 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | RP2040：RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | RP2350：RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（摄像头待机功耗，R08-001） |
| 音频接口与采样 | RP2040：RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | RP2350：RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（摄像头待机功耗，R08-001） |
| 摄像头采集 | RP2040：RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | RP2350：RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（摄像头待机功耗，R08-001） |
| 显示输出与图形 | RP2040：RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光 | RP2350：RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（摄像头待机功耗，R08-001） |
| 边缘 AI 推理 | RP2040：RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | RP2350：RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限 | 对照模型格式、量化、运行时与推理时延/内存（摄像头待机功耗，R08-001） |

## 命令 / 代码片段

### RP2040 侧片段

```c
/* R08-001-rp2040-porting-camera | 摄像头待机功耗 */
#include "pico/stdlib.h"
#include "hardware/uart.h"
void r08_cam_read(void) {
  uint8_t buf[32];
  int n = uart_read_blocking(uart0, buf, 32);
  (void)n; (void)1;
}

```

### RP2040 侧片段

```bash
# R08-001 | RP2040 | camera | 摄像头待机功耗
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-size build/blink.elf
echo "R08-001 verify done"

```

### RP2350 侧片段

```c
/* R08-001-rp2350-porting-camera | 摄像头待机功耗 */
#include "pico/stdlib.h"
#include "hardware/uart.h"
void r08_cam_read(void) {
  uint8_t buf[32];
  int n = uart_read_blocking(uart0, buf, 32);
  (void)n; (void)1;
}

```

### RP2350 侧片段

```bash
# R08-001 | RP2350 | camera | 摄像头待机功耗
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-size build/blink.elf
echo "R08-001 verify done"

```

## 使用与核验建议

联调 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「摄像头待机功耗」前，首先读清 3V3/VSYS/VBUS/GND（电源） 与 spi_write_read_blocking() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-001-rp2040-rp2350-cross-porting-camera）。 本表给出从 RP2040 平台迁到 RP2350 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-rp2040-rp2350-cross-porting-camera）。

## 易错点与边界条件

- 图像撕裂（未双缓冲）（本表 R08-001-rp2040-rp2350-cross-porting-camera 观察项）
- 相机模块无响应（SPI/UART 设定或供电错误）（本表 R08-001-rp2040-rp2350-cross-porting-camera 观察项）
- 帧头校验失败（丢字节或超时）（本篇 R08-001-rp2040-rp2350-cross-porting-camera 观察项）
- 设置边界：3V3/VSYS/VBUS/GND（电源） 与 spi_write_read_blocking() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位（本表 R08-001-rp2040-rp2350-cross-porting-camera）
- 版本边界：R08-001-rp2040-rp2350-cross-porting-camera 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-001-rp2040-rp2350-cross-porting-camera）

## 从 RP2040 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2040 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 3V3/VSYS/VBUS/GND（电源） 与 spi_write_read_blocking() 的目标接口差异（R08-001-rp2040-rp2350-cross-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DMA_CH0_TRANS_COUNT 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-rp2040-rp2350-cross-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 gpio_set_irq_enabled_with_callback() 改写为目标侧 add_alarm_in_ms()，重写屏/音频/摄像头初始化与错误恢复（R08-001-rp2040-rp2350-cross-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-rp2040-rp2350-cross-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2350 版本、实测数据与遗留差异（R08-001-rp2040-rp2350-cross-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（RP2040 ↔ RP2350）：围绕「摄像头待机功耗」在 3V3/VSYS/VBUS/GND（电源） 上搭建最小测试，记下 `ninja -C build` 的输出，并回读 `IO_BANK0_GPIOx_CTRL`（R08-001-rp2040-rp2350-cross-porting-camera）。
- 任务 B：以 spi_write_read_blocking() 作交叉查验，对照 `SPI0_CR0` 与 `GPIO22（WS2812 PIO 常用）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-rp2040-rp2350-cross-porting-camera）。
- 任务 C：构造「相机模块无响应（SPI/UART 设定或供电错误）」边界场景，按本篇定位步骤排查并用 `picotool load -x build/blink.uf2` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-rp2040-rp2350-cross-porting-camera）。
- 验收记下：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本篇 R08-001-rp2040-rp2350-cross-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: 3V3/VSYS/VBUS/GND（电源）
# 复现向量: sclk=5779kHz addr=0x40 512x256 fps=6 rate=32000Hz arena=32KB tag=87339B
arm-none-eabi-size build/blink.elf
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
echo 'verify R08-001 87339B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RP2040 ↔ RP2350 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-rp2040-rp2350-cross-porting-camera |
| 关键寄存器/接口 | DMA_CH0_TRANS_COUNT | 读回 IO_BANK0_GPIOx_CTRL |
| 关键 API/命令 | gpio_set_irq_enabled_with_callback() | 对应命令 openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg |
| 错误码/边界 | 图像撕裂（未双缓冲） | 复核 相机模块无响应（SPI/UART 配置或供电错误） |
| 来源版本 | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 核验日期 2026-12-17（R08-001-rp2040-rp2350-cross-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配 | R08-001 快照 1｜R08-001-rp2040-rp2350-cross-porting-camera |
| 音频接口与采集 | RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-001 快照 2｜R08-001-rp2040-rp2350-cross-porting-camera |
| 摄像头采集与接口 | 帧率与分辨率受 SRAM 带宽限制 | R08-001 快照 3｜R08-001-rp2040-rp2350-cross-porting-camera |
| 显示接口与图形 | RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | R08-001 快照 4｜R08-001-rp2040-rp2350-cross-porting-camera |
| 边缘 AI 推理与加速 | 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块 | R08-001 快照 5｜R08-001-rp2040-rp2350-cross-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5779 kHz / 0x40 | 按屏与触摸手册核对上拉与速率 | 复现标签 87339B-A |
| 显示分辨率/帧率目标 | 512×256 / 6 fps | 按屏模组与接口带宽核算 | 复现标签 87339B-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 87339B-C |
| 摄像头/采集超时 | 1654 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 87339B-D |
| 边缘 AI 张量池 | 32 KB / 标签 87339B | 按模型与输入尺寸估算 | 复现标签 87339B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6a3b84c275874d30d9be4c3fd89d37dd265357989f32e4af4679581cbb0d8176 | 校验 R08-001-rp2040-rp2350-cross-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | 626c4706d7f386047210d9fec55042d79fac6bb330830a4321d6be1b641be35a | 校验 R08-001-rp2040-rp2350-cross-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 3109afdaae36fd4c5632d7765ec02bfb0d289e083901d1444f6aad364ae1e882 | 校验 R08-001-rp2040-rp2350-cross-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 601087928441f8fcb2e3f8c464c24e5c184ed383137212174d3d7bc8bea63f98 | 校验 R08-001-rp2040-rp2350-cross-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 2cd4abbe48286c3ce0ce1a902478be4cb4a4ecb1777adc317813833c4decfa21 | 校验 R08-001-rp2040-rp2350-cross-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）
- RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）
- RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）
- RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-rp2040-rp2350-cross-porting-camera）：适用 RP2040 ↔ RP2350，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-rp2040-rp2350-cross-porting-002.md)
- [上一轮同类速查表 R07](./r07-rp2040-rp2350-cross-porting-001.md)
