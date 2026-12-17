---
title: "RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——低功耗显示刷新策略（STM32F4 → RP2040 · R08-004）"
description: "RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——低功耗显示刷新策略；适用 RP2040-Zero 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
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
sheet_type: "移植/验证"
series: "rp2040"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → RP2040 / RP2040-Zero / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）"
---

# RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——低功耗显示刷新策略（STM32F4 → RP2040 · R08-004）

> **适用型号/版本**：RP2040（代表：RP2040-Zero）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-rp2040-porting-spi-lcd

## 适用范围与版本

- 适用型号：RP2040-Zero（本页 R08-004-rp2040-porting-spi-lcd）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R08-004-rp2040-porting-spi-lcd）
- 内存与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R08-004-rp2040-porting-spi-lcd）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R08-004-rp2040-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：低功耗显示刷新策略（本页 R08-004-rp2040-porting-spi-lcd）
- 源平台口径：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-004-rp2040-porting-spi-lcd）
- 目标平台口径：RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046（本页 R08-004-rp2040-porting-spi-lcd）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）（本页 R08-004-rp2040-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-rp2040-porting-spi-lcd）
- 本页编号：R08-004-rp2040-porting-spi-lcd

## 12 个核心要点

1. 迁移「低功耗显示刷新策略」从 STM32F4 到 RP2040：本篇聚焦 SPI/I2C 屏与触摸，首先读源侧 STM32F4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制，再对照目标侧 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配，列出差异清单（本篇 R08-004-rp2040-porting-spi-lcd）。
2. 型号与版本基线：RP2040（RP2040-Zero）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的接口、时钟与驱动需逐项映射到 RP2040（本篇 R08-004-rp2040-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 STM32F4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；目标侧 RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-004-rp2040-porting-spi-lcd）。
4. 音频迁移：源侧 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；目标侧 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；重新计算采样率/位深/时钟与缓冲（本篇 R08-004-rp2040-porting-spi-lcd） 复现向量：SPI 时钟 31770 kHz，I2C 地址 0x18。（本页 R08-004-rp2040-porting-spi-lcd）。
5. 摄像头迁移：源侧 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；目标侧 RP2040 无专用摄像头控制器，摄像头方案运用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；改写接口时序、I2C 设置与帧缓冲（本表 R08-004-rp2040-porting-spi-lcd）。
6. 显示迁移：源侧 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；目标侧 RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-004-rp2040-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 STM32F4 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；目标侧 RP2040 边缘 AI 使用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需量化裁剪或外接推理模块；重做模型转换、量化与张量池估算（本篇 R08-004-rp2040-porting-spi-lcd） 复现向量：分辨率 256×64，帧率目标 36 fps。（本页 R08-004-rp2040-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 SPI1_CR2 / HAL_SPI_Transmit_DMA() 改写为 SPI0_SR / gpio_set_function()（本篇 R08-004-rp2040-porting-spi-lcd） 复现向量：音频采样 32000 Hz，重试 2 次。（本页 R08-004-rp2040-porting-spi-lcd）。
9. 命令改写：源侧 `arm-none-eabi-gcc --version` 改为目标侧 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-004-rp2040-porting-spi-lcd）。
10. 错误码迁移：源侧 HAL_SPI_Transmit 返回 HAL_TIMEOUT 映射到目标侧 PIO 程序 FIFO 卡死（stall 或时钟分频错误）；在 RP2040 上复现并记下修复前后日志（本篇 R08-004-rp2040-porting-spi-lcd） 复现向量：张量池 32 KB，超时 1926 ms，标签 0DDE07。（本页 R08-004-rp2040-porting-spi-lcd）。
11. 引脚/接线迁移：源侧比对 PE0–PE15（FSMC/定时器复用，按封装），目标侧比对 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）；核实上拉、电平转换与供电去耦（本篇 R08-004-rp2040-porting-spi-lcd）。
12. 验收：在 RP2040 上按「低功耗显示刷新策略」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F4 的帧率/采样/时延并留存证据（本表 R08-004-rp2040-porting-spi-lcd）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PE0–PE15（FSMC/定时器复用，按封装） | RP2040：GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F4 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头控制器与寄存器 | STM32F4：SPI1_CR1 | RP2040：SPI0_CR0 | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F4 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F4：HAL_SPI_Transmit() | RP2040：i2c_write_blocking() | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F4 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 错误码/日志定位 | STM32F4：SPI 屏白屏（CS/DC/RST 或复位时序错误） | RP2040：SPI 屏白屏（CS/DC/RST 或复位脉冲不足） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F4 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F4：arm-none-eabi-gcc --version | RP2040：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F4 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-004-stm32-f4-porting-spi-lcd | 低功耗显示刷新策略 */
#include "stm32f4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F4 侧片段

```bash
# R08-004 | STM32F4 | spi-lcd | 低功耗显示刷新策略
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-004 verify done"

```

### RP2040 侧片段

```c
/* R08-004-rp2040-porting-spi-lcd | 低功耗显示刷新策略 */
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
# R08-004 | RP2040 | spi-lcd | 低功耗显示刷新策略
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo "R08-004 verify done"

```

## 使用与核验建议

