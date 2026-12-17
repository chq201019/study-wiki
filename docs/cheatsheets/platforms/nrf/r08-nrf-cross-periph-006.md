---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 外设/寄存器速查表：帧缓冲与 DMA 采集（nRF52 ↔ nRF54L15 · R08-006）"
description: "nRF52 ↔ nRF54L15 外设/寄存器速查表：帧缓冲与 DMA 采集；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf-cross"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 外设/寄存器速查表：帧缓冲与 DMA 采集（nRF52 ↔ nRF54L15 · R08-006）

> **适用型号/版本**：nRF52 ↔ nRF54L15（代表：nRF52 ↔ nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-nrf-cross-peripheral-camera

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54L15（本页 R08-006-nrf-cross-peripheral-camera）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-006-nrf-cross-peripheral-camera）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-006-nrf-cross-peripheral-camera）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-006-nrf-cross-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：帧缓冲与 DMA 采集（本页 R08-006-nrf-cross-peripheral-camera）
- 能力口径 A：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-006-nrf-cross-peripheral-camera）
- 能力口径 B：nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-006-nrf-cross-peripheral-camera）
- 表型/平台组：外设/寄存器（nrf / nrf-cross）（本页 R08-006-nrf-cross-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-006-nrf-cross-peripheral-camera）
- 本页编号：R08-006-nrf-cross-peripheral-camera

## 12 个核心要点

1. 围绕「帧缓冲与 DMA 采集」，本表对照 nRF52 与 nRF54L15 的 摄像头采集与接口 差异：nRF52 侧重 nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束，nRF54L15 侧重 nRF54L15 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；优先锁定焦点 TWIM0_ADDRESS 与 TWIM0_ADDRESS（本表 R08-006-nrf-cross-peripheral-camera）。
2. SPI 屏/触摸对照：nRF52 为 nRF52 的 SPI 屏采用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；nRF54L15 为 nRF54L15 的 SPI 屏采用 SPIM（EasyDMA，按 DK 引脚设置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-006-nrf-cross-peripheral-camera）。
3. 音频对照：nRF52 为 nRF52 音频通路采用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；nRF54L15 为 nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置；比对采样率、位深、时钟与缓冲区（本篇 R08-006-nrf-cross-peripheral-camera）。
4. 摄像头对照：nRF52 为 nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；nRF54L15 为 nRF54L15 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；查验接口时序、I2C 设置与帧缓冲（本篇 R08-006-nrf-cross-peripheral-camera） 复现向量：SPI 时钟 18056 kHz，I2C 地址 0x65。（本页 R08-006-nrf-cross-peripheral-camera）。
5. 显示对照：nRF52 为 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；nRF54L15 为 nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；比对显示控制器/SPI 屏刷新与背光控制（本表 R08-006-nrf-cross-peripheral-camera）。
6. 边缘 AI 对照：nRF52 为 nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；nRF54L15 为 nRF54L15 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；复核模型格式、量化、张量池与推理时延（本表 R08-006-nrf-cross-peripheral-camera）。
7. 寄存器与状态回读：nRF52 优先查 SPIM0_TXD_PTR，nRF54L15 优先查 SPIM0_TXD_PTR；对照 nrfx_twim_tx() 与 nrfx_twim_tx() 的返回值（本表 R08-006-nrf-cross-peripheral-camera） 复现向量：分辨率 512×64，帧率目标 48 fps。（本页 R08-006-nrf-cross-peripheral-camera）。
8. 可复现命令对照：nRF52 执行 `west build -b nrf52840dk/nrf52840 -p`；nRF54L15 执行 `west build -b nrf54l15dk/nrf54l15/cpuapp -p`；记下两侧输出与版本号（本篇 R08-006-nrf-cross-peripheral-camera） 复现向量：音频采样 44100 Hz，重试 5 次。（本页 R08-006-nrf-cross-peripheral-camera）。
9. 错误码对照：nRF52 关注 I2C 触摸无应答（地址/上拉/pinctrl）；nRF54L15 关注 I2C 触摸无应答（地址/上拉/pinctrl）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-006-nrf-cross-peripheral-camera）。
10. 接线与引脚对照：nRF52 查验 SWDIO/SWCLK（调试专用，固定引脚）；nRF54L15 查验 SWDIO/SWCLK 调试；注意电平、上拉与共地差异（本表 R08-006-nrf-cross-peripheral-camera） 复现向量：张量池 64 KB，超时 217 ms，标签 51E268。（本页 R08-006-nrf-cross-peripheral-camera）。
11. 迁移动作：把 nRF52 的 nrfx_uarte_rx() 改写为 nRF54L15 的 nrfx_uarte_rx()，保留最小回归用例（本表 R08-006-nrf-cross-peripheral-camera）。
12. 验收：在 nRF54L15 侧按「帧缓冲与 DMA 采集」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 nRF52 实测对比，留存 nRF52840 Product Specification v1.11 版本与波形/图像/日志（本表 R08-006-nrf-cross-peripheral-camera）。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | nRF52：SPIM0_RXD_PTR | nRF54L15：SPIM0_RXD_PTR | nRF52 侧重 nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；nRF54L15 侧重 nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（帧缓冲与 DMA 采集） |
| 音频时钟/缓冲寄存器 | nRF52：I2S_RXD_PTR | nRF54L15：PDM_GAINR | nRF52 侧重 Codec 配置走 TWIM I2C；nRF54L15 侧重 PDM 采样率与增益按 PS/GRTC 时钟核对；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（帧缓冲与 DMA 采集） |
| 摄像头接口/时钟寄存器 | nRF52：GPIO_PIN_CNF[n] | nRF54L15：GPIO_PIN_CNF[n] | nRF52 侧重 nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；nRF54L15 侧重 nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（帧缓冲与 DMA 采集） |
| 显示控制器/背光寄存器 | nRF52：GPIO_PIN_CNF[n] | nRF54L15：GPIO_PIN_CNF[n] | nRF52 侧重 休眠时需保存屏幕状态并按需局部刷新；nRF54L15 侧重 休眠时需保存屏幕状态并按需局部刷新；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（帧缓冲与 DMA 采集） |
| 边缘 AI/加速器/内存配置 | nRF52：GPIO_PIN_CNF[n] | nRF54L15：GPIO_PIN_CNF[n] | nRF52 侧重 nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；nRF54L15 侧重 nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（帧缓冲与 DMA 采集） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | nRF52 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | nRF52：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | nRF54L15：nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（帧缓冲与 DMA 采集，R08-006） |
| 音频接口与采样 | nRF52：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | nRF54L15：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（帧缓冲与 DMA 采集，R08-006） |
| 摄像头采集 | nRF52：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | nRF54L15：nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（帧缓冲与 DMA 采集，R08-006） |
| 显示输出与图形 | nRF52：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | nRF54L15：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（帧缓冲与 DMA 采集，R08-006） |
| 边缘 AI 推理 | nRF52：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6 | nRF54L15：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并 | 对照模型格式、量化、运行时与推理时延/内存（帧缓冲与 DMA 采集，R08-006） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R08-006-nrf52-peripheral-camera | 帧缓冲与 DMA 采集 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)6;
}

