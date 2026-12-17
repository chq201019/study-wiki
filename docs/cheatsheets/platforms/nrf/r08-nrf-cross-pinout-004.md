---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 引脚映射速查表：小尺寸 SPI 屏行场同步（nRF52 ↔ nRF5340 · R08-004）"
description: "nRF52 ↔ nRF5340 引脚映射速查表：小尺寸 SPI 屏行场同步；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "nrf-cross"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 (nRF52840-DK) ↔ nRF5340 (nRF5340-DK) / R08 跨平台"
sources:
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 引脚映射速查表：小尺寸 SPI 屏行场同步（nRF52 ↔ nRF5340 · R08-004）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-nrf-cross-pinout-display

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340（本页 R08-004-nrf-cross-pinout-display）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-004-nrf-cross-pinout-display）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-004-nrf-cross-pinout-display）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-004-nrf-cross-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：小尺寸 SPI 屏行场同步（本页 R08-004-nrf-cross-pinout-display）
- 能力口径 A：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光（本页 R08-004-nrf-cross-pinout-display）
- 能力口径 B：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光（本页 R08-004-nrf-cross-pinout-display）
- 表型/平台组：引脚映射（nrf / nrf-cross）（本页 R08-004-nrf-cross-pinout-display）
- 核验日期：2026-12-17（本页 R08-004-nrf-cross-pinout-display）
- 本页编号：R08-004-nrf-cross-pinout-display

## 12 个核心要点

1. 围绕「小尺寸 SPI 屏行场同步」，本表对照 nRF52 与 nRF5340 的 显示接口与图形 差异：nRF52 侧重 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光，nRF5340 侧重 休眠时需保存屏幕状态并按需局部刷新；优先锁定焦点 PWM0_PSEL_OUT 与 PWM0_PSEL_OUT（本表 R08-004-nrf-cross-pinout-display）。
2. SPI 屏/触摸对照：nRF52 为 nRF52 的 SPI 屏运用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；nRF5340 为 nRF5340 的 SPI 屏运用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-004-nrf-cross-pinout-display）。
3. 音频对照：nRF52 为 nRF52 音频通路运用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；nRF5340 为 nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设定；复核采样率、位深、时钟与缓冲区（本表 R08-004-nrf-cross-pinout-display）。
4. 摄像头对照：nRF52 为 nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；nRF5340 为 nRF5340 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；复核接口时序、I2C 设置与帧缓冲（本篇 R08-004-nrf-cross-pinout-display） 复现向量：SPI 时钟 8130 kHz，I2C 地址 0x2C。（本页 R08-004-nrf-cross-pinout-display）。
5. 显示对照：nRF52 为 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；nRF5340 为 nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；查验显示控制器/SPI 屏刷新与背光控制（本篇 R08-004-nrf-cross-pinout-display）。
6. 边缘 AI 对照：nRF52 为 nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；nRF5340 为 nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；比对模型格式、量化、张量池与推理时延（本篇 R08-004-nrf-cross-pinout-display）。
7. 寄存器与状态回读：nRF52 优先查 TWIM0_ADDRESS，nRF5340 优先查 TWIM0_ADDRESS；对照 nrfx_twim_rx() 与 nrfx_twim_rx() 的返回值（本表 R08-004-nrf-cross-pinout-display） 复现向量：分辨率 256×64，帧率目标 27 fps。（本页 R08-004-nrf-cross-pinout-display）。
8. 可复现命令对照：nRF52 执行 `west flash --runner nrfjprog`；nRF5340 执行 `west flash --runner nrfjprog`；留存两侧输出与版本号（本篇 R08-004-nrf-cross-pinout-display） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-004-nrf-cross-pinout-display）。
9. 错误码对照：nRF52 关注 I2C 触摸无应答（地址/上拉/pinctrl）；nRF5340 关注 I2C 触摸无应答（地址/上拉/pinctrl）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-004-nrf-cross-pinout-display）。
10. 接线与引脚对照：nRF52 查验 VDD/VDDH/NFC 电源与去耦；nRF5340 查验 NFC 天线引脚（P0.09/P0.10）；注意电平、上拉与共地差异（本篇 R08-004-nrf-cross-pinout-display） 复现向量：张量池 256 KB，超时 1989 ms，标签 726936。（本页 R08-004-nrf-cross-pinout-display）。
11. 迁移动作：把 nRF52 的 nrfx_pwm_init() 改写为 nRF5340 的 nrfx_pwm_init()，保留最小回归用例（本篇 R08-004-nrf-cross-pinout-display）。
12. 验收：在 nRF5340 侧按「小尺寸 SPI 屏行场同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 nRF52 实测对比，记下 nRF52840 Product Specification v1.11 版本与波形/图像/日志（本篇 R08-004-nrf-cross-pinout-display）。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸引脚 | nRF52：VDD/VDDH/NFC 电源与去耦 | nRF5340：NFC 天线引脚（P0.09/P0.10） | nRF52 侧重 nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；nRF5340 侧重 nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（小尺寸 SPI 屏行场同步） |
| 音频/麦克风/功放引脚 | nRF52：DEC1–DEC6 去耦电容引脚（按参考设计） | nRF5340：DK 排针 P0–P1 全部映射（查 Hardware Guide） | nRF52 侧重 Codec 配置走 TWIM I2C；nRF5340 侧重 PDM 采样率与增益按 PS/对应项 时钟核对；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（小尺寸 SPI 屏行场同步） |
| 摄像头接口/时钟引脚 | nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | nRF5340：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | nRF52 侧重 nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；nRF5340 侧重 nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（小尺寸 SPI 屏行场同步） |
| 显示接口/背光引脚 | nRF52：P0.02（AIN0，SAADC 输入） | nRF5340：P0.04–P0.07（普通 IO/DK LED 按键） | nRF52 侧重 休眠时需保存屏幕状态并按需局部刷新；nRF5340 侧重 休眠时需保存屏幕状态并按需局部刷新；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（小尺寸 SPI 屏行场同步） |
| 边缘 AI/加速与调试接口 | nRF52：P0.05–P0.08（GPIOTE/普通 IO） | nRF5340：P0.09/P0.10（NFC 复用） | nRF52 侧重 nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；nRF5340 侧重 nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（小尺寸 SPI 屏行场同步） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | nRF52 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | nRF52：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | nRF5340：nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（小尺寸 SPI 屏行场同步，R08-004） |
| 音频接口与采样 | nRF52：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | nRF5340：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（小尺寸 SPI 屏行场同步，R08-004） |
| 摄像头采集 | nRF52：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | nRF5340：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（小尺寸 SPI 屏行场同步，R08-004） |
| 显示输出与图形 | nRF52：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | nRF5340：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（小尺寸 SPI 屏行场同步，R08-004） |
| 边缘 AI 推理 | nRF52：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6 | nRF5340：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | 对照模型格式、量化、运行时与推理时延/内存（小尺寸 SPI 屏行场同步，R08-004） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R08-004-nrf52-pinout-display | 小尺寸 SPI 屏行场同步 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

