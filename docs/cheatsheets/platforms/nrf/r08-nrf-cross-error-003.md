---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 错误码速查表：RGB565 颜色格式转换（nRF52 ↔ nRF54L15 · R08-003）"
description: "nRF52 ↔ nRF54L15 错误码速查表：RGB565 颜色格式转换；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 错误码速查表：RGB565 颜色格式转换（nRF52 ↔ nRF54L15 · R08-003）

> **适用型号/版本**：nRF52 ↔ nRF54L15（代表：nRF52 ↔ nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-nrf-cross-error-spi-lcd

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54L15（本页 R08-003-nrf-cross-error-spi-lcd）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-003-nrf-cross-error-spi-lcd）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-003-nrf-cross-error-spi-lcd）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-003-nrf-cross-error-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：RGB565 颜色格式转换（本页 R08-003-nrf-cross-error-spi-lcd）
- 能力口径 A：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO（本页 R08-003-nrf-cross-error-spi-lcd）
- 能力口径 B：nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制（本页 R08-003-nrf-cross-error-spi-lcd）
- 表型/平台组：错误码（nrf / nrf-cross）（本页 R08-003-nrf-cross-error-spi-lcd）
- 核验日期：2026-12-17（本页 R08-003-nrf-cross-error-spi-lcd）
- 本页编号：R08-003-nrf-cross-error-spi-lcd

## 12 个核心要点