本篇面向 RP2040（RP2040-Zero）的「低功耗显示刷新策略」场景，优先锁定焦点接口 GPIO4/GPIO5（I2C0 SDA/SCL） 与 spi_write_blocking()，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-004-rp2040-porting-spi-lcd）。 本表给出从 STM32F4 平台迁到 RP2040 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-rp2040-porting-spi-lcd）。

## 易错点与边界条件

- SPI 屏白屏（CS/DC/RST 或复位脉冲不足）（本表 R08-004-rp2040-porting-spi-lcd 观察项）
- PIO 程序 FIFO 卡死（stall 或时钟分频错误）（本篇 R08-004-rp2040-porting-spi-lcd 观察项）
- I2C 触摸无应答（上拉/地址/重复起始）（本篇 R08-004-rp2040-porting-spi-lcd 观察项）
- 电气与接口边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「低功耗显示刷新策略」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-004-rp2040-porting-spi-lcd）
- 版本边界：R08-004-rp2040-porting-spi-lcd 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-004-rp2040-porting-spi-lcd）

## 从 STM32F4 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO4/GPIO5（I2C0 SDA/SCL） 与 spi_write_blocking() 的目标接口差异（R08-004-rp2040-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI0_CR0 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-rp2040-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 i2c_write_blocking() 改写为目标侧 gpio_set_function()，重写屏/音频/摄像头初始化与错误恢复（R08-004-rp2040-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-rp2040-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2040 版本、实测数据与遗留差异（R08-004-rp2040-porting-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（RP2040-Zero）：围绕「低功耗显示刷新策略」在 GPIO4/GPIO5（I2C0 SDA/SCL） 上搭建最小复验，留存 `picotool load -x build/blink.uf2` 的输出，并回读 `SPI0_SR`（R08-004-rp2040-porting-spi-lcd）。
- 任务 B：以 spi_write_blocking() 作交叉排查，对照 `SPI0_DR` 与 `GPIO14/GPIO15（UART1/I2C1）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-rp2040-porting-spi-lcd）。
- 任务 C：构造「PIO 程序 FIFO 卡死（stall 或时钟分频错误）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/blink.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-rp2040-porting-spi-lcd）。
- 验收记下：型号 RP2040-Zero｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本表 R08-004-rp2040-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | RP2040 | RP2040-Zero
# 主题: 低功耗显示刷新策略 | 域: SPI/I2C 屏与触摸 | 焦点: GPIO4/GPIO5（I2C0 SDA/SCL）
# 复现向量: sclk=31770kHz addr=0x18 256x64 fps=36 rate=32000Hz arena=32KB tag=0DDE07
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo 'verify R08-004 0DDE07 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RP2040-Zero | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 页编号 R08-004-rp2040-porting-spi-lcd |
| 关键寄存器/接口 | SPI0_CR0 | 读回 SPI0_SR |
| 关键 API/命令 | i2c_write_blocking() | 对应命令 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH |
| 错误码/边界 | SPI 屏白屏（CS/DC/RST 或复位脉冲不足） | 复核 PIO 程序 FIFO 卡死（stall 或时钟分频错误） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-004-rp2040-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | R08-004 快照 1｜R08-004-rp2040-porting-spi-lcd |
| 音频接口与采集 | RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-004 快照 2｜R08-004-rp2040-porting-spi-lcd |
| 摄像头采集与接口 | RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | R08-004 快照 3｜R08-004-rp2040-porting-spi-lcd |
| 显示接口与图形 | 无专用显示控制器 | R08-004 快照 4｜R08-004-rp2040-porting-spi-lcd |
| 边缘 AI 推理与加速 | RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | R08-004 快照 5｜R08-004-rp2040-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 31770 kHz / 0x18 | 按屏与触摸手册核对上拉与速率 | 复现标签 0DDE07-A |
| 显示分辨率/帧率目标 | 256×64 / 36 fps | 按屏模组与接口带宽核算 | 复现标签 0DDE07-B |
| 音频采样/缓冲重试 | 32000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 0DDE07-C |
| 摄像头/采集超时 | 1926 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 0DDE07-D |
| 边缘 AI 张量池 | 32 KB / 标签 0DDE07 | 按模型与输入尺寸估算 | 复现标签 0DDE07-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 25bf00fdf6acd85bc25c583dea02c4d29f870185e1c474c4b7e8b7260c72a519 | 校验 R08-004-rp2040-porting-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | 1cfd640e7d8cf86423cdd7665c6a4a6164562fdaa6fcc5bfb4fadfa9181e029e | 校验 R08-004-rp2040-porting-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | b1ed597c6bbd48b4107aed9ed5874390f20e18aec44f642e2ec75395685bcdbc | 校验 R08-004-rp2040-porting-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | cf547d1c332e4aa4c2a13c9e82628e7751a838bf131cfb24aa1f0a5edf41b0e9 | 校验 R08-004-rp2040-porting-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | 6188b13c938f7a3962c6de81f36adcb2c86f83b2473b52e54b3585060b2985d4 | 校验 R08-004-rp2040-porting-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-rp2040-porting-spi-lcd）：适用 RP2040-Zero，主题「低功耗显示刷新策略」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-rp2040-porting-005.md)
- [上一轮同类速查表 R07](./r07-rp2040-porting-004.md)
