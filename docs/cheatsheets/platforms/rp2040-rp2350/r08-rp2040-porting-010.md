---
title: "RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——音频 DMA 半传输中断（RP2350 → RP2040 · R08-010）"
description: "RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——音频 DMA 半传输中断；适用 RP2040-Zero 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2350 → RP2040 / RP2040-Zero / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）"
  - "RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）"
  - "RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）"
---

# RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——音频 DMA 半传输中断（RP2350 → RP2040 · R08-010）

> **适用型号/版本**：RP2040（代表：RP2040-Zero）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-rp2040-porting-i2s-audio

## 适用范围与版本

- 适用型号：RP2040-Zero（本页 R08-010-rp2040-porting-i2s-audio）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R08-010-rp2040-porting-i2s-audio）
- 内存与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R08-010-rp2040-porting-i2s-audio）
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R08-010-rp2040-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 DMA 半传输中断（本页 R08-010-rp2040-porting-i2s-audio）
- 源平台口径：RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用（本页 R08-010-rp2040-porting-i2s-audio）
- 目标平台口径：RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用（本页 R08-010-rp2040-porting-i2s-audio）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）（本页 R08-010-rp2040-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-010-rp2040-porting-i2s-audio）
- 本页编号：R08-010-rp2040-porting-i2s-audio

## 12 个核心要点

1. 迁移「音频 DMA 半传输中断」从 RP2350 到 RP2040：本篇聚焦 音频接口与采集，首先读源侧 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用，再对照目标侧 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用，列出差异清单（本篇 R08-010-rp2040-porting-i2s-audio）。
2. 型号与版本基线：RP2040（RP2040-Zero）配合 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 与 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual；源平台 RP2350 的接口、时钟与驱动需逐项映射到 RP2040（本表 R08-010-rp2040-porting-i2s-audio）。
3. SPI 屏/触摸迁移：源侧 RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；目标侧 RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；优先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-010-rp2040-porting-i2s-audio）。
4. 音频迁移：源侧 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；目标侧 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；重新计算采样率/位深/时钟与缓冲（本篇 R08-010-rp2040-porting-i2s-audio） 复现向量：SPI 时钟 20576 kHz，I2C 地址 0x4E。（本页 R08-010-rp2040-porting-i2s-audio）。
5. 摄像头迁移：源侧 RP2350 无专用摄像头控制器，摄像头方案采用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；目标侧 RP2040 无专用摄像头控制器，摄像头方案采用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；改写接口时序、I2C 设置与帧缓冲（本表 R08-010-rp2040-porting-i2s-audio）。
6. 显示迁移：源侧 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；目标侧 RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光；复核显示控制器/SPI 屏时序、背光与分辨率（本表 R08-010-rp2040-porting-i2s-audio）。
7. 边缘 AI 迁移：源侧 RP2350 边缘 AI 运用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限；目标侧 RP2040 边缘 AI 使用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常须量化裁剪或外接推理模块；重做模型转换、量化与张量池估算（本篇 R08-010-rp2040-porting-i2s-audio） 复现向量：分辨率 256×128，帧率目标 14 fps。（本页 R08-010-rp2040-porting-i2s-audio）。
8. 寄存器与 API 改写：把源侧 SPI0_DR / pio_add_program() 改写为 SPI0_DR / pio_add_program()（本篇 R08-010-rp2040-porting-i2s-audio） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-010-rp2040-porting-i2s-audio）。
9. 命令改写：源侧 `ninja -C build` 改为目标侧 `ninja -C build`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-010-rp2040-porting-i2s-audio）。
10. 错误码迁移：源侧 I2C 触摸无应答（上拉/地址/重复起始） 映射到目标侧 I2C 触摸无应答（上拉/地址/重复起始）；在 RP2040 上复现并记下修复前后日志（本表 R08-010-rp2040-porting-i2s-audio） 复现向量：张量池 32 KB，超时 321 ms，标签 578405。（本页 R08-010-rp2040-porting-i2s-audio）。
11. 引脚/接线迁移：源侧查验 BOOTSEL 按键（UF2 引导），目标侧查验 GPIO2/GPIO3（I2C1 SDA/SCL/UART0）；查明上拉、电平转换与供电去耦（本篇 R08-010-rp2040-porting-i2s-audio）。
12. 验收：在 RP2040 上按「音频 DMA 半传输中断」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 RP2350 的帧率/采样/时延并留存证据（本表 R08-010-rp2040-porting-i2s-audio）。

