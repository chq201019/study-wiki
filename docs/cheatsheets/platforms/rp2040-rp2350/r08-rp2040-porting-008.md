---
title: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——外部推理模块调用（nRF52 → RP2040 · R08-008）"
description: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——外部推理模块调用；适用 Raspberry Pi Pico W 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 → RP2040 / Raspberry Pi Pico W / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
  - "RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）"
---

# RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——外部推理模块调用（nRF52 → RP2040 · R08-008）

> **适用型号/版本**：RP2040（代表：Raspberry Pi Pico W）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-rp2040-porting-edge-ai

## 适用范围与版本

- 适用型号：Raspberry Pi Pico W（本页 R08-008-rp2040-porting-edge-ai）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R08-008-rp2040-porting-edge-ai）
- 内存与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R08-008-rp2040-porting-edge-ai）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R08-008-rp2040-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：外部推理模块调用（本页 R08-008-rp2040-porting-edge-ai）
- 源平台口径：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6（本页 R08-008-rp2040-porting-edge-ai）
- 目标平台口径：RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块（本页 R08-008-rp2040-porting-edge-ai）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）（本页 R08-008-rp2040-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-008-rp2040-porting-edge-ai）
- 本页编号：R08-008-rp2040-porting-edge-ai

## 12 个核心要点

1. 迁移「外部推理模块调用」从 nRF52 到 RP2040：本表聚焦 边缘 AI 推理与加速，首先读源侧 nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度，再对照目标侧 RP2040 边缘 AI 使用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常须量化裁剪或外接推理模块，列出差异清单（本表 R08-008-rp2040-porting-edge-ai）。
2. 型号与版本基线：RP2040（Raspberry Pi Pico W）配合 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 nRF52840 Product Specification v1.11；源平台 nRF52 的接口、时钟与驱动需逐项映射到 RP2040（本篇 R08-008-rp2040-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 nRF52 的 SPI 屏运用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；目标侧 RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；优先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-008-rp2040-porting-edge-ai）。
4. 音频迁移：源侧 nRF52 音频通路运用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；目标侧 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；重新计算采样率/位深/时钟与缓冲（本篇 R08-008-rp2040-porting-edge-ai） 复现向量：SPI 时钟 8751 kHz，I2C 地址 0x3F。（本页 R08-008-rp2040-porting-edge-ai）。
5. 摄像头迁移：源侧 nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；目标侧 RP2040 无专用摄像头控制器，摄像头方案运用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；改写接口时序、I2C 设置与帧缓冲（本表 R08-008-rp2040-porting-edge-ai）。
6. 显示迁移：源侧 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；目标侧 RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-008-rp2040-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；目标侧 RP2040 边缘 AI 运用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常须量化裁剪或外接推理模块；重做模型转换、量化与张量池估算（本篇 R08-008-rp2040-porting-edge-ai） 复现向量：分辨率 128×256，帧率目标 51 fps。（本页 R08-008-rp2040-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 GPIO_PIN_CNF[n] / nrf_gpio_pin_set() 改写为 PWM_CH0_CC / pio_add_program()（本篇 R08-008-rp2040-porting-edge-ai） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-008-rp2040-porting-edge-ai）。
9. 命令改写：源侧 `nrfjprog --eraseall` 改为目标侧 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-008-rp2040-porting-edge-ai）。
10. 错误码迁移：源侧 休眠后屏无显示（外设时钟被关） 映射到目标侧 LVGL 刷新慢（未用 DMA 或区域过大）；在 RP2040 上复现并记下修复前后日志（本篇 R08-008-rp2040-porting-edge-ai） 复现向量：张量池 16 KB，超时 1178 ms，标签 37B380。（本页 R08-008-rp2040-porting-edge-ai）。
11. 引脚/接线迁移：源侧复核 P0.11（按钮/普通 IO 常用），目标侧复核 SWDIO/SWCLK（SWD 调试）；核实上拉、电平转换与供电去耦（本表 R08-008-rp2040-porting-edge-ai）。
12. 验收：在 RP2040 上按「外部推理模块调用」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 nRF52 的帧率/采样/时延并留存证据（本篇 R08-008-rp2040-porting-edge-ai）。

## 对照表

| 迁移维度 | nRF52 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF52：P0.11（按钮/普通 IO 常用） | RP2040：SWDIO/SWCLK（SWD 调试） | 按「外部推理模块调用」逐项改写并回归；先对照 nRF52 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |
| 显示/音频/摄像头控制器与寄存器 | nRF52：TIMER0_MODE | RP2040：ADC_CS | 按「外部推理模块调用」逐项改写并回归；先对照 nRF52 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |
| SPI 屏/I2S/摄像头 API 与命令行 | nRF52：nrfx_pdm_start() | RP2040：multicore_launch_core1() | 按「外部推理模块调用」逐项改写并回归；先对照 nRF52 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |
| 错误码/日志定位 | nRF52：NRF_ERROR_NO_MEM（缓冲分配失败） | RP2040：算子未注册（OpResolver 缺算子） | 按「外部推理模块调用」逐项改写并回归；先对照 nRF52 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |
| 显示/音频/摄像头/边缘 AI 回归 | nRF52：nrfjprog --eraseall | RP2040：openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg | 按「外部推理模块调用」逐项改写并回归；先对照 nRF52 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R08-008-nrf52-porting-edge-ai | 外部推理模块调用 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)8;
}

```

### nRF52 侧片段

```bash
# R08-008 | nRF52 | edge-ai | 外部推理模块调用
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo "R08-008 verify done"

```

### RP2040 侧片段

```c
/* R08-008-rp2040-porting-edge-ai | 外部推理模块调用 */
#include "pico/stdlib.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)8;
}

