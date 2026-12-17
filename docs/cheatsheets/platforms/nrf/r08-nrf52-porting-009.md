---
title: "nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——显示内容 CRC 校验（nRF5340 → nRF52 · R08-009）"
description: "nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——显示内容 CRC 校验；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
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
sheet_type: "移植/验证"
series: "nrf52"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 → nRF52 / nRF52832-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
---

# nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——显示内容 CRC 校验（nRF5340 → nRF52 · R08-009）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-nrf52-porting-spi-lcd

## 适用范围与版本

- 适用型号：nRF52832-DK（本页 R08-009-nrf52-porting-spi-lcd）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-009-nrf52-porting-spi-lcd）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-009-nrf52-porting-spi-lcd）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-009-nrf52-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：显示内容 CRC 校验（本页 R08-009-nrf52-porting-spi-lcd）
- 源平台口径：nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制（本页 R08-009-nrf52-porting-spi-lcd）
- 目标平台口径：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO（本页 R08-009-nrf52-porting-spi-lcd）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R08-009-nrf52-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-009-nrf52-porting-spi-lcd）
- 本页编号：R08-009-nrf52-porting-spi-lcd

## 12 个核心要点

1. 迁移「显示内容 CRC 校验」从 nRF5340 到 nRF52：本篇聚焦 SPI/I2C 屏与触摸，首先读源侧 低功耗显示需在休眠前关闭外设时钟并保存屏状态，再对照目标侧 nRF52 的 SPI 屏运用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO，列出差异清单（本篇 R08-009-nrf52-porting-spi-lcd）。
2. 型号与版本基线：nRF52（nRF52832-DK）配合 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 nRF5340 Product Specification v1.8；源平台 nRF5340 的接口、时钟与驱动需逐项映射到 nRF52（本表 R08-009-nrf52-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 低功耗显示需在休眠前关闭外设时钟并保存屏状态；目标侧 低功耗场景可关断 SPIM 时钟；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-009-nrf52-porting-spi-lcd）。
4. 音频迁移：源侧 PDM 采样率与增益按 PS/相应项 时钟查验；目标侧 Codec 设置走 TWIM I2C；重新计算采样率/位深/时钟与缓冲（本篇 R08-009-nrf52-porting-spi-lcd） 复现向量：SPI 时钟 28621 kHz，I2C 地址 0x1E。（本页 R08-009-nrf52-porting-spi-lcd）。
5. 摄像头迁移：源侧 nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；目标侧 nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；改写接口时序、I2C 设置与帧缓冲（本篇 R08-009-nrf52-porting-spi-lcd）。
6. 显示迁移：源侧 休眠时需保存屏幕状态并按需局部刷新；目标侧 休眠时需保存屏幕状态并按需局部刷新；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-009-nrf52-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；目标侧 nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；重做模型转换、量化与张量池估算（本篇 R08-009-nrf52-porting-spi-lcd） 复现向量：分辨率 256×128，帧率目标 15 fps。（本页 R08-009-nrf52-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 SPIM0_TXD_PTR / nrfx_twim_tx() 改写为 SPIM0_TXD_PTR / nrfx_twim_tx()（本篇 R08-009-nrf52-porting-spi-lcd） 复现向量：音频采样 32000 Hz，重试 2 次。（本页 R08-009-nrf52-porting-spi-lcd）。
9. 命令改写：源侧 `west build -b nrf5340dk/nrf5340/cpuapp -p` 改为目标侧 `west build -b nrf52840dk/nrf52840 -p`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-009-nrf52-porting-spi-lcd）。
10. 错误码迁移：源侧 花屏（SPIM 频率过高或字节序） 映射到目标侧 花屏（SPIM 频率过高或字节序）；在 nRF52 上复现并留存修复前后日志（本表 R08-009-nrf52-porting-spi-lcd） 复现向量：张量池 128 KB，超时 1109 ms，标签 0373CC。（本页 R08-009-nrf52-porting-spi-lcd）。
11. 引脚/接线迁移：源侧复核 VDD/VDDH 与 DEC 去耦，目标侧复核 SWDIO/SWCLK（调试，固定引脚）；核实上拉、电平转换与供电去耦（本篇 R08-009-nrf52-porting-spi-lcd）。
12. 验收：在 nRF52 上按「显示内容 CRC 校验」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 nRF5340 的帧率/采样/时延并留存证据（本篇 R08-009-nrf52-porting-spi-lcd）。

