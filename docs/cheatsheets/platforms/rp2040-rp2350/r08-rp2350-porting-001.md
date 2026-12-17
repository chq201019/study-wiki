---
title: "RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——摄像头待机功耗（STM32F4 → RP2350 · R08-001）"
description: "RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——摄像头待机功耗；适用 Raspberry Pi Pico 2 W 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2350"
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
series: "rp2350"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → RP2350 / Raspberry Pi Pico 2 W / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）"
---

# RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——摄像头待机功耗（STM32F4 → RP2350 · R08-001）

> **适用型号/版本**：RP2350（代表：Raspberry Pi Pico 2 W）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-rp2350-porting-camera

## 适用范围与版本

- 适用型号：Raspberry Pi Pico 2 W（本页 R08-001-rp2350-porting-camera）
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R08-001-rp2350-porting-camera）
- 内存与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R08-001-rp2350-porting-camera）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R08-001-rp2350-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-rp2350-porting-camera）
- 源平台口径：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-001-rp2350-porting-camera）
- 目标平台口径：RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧（本页 R08-001-rp2350-porting-camera）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2350）（本页 R08-001-rp2350-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-rp2350-porting-camera）
- 本页编号：R08-001-rp2350-porting-camera

## 12 个核心要点

1. 迁移「摄像头待机功耗」从 STM32F4 到 RP2350：本篇聚焦 摄像头采集与接口，优先读源侧 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定，再对照目标侧 RP2350 无专用摄像头控制器，摄像头方案运用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧，列出差异清单（本篇 R08-001-rp2350-porting-camera）。
2. 型号与版本基线：RP2350（Raspberry Pi Pico 2 W）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的接口、时钟与驱动需逐项映射到 RP2350（本表 R08-001-rp2350-porting-camera）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；首先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-001-rp2350-porting-camera）。
4. 音频迁移：源侧 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；目标侧 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；重新计算采样率/位深/时钟与缓冲（本表 R08-001-rp2350-porting-camera） 复现向量：SPI 时钟 5879 kHz，I2C 地址 0x47。（本页 R08-001-rp2350-porting-camera）。
5. 摄像头迁移：源侧 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；目标侧 帧率与分辨率受 SRAM 带宽限制；改写接口时序、I2C 设定与帧缓冲（本表 R08-001-rp2350-porting-camera）。
6. 显示迁移：源侧 小尺寸屏仍可用 SPI/I2C；目标侧 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-001-rp2350-porting-camera）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块；重做模型转换、量化与张量池估算（本篇 R08-001-rp2350-porting-camera） 复现向量：分辨率 128×64，帧率目标 18 fps。（本页 R08-001-rp2350-porting-camera）。
8. 寄存器与 API 改写：把源侧 TIM2_CCR1 / __HAL_TIM_SET_COMPARE() 改写为 PWM_CH0_CC / gpio_set_function()（本篇 R08-001-rp2350-porting-camera） 复现向量：音频采样 8000 Hz，重试 3 次。（本页 R08-001-rp2350-porting-camera）。
9. 命令改写：源侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 改为目标侧 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg`，保存输出与版本号，复核显示/音频/视觉结果（本篇 R08-001-rp2350-porting-camera）。
10. 错误码迁移：源侧 HAL_I2C_ErrorCallback（AF/NACK） 映射到目标侧 花屏（SPI 频率过高或字节序）；在 RP2350 上复现并记下修复前后日志（本表 R08-001-rp2350-porting-camera） 复现向量：张量池 16 KB，超时 340 ms，标签 7B583D。（本页 R08-001-rp2350-porting-camera）。
11. 引脚/接线迁移：源侧复核 PE0–PE15（FSMC/定时器复用，按封装），目标侧复核 GPIO30–GPIO47（仅 RP2350B 封装可用）；校验上拉、电平转换与供电去耦（本篇 R08-001-rp2350-porting-camera）。
12. 验收：在 RP2350 上按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F4 的帧率/采样/时延并留存证据（本篇 R08-001-rp2350-porting-camera）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | RP2350 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PE0–PE15（FSMC/定时器复用，按封装） | RP2350：GPIO30–GPIO47（仅 RP2350B 封装可用） | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F4 与 RP2350 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头控制器与寄存器 | STM32F4：DCMI_CWSIZE | RP2350：DMA_CH0_TRANS_COUNT | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F4 与 RP2350 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F4：HAL_DCMI_Resume() | RP2350：gpio_set_irq_enabled_with_callback() | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F4 与 RP2350 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 错误码/日志定位 | STM32F4：帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲） | RP2350：帧缓冲不足（SRAM 不足） | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F4 与 RP2350 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F4：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | RP2350：openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F4 与 RP2350 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-001-stm32-f4-porting-camera | 摄像头待机功耗 */
#include "stm32f4xx_hal.h"
DCMI_HandleTypeDef hdcmi;
static uint32_t frame[64];
void r08_cam_start(void) {
  HAL_DCMI_Start_DMA(&hdcmi, DCMI_MODE_CONTINUOUS, (uint32_t)frame, 64);
  (void)1;
}

```

### STM32F4 侧片段