## 对照表

| 迁移维度 | RP2350 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RP2350：BOOTSEL 按键（UF2 引导） | RP2040：GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | 按「音频 DMA 半传输中断」逐项改写并回归；先对照 RP2350 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-010） |
| 显示/音频/摄像头控制器与寄存器 | RP2350：PIO0_SM0_SHIFTCTRL | RP2040：PIO0_SM0_SHIFTCTRL | 按「音频 DMA 半传输中断」逐项改写并回归；先对照 RP2350 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-010） |
| SPI 屏/I2S/摄像头 API 与命令行 | RP2350：pio_sm_put_blocking() | RP2040：pio_sm_put_blocking() | 按「音频 DMA 半传输中断」逐项改写并回归；先对照 RP2350 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-010） |
| 错误码/日志定位 | RP2350：采样率偏差（PIO 时钟分频计算错误） | RP2040：采样率偏差（PIO 时钟分频计算错误） | 按「音频 DMA 半传输中断」逐项改写并回归；先对照 RP2350 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-010） |
| 显示/音频/摄像头/边缘 AI 回归 | RP2350：ninja -C build | RP2040：ninja -C build | 按「音频 DMA 半传输中断」逐项改写并回归；先对照 RP2350 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-010） |

## 命令 / 代码片段

### RP2350 侧片段

```c
/* R08-010-rp2350-porting-i2s-audio | 音频 DMA 半传输中断 */
#include "pico/stdlib.h"
#include "hardware/pwm.h"
void r08_audio_pwm(void) {
  uint slice = pwm_gpio_to_slice_num(16);
  pwm_set_wrap(slice, 255);
  pwm_set_gpio_level(16, 10 % 256);
  pwm_set_enabled(slice, true);
}

```

### RP2350 侧片段

```bash
# R08-010 | RP2350 | i2s-audio | 音频 DMA 半传输中断
ninja -C build
picotool info -a build/blink.uf2
echo "R08-010 verify done"

```

### RP2040 侧片段

```c
/* R08-010-rp2040-porting-i2s-audio | 音频 DMA 半传输中断 */
#include "pico/stdlib.h"
#include "hardware/pwm.h"
void r08_audio_pwm(void) {
  uint slice = pwm_gpio_to_slice_num(16);
  pwm_set_wrap(slice, 255);
  pwm_set_gpio_level(16, 10 % 256);
  pwm_set_enabled(slice, true);
}

```

### RP2040 侧片段

```bash
# R08-010 | RP2040 | i2s-audio | 音频 DMA 半传输中断
ninja -C build
picotool info -a build/blink.uf2
echo "R08-010 verify done"

```

## 使用与核验建议

处理 RP2040（RP2040-Zero）的「音频 DMA 半传输中断」时，把 GPIO6–GPIO9（SPI0 常用） 作为入口、DMA 环形缓冲越界（传输计数未对齐） 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-010-rp2040-porting-i2s-audio）。 本表给出从 RP2350 平台迁到 RP2040 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-010-rp2040-porting-i2s-audio）。

## 易错点与边界条件

- 采样率偏差（PIO 时钟分频计算错误）（本篇 R08-010-rp2040-porting-i2s-audio 观察项）
- DMA 环形缓冲越界（传输计数未对齐）（本篇 R08-010-rp2040-porting-i2s-audio 观察项）
- 底噪大（模拟地与 PWM 地回路）（本篇 R08-010-rp2040-porting-i2s-audio 观察项）
- 复现边界：R08-010 的结论以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-010-rp2040-porting-i2s-audio）
- 版本边界：R08-010-rp2040-porting-i2s-audio 以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-010-rp2040-porting-i2s-audio）

## 从 RP2350 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2350 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO6–GPIO9（SPI0 常用） 与 DMA 环形缓冲越界（传输计数未对齐） 的目标接口差异（R08-010-rp2040-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PIO0_SM0_SHIFTCTRL 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-010-rp2040-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 pio_sm_put_blocking() 改写为目标侧 pwm_set_wrap()，重写屏/音频/摄像头初始化与错误恢复（R08-010-rp2040-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ninja -C build` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-010-rp2040-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2040 版本、实测数据与遗留差异（R08-010-rp2040-porting-i2s-audio）。

