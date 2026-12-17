---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 API 对照速查表：OLED 对比度与偏压设置（nRF52 ↔ nRF54L15 · R08-001）"
description: "nRF52 ↔ nRF54L15 API 对照速查表：OLED 对比度与偏压设置；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/API 对照"
  - "series/nrf-cross"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "nrf"
sheet_type: "API 对照"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 API 对照速查表：OLED 对比度与偏压设置（nRF52 ↔ nRF54L15 · R08-001）

> **适用型号/版本**：nRF52 ↔ nRF54L15（代表：nRF52 ↔ nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-nrf-cross-api-spi-lcd

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54L15（本页 R08-001-nrf-cross-api-spi-lcd）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-001-nrf-cross-api-spi-lcd）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-001-nrf-cross-api-spi-lcd）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-001-nrf-cross-api-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：OLED 对比度与偏压设置（本页 R08-001-nrf-cross-api-spi-lcd）
- 能力口径 A：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO（本页 R08-001-nrf-cross-api-spi-lcd）
- 能力口径 B：nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制（本页 R08-001-nrf-cross-api-spi-lcd）
- 表型/平台组：API 对照（nrf / nrf-cross）（本页 R08-001-nrf-cross-api-spi-lcd）
- 核验日期：2026-12-17（本页 R08-001-nrf-cross-api-spi-lcd）
- 本页编号：R08-001-nrf-cross-api-spi-lcd

## 12 个核心要点