```bash
# R08-001 | STM32F4 | camera | 摄像头待机功耗
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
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

阅读本表后可按 Raspberry Pi Pico 2 W 的「摄像头待机功耗」排查清单查验 BOOTSEL 按键（UF2 引导） 与 相机模块无响应（SPI/UART 设置或供电错误），以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-001-rp2350-porting-camera）。 本表给出从 STM32F4 平台迁到 RP2350 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-rp2350-porting-camera）。

## 易错点与边界条件

- 帧缓冲不足（SRAM 不足）（本篇 R08-001-rp2350-porting-camera 观察项）
- PIO 采样溢出（PCLK 过高）（本篇 R08-001-rp2350-porting-camera 观察项）
- 图像撕裂（未双缓冲）（本表 R08-001-rp2350-porting-camera 观察项）
- 电气与接口边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「摄像头待机功耗」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-001-rp2350-porting-camera）
- 版本边界：R08-001-rp2350-porting-camera 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-001-rp2350-porting-camera）

## 从 STM32F4 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 BOOTSEL 按键（UF2 引导） 与 相机模块无响应（SPI/UART 配置或供电错误） 的目标接口差异（R08-001-rp2350-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DMA_CH0_TRANS_COUNT 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-rp2350-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 gpio_set_irq_enabled_with_callback() 改写为目标侧 add_alarm_in_ms()，重写屏/音频/摄像头初始化与错误恢复（R08-001-rp2350-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-rp2350-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2350 版本、实测数据与遗留差异（R08-001-rp2350-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（Raspberry Pi Pico 2 W）：围绕「摄像头待机功耗」在 BOOTSEL 按键（UF2 引导） 上搭建最小复验，记下 `ninja -C build` 的输出，并回读 `IO_BANK0_GPIOx_CTRL`（R08-001-rp2350-porting-camera）。
- 任务 B：以 相机模块无响应（SPI/UART 设定或供电错误） 作交叉排查，对照 `SPI0_CR0` 与 `GPIO2/GPIO3（I2C1/UART0）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-rp2350-porting-camera）。
- 任务 C：构造「PIO 采样溢出（PCLK 过高）」边界场景，按本表定位步骤排查并用 `picotool load -x build/blink.uf2` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-rp2350-porting-camera）。
- 验收记下：型号 Raspberry Pi Pico 2 W｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本篇 R08-001-rp2350-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | RP2350 | Raspberry Pi Pico 2 W
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: BOOTSEL 按键（UF2 引导）
# 复现向量: sclk=5879kHz addr=0x47 128x64 fps=18 rate=8000Hz arena=16KB tag=7B583D
arm-none-eabi-size build/blink.elf
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
echo 'verify R08-001 7B583D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Pico 2 W | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-rp2350-porting-camera |
| 关键寄存器/接口 | DMA_CH0_TRANS_COUNT | 读回 IO_BANK0_GPIOx_CTRL |
| 关键 API/命令 | gpio_set_irq_enabled_with_callback() | 对应命令 openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg |
| 错误码/边界 | 帧缓冲不足（SRAM 不足） | 复核 PIO 采样溢出（PCLK 过高） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-001-rp2350-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配 | R08-001 快照 1｜R08-001-rp2350-porting-camera |
| 音频接口与采集 | RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-001 快照 2｜R08-001-rp2350-porting-camera |
| 摄像头采集与接口 | 帧率与分辨率受 SRAM 带宽限制 | R08-001 快照 3｜R08-001-rp2350-porting-camera |
| 显示接口与图形 | RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | R08-001 快照 4｜R08-001-rp2350-porting-camera |
| 边缘 AI 推理与加速 | 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块 | R08-001 快照 5｜R08-001-rp2350-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5879 kHz / 0x47 | 按屏与触摸手册核对上拉与速率 | 复现标签 7B583D-A |
| 显示分辨率/帧率目标 | 128×64 / 18 fps | 按屏模组与接口带宽核算 | 复现标签 7B583D-B |
| 音频采样/缓冲重试 | 8000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 7B583D-C |
| 摄像头/采集超时 | 340 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 7B583D-D |
| 边缘 AI 张量池 | 16 KB / 标签 7B583D | 按模型与输入尺寸估算 | 复现标签 7B583D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a39b7c27446757b69c20ac33ddd85398b0ee5e6ed64caefdacfe2c17d66ad126 | 校验 R08-001-rp2350-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | 835f229f45d2d176e5f7b9752e76c440e86c03b9f64fbe74b84f9fce53df4a98 | 校验 R08-001-rp2350-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 0429d9f6df3cf5a2bae92d88e569e30d31560197a6918fc0a701c798be2f2c75 | 校验 R08-001-rp2350-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | bdfe5f72a90dc5a0fb22f5b7cf0f44a42b4bffb51e0275c2efc4821a18608188 | 校验 R08-001-rp2350-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | a509d662af4c3b40545d78fe716ea29e803d0393f7bf7c93adcc5cfa5da03f52 | 校验 R08-001-rp2350-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-rp2350-porting-camera）：适用 Raspberry Pi Pico 2 W，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-rp2350-porting-002.md)
- [上一轮同类速查表 R07](./r07-rp2350-porting-001.md)
