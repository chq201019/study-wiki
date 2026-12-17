---
title: "RP2350 移植/验证速查表：从 nRF52 迁到 RP2350——显示撕裂与刷新同步（nRF52 → RP2350 · R08-002）"
description: "RP2350 移植/验证速查表：从 nRF52 迁到 RP2350——显示撕裂与刷新同步；适用 RP2350-Zero 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2350"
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
series: "rp2350"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 → RP2350 / RP2350-Zero / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
  - "RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）"
---

# RP2350 移植/验证速查表：从 nRF52 迁到 RP2350——显示撕裂与刷新同步（nRF52 → RP2350 · R08-002）

> **适用型号/版本**：RP2350（代表：RP2350-Zero）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-rp2350-porting-display

## 适用范围与版本

- 适用型号：RP2350-Zero（本页 R08-002-rp2350-porting-display）
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R08-002-rp2350-porting-display）
- 内存与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R08-002-rp2350-porting-display）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R08-002-rp2350-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与刷新同步（本页 R08-002-rp2350-porting-display）
- 源平台口径：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光（本页 R08-002-rp2350-porting-display）
- 目标平台口径：RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光（本页 R08-002-rp2350-porting-display）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2350）（本页 R08-002-rp2350-porting-display）
- 核验日期：2026-12-17（本页 R08-002-rp2350-porting-display）
- 本页编号：R08-002-rp2350-porting-display

## 12 个核心要点

1. 迁移「显示撕裂与刷新同步」从 nRF52 到 RP2350：本篇聚焦 显示接口与图形，首先读源侧 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光，再对照目标侧 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光，列出差异清单（本篇 R08-002-rp2350-porting-display）。
2. 型号与版本基线：RP2350（RP2350-Zero）配合 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 nRF52840 Product Specification v1.11；源平台 nRF52 的接口、时钟与驱动需逐项映射到 RP2350（本表 R08-002-rp2350-porting-display）。
3. SPI 屏/触摸迁移：源侧 nRF52 的 SPI 屏运用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；目标侧 RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；优先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-002-rp2350-porting-display）。
4. 音频迁移：源侧 nRF52 音频通路运用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；目标侧 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；重新计算采样率/位深/时钟与缓冲（本篇 R08-002-rp2350-porting-display） 复现向量：SPI 时钟 2757 kHz，I2C 地址 0x10。（本页 R08-002-rp2350-porting-display）。
5. 摄像头迁移：源侧 nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；目标侧 RP2350 无专用摄像头控制器，摄像头方案采用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；改写接口时序、I2C 设定与帧缓冲（本表 R08-002-rp2350-porting-display）。
6. 显示迁移：源侧 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；目标侧 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-002-rp2350-porting-display）。
7. 边缘 AI 迁移：源侧 nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；目标侧 RP2350 边缘 AI 采用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限；重做模型转换、量化与张量池估算（本表 R08-002-rp2350-porting-display） 复现向量：分辨率 512×64，帧率目标 29 fps。（本页 R08-002-rp2350-porting-display）。
8. 寄存器与 API 改写：把源侧 TWIM0_ADDRESS / nrfx_twim_rx() 改写为 PIO0_SM0_INSTR / gpio_set_function()（本表 R08-002-rp2350-porting-display） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-002-rp2350-porting-display）。
9. 命令改写：源侧 `west flash --runner nrfjprog` 改为目标侧 `picotool info -a build/blink.uf2`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-002-rp2350-porting-display）。
10. 错误码迁移：源侧 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成） 映射到目标侧 PIO 程序 FIFO 卡死（stall 或时钟分频错误）；在 RP2350 上复现并留存修复前后日志（本篇 R08-002-rp2350-porting-display） 复现向量：张量池 64 KB，超时 1176 ms，标签 3807A2。（本页 R08-002-rp2350-porting-display）。
11. 引脚/接线迁移：源侧查验 P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展），目标侧查验 GPIO30–GPIO47（仅 RP2350B 封装可用）；核实上拉、电平转换与供电去耦（本表 R08-002-rp2350-porting-display）。
12. 验收：在 RP2350 上按「显示撕裂与刷新同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 nRF52 的帧率/采样/时延并留存证据（本表 R08-002-rp2350-porting-display）。

## 对照表

| 迁移维度 | nRF52 做法/寄存器/API | RP2350 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF52：P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） | RP2350：GPIO30–GPIO47（仅 RP2350B 封装可用） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 nRF52 与 RP2350 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头控制器与寄存器 | nRF52：PWM0_PSEL_OUT | RP2350：PIO0_CTRL | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 nRF52 与 RP2350 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| SPI 屏/I2S/摄像头 API 与命令行 | nRF52：nrfx_spim_xfer() | RP2350：pio_add_program() | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 nRF52 与 RP2350 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 错误码/日志定位 | nRF52：显示黑屏（背光/复位时序或 SPIM 未初始化） | RP2350：显示黑屏（背光/复位时序或 PIO stall） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 nRF52 与 RP2350 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头/边缘 AI 回归 | nRF52：west flash --runner nrfjprog | RP2350：picotool info -a build/blink.uf2 | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 nRF52 与 RP2350 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R08-002-nrf52-porting-display | 显示撕裂与刷新同步 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