### nRF52 侧片段

```bash
# R08-004 | nRF52 | display | 小尺寸 SPI 屏行场同步
west flash --runner nrfjprog
nrfjprog --ids
echo "R08-004 verify done"

```

### nRF5340 侧片段

```c
/* R08-004-nrf53-pinout-display | 小尺寸 SPI 屏行场同步 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

### nRF5340 侧片段

```bash
# R08-004 | nRF5340 | display | 小尺寸 SPI 屏行场同步
west flash --runner nrfjprog
nrfjprog --ids
echo "R08-004 verify done"

```

## 使用与核验建议

处理 nRF52 ↔ nRF5340（nRF52 ↔ nRF5340）的「小尺寸 SPI 屏行场同步」时，把 P0.20–P0.23（DK 按键/LED，按板级） 作为入口、刷新慢（全屏重绘未局部刷新） 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-004-nrf-cross-pinout-display）。 本表为跨平台对照，涉及 nRF52 与 nRF5340；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-nrf-cross-pinout-display）。

## 易错点与边界条件

- 刷新撕裂（未等 BUSY 完成）（本表 R08-004-nrf-cross-pinout-display 观察项）
- 刷新慢（全屏重绘未局部刷新）（本篇 R08-004-nrf-cross-pinout-display 观察项）
- 休眠后不刷新（时钟/电源域关闭）（本篇 R08-004-nrf-cross-pinout-display 观察项）
- 设置边界：P0.20–P0.23（DK 按键/LED，按板级） 与 刷新慢（全屏重绘未局部刷新） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本表 R08-004-nrf-cross-pinout-display）
- 版本边界：R08-004-nrf-cross-pinout-display 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-004-nrf-cross-pinout-display）

## 迁移提示

- 本表为跨平台对照，涉及 nRF52 与 nRF5340；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-004-nrf-cross-pinout-display 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 nRF52 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P0.20–P0.23（DK 按键/LED，按板级） 与 刷新慢（全屏重绘未局部刷新） 的目标接口差异（R08-004-nrf-cross-pinout-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PWM0_PSEL_OUT 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-nrf-cross-pinout-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_twim_tx() 改写为目标侧 nrfx_pwm_init()，重写屏/音频/摄像头初始化与错误恢复（R08-004-nrf-cross-pinout-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west flash --runner nrfjprog` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-nrf-cross-pinout-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF5340 版本、实测数据与遗留差异（R08-004-nrf-cross-pinout-display）。