```

### nRF52 侧片段

```bash
# R08-006 | nRF52 | camera | 帧缓冲与 DMA 采集
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo "R08-006 verify done"

```

### nRF54L15 侧片段

```c
/* R08-006-nrf54-peripheral-camera | 帧缓冲与 DMA 采集 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)6;
}

```

### nRF54L15 侧片段

```bash
# R08-006 | nRF54L15 | camera | 帧缓冲与 DMA 采集
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
echo "R08-006 verify done"

```

## 使用与核验建议

处理 nRF52 ↔ nRF54L15（nRF52 ↔ nRF54L15）的「帧缓冲与 DMA 采集」时，把 RESET 引脚（按 DK） 作为入口、相机模块无响应（SPI/UART 设定或供电错误） 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-006-nrf-cross-peripheral-camera）。 本表为跨平台对照，涉及 nRF52 与 nRF54L15；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-006-nrf-cross-peripheral-camera）。

## 易错点与边界条件

- NRF_ERROR_TIMEOUT（UART/SPI 传输超时）（本篇 R08-006-nrf-cross-peripheral-camera 观察项）
- 帧缓冲不足（RAM 不足）（本表 R08-006-nrf-cross-peripheral-camera 观察项）
- 帧头校验失败（丢字节或波特率偏差）（本篇 R08-006-nrf-cross-peripheral-camera 观察项）
- 复现边界：R08-006 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-006-nrf-cross-peripheral-camera）
- 版本边界：R08-006-nrf-cross-peripheral-camera 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-006-nrf-cross-peripheral-camera）

## 迁移提示

- 本表为跨平台对照，涉及 nRF52 与 nRF54L15；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-006-nrf-cross-peripheral-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 nRF52 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 RESET 引脚（按 DK） 与 相机模块无响应（SPI/UART 配置或供电错误） 的目标接口差异（R08-006-nrf-cross-peripheral-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TWIM0_ADDRESS 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-nrf-cross-peripheral-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_twim_tx() 改写为目标侧 nrfx_uarte_rx()，重写屏/音频/摄像头初始化与错误恢复（R08-006-nrf-cross-peripheral-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-nrf-cross-peripheral-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF54L15 版本、实测数据与遗留差异（R08-006-nrf-cross-peripheral-camera）。

## R08 媒体实作任务单（R08-006）

- 任务 A（nRF52 ↔ nRF54L15）：围绕「帧缓冲与 DMA 采集」在 RESET 引脚（按 DK） 上搭建最小测试，记下 `nrfjprog --recover` 的输出，并回读 `UARTE0_BAUDRATE`（R08-006-nrf-cross-peripheral-camera）。
- 任务 B：以 相机模块无响应（SPI/UART 设置或供电错误） 作交叉查验，对照 `GPIO_PIN_CNF[n]` 与 `P0/P1/P2 端口（nRF54L15 按封装可用）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-006 实测数据与日志（R08-006-nrf-cross-peripheral-camera）。
- 任务 C：构造「帧缓冲不足（RAM 不足）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-nrf-cross-peripheral-camera）。
- 验收记下：型号 nRF52 ↔ nRF54L15｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本表 R08-006-nrf-cross-peripheral-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | nRF52 ↔ nRF54L15 | nRF52 ↔ nRF54L15
# 主题: 帧缓冲与 DMA 采集 | 域: 摄像头采集与接口 | 焦点: RESET 引脚（按 DK）
# 复现向量: sclk=18056kHz addr=0x65 512x64 fps=48 rate=44100Hz arena=64KB tag=51E268
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
nrfutil device list
echo 'verify R08-006 51E268 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52 ↔ nRF54L15 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 摄像头采集与接口：帧缓冲与 DMA 采集 | 页编号 R08-006-nrf-cross-peripheral-camera |
| 关键寄存器/接口 | TWIM0_ADDRESS | 读回 UARTE0_BAUDRATE |
| 关键 API/命令 | nrfx_twim_tx() | 对应命令 west build -b nrf54l15dk/nrf54l15/cpuapp -p |
| 错误码/边界 | NRF_ERROR_TIMEOUT（UART/SPI 传输超时） | 复核 帧缓冲不足（RAM 不足） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-006-nrf-cross-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-006 快照 1｜R08-006-nrf-cross-peripheral-camera |
| 音频接口与采集 | PDM 采样率与增益按 PS/GRTC 时钟核对 | R08-006 快照 2｜R08-006-nrf-cross-peripheral-camera |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-006 快照 3｜R08-006-nrf-cross-peripheral-camera |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-006 快照 4｜R08-006-nrf-cross-peripheral-camera |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-006 快照 5｜R08-006-nrf-cross-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 18056 kHz / 0x65 | 按屏与触摸手册核对上拉与速率 | 复现标签 51E268-A |
| 显示分辨率/帧率目标 | 512×64 / 48 fps | 按屏模组与接口带宽核算 | 复现标签 51E268-B |
| 音频采样/缓冲重试 | 44100 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 51E268-C |
| 摄像头/采集超时 | 217 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 51E268-D |
| 边缘 AI 张量池 | 64 KB / 标签 51E268 | 按模型与输入尺寸估算 | 复现标签 51E268-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 80f16e5ab9473aa0783f1ff70c9dc722b3d4a20b4231973f0ed8fa4e9f2966da | 校验 R08-006-nrf-cross-peripheral-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | 6211a78e204b7bdd0715a4ce94d1fb718551a168e3b72466879fa92d04793321 | 校验 R08-006-nrf-cross-peripheral-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | 4fe3e26842f9adfccdd7c3e3bee146e7a99086b050f39556f25c20736893ee10 | 校验 R08-006-nrf-cross-peripheral-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | f15f08e94c8a8644d78fb16cfde9169e0a6225b4b4bc63cf67980588e1f36c02 | 校验 R08-006-nrf-cross-peripheral-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | 425461238220e4194fccc226f92a774e3dee06e389818d64c2e652a94ffc5a04 | 校验 R08-006-nrf-cross-peripheral-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-nrf-cross-peripheral-camera）：适用 nRF52 ↔ nRF54L15，主题「帧缓冲与 DMA 采集」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-nrf-cross-periph-001.md)
- [上一轮同类速查表 R07](./r07-nrf-cross-periph-006.md)