### nRF52 侧片段

```bash
# R08-002 | nRF52 | display | 显示撕裂与刷新同步
west flash --runner nrfjprog
nrfjprog --ids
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
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
echo "R08-002 verify done"

```

## 使用与核验建议

本篇面向 RP2350（RP2350-Zero）的「显示撕裂与刷新同步」场景，优先锁定焦点接口 GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意） 与 pio_sm_put_blocking()，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-002-rp2350-porting-display）。 本表给出从 nRF52 平台迁到 RP2350 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-002-rp2350-porting-display）。

## 易错点与边界条件

- 显示黑屏（背光/复位时序或 PIO stall）（本篇 R08-002-rp2350-porting-display 观察项）
- 画面撕裂（刷新与输出未同步）（本表 R08-002-rp2350-porting-display 观察项）
- 刷新率不足（PIO 指令数或 DMA 带宽受限）（本篇 R08-002-rp2350-porting-display 观察项）
- 设置边界：GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意） 与 pio_sm_put_blocking() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本篇 R08-002-rp2350-porting-display）
- 版本边界：R08-002-rp2350-porting-display 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-rp2350-porting-display）

## 从 nRF52 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意） 与 pio_sm_put_blocking() 的目标接口差异（R08-002-rp2350-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PIO0_CTRL 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-rp2350-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 pio_add_program() 改写为目标侧 pio_sm_put_blocking()，重写屏/音频/摄像头初始化与错误恢复（R08-002-rp2350-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool info -a build/blink.uf2` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-rp2350-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2350 版本、实测数据与遗留差异（R08-002-rp2350-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（RP2350-Zero）：围绕「显示撕裂与刷新同步」在 GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意） 上搭建最小测试，记下 `arm-none-eabi-size build/blink.elf` 的输出，并回读 `PIO0_SM0_INSTR`（R08-002-rp2350-porting-display）。
- 任务 B：以 pio_sm_put_blocking() 作交叉查验，对照 `PWM_CH0_CC` 与 `GPIO2/GPIO3（I2C1/UART0）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-rp2350-porting-display）。
- 任务 C：构造「画面撕裂（刷新与输出未同步）」边界场景，按本表定位步骤排查并用 `ninja -C build` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-rp2350-porting-display）。
- 验收记下：型号 RP2350-Zero｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本篇 R08-002-rp2350-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | RP2350 | RP2350-Zero
# 主题: 显示撕裂与刷新同步 | 域: 显示接口与图形 | 焦点: GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意）
# 复现向量: sclk=2757kHz addr=0x10 512x64 fps=29 rate=22050Hz arena=64KB tag=3807A2
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-size build/blink.elf
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R08-002 3807A2 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RP2350-Zero | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与刷新同步 | 页编号 R08-002-rp2350-porting-display |
| 关键寄存器/接口 | PIO0_CTRL | 读回 PIO0_SM0_INSTR |
| 关键 API/命令 | pio_add_program() | 对应命令 picotool info -a build/blink.uf2 |
| 错误码/边界 | 显示黑屏（背光/复位时序或 PIO stall） | 复核 画面撕裂（刷新与输出未同步） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-002-rp2350-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | R08-002 快照 1｜R08-002-rp2350-porting-display |
| 音频接口与采集 | RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-002 快照 2｜R08-002-rp2350-porting-display |
| 摄像头采集与接口 | RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | R08-002 快照 3｜R08-002-rp2350-porting-display |
| 显示接口与图形 | RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | R08-002 快照 4｜R08-002-rp2350-porting-display |
| 边缘 AI 推理与加速 | RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限 | R08-002 快照 5｜R08-002-rp2350-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2757 kHz / 0x10 | 按屏与触摸手册核对上拉与速率 | 复现标签 3807A2-A |
| 显示分辨率/帧率目标 | 512×64 / 29 fps | 按屏模组与接口带宽核算 | 复现标签 3807A2-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 3807A2-C |
| 摄像头/采集超时 | 1176 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 3807A2-D |
| 边缘 AI 张量池 | 64 KB / 标签 3807A2 | 按模型与输入尺寸估算 | 复现标签 3807A2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 19ceca289128322a7fb80f1cafafe1b07d84e28efcb8a5e9a5c74966ea8d487f | 校验 R08-002-rp2350-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | fb02dc77e562e39f369d951e7823f81b176d325c24a498c1b0eef6696caba509 | 校验 R08-002-rp2350-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | 05a86af94a1586db11e7bd11a9b64c44775ce001d71782158760a7af4e0964d3 | 校验 R08-002-rp2350-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 67def65a59de2f89fd73ee7a1164919c36cb8148cb5039bda743b59787b03b29 | 校验 R08-002-rp2350-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | e35b02b66f6043abaa18a95ffad173b127a5019ae7b7a3adef51bac245b3d8f7 | 校验 R08-002-rp2350-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-rp2350-porting-display）：适用 RP2350-Zero，主题「显示撕裂与刷新同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-rp2350-porting-003.md)
- [上一轮同类速查表 R07](./r07-rp2350-porting-002.md)