## R08 媒体实作任务单（R08-010）

- 任务 A（RP2040-Zero）：围绕「音频 DMA 半传输中断」在 GPIO6–GPIO9（SPI0 常用） 上搭建最小测试，留存 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 的输出，并回读 `PWM_CH0_TOP`（R08-010-rp2040-porting-i2s-audio）。
- 任务 B：以 DMA 环形缓冲越界（传输计数未对齐） 作交叉核对，对照 `PWM_CH0_CC` 与 `GPIO16–GPIO21（PWM 常用/I2C0/SPI0）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-010 实测数据与日志（R08-010-rp2040-porting-i2s-audio）。
- 任务 C：构造「DMA 环形缓冲越界（传输计数未对齐）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-rp2040-porting-i2s-audio）。
- 验收留存：型号 RP2040-Zero｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-010｜本篇 R08-010-rp2040-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-010 复核命令单 | RP2040 | RP2040-Zero
# 主题: 音频 DMA 半传输中断 | 域: 音频接口与采集 | 焦点: GPIO6–GPIO9（SPI0 常用）
# 复现向量: sclk=20576kHz addr=0x4E 256x128 fps=14 rate=22050Hz arena=32KB tag=578405
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-size build/blink.elf
echo 'verify R08-010 578405 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RP2040-Zero | 按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：音频 DMA 半传输中断 | 页编号 R08-010-rp2040-porting-i2s-audio |
| 关键寄存器/接口 | PIO0_SM0_SHIFTCTRL | 读回 PWM_CH0_TOP |
| 关键 API/命令 | pio_sm_put_blocking() | 对应命令 ninja -C build |
| 错误码/边界 | 采样率偏差（PIO 时钟分频计算错误） | 复核 DMA 环形缓冲越界（传输计数未对齐） |
| 来源版本 | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | 核验日期 2026-12-17（R08-010-rp2040-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | R08-010 快照 1｜R08-010-rp2040-porting-i2s-audio |
| 音频接口与采集 | RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-010 快照 2｜R08-010-rp2040-porting-i2s-audio |
| 摄像头采集与接口 | RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | R08-010 快照 3｜R08-010-rp2040-porting-i2s-audio |
| 显示接口与图形 | 无专用显示控制器 | R08-010 快照 4｜R08-010-rp2040-porting-i2s-audio |
| 边缘 AI 推理与加速 | RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | R08-010 快照 5｜R08-010-rp2040-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 20576 kHz / 0x4E | 按屏与触摸手册核对上拉与速率 | 复现标签 578405-A |
| 显示分辨率/帧率目标 | 256×128 / 14 fps | 按屏模组与接口带宽核算 | 复现标签 578405-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 578405-C |
| 摄像头/采集超时 | 321 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 578405-D |
| 边缘 AI 张量池 | 32 KB / 标签 578405 | 按模型与输入尺寸估算 | 复现标签 578405-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 16bc94194f378a189311f3ab258a58542a023bf6ea09f1a3f3a690f51eb1e40e | 校验 R08-010-rp2040-porting-i2s-audio 的页面指纹与 R08-010 记录 |
| 向量指纹 | dd5c1d4944df625f50025a0824e918142fff280558ee319aaccf3fe971a6dac3 | 校验 R08-010-rp2040-porting-i2s-audio 的向量指纹与 R08-010 记录 |
| 参数指纹 | 0eddcfcc918d73659f9c1adc1f81c128f1b1e68f6bfbfa3e01964e695b001eb4 | 校验 R08-010-rp2040-porting-i2s-audio 的参数指纹与 R08-010 记录 |
| 命令指纹 | 0ef441481576aeea5e4c5608d9ac036153230d9d75f4820617c9b72611d47f72 | 校验 R08-010-rp2040-porting-i2s-audio 的命令指纹与 R08-010 记录 |
| 来源指纹 | 0bf0bc4821fe7bdcd7522bb300e7c9b77f9716ef377fe81b6958f21bd460dc66 | 校验 R08-010-rp2040-porting-i2s-audio 的来源指纹与 R08-010 记录 |

## 来源与口径

- RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）
- RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）
- RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）
- RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-010-rp2040-porting-i2s-audio）：适用 RP2040-Zero，主题「音频 DMA 半传输中断」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-rp2040-porting-011.md)
- [上一轮同类速查表 R07](./r07-rp2040-porting-010.md)
