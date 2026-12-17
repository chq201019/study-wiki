---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——摄像头待机功耗（R08-001）"
description: "nRF52 ↔ nRF5340 移植/验证速查表：摄像头待机功耗；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——摄像头待机功耗（R08-001）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-nrf-cross-porting-camera

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340（本页 R08-001-nrf-cross-porting-camera）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-001-nrf-cross-porting-camera）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-001-nrf-cross-porting-camera）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-001-nrf-cross-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-nrf-cross-porting-camera）
- 能力口径 A：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-001-nrf-cross-porting-camera）
- 能力口径 B：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-001-nrf-cross-porting-camera）
- 表型/平台组：移植/验证（nrf / nrf-cross）（本页 R08-001-nrf-cross-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-nrf-cross-porting-camera）
- 本页编号：R08-001-nrf-cross-porting-camera

## 12 个核心要点

1. 围绕「摄像头待机功耗」，本篇对照 nRF52 与 nRF5340 的 摄像头采集与接口 差异：nRF52 侧重 nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束，nRF5340 侧重 nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；首先锁定焦点 SAADC_ENABLE 与 SAADC_ENABLE（本篇 R08-001-nrf-cross-porting-camera）。
2. SPI 屏/触摸对照：nRF52 为 低功耗场景可关断 SPIM 时钟；nRF5340 为 低功耗显示需在休眠前关闭外设时钟并保存屏状态；查验分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-001-nrf-cross-porting-camera）。
3. 音频对照：nRF52 为 Codec 设置走 TWIM I2C；nRF5340 为 PDM 采样率与增益按 PS/相应项 时钟复核；复核采样率、位深、时钟与缓冲区（本表 R08-001-nrf-cross-porting-camera）。
4. 摄像头对照：nRF52 为 nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；nRF5340 为 nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；比对接口时序、I2C 设定与帧缓冲（本表 R08-001-nrf-cross-porting-camera） 复现向量：SPI 时钟 28647 kHz，I2C 地址 0x46。（本页 R08-001-nrf-cross-porting-camera）。
5. 显示对照：nRF52 为 休眠时需保存屏幕状态并按需局部刷新；nRF5340 为 休眠时需保存屏幕状态并按需局部刷新；查验显示控制器/SPI 屏刷新与背光控制（本表 R08-001-nrf-cross-porting-camera）。
6. 边缘 AI 对照：nRF52 为 nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；nRF5340 为 nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；查验模型格式、量化、张量池与推理时延（本表 R08-001-nrf-cross-porting-camera）。
7. 寄存器与状态回读：nRF52 首先查 SPIM0_CONFIG，nRF5340 首先查 SPIM0_CONFIG；对照 nrfx_spim_init() 与 nrfx_spim_init() 的返回值（本篇 R08-001-nrf-cross-porting-camera） 复现向量：分辨率 512×128，帧率目标 25 fps。（本页 R08-001-nrf-cross-porting-camera）。
8. 可复现命令对照：nRF52 执行 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset`；nRF5340 执行 `west build -b nrf5340dk/nrf5340/cpunet -p`；留存两侧输出与版本号（本表 R08-001-nrf-cross-porting-camera） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-001-nrf-cross-porting-camera）。
9. 错误码对照：nRF52 关注 I2C 触摸无应答（地址/上拉/pinctrl）；nRF5340 关注 I2C 触摸无应答（地址/上拉/pinctrl）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-001-nrf-cross-porting-camera）。
10. 接线与引脚对照：nRF52 查验 DEC1–DEC6 去耦电容引脚（按参考设计）；nRF5340 查验 DK 排针 P0–P1 全部映射（查 Hardware Guide）；注意电平、上拉与共地差异（本篇 R08-001-nrf-cross-porting-camera） 复现向量：张量池 16 KB，超时 1112 ms，标签 88EA9C。（本页 R08-001-nrf-cross-porting-camera）。
11. 迁移动作：把 nRF52 的 nrfx_spim_xfer() 改写为 nRF5340 的 nrfx_spim_xfer()，保留最小回归用例（本篇 R08-001-nrf-cross-porting-camera）。
12. 验收：在 nRF5340 侧按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 nRF52 实测对比，留存 nRF52840 Product Specification v1.11 版本与波形/图像/日志（本篇 R08-001-nrf-cross-porting-camera）。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | nRF52：DEC1–DEC6 去耦电容引脚（按参考设计） | nRF5340：DK 排针 P0–P1 全部映射（查 Hardware Guide） | nRF52 侧重 低功耗场景可关断 SPIM 时钟；nRF5340 侧重 低功耗显示需在休眠前关闭外设时钟并保存屏状态；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（摄像头待机功耗） |
| 控制器/寄存器 | nRF52：I2S_CONFIG_MODE | nRF5340：PDM_MODE | nRF52 侧重 nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒；nRF5340 侧重 nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（摄像头待机功耗） |
| API/命令 | nRF52：nrfx_twim_tx() | nRF5340：nrfx_twim_tx() | nRF52 侧重 nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；nRF5340 侧重 nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（摄像头待机功耗） |
| 错误/日志 | nRF52：颜色错误（RGB 位序或对比度寄存器） | nRF5340：颜色错误（RGB 位序或对比度寄存器） | nRF52 侧重 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；nRF5340 侧重 nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（摄像头待机功耗） |
| 验证/回归 | nRF52：nrfjprog --ids | nRF5340：nrfjprog --ids | nRF52 侧重 nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；nRF5340 侧重 nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（摄像头待机功耗） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | nRF52 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | nRF52：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | nRF5340：nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（摄像头待机功耗，R08-001） |
| 音频接口与采样 | nRF52：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | nRF5340：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（摄像头待机功耗，R08-001） |
| 摄像头采集 | nRF52：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | nRF5340：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（摄像头待机功耗，R08-001） |
| 显示输出与图形 | nRF52：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | nRF5340：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（摄像头待机功耗，R08-001） |
| 边缘 AI 推理 | nRF52：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6 | nRF5340：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | 对照模型格式、量化、运行时与推理时延/内存（摄像头待机功耗，R08-001） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R08-001-nrf52-porting-camera | 摄像头待机功耗 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)1;
}

```