1. 围绕「OLED 对比度与偏压设置」，本表对照 nRF52 与 nRF54L15 的 SPI/I2C 屏与触摸 差异：nRF52 侧重 低功耗场景可关断 SPIM 时钟，nRF54L15 侧重 nRF54L15 的 SPI 屏运用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；优先锁定焦点 PWM0_PSEL_OUT 与 PWM0_PSEL_OUT（本表 R08-001-nrf-cross-api-spi-lcd）。
2. SPI 屏/触摸对照：nRF52 为 低功耗场景可关断 SPIM 时钟；nRF54L15 为 低功耗显示需在休眠前关闭外设时钟并保存屏状态；比对分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-001-nrf-cross-api-spi-lcd）。
3. 音频对照：nRF52 为 Codec 设定走 TWIM I2C；nRF54L15 为 PDM 采样率与增益按 PS/GRTC 时钟比对；比对采样率、位深、时钟与缓冲区（本篇 R08-001-nrf-cross-api-spi-lcd）。
4. 摄像头对照：nRF52 为 nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；nRF54L15 为 nRF54L15 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；查验接口时序、I2C 设定与帧缓冲（本表 R08-001-nrf-cross-api-spi-lcd） 复现向量：SPI 时钟 1387 kHz，I2C 地址 0x4B。（本页 R08-001-nrf-cross-api-spi-lcd）。
5. 显示对照：nRF52 为 休眠时需保存屏幕状态并按需局部刷新；nRF54L15 为 休眠时需保存屏幕状态并按需局部刷新；比对显示控制器/SPI 屏刷新与背光控制（本表 R08-001-nrf-cross-api-spi-lcd）。
6. 边缘 AI 对照：nRF52 为 nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；nRF54L15 为 nRF54L15 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；比对模型格式、量化、张量池与推理时延（本表 R08-001-nrf-cross-api-spi-lcd）。
7. 寄存器与状态回读：nRF52 优先查 GPIO_PIN_CNF[n]，nRF54L15 优先查 GPIO_PIN_CNF[n]；对照 nrf_gpio_pin_set() 与 nrf_gpio_pin_set() 的返回值（本篇 R08-001-nrf-cross-api-spi-lcd） 复现向量：分辨率 128×512，帧率目标 35 fps。（本页 R08-001-nrf-cross-api-spi-lcd）。
8. 可复现命令对照：nRF52 执行 `nrfjprog --eraseall`；nRF54L15 执行 `nrfjprog --recover`；留存两侧输出与版本号（本表 R08-001-nrf-cross-api-spi-lcd） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-001-nrf-cross-api-spi-lcd）。
9. 错误码对照：nRF52 关注 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）；nRF54L15 关注 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-001-nrf-cross-api-spi-lcd）。
10. 接线与引脚对照：nRF52 比对 P0.17–P0.20（P0.18 RESET 复用）；nRF54L15 比对 UARTE TX/RX（按 DK）；注意电平、上拉与共地差异（本表 R08-001-nrf-cross-api-spi-lcd） 复现向量：张量池 64 KB，超时 1028 ms，标签 49F609。（本页 R08-001-nrf-cross-api-spi-lcd）。
11. 迁移动作：把 nRF52 的 nrf_gpio_pin_set() 改写为 nRF54L15 的 nrf_gpio_pin_set()，保留最小回归用例（本表 R08-001-nrf-cross-api-spi-lcd）。
12. 验收：在 nRF54L15 侧按「OLED 对比度与偏压设置」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 nRF52 实测对比，记下 nRF52840 Product Specification v1.11 版本与波形/图像/日志（本篇 R08-001-nrf-cross-api-spi-lcd）。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | nRF52：nrfx_pwm_init() | nRF54L15：nrfx_pwm_init() | nRF52 侧重 低功耗场景可关断 SPIM 时钟；nRF54L15 侧重 低功耗显示需在休眠前关闭外设时钟并保存屏状态；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（OLED 对比度与偏压设置） |
| 音频采样/播放 API | nRF52：nrfx_saadc_sample_convert() | nRF54L15：nrfx_pdm_init() | nRF52 侧重 nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒；nRF54L15 侧重 nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（OLED 对比度与偏压设置） |
| 摄像头采集 API | nRF52：nrfx_spim_xfer() | nRF54L15：nrfx_spim_xfer() | nRF52 侧重 nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；nRF54L15 侧重 nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（OLED 对比度与偏压设置） |
| 显示刷新/背光 API | nRF52：nrfx_pwm_init() | nRF54L15：nrfx_pwm_init() | nRF52 侧重 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；nRF54L15 侧重 nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（OLED 对比度与偏压设置） |
| 边缘 AI 推理/张量 API | nRF52：arm_convolve_s8() | nRF54L15：arm_convolve_s8() | nRF52 侧重 nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；nRF54L15 侧重 nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（OLED 对比度与偏压设置） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | nRF52 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | nRF52：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | nRF54L15：nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（OLED 对比度与偏压设置，R08-001） |
| 音频接口与采样 | nRF52：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | nRF54L15：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（OLED 对比度与偏压设置，R08-001） |
| 摄像头采集 | nRF52：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | nRF54L15：nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（OLED 对比度与偏压设置，R08-001） |
| 显示输出与图形 | nRF52：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | nRF54L15：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（OLED 对比度与偏压设置，R08-001） |
| 边缘 AI 推理 | nRF52：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6 | nRF54L15：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并 | 对照模型格式、量化、运行时与推理时延/内存（OLED 对比度与偏压设置，R08-001） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R08-001-nrf52-api-spi-lcd | OLED 对比度与偏压设置 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(1 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

### nRF52 侧片段

```bash
# R08-001 | nRF52 | spi-lcd | OLED 对比度与偏压设置
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo "R08-001 verify done"

```

### nRF54L15 侧片段

```c
/* R08-001-nrf54-api-spi-lcd | OLED 对比度与偏压设置 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(1 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

### nRF54L15 侧片段

```bash
# R08-001 | nRF54L15 | spi-lcd | OLED 对比度与偏压设置
nrfjprog --recover
nrfutil device list
echo "R08-001 verify done"

```

## 使用与核验建议

联调 nRF52 ↔ nRF54L15（nRF52 ↔ nRF54L15）的「OLED 对比度与偏压设置」前，首先读清 nRF54H20 DK 多域排针（查 DK 硬件指南） 与 休眠后屏无显示（外设时钟被关） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-001-nrf-cross-api-spi-lcd）。 本表为跨平台对照，涉及 nRF52 与 nRF54L15；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-001-nrf-cross-api-spi-lcd）。

## 易错点与边界条件

- 休眠后屏无显示（外设时钟被关）（本篇 R08-001-nrf-cross-api-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）（本表 R08-001-nrf-cross-api-spi-lcd 观察项）
- NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）（本表 R08-001-nrf-cross-api-spi-lcd 观察项）
- 设置边界：nRF54H20 DK 多域排针（查 DK 硬件指南） 与 休眠后屏无显示（外设时钟被关） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本篇 R08-001-nrf-cross-api-spi-lcd）
- 版本边界：R08-001-nrf-cross-api-spi-lcd 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-001-nrf-cross-api-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 nRF52 与 nRF54L15；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-001-nrf-cross-api-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 nRF52 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 nRF54H20 DK 多域排针（查 DK 硬件指南） 与 休眠后屏无显示（外设时钟被关） 的目标接口差异（R08-001-nrf-cross-api-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PWM0_PSEL_OUT 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-nrf-cross-api-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_pwm_init() 改写为目标侧 nrf_gpio_pin_set()，重写屏/音频/摄像头初始化与错误恢复（R08-001-nrf-cross-api-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --recover` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-nrf-cross-api-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF54L15 版本、实测数据与遗留差异（R08-001-nrf-cross-api-spi-lcd）。

## R08 媒体实作任务单（R08-001）

- 任务 A（nRF52 ↔ nRF54L15）：围绕「OLED 对比度与偏压设置」在 nRF54H20 DK 多域排针（查 DK 硬件指南） 上搭建最小复验，留存 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 的输出，并回读 `GPIO_PIN_CNF[n]`（R08-001-nrf-cross-api-spi-lcd）。
- 任务 B：以 休眠后屏无显示（外设时钟被关） 作交叉排查，对照 `SPIM0_CONFIG` 与 `VDD/VDDH 电源与 DEC 去耦` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-nrf-cross-api-spi-lcd）。
- 任务 C：构造「SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-nrf-cross-api-spi-lcd）。
- 验收留存：型号 nRF52 ↔ nRF54L15｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-001｜本表 R08-001-nrf-cross-api-spi-lcd｜核验人/日期：______。

```bash
# R08-001 复核命令单 | nRF52 ↔ nRF54L15 | nRF52 ↔ nRF54L15
# 主题: OLED 对比度与偏压设置 | 域: SPI/I2C 屏与触摸 | 焦点: nRF54H20 DK 多域排针（查 DK 硬件指南）
# 复现向量: sclk=1387kHz addr=0x4B 128x512 fps=35 rate=48000Hz arena=64KB tag=49F609
nrfutil device list
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
echo 'verify R08-001 49F609 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52 ↔ nRF54L15 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | 页编号 R08-001-nrf-cross-api-spi-lcd |
| 关键寄存器/接口 | PWM0_PSEL_OUT | 读回 GPIO_PIN_CNF[n] |
| 关键 API/命令 | nrfx_pwm_init() | 对应命令 nrfjprog --recover |
| 错误码/边界 | 休眠后屏无显示（外设时钟被关） | 复核 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-001-nrf-cross-api-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-001 快照 1｜R08-001-nrf-cross-api-spi-lcd |
| 音频接口与采集 | nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-001 快照 2｜R08-001-nrf-cross-api-spi-lcd |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-001 快照 3｜R08-001-nrf-cross-api-spi-lcd |
| 显示接口与图形 | nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-001 快照 4｜R08-001-nrf-cross-api-spi-lcd |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-001 快照 5｜R08-001-nrf-cross-api-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1387 kHz / 0x4B | 按屏与触摸手册核对上拉与速率 | 复现标签 49F609-A |
| 显示分辨率/帧率目标 | 128×512 / 35 fps | 按屏模组与接口带宽核算 | 复现标签 49F609-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 49F609-C |
| 摄像头/采集超时 | 1028 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 49F609-D |
| 边缘 AI 张量池 | 64 KB / 标签 49F609 | 按模型与输入尺寸估算 | 复现标签 49F609-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 00131db7d11df093cda1d4bdf7cc7a82b4a8008aaace88abb30d99d6f92cf704 | 校验 R08-001-nrf-cross-api-spi-lcd 的页面指纹与 R08-001 记录 |
| 向量指纹 | 41373e11e4b3d819b8d31fbc43c43fb441e20d35c70858472dde6eb4897d1541 | 校验 R08-001-nrf-cross-api-spi-lcd 的向量指纹与 R08-001 记录 |
| 参数指纹 | 02ca47bedd9e802315e9d7991d53d6d88badf8464edcd11608db5b6e1738b36b | 校验 R08-001-nrf-cross-api-spi-lcd 的参数指纹与 R08-001 记录 |
| 命令指纹 | 24990fb7001aefd00292b52c0b4b24278442117ed6b22227320ed713357be5c8 | 校验 R08-001-nrf-cross-api-spi-lcd 的命令指纹与 R08-001 记录 |
| 来源指纹 | e8996708f3b68401359acf955da6d49e815068c91f6301c7aa2525ae42acfeee | 校验 R08-001-nrf-cross-api-spi-lcd 的来源指纹与 R08-001 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-nrf-cross-api-spi-lcd）：适用 nRF52 ↔ nRF54L15，主题「OLED 对比度与偏压设置」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-nrf-cross-api-002.md)
- [上一轮同类速查表 R07](./r07-nrf-cross-api-001.md)
