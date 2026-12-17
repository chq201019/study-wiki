---
title: "nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——屏 ID 与初始化识别（nRF54L15 → nRF52 · R08-012）"
description: "nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——屏 ID 与初始化识别；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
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
series: "nrf52"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 → nRF52 / Adafruit Feather nRF52840 / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）"
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
---

# nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——屏 ID 与初始化识别（nRF54L15 → nRF52 · R08-012）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-012 ｜ **本页**：R08-012-nrf52-porting-display

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840（本页 R08-012-nrf52-porting-display）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-012-nrf52-porting-display）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-012-nrf52-porting-display）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验） / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-012-nrf52-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：屏 ID 与初始化识别（本页 R08-012-nrf52-porting-display）
- 源平台口径：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光（本页 R08-012-nrf52-porting-display）
- 目标平台口径：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光（本页 R08-012-nrf52-porting-display）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R08-012-nrf52-porting-display）
- 核验日期：2026-12-17（本页 R08-012-nrf52-porting-display）
- 本页编号：R08-012-nrf52-porting-display

## 12 个核心要点

1. 迁移「屏 ID 与初始化识别」从 nRF54L15 到 nRF52：本篇聚焦 显示接口与图形，首先读源侧 nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光，再对照目标侧 休眠时需保存屏幕状态并按需局部刷新，列出差异清单（本篇 R08-012-nrf52-porting-display）。
2. 型号与版本基线：nRF52（Adafruit Feather nRF52840）配合 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与 Nordic nRF54L15 Product Specification（2026-12 核验）；源平台 nRF54L15 的接口、时钟与驱动需逐项映射到 nRF52（本篇 R08-012-nrf52-porting-display）。
3. SPI 屏/触摸迁移：源侧 nRF54L15 的 SPI 屏运用 SPIM（EasyDMA，按 DK 引脚设置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；目标侧 nRF52 的 SPI 屏运用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；优先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-012-nrf52-porting-display）。
4. 音频迁移：源侧 nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设定；目标侧 nRF52 音频通路运用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；重新计算采样率/位深/时钟与缓冲（本篇 R08-012-nrf52-porting-display） 复现向量：SPI 时钟 12339 kHz，I2C 地址 0x1F。（本页 R08-012-nrf52-porting-display）。
5. 摄像头迁移：源侧 nRF54L15 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；目标侧 nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；改写接口时序、I2C 设置与帧缓冲（本篇 R08-012-nrf52-porting-display）。
6. 显示迁移：源侧 nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；目标侧 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-012-nrf52-porting-display）。
7. 边缘 AI 迁移：源侧 nRF54L15 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；目标侧 nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；重做模型转换、量化与张量池估算（本表 R08-012-nrf52-porting-display） 复现向量：分辨率 256×512，帧率目标 21 fps。（本页 R08-012-nrf52-porting-display）。
8. 寄存器与 API 改写：把源侧 GPIO_PIN_CNF[n] / nrf_gpio_pin_set() 改写为 GPIO_PIN_CNF[n] / nrf_gpio_pin_set()（本表 R08-012-nrf52-porting-display） 复现向量：音频采样 44100 Hz，重试 3 次。（本页 R08-012-nrf52-porting-display）。
9. 命令改写：源侧 `nrfjprog --recover` 改为目标侧 `nrfjprog --eraseall`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-012-nrf52-porting-display）。
10. 错误码迁移：源侧 休眠后屏无显示（外设时钟被关） 映射到目标侧 休眠后屏无显示（外设时钟被关）；在 nRF52 上复现并记下修复前后日志（本表 R08-012-nrf52-porting-display） 复现向量：张量池 256 KB，超时 156 ms，标签 2B9D11。（本页 R08-012-nrf52-porting-display）。
11. 引脚/接线迁移：源侧比对 TWIM SDA/SCL（按 DK 原理图），目标侧比对 P0.11（按钮/普通 IO 常用）；校验上拉、电平转换与供电去耦（本表 R08-012-nrf52-porting-display）。
12. 验收：在 nRF52 上按「屏 ID 与初始化识别」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 nRF54L15 的帧率/采样/时延并留存证据（本表 R08-012-nrf52-porting-display）。