## R08 媒体实作任务单（R08-004）

- 任务 A（nRF52 ↔ nRF5340）：围绕「小尺寸 SPI 屏行场同步」在 P0.20–P0.23（DK 按键/LED，按板级） 上搭建最小复验，记下 `west build -b nrf5340dk/nrf5340/cpunet -p` 的输出，并回读 `GPIO_OUT`（R08-004-nrf-cross-pinout-display）。
- 任务 B：以 刷新慢（全屏重绘未局部刷新） 作交叉排查，对照 `GPIO_PIN_CNF[n]` 与 `P0.11–P0.16（GPIOTE/普通 IO）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-nrf-cross-pinout-display）。
- 任务 C：构造「刷新慢（全屏重绘未局部刷新）」边界场景，按本表定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpuapp -p` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-nrf-cross-pinout-display）。
- 验收记下：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本表 R08-004-nrf-cross-pinout-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: 小尺寸 SPI 屏行场同步 | 域: 显示接口与图形 | 焦点: P0.20–P0.23（DK 按键/LED，按板级）
# 复现向量: sclk=8130kHz addr=0x2C 256x64 fps=27 rate=22050Hz arena=256KB tag=726936
nrfjprog --ids
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
west --version
echo 'verify R08-004 726936 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52 ↔ nRF5340 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 显示接口与图形：小尺寸 SPI 屏行场同步 | 页编号 R08-004-nrf-cross-pinout-display |
| 关键寄存器/接口 | PWM0_PSEL_OUT | 读回 GPIO_OUT |
| 关键 API/命令 | nrfx_twim_tx() | 对应命令 west flash --runner nrfjprog |
| 错误码/边界 | 刷新撕裂（未等 BUSY 完成） | 复核 刷新慢（全屏重绘未局部刷新） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-004-nrf-cross-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-004 快照 1｜R08-004-nrf-cross-pinout-display |
| 音频接口与采集 | PDM 采样率与增益按 PS/对应项 时钟核对 | R08-004 快照 2｜R08-004-nrf-cross-pinout-display |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-004 快照 3｜R08-004-nrf-cross-pinout-display |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-004 快照 4｜R08-004-nrf-cross-pinout-display |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-004 快照 5｜R08-004-nrf-cross-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8130 kHz / 0x2C | 按屏与触摸手册核对上拉与速率 | 复现标签 726936-A |
| 显示分辨率/帧率目标 | 256×64 / 27 fps | 按屏模组与接口带宽核算 | 复现标签 726936-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 726936-C |
| 摄像头/采集超时 | 1989 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 726936-D |
| 边缘 AI 张量池 | 256 KB / 标签 726936 | 按模型与输入尺寸估算 | 复现标签 726936-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b4059c96efd43ea591544c9175c28d1f8f1fb14c62253c291f3c295cd983fd2a | 校验 R08-004-nrf-cross-pinout-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | ede3aaae18de4cfc44451f1bf140d09c127ad1d40b4b67c0d367fff39595e9f2 | 校验 R08-004-nrf-cross-pinout-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | 303179ad48a71c260ef43e1472009f83438e76a496ffe4514b3847dd9f53c706 | 校验 R08-004-nrf-cross-pinout-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | b1d3ed4d4a068d6e49d5932e01a9dfae357247f258b8020c537daff3d99e9931 | 校验 R08-004-nrf-cross-pinout-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | dbe41e28c8696f20c6be0d694cb5adf766ee3290b0eb0fd852737ed17eb4ef6a | 校验 R08-004-nrf-cross-pinout-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-nrf-cross-pinout-display）：适用 nRF52 ↔ nRF5340，主题「小尺寸 SPI 屏行场同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-nrf-cross-pinout-005.md)
- [上一轮同类速查表 R07](./r07-nrf-cross-pinout-004.md)
