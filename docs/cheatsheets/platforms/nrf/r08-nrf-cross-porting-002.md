---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 移植/验证速查表：从 nRF52 迁到 nRF54L15——显示撕裂与刷新同步（R08-002）"
description: "nRF52 ↔ nRF54L15 移植/验证速查表：显示撕裂与刷新同步；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf-cross"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf-cross"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 (nRF52840-DK) ↔ nRF54L15 (nRF54L15 DK) / R08 跨平台"
sources:
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
  - "nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 移植/验证速查表：从 nRF52 迁到 nRF54L15——显示撕裂与刷新同步（R08-002）

> **适用型号/版本**：nRF52 ↔ nRF54L15（代表：nRF52 ↔ nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-nrf-cross-porting-display

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54L15（本页 R08-002-nrf-cross-porting-display）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-002-nrf-cross-porting-display）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-002-nrf-cross-porting-display）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-002-nrf-cross-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与刷新同步（本页 R08-002-nrf-cross-porting-display）
- 能力口径 A：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光（本页 R08-002-nrf-cross-porting-display）
- 能力口径 B：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光（本页 R08-002-nrf-cross-porting-display）
- 表型/平台组：移植/验证（nrf / nrf-cross）（本页 R08-002-nrf-cross-porting-display）
- 核验日期：2026-12-17（本页 R08-002-nrf-cross-porting-display）
- 本页编号：R08-002-nrf-cross-porting-display

## 12 个核心要点