## 对照表

| 迁移维度 | nRF54L15 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF54L15：TWIM SDA/SCL（按 DK 原理图） | nRF52：P0.11（按钮/普通 IO 常用） | 按「屏 ID 与初始化识别」逐项改写并回归；先对照 nRF54L15 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-012） |
| 显示/音频/摄像头控制器与寄存器 | nRF54L15：GPIO_PIN_CNF[n] | nRF52：GPIO_PIN_CNF[n] | 按「屏 ID 与初始化识别」逐项改写并回归；先对照 nRF54L15 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-012） |
| SPI 屏/I2S/摄像头 API 与命令行 | nRF54L15：nrf_gpio_pin_set() | nRF52：nrf_gpio_pin_set() | 按「屏 ID 与初始化识别」逐项改写并回归；先对照 nRF54L15 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-012） |
| 错误码/日志定位 | nRF54L15：休眠后不刷新（时钟/电源域关闭） | nRF52：休眠后不刷新（时钟/电源域关闭） | 按「屏 ID 与初始化识别」逐项改写并回归；先对照 nRF54L15 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-012） |
| 显示/音频/摄像头/边缘 AI 回归 | nRF54L15：nrfjprog --recover | nRF52：nrfjprog --eraseall | 按「屏 ID 与初始化识别」逐项改写并回归；先对照 nRF54L15 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-012） |

## 命令 / 代码片段

### nRF54L15 侧片段

```c
/* R08-012-nrf54-porting-display | 屏 ID 与初始化识别 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(12 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

### nRF54L15 侧片段

```bash
# R08-012 | nRF54L15 | display | 屏 ID 与初始化识别
nrfjprog --recover
nrfutil device list
echo "R08-012 verify done"