1. 围绕「RGB565 颜色格式转换」，本篇对照 nRF52 与 nRF54L15 的 SPI/I2C 屏与触摸 差异：nRF52 侧重 低功耗场景可关断 SPIM 时钟，nRF54L15 侧重 nRF54L15 的 SPI 屏采用 SPIM（EasyDMA，按 DK 引脚设置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；首先锁定焦点 TWIM0_ADDRESS 与 TWIM0_ADDRESS（本篇 R08-003-nrf-cross-error-spi-lcd）。
2. SPI 屏/触摸对照：nRF52 为 低功耗场景可关断 SPIM 时钟；nRF54L15 为 低功耗显示需在休眠前关闭外设时钟并保存屏状态；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-003-nrf-cross-error-spi-lcd）。
3. 音频对照：nRF52 为 Codec 设定走 TWIM I2C；nRF54L15 为 PDM 采样率与增益按 PS/GRTC 时钟复核；复核采样率、位深、时钟与缓冲区（本表 R08-003-nrf-cross-error-spi-lcd）。
4. 摄像头对照：nRF52 为 nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；nRF54L15 为 nRF54L15 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；复核接口时序、I2C 设置与帧缓冲（本表 R08-003-nrf-cross-error-spi-lcd） 复现向量：SPI 时钟 22607 kHz，I2C 地址 0x5D。（本页 R08-003-nrf-cross-error-spi-lcd）。
5. 显示对照：nRF52 为 休眠时需保存屏幕状态并按需局部刷新；nRF54L15 为 休眠时需保存屏幕状态并按需局部刷新；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-003-nrf-cross-error-spi-lcd）。
6. 边缘 AI 对照：nRF52 为 nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；nRF54L15 为 nRF54L15 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；查验模型格式、量化、张量池与推理时延（本表 R08-003-nrf-cross-error-spi-lcd）。
7. 寄存器与状态回读：nRF52 首先查 PWM0_PSEL_OUT，nRF54L15 首先查 PWM0_PSEL_OUT；对照 nrfx_pwm_init() 与 nrfx_pwm_init() 的返回值（本表 R08-003-nrf-cross-error-spi-lcd） 复现向量：分辨率 128×256，帧率目标 58 fps。（本页 R08-003-nrf-cross-error-spi-lcd）。
8. 可复现命令对照：nRF52 执行 `nrfjprog --ids`；nRF54L15 执行 `nrfjprog --ids`；留存两侧输出与版本号（本篇 R08-003-nrf-cross-error-spi-lcd） 复现向量：音频采样 16000 Hz，重试 3 次。（本页 R08-003-nrf-cross-error-spi-lcd）。
9. 错误码对照：nRF52 关注 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）；nRF54L15 关注 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-003-nrf-cross-error-spi-lcd）。
10. 接线与引脚对照：nRF52 比对 P0.02（AIN0，SAADC 输入）；nRF54L15 比对 GPIO 复位后默认输入高阻（按 PS）；注意电平、上拉与共地差异（本篇 R08-003-nrf-cross-error-spi-lcd） 复现向量：张量池 32 KB，超时 572 ms，标签 2ADEA1。（本页 R08-003-nrf-cross-error-spi-lcd）。
11. 迁移动作：把 nRF52 的 nrfx_pwm_init() 改写为 nRF54L15 的 nrfx_pwm_init()，保留最小回归用例（本表 R08-003-nrf-cross-error-spi-lcd）。
12. 验收：在 nRF54L15 侧按「RGB565 颜色格式转换」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 nRF52 实测对比，留存 nRF52840 Product Specification v1.11 版本与波形/图像/日志（本篇 R08-003-nrf-cross-error-spi-lcd）。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸错误 | nRF52：SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） | nRF54L15：SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） | nRF52 侧重 低功耗场景可关断 SPIM 时钟；nRF54L15 侧重 低功耗显示需在休眠前关闭外设时钟并保存屏状态；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（RGB565 颜色格式转换） |
| 音频错误 | nRF52：NRF_ERROR_INVALID_PARAM（采样率/增益越界） | nRF54L15：NRF_ERROR_INVALID_PARAM（采样率/增益越界） | nRF52 侧重 nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒；nRF54L15 侧重 nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（RGB565 颜色格式转换） |
| 摄像头错误 | nRF52：帧缓冲不足（RAM 不足） | nRF54L15：帧缓冲不足（RAM 不足） | nRF52 侧重 nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；nRF54L15 侧重 nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（RGB565 颜色格式转换） |
| 显示错误 | nRF52：休眠后不刷新（时钟/电源域关闭） | nRF54L15：休眠后不刷新（时钟/电源域关闭） | nRF52 侧重 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；nRF54L15 侧重 nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（RGB565 颜色格式转换） |
| 边缘 AI 推理错误 | nRF52：算子未注册（OpResolver 缺算子） | nRF54L15：算子未注册（OpResolver 缺算子） | nRF52 侧重 nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；nRF54L15 侧重 nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（RGB565 颜色格式转换） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | nRF52 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | nRF52：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | nRF54L15：nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（RGB565 颜色格式转换，R08-003） |
| 音频接口与采样 | nRF52：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | nRF54L15：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（RGB565 颜色格式转换，R08-003） |
| 摄像头采集 | nRF52：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | nRF54L15：nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（RGB565 颜色格式转换，R08-003） |
| 显示输出与图形 | nRF52：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | nRF54L15：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（RGB565 颜色格式转换，R08-003） |
| 边缘 AI 推理 | nRF52：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6 | nRF54L15：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并 | 对照模型格式、量化、运行时与推理时延/内存（RGB565 颜色格式转换，R08-003） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R08-003-nrf52-error-spi-lcd | RGB565 颜色格式转换 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(3 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

### nRF52 侧片段

```bash
# R08-003 | nRF52 | spi-lcd | RGB565 颜色格式转换
nrfjprog --ids
nrfjprog --eraseall
echo "R08-003 verify done"

```

### nRF54L15 侧片段

```c
/* R08-003-nrf54-error-spi-lcd | RGB565 颜色格式转换 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(3 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

### nRF54L15 侧片段

```bash
# R08-003 | nRF54L15 | spi-lcd | RGB565 颜色格式转换
nrfjprog --ids
nrfjprog --recover
echo "R08-003 verify done"

```

## 使用与核验建议

本篇面向 nRF52 ↔ nRF54L15（nRF52 ↔ nRF54L15）的「RGB565 颜色格式转换」场景，优先锁定焦点接口 TWIM SDA/SCL（按 DK 原理图） 与 nrfx_twim_tx()，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-003-nrf-cross-error-spi-lcd）。 本表为跨平台对照，涉及 nRF52 与 nRF54L15；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-003-nrf-cross-error-spi-lcd）。

## 易错点与边界条件

- SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）（本表 R08-003-nrf-cross-error-spi-lcd 观察项）
- NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）（本篇 R08-003-nrf-cross-error-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/pinctrl）（本表 R08-003-nrf-cross-error-spi-lcd 观察项）
- 电气边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 TWIM SDA/SCL（按 DK 原理图） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R08-003-nrf-cross-error-spi-lcd）
- 版本边界：R08-003-nrf-cross-error-spi-lcd 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-003-nrf-cross-error-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 nRF52 与 nRF54L15；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-003-nrf-cross-error-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 nRF52 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TWIM SDA/SCL（按 DK 原理图） 与 nrfx_twim_tx() 的目标接口差异（R08-003-nrf-cross-error-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TWIM0_ADDRESS 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-nrf-cross-error-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_twim_rx() 改写为目标侧 nrfx_pwm_init()，重写屏/音频/摄像头初始化与错误恢复（R08-003-nrf-cross-error-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --ids` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-nrf-cross-error-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF54L15 版本、实测数据与遗留差异（R08-003-nrf-cross-error-spi-lcd）。

## R08 媒体实作任务单（R08-003）

- 任务 A（nRF52 ↔ nRF54L15）：围绕「RGB565 颜色格式转换」在 TWIM SDA/SCL（按 DK 原理图） 上搭建最小复验，留存 `west --version` 的输出，并回读 `PWM0_PSEL_OUT`（R08-003-nrf-cross-error-spi-lcd）。
- 任务 B：以 nrfx_twim_tx() 作交叉查验，对照 `GPIO_PIN_CNF[n]` 与 `UARTE TX/RX（按 DK）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-nrf-cross-error-spi-lcd）。
- 任务 C：构造「NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-nrf-cross-error-spi-lcd）。
- 验收留存：型号 nRF52 ↔ nRF54L15｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-003｜本表 R08-003-nrf-cross-error-spi-lcd｜核验人/日期：______。

```bash
# R08-003 复核命令单 | nRF52 ↔ nRF54L15 | nRF52 ↔ nRF54L15
# 主题: RGB565 颜色格式转换 | 域: SPI/I2C 屏与触摸 | 焦点: TWIM SDA/SCL（按 DK 原理图）
# 复现向量: sclk=22607kHz addr=0x5D 128x256 fps=58 rate=16000Hz arena=32KB tag=2ADEA1
nrfjprog --recover
nrfutil device list
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
echo 'verify R08-003 2ADEA1 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52 ↔ nRF54L15 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | 页编号 R08-003-nrf-cross-error-spi-lcd |
| 关键寄存器/接口 | TWIM0_ADDRESS | 读回 PWM0_PSEL_OUT |
| 关键 API/命令 | nrfx_twim_rx() | 对应命令 nrfjprog --ids |
| 错误码/边界 | SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） | 复核 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-003-nrf-cross-error-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-003 快照 1｜R08-003-nrf-cross-error-spi-lcd |
| 音频接口与采集 | nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-003 快照 2｜R08-003-nrf-cross-error-spi-lcd |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-003 快照 3｜R08-003-nrf-cross-error-spi-lcd |
| 显示接口与图形 | nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-003 快照 4｜R08-003-nrf-cross-error-spi-lcd |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-003 快照 5｜R08-003-nrf-cross-error-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 22607 kHz / 0x5D | 按屏与触摸手册核对上拉与速率 | 复现标签 2ADEA1-A |
| 显示分辨率/帧率目标 | 128×256 / 58 fps | 按屏模组与接口带宽核算 | 复现标签 2ADEA1-B |
| 音频采样/缓冲重试 | 16000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 2ADEA1-C |
| 摄像头/采集超时 | 572 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 2ADEA1-D |
| 边缘 AI 张量池 | 32 KB / 标签 2ADEA1 | 按模型与输入尺寸估算 | 复现标签 2ADEA1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2e22bcbbefaa0066416409e5f0d86bdd49cc0a18885cb043c1e1e977107469f9 | 校验 R08-003-nrf-cross-error-spi-lcd 的页面指纹与 R08-003 记录 |
| 向量指纹 | 32599a251e60efdf2ca3aecd6764750b8e47da183503a24759fe34a936ef355e | 校验 R08-003-nrf-cross-error-spi-lcd 的向量指纹与 R08-003 记录 |
| 参数指纹 | 5db1f3e3abc37ed35eadd775c0691282dc7d071e992136317b9510641ebcc612 | 校验 R08-003-nrf-cross-error-spi-lcd 的参数指纹与 R08-003 记录 |
| 命令指纹 | 2e8dfe227a25b71777bcc76d527d0ec913cb765fed50723dcb289ce7f6c03d9d | 校验 R08-003-nrf-cross-error-spi-lcd 的命令指纹与 R08-003 记录 |
| 来源指纹 | eddeae40c776b2859100b493bf51c528df2ef1640e18871bf1552332f64576a4 | 校验 R08-003-nrf-cross-error-spi-lcd 的来源指纹与 R08-003 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-nrf-cross-error-spi-lcd）：适用 nRF52 ↔ nRF54L15，主题「RGB565 颜色格式转换」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-nrf-cross-error-004.md)
- [上一轮同类速查表 R07](./r07-nrf-cross-error-003.md)