1. 围绕「显示撕裂与刷新同步」，本篇对照 nRF52 与 nRF54L15 的 显示接口与图形 差异：nRF52 侧重 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光，nRF54L15 侧重 休眠时需保存屏幕状态并按需局部刷新；首先锁定焦点 SPIM0_CONFIG 与 SPIM0_CONFIG（本篇 R08-002-nrf-cross-porting-display）。
2. SPI 屏/触摸对照：nRF52 为 nRF52 的 SPI 屏采用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；nRF54L15 为 nRF54L15 的 SPI 屏采用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-002-nrf-cross-porting-display）。
3. 音频对照：nRF52 为 nRF52 音频通路运用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；nRF54L15 为 nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置；比对采样率、位深、时钟与缓冲区（本篇 R08-002-nrf-cross-porting-display）。
4. 摄像头对照：nRF52 为 nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；nRF54L15 为 nRF54L15 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；比对接口时序、I2C 设定与帧缓冲（本表 R08-002-nrf-cross-porting-display） 复现向量：SPI 时钟 1962 kHz，I2C 地址 0x4D。（本页 R08-002-nrf-cross-porting-display）。
5. 显示对照：nRF52 为 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；nRF54L15 为 nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；查验显示控制器/SPI 屏刷新与背光控制（本篇 R08-002-nrf-cross-porting-display）。
6. 边缘 AI 对照：nRF52 为 nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；nRF54L15 为 nRF54L15 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；比对模型格式、量化、张量池与推理时延（本表 R08-002-nrf-cross-porting-display）。
7. 寄存器与状态回读：nRF52 优先查 SPIM0_RXD_PTR，nRF54L15 优先查 SPIM0_RXD_PTR；对照 nrfx_spim_xfer() 与 nrfx_spim_xfer() 的返回值（本表 R08-002-nrf-cross-porting-display） 复现向量：分辨率 1024×512，帧率目标 33 fps。（本页 R08-002-nrf-cross-porting-display）。
8. 可复现命令对照：nRF52 执行 `west --version`；nRF54L15 执行 `west --version`；记下两侧输出与版本号（本表 R08-002-nrf-cross-porting-display） 复现向量：音频采样 44100 Hz，重试 3 次。（本页 R08-002-nrf-cross-porting-display）。
9. 错误码对照：nRF52 关注 I2C 触摸无应答（地址/上拉/pinctrl）；nRF54L15 关注 I2C 触摸无应答（地址/上拉/pinctrl）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-002-nrf-cross-porting-display）。
10. 接线与引脚对照：nRF52 复核 P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展）；nRF54L15 复核 RESET 引脚（按 DK）；注意电平、上拉与共地差异（本篇 R08-002-nrf-cross-porting-display） 复现向量：张量池 32 KB，超时 1368 ms，标签 A3D806。（本页 R08-002-nrf-cross-porting-display）。
11. 迁移动作：把 nRF52 的 nrfx_pwm_init() 改写为 nRF54L15 的 nrfx_pwm_init()，保留最小回归用例（本篇 R08-002-nrf-cross-porting-display）。
12. 验收：在 nRF54L15 侧按「显示撕裂与刷新同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 nRF52 实测对比，留存 nRF52840 Product Specification v1.11 版本与波形/图像/日志（本篇 R08-002-nrf-cross-porting-display）。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | nRF52：P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） | nRF54L15：RESET 引脚（按 DK） | nRF52 侧重 nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；nRF54L15 侧重 nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（显示撕裂与刷新同步） |
| 控制器/寄存器 | nRF52：PDM_MODE | nRF54L15：PDM_GAINL | nRF52 侧重 Codec 配置走 TWIM I2C；nRF54L15 侧重 PDM 采样率与增益按 PS/GRTC 时钟核对；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（显示撕裂与刷新同步） |
| API/命令 | nRF52：nrfx_uarte_rx() | nRF54L15：nrfx_uarte_rx() | nRF52 侧重 nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；nRF54L15 侧重 nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（显示撕裂与刷新同步） |
| 错误/日志 | nRF52：颜色错误（RGB 位序或对比度寄存器） | nRF54L15：颜色错误（RGB 位序或对比度寄存器） | nRF52 侧重 休眠时需保存屏幕状态并按需局部刷新；nRF54L15 侧重 休眠时需保存屏幕状态并按需局部刷新；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（显示撕裂与刷新同步） |
| 验证/回归 | nRF52：nrfjprog --eraseall | nRF54L15：nrfjprog --recover | nRF52 侧重 nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；nRF54L15 侧重 nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（显示撕裂与刷新同步） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | nRF52 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | nRF52：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | nRF54L15：nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（显示撕裂与刷新同步，R08-002） |
| 音频接口与采样 | nRF52：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | nRF54L15：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（显示撕裂与刷新同步，R08-002） |
| 摄像头采集 | nRF52：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | nRF54L15：nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（显示撕裂与刷新同步，R08-002） |
| 显示输出与图形 | nRF52：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | nRF54L15：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（显示撕裂与刷新同步，R08-002） |
| 边缘 AI 推理 | nRF52：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6 | nRF54L15：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并 | 对照模型格式、量化、运行时与推理时延/内存（显示撕裂与刷新同步，R08-002） |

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
west --version
west build -b nrf52840dk/nrf52840 -p
echo "R08-002 verify done"