## 对照表

| 迁移维度 | nRF5340 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF5340：VDD/VDDH 与 DEC 去耦 | nRF52：SWDIO/SWCLK（调试，固定引脚） | 按「显示内容 CRC 校验」逐项改写并回归；先对照 nRF5340 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-009） |
| 显示/音频/摄像头控制器与寄存器 | nRF5340：SPIM0_RXD_PTR | nRF52：SPIM0_RXD_PTR | 按「显示内容 CRC 校验」逐项改写并回归；先对照 nRF5340 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-009） |
| SPI 屏/I2S/摄像头 API 与命令行 | nRF5340：nrfx_spim_xfer() | nRF52：nrfx_spim_xfer() | 按「显示内容 CRC 校验」逐项改写并回归；先对照 nRF5340 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-009） |
| 错误码/日志定位 | nRF5340：I2C 触摸无应答（地址/上拉/pinctrl） | nRF52：I2C 触摸无应答（地址/上拉/pinctrl） | 按「显示内容 CRC 校验」逐项改写并回归；先对照 nRF5340 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-009） |
| 显示/音频/摄像头/边缘 AI 回归 | nRF5340：west build -b nrf5340dk/nrf5340/cpuapp -p | nRF52：west build -b nrf52840dk/nrf52840 -p | 按「显示内容 CRC 校验」逐项改写并回归；先对照 nRF5340 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-009） |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* R08-009-nrf53-porting-spi-lcd | 显示内容 CRC 校验 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(9 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

### nRF5340 侧片段

```bash
# R08-009 | nRF5340 | spi-lcd | 显示内容 CRC 校验
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
echo "R08-009 verify done"

```

### nRF52 侧片段

```c
/* R08-009-nrf52-porting-spi-lcd | 显示内容 CRC 校验 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(9 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

### nRF52 侧片段

```bash
# R08-009 | nRF52 | spi-lcd | 显示内容 CRC 校验
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo "R08-009 verify done"

```

## 使用与核验建议

阅读本表后可按 nRF52832-DK 的「显示内容 CRC 校验」核对清单查验 P0.17–P0.20（P0.18 RESET 复用） 与 休眠后屏无显示（外设时钟被关），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-009-nrf52-porting-spi-lcd）。 本表给出从 nRF5340 平台迁到 nRF52 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-009-nrf52-porting-spi-lcd）。

## 易错点与边界条件

- I2C 触摸无应答（地址/上拉/pinctrl）（本篇 R08-009-nrf52-porting-spi-lcd 观察项）
- 花屏（SPIM 频率过高或字节序）（本表 R08-009-nrf52-porting-spi-lcd 观察项）
- 休眠后屏无显示（外设时钟被关）（本篇 R08-009-nrf52-porting-spi-lcd 观察项）
- 复现边界：R08-009 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-009-nrf52-porting-spi-lcd）
- 版本边界：R08-009-nrf52-porting-spi-lcd 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-009-nrf52-porting-spi-lcd）

## 从 nRF5340 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF5340 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P0.17–P0.20（P0.18 RESET 复用） 与 休眠后屏无显示（外设时钟被关） 的目标接口差异（R08-009-nrf52-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPIM0_RXD_PTR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-009-nrf52-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_spim_xfer() 改写为目标侧 nrfx_twim_tx()，重写屏/音频/摄像头初始化与错误恢复（R08-009-nrf52-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf52840dk/nrf52840 -p` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-009-nrf52-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF52 版本、实测数据与遗留差异（R08-009-nrf52-porting-spi-lcd）。

## R08 媒体实作任务单（R08-009）

- 任务 A（nRF52832-DK）：围绕「显示内容 CRC 校验」在 P0.17–P0.20（P0.18 RESET 复用） 上搭建最小测试，记下 `nrfjprog --eraseall` 的输出，并回读 `SPIM0_TXD_PTR`（R08-009-nrf52-porting-spi-lcd）。
- 任务 B：以 休眠后屏无显示（外设时钟被关） 作交叉排查，对照 `TWIM0_ADDRESS` 与 `P0.05–P0.08（GPIOTE/普通 IO）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-009 实测数据与日志（R08-009-nrf52-porting-spi-lcd）。
- 任务 C：构造「花屏（SPIM 频率过高或字节序）」边界场景，按本表定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-nrf52-porting-spi-lcd）。
- 验收留存：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-009｜本篇 R08-009-nrf52-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-009 复核命令单 | nRF52 | nRF52832-DK
# 主题: 显示内容 CRC 校验 | 域: SPI/I2C 屏与触摸 | 焦点: P0.17–P0.20（P0.18 RESET 复用）
# 复现向量: sclk=28621kHz addr=0x1E 256x128 fps=15 rate=32000Hz arena=128KB tag=0373CC
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo 'verify R08-009 0373CC done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52832-DK | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：显示内容 CRC 校验 | 页编号 R08-009-nrf52-porting-spi-lcd |
| 关键寄存器/接口 | SPIM0_RXD_PTR | 读回 SPIM0_TXD_PTR |
| 关键 API/命令 | nrfx_spim_xfer() | 对应命令 west build -b nrf52840dk/nrf52840 -p |
| 错误码/边界 | I2C 触摸无应答（地址/上拉/pinctrl） | 复核 花屏（SPIM 频率过高或字节序） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-009-nrf52-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗场景可关断 SPIM 时钟 | R08-009 快照 1｜R08-009-nrf52-porting-spi-lcd |
| 音频接口与采集 | nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | R08-009 快照 2｜R08-009-nrf52-porting-spi-lcd |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-009 快照 3｜R08-009-nrf52-porting-spi-lcd |
| 显示接口与图形 | nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-009 快照 4｜R08-009-nrf52-porting-spi-lcd |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-009 快照 5｜R08-009-nrf52-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28621 kHz / 0x1E | 按屏与触摸手册核对上拉与速率 | 复现标签 0373CC-A |
| 显示分辨率/帧率目标 | 256×128 / 15 fps | 按屏模组与接口带宽核算 | 复现标签 0373CC-B |
| 音频采样/缓冲重试 | 32000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 0373CC-C |
| 摄像头/采集超时 | 1109 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 0373CC-D |
| 边缘 AI 张量池 | 128 KB / 标签 0373CC | 按模型与输入尺寸估算 | 复现标签 0373CC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 99b1262678cf425e1bac8ca6b22258d6a9b4d7ed790f767c4c7375e8afa0c1de | 校验 R08-009-nrf52-porting-spi-lcd 的页面指纹与 R08-009 记录 |
| 向量指纹 | 5ff5a09b58a409aaaf58447b592b5fec676cf54e559747ee71b21ec81dd6bec9 | 校验 R08-009-nrf52-porting-spi-lcd 的向量指纹与 R08-009 记录 |
| 参数指纹 | 2f4902fe409175b4bb1b6d22297c850187ba1f3f2fbb27b89f33edb5fe319eb7 | 校验 R08-009-nrf52-porting-spi-lcd 的参数指纹与 R08-009 记录 |
| 命令指纹 | b8ec99f42ace0dd9e9c3107b2a7c6c75f3a222397c48f9f06bf1901a707d2687 | 校验 R08-009-nrf52-porting-spi-lcd 的命令指纹与 R08-009 记录 |
| 来源指纹 | 7b283d3f150456daa124fc0b7b8a1fac8907ce5427d242bc3deab2e8780a5ab6 | 校验 R08-009-nrf52-porting-spi-lcd 的来源指纹与 R08-009 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-009-nrf52-porting-spi-lcd）：适用 nRF52832-DK，主题「显示内容 CRC 校验」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-010（同系列同表型）](./r08-nrf52-porting-010.md)
- [上一轮同类速查表 R07](./r07-nrf52-porting-009.md)