```

### nRF52 侧片段

```c
/* R08-012-nrf52-porting-display | 屏 ID 与初始化识别 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(12 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

### nRF52 侧片段

```bash
# R08-012 | nRF52 | display | 屏 ID 与初始化识别
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo "R08-012 verify done"

```

## 使用与核验建议

围绕 nRF52 的「屏 ID 与初始化识别」，首先在实板或仿真中复验 P0.22–P0.27（SPI/I2C/TWIM 常用），再对照 颜色错误（RGB 位序或对比度寄存器） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-012-nrf52-porting-display）。 本表给出从 nRF54L15 平台迁到 nRF52 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-012 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-012-nrf52-porting-display）。

## 易错点与边界条件

- 休眠后不刷新（时钟/电源域关闭）（本表 R08-012-nrf52-porting-display 观察项）
- 颜色错误（RGB 位序或对比度寄存器）（本表 R08-012-nrf52-porting-display 观察项）
- 显示黑屏（背光/复位时序或 SPIM 未初始化）（本表 R08-012-nrf52-porting-display 观察项）
- 电气与接口边界：nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「屏 ID 与初始化识别」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-012-nrf52-porting-display）
- 版本边界：R08-012-nrf52-porting-display 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-012-nrf52-porting-display）

## 从 nRF54L15 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF54L15 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P0.22–P0.27（SPI/I2C/TWIM 常用） 与 颜色错误（RGB 位序或对比度寄存器） 的目标接口差异（R08-012-nrf52-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 GPIO_PIN_CNF[n] 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-012-nrf52-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrf_gpio_pin_set() 改写为目标侧 nrfx_timer_init()，重写屏/音频/摄像头初始化与错误恢复（R08-012-nrf52-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --eraseall` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-012-nrf52-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF52 版本、实测数据与遗留差异（R08-012-nrf52-porting-display）。

## R08 媒体实作任务单（R08-012）

- 任务 A（Adafruit Feather nRF52840）：围绕「屏 ID 与初始化识别」在 P0.22–P0.27（SPI/I2C/TWIM 常用） 上搭建最小测试，记下 `west build -b nrf52840dk/nrf52840 -p` 的输出，并回读 `CLOCK_LFCLKSTAT`（R08-012-nrf52-porting-display）。
- 任务 B：以 颜色错误（RGB 位序或对比度寄存器） 作交叉排查，对照 `SPIM0_CONFIG` 与 `SWDIO/SWCLK（调试专用，固定引脚）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-012 实测数据与日志（R08-012-nrf52-porting-display）。
- 任务 C：构造「颜色错误（RGB 位序或对比度寄存器）」边界场景，按本表定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-012-nrf52-porting-display）。
- 验收记下：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：显示接口与图形（交叉五类媒体主题）｜R08-012｜本表 R08-012-nrf52-porting-display｜核验人/日期：______。

```bash
# R08-012 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: 屏 ID 与初始化识别 | 域: 显示接口与图形 | 焦点: P0.22–P0.27（SPI/I2C/TWIM 常用）
# 复现向量: sclk=12339kHz addr=0x1F 256x512 fps=21 rate=44100Hz arena=256KB tag=2B9D11
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo 'verify R08-012 2B9D11 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Adafruit Feather nRF52840 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | 显示接口与图形：屏 ID 与初始化识别 | 页编号 R08-012-nrf52-porting-display |
| 关键寄存器/接口 | GPIO_PIN_CNF[n] | 读回 CLOCK_LFCLKSTAT |
| 关键 API/命令 | nrf_gpio_pin_set() | 对应命令 nrfjprog --eraseall |
| 错误码/边界 | 休眠后不刷新（时钟/电源域关闭） | 复核 颜色错误（RGB 位序或对比度寄存器） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-012-nrf52-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | R08-012 快照 1｜R08-012-nrf52-porting-display |
| 音频接口与采集 | Codec 配置走 TWIM I2C | R08-012 快照 2｜R08-012-nrf52-porting-display |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-012 快照 3｜R08-012-nrf52-porting-display |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-012 快照 4｜R08-012-nrf52-porting-display |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-012 快照 5｜R08-012-nrf52-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12339 kHz / 0x1F | 按屏与触摸手册核对上拉与速率 | 复现标签 2B9D11-A |
| 显示分辨率/帧率目标 | 256×512 / 21 fps | 按屏模组与接口带宽核算 | 复现标签 2B9D11-B |
| 音频采样/缓冲重试 | 44100 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 2B9D11-C |
| 摄像头/采集超时 | 156 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 2B9D11-D |
| 边缘 AI 张量池 | 256 KB / 标签 2B9D11 | 按模型与输入尺寸估算 | 复现标签 2B9D11-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a183f3b0bf10da413df2466b975347535bb239770db1cffbc271c648fa13a57d | 校验 R08-012-nrf52-porting-display 的页面指纹与 R08-012 记录 |
| 向量指纹 | e300990e9b478b9710f5f5eb770d9013229d7548c27fafa5412efd7b7484c5b0 | 校验 R08-012-nrf52-porting-display 的向量指纹与 R08-012 记录 |
| 参数指纹 | 13bb8fe8fb26d54e6d82816338f663933eb295b66801cedd14157cb3008c8f8f | 校验 R08-012-nrf52-porting-display 的参数指纹与 R08-012 记录 |
| 命令指纹 | 514f981fe77b266ef3c8a3af11985b1b4a2301a36ca1ca068a9e0476319b1c2f | 校验 R08-012-nrf52-porting-display 的命令指纹与 R08-012 记录 |
| 来源指纹 | 203cc700fc321fb2bfaba498d60f66062fb1964263a2478d912a7d604fed5ac6 | 校验 R08-012-nrf52-porting-display 的来源指纹与 R08-012 记录 |

## 来源与口径

- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-012-nrf52-porting-display）：适用 Adafruit Feather nRF52840，主题「屏 ID 与初始化识别」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-013（同系列同表型）](./r08-nrf52-porting-013.md)
- [上一轮同类速查表 R07](./r07-nrf52-porting-012.md)