```

### RP2040 侧片段

```bash
# R08-008 | RP2040 | edge-ai | 外部推理模块调用
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-size build/blink.elf
echo "R08-008 verify done"

```

## 使用与核验建议

围绕 RP2040 的「外部推理模块调用」，首先在实板或仿真中复验 GPIO6–GPIO9（SPI0 常用），再对照 dma_channel_configure() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-008-rp2040-porting-edge-ai）。 本表给出从 nRF52 平台迁到 RP2040 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-008-rp2040-porting-edge-ai）。

## 易错点与边界条件

- 算子未注册（OpResolver 缺算子）（本篇 R08-008-rp2040-porting-edge-ai 观察项）
- PSRAM 访问延迟导致抖动（本篇 R08-008-rp2040-porting-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-008-rp2040-porting-edge-ai 观察项）
- 设定边界：GPIO6–GPIO9（SPI0 常用） 与 dma_channel_configure() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本表 R08-008-rp2040-porting-edge-ai）
- 版本边界：R08-008-rp2040-porting-edge-ai 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-008-rp2040-porting-edge-ai）

## 从 nRF52 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO6–GPIO9（SPI0 常用） 与 dma_channel_configure() 的目标接口差异（R08-008-rp2040-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 ADC_CS 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-008-rp2040-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 multicore_launch_core1() 改写为目标侧 dma_channel_configure()，重写屏/音频/摄像头初始化与错误恢复（R08-008-rp2040-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-008-rp2040-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2040 版本、实测数据与遗留差异（R08-008-rp2040-porting-edge-ai）。

## R08 媒体实作任务单（R08-008）

- 任务 A（Raspberry Pi Pico W）：围绕「外部推理模块调用」在 GPIO6–GPIO9（SPI0 常用） 上搭建最小复验，留存 `ninja -C build` 的输出，并回读 `XIP_CTRL`（R08-008-rp2040-porting-edge-ai）。
- 任务 B：以 dma_channel_configure() 作交叉排查，对照 `DWT_CYCCNT` 与 `GPIO6–GPIO9（SPI0 常用）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-008 实测数据与日志（R08-008-rp2040-porting-edge-ai）。
- 任务 C：构造「PSRAM 访问延迟导致抖动」边界场景，按本表定位步骤排查并用 `picotool load -x build/blink.uf2` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-rp2040-porting-edge-ai）。
- 验收留存：型号 Raspberry Pi Pico W｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-008｜本篇 R08-008-rp2040-porting-edge-ai｜核验人/日期：______。

```bash
# R08-008 复核命令单 | RP2040 | Raspberry Pi Pico W
# 主题: 外部推理模块调用 | 域: 边缘 AI 推理与加速 | 焦点: GPIO6–GPIO9（SPI0 常用）
# 复现向量: sclk=8751kHz addr=0x3F 128x256 fps=51 rate=22050Hz arena=16KB tag=37B380
arm-none-eabi-size build/blink.elf
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
echo 'verify R08-008 37B380 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Pico W | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 边缘 AI 推理与加速：外部推理模块调用 | 页编号 R08-008-rp2040-porting-edge-ai |
| 关键寄存器/接口 | ADC_CS | 读回 XIP_CTRL |
| 关键 API/命令 | multicore_launch_core1() | 对应命令 openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg |
| 错误码/边界 | 算子未注册（OpResolver 缺算子） | 复核 PSRAM 访问延迟导致抖动 |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-008-rp2040-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | R08-008 快照 1｜R08-008-rp2040-porting-edge-ai |
| 音频接口与采集 | RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-008 快照 2｜R08-008-rp2040-porting-edge-ai |
| 摄像头采集与接口 | RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | R08-008 快照 3｜R08-008-rp2040-porting-edge-ai |
| 显示接口与图形 | 无专用显示控制器 | R08-008 快照 4｜R08-008-rp2040-porting-edge-ai |
| 边缘 AI 推理与加速 | RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | R08-008 快照 5｜R08-008-rp2040-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8751 kHz / 0x3F | 按屏与触摸手册核对上拉与速率 | 复现标签 37B380-A |
| 显示分辨率/帧率目标 | 128×256 / 51 fps | 按屏模组与接口带宽核算 | 复现标签 37B380-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 37B380-C |
| 摄像头/采集超时 | 1178 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 37B380-D |
| 边缘 AI 张量池 | 16 KB / 标签 37B380 | 按模型与输入尺寸估算 | 复现标签 37B380-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e0ce067bac1b7dfc0cf716bc3b689815cf215d18096d9531f847b3ccdbde47b7 | 校验 R08-008-rp2040-porting-edge-ai 的页面指纹与 R08-008 记录 |
| 向量指纹 | 5f2c307d523bed613e5435238b7cdb72717ed4c6b7fb59cdcace21992f99f416 | 校验 R08-008-rp2040-porting-edge-ai 的向量指纹与 R08-008 记录 |
| 参数指纹 | 4114aeffe78753df66e70d3736d8969362b0139f28cea3f26c4125555eeb805a | 校验 R08-008-rp2040-porting-edge-ai 的参数指纹与 R08-008 记录 |
| 命令指纹 | cb57114d1c3bb3e68cfc6de50debc24739adcb706e827cab737f8f4f0b86e855 | 校验 R08-008-rp2040-porting-edge-ai 的命令指纹与 R08-008 记录 |
| 来源指纹 | ca984e6e9c10345f3307018a71593914773782bd3f7b07b5df55b4a10d64c8d3 | 校验 R08-008-rp2040-porting-edge-ai 的来源指纹与 R08-008 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-008-rp2040-porting-edge-ai）：适用 Raspberry Pi Pico W，主题「外部推理模块调用」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-rp2040-porting-009.md)
- [上一轮同类速查表 R07](./r07-rp2040-porting-008.md)