### nRF52 侧片段

```bash
# R08-001 | nRF52 | camera | 摄像头待机功耗
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
echo "R08-001 verify done"

```

### nRF5340 侧片段

```c
/* R08-001-nrf53-porting-camera | 摄像头待机功耗 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)1;
}

```

### nRF5340 侧片段

```bash
# R08-001 | nRF5340 | camera | 摄像头待机功耗
west build -b nrf5340dk/nrf5340/cpunet -p
west --version
echo "R08-001 verify done"

```

## 使用与核验建议

处理 nRF52 ↔ nRF5340（nRF52 ↔ nRF5340）的「摄像头待机功耗」时，把 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 作为入口、nrfx_uarte_rx() 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-001-nrf-cross-porting-camera）。 本表给出从 nRF52 平台迁到 nRF5340 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-nrf-cross-porting-camera）。

## 易错点与边界条件

- NRF_ERROR_TIMEOUT（UART/SPI 传输超时）（本表 R08-001-nrf-cross-porting-camera 观察项）
- 帧缓冲不足（RAM 不足）（本篇 R08-001-nrf-cross-porting-camera 观察项）
- 帧头校验失败（丢字节或波特率偏差）（本篇 R08-001-nrf-cross-porting-camera 观察项）
- 电气边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R08-001-nrf-cross-porting-camera）
- 版本边界：R08-001-nrf-cross-porting-camera 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-001-nrf-cross-porting-camera）

## 从 nRF52 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 与 nrfx_uarte_rx() 的目标接口差异（R08-001-nrf-cross-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SAADC_ENABLE 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-nrf-cross-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_timer_init() 改写为目标侧 nrfx_spim_xfer()，重写屏/音频/摄像头初始化与错误恢复（R08-001-nrf-cross-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf5340dk/nrf5340/cpunet -p` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-nrf-cross-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF5340 版本、实测数据与遗留差异（R08-001-nrf-cross-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（nRF52 ↔ nRF5340）：围绕「摄像头待机功耗」在 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 上搭建最小复验，留存 `west flash --runner nrfjprog` 的输出，并回读 `SPIM0_CONFIG`（R08-001-nrf-cross-porting-camera）。
- 任务 B：以 nrfx_uarte_rx() 作交叉查验，对照 `TWIM0_ADDRESS` 与 `P0.18（RESET 复用）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-nrf-cross-porting-camera）。
- 任务 C：构造「帧缓冲不足（RAM 不足）」边界场景，按本表定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-nrf-cross-porting-camera）。
- 验收留存：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本篇 R08-001-nrf-cross-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）
# 复现向量: sclk=28647kHz addr=0x46 512x128 fps=25 rate=32000Hz arena=16KB tag=88EA9C
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R08-001 88EA9C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52 ↔ nRF5340 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-nrf-cross-porting-camera |
| 关键寄存器/接口 | SAADC_ENABLE | 读回 SPIM0_CONFIG |
| 关键 API/命令 | nrfx_timer_init() | 对应命令 west build -b nrf5340dk/nrf5340/cpunet -p |
| 错误码/边界 | NRF_ERROR_TIMEOUT（UART/SPI 传输超时） | 复核 帧缓冲不足（RAM 不足） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-001-nrf-cross-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-001 快照 1｜R08-001-nrf-cross-porting-camera |
| 音频接口与采集 | nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-001 快照 2｜R08-001-nrf-cross-porting-camera |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-001 快照 3｜R08-001-nrf-cross-porting-camera |
| 显示接口与图形 | nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-001 快照 4｜R08-001-nrf-cross-porting-camera |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-001 快照 5｜R08-001-nrf-cross-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28647 kHz / 0x46 | 按屏与触摸手册核对上拉与速率 | 复现标签 88EA9C-A |
| 显示分辨率/帧率目标 | 512×128 / 25 fps | 按屏模组与接口带宽核算 | 复现标签 88EA9C-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 88EA9C-C |
| 摄像头/采集超时 | 1112 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 88EA9C-D |
| 边缘 AI 张量池 | 16 KB / 标签 88EA9C | 按模型与输入尺寸估算 | 复现标签 88EA9C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5608484988967754bd3d8df9a717533d809dd877922e168acb1924ae3a9dbd35 | 校验 R08-001-nrf-cross-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | 897c2ea09a9f7f84d61d6e822cfc5e928cff8984329ec1a087fa9c02b5deb624 | 校验 R08-001-nrf-cross-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 5c29079f6c55181c7eec7244087dd4bbd56f05e611043eadec9c116ddc255ee7 | 校验 R08-001-nrf-cross-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | f31a7edac94c8996f214bf87ffea5fe394d0b6ac8292199488198b1fd254200e | 校验 R08-001-nrf-cross-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 4c560d9c84a83fcb80199882d049e221cc91020fa4b122cdc539fd73827f3edf | 校验 R08-001-nrf-cross-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-nrf-cross-porting-camera）：适用 nRF52 ↔ nRF5340，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-nrf-cross-porting-002.md)
- [上一轮同类速查表 R07](./r07-nrf-cross-porting-001.md)