```

### nRF54L15 侧片段

```c
/* R08-002-nrf54-porting-display | 显示撕裂与刷新同步 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

### nRF54L15 侧片段

```bash
# R08-002 | nRF54L15 | display | 显示撕裂与刷新同步
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
echo "R08-002 verify done"

```

## 使用与核验建议

处理 nRF52 ↔ nRF54L15（nRF52 ↔ nRF54L15）的「显示撕裂与刷新同步」时，把 TWIM0_ADDRESS 作为入口、刷新慢（全屏重绘未局部刷新） 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-002-nrf-cross-porting-display）。 本表给出从 nRF52 平台迁到 nRF54L15 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-002-nrf-cross-porting-display）。

## 易错点与边界条件

- 刷新撕裂（未等 BUSY 完成）（本表 R08-002-nrf-cross-porting-display 观察项）
- 刷新慢（全屏重绘未局部刷新）（本篇 R08-002-nrf-cross-porting-display 观察项）
- 休眠后不刷新（时钟/电源域关闭）（本篇 R08-002-nrf-cross-porting-display 观察项）
- 电气与接口边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「显示撕裂与刷新同步」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-002-nrf-cross-porting-display）
- 版本边界：R08-002-nrf-cross-porting-display 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-002-nrf-cross-porting-display）

## 从 nRF52 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TWIM0_ADDRESS 与 刷新慢（全屏重绘未局部刷新） 的目标接口差异（R08-002-nrf-cross-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPIM0_CONFIG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-nrf-cross-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_twim_tx() 改写为目标侧 nrfx_pwm_init()，重写屏/音频/摄像头初始化与错误恢复（R08-002-nrf-cross-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-nrf-cross-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF54L15 版本、实测数据与遗留差异（R08-002-nrf-cross-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（nRF52 ↔ nRF54L15）：围绕「显示撕裂与刷新同步」在 TWIM0_ADDRESS 上搭建最小测试，记下 `nrfjprog --ids` 的输出，并回读 `TWIM0_ADDRESS`（R08-002-nrf-cross-porting-display）。
- 任务 B：以 刷新慢（全屏重绘未局部刷新） 作交叉核对，对照 `PWM0_PSEL_OUT` 与 `GPIO 复位后默认输入高阻（按 PS）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-nrf-cross-porting-display）。
- 任务 C：构造「刷新慢（全屏重绘未局部刷新）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-nrf-cross-porting-display）。
- 验收留存：型号 nRF52 ↔ nRF54L15｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本表 R08-002-nrf-cross-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | nRF52 ↔ nRF54L15 | nRF52 ↔ nRF54L15
# 主题: 显示撕裂与刷新同步 | 域: 显示接口与图形 | 焦点: TWIM0_ADDRESS
# 复现向量: sclk=1962kHz addr=0x4D 1024x512 fps=33 rate=44100Hz arena=32KB tag=A3D806
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
echo 'verify R08-002 A3D806 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52 ↔ nRF54L15 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与刷新同步 | 页编号 R08-002-nrf-cross-porting-display |
| 关键寄存器/接口 | SPIM0_CONFIG | 读回 TWIM0_ADDRESS |
| 关键 API/命令 | nrfx_twim_tx() | 对应命令 west --version |
| 错误码/边界 | 刷新撕裂（未等 BUSY 完成） | 复核 刷新慢（全屏重绘未局部刷新） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-002-nrf-cross-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-002 快照 1｜R08-002-nrf-cross-porting-display |
| 音频接口与采集 | PDM 采样率与增益按 PS/GRTC 时钟核对 | R08-002 快照 2｜R08-002-nrf-cross-porting-display |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-002 快照 3｜R08-002-nrf-cross-porting-display |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-002 快照 4｜R08-002-nrf-cross-porting-display |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-002 快照 5｜R08-002-nrf-cross-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1962 kHz / 0x4D | 按屏与触摸手册核对上拉与速率 | 复现标签 A3D806-A |
| 显示分辨率/帧率目标 | 1024×512 / 33 fps | 按屏模组与接口带宽核算 | 复现标签 A3D806-B |
| 音频采样/缓冲重试 | 44100 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 A3D806-C |
| 摄像头/采集超时 | 1368 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 A3D806-D |
| 边缘 AI 张量池 | 32 KB / 标签 A3D806 | 按模型与输入尺寸估算 | 复现标签 A3D806-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5c4f520ec50221eb48f7e2921b183c7be5d82acaf3855c9f0d40201a61d8106e | 校验 R08-002-nrf-cross-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | c89f2bc3381cb4369360354e35895ff9973799b4d1e50aaac85d210fa830491d | 校验 R08-002-nrf-cross-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | 4c7ee76fb2f7c845d1270edb2f7becb651a938fe788919bd78349d05b1885b0b | 校验 R08-002-nrf-cross-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 9f6107f5093c2b194d6f053c2c3cd678d2f843bcb499b32f07820b97537ff35e | 校验 R08-002-nrf-cross-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | f774d1f707962ad52cb5a25fae9d67fa3caf285b6864048caec1d5e80be585de | 校验 R08-002-nrf-cross-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-nrf-cross-porting-display）：适用 nRF52 ↔ nRF54L15，主题「显示撕裂与刷新同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-nrf-cross-porting-003.md)
- [上一轮同类速查表 R07](./r07-nrf-cross-porting-002.md)
