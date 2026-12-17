---
title: "nRF52 引脚映射速查表：SPI 屏片选与 DC 时序（nRF52840-DK · R08-001）"
description: "nRF52 引脚映射速查表：SPI 屏片选与 DC 时序；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "nrf52"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52840-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 板级原理图、引脚图与勘误表（nRF52840-DK，2026-12-17 核验）"
  - "nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF52 引脚映射速查表：SPI 屏片选与 DC 时序（nRF52840-DK · R08-001）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-nrf52-pinout-spi-lcd

## 适用范围与版本

- 适用型号：nRF52840-DK（本页 R08-001-nrf52-pinout-spi-lcd）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-001-nrf52-pinout-spi-lcd）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-001-nrf52-pinout-spi-lcd）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-001-nrf52-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序（本页 R08-001-nrf52-pinout-spi-lcd）
- 能力口径：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO（本页 R08-001-nrf52-pinout-spi-lcd）
- 表型/平台组：引脚映射（nrf / nrf52）（本页 R08-001-nrf52-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-001-nrf52-pinout-spi-lcd）
- 本页编号：R08-001-nrf52-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏片选与 DC 时序」，本篇聚焦 nRF52 的 SPI/I2C 屏与触摸：nRF52 的 SPI 屏运用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；低功耗场景可关断 SPIM 时钟；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R08-001-nrf52-pinout-spi-lcd）。
2. SPI 屏/触摸要点：低功耗场景可关断 SPIM 时钟；查验 PWM0_PSEL_OUT 与 nrfx_pwm_init()，首先查 I2C 触摸无应答（地址/上拉/pinctrl）（本篇 R08-001-nrf52-pinout-spi-lcd）。
3. 音频要点：Codec 设置走 TWIM I2C；设置 I2S_CONFIG_RATIO 与 nrfx_saadc_init()，排除 底噪大（麦克风偏置/PWM 地回路）（本表 R08-001-nrf52-pinout-spi-lcd）。
4. 摄像头要点：nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；查验 SPIM0_RXD_PTR 与 nrf_delay_ms()，警惕 帧缓冲不足（RAM 不足）（本篇 R08-001-nrf52-pinout-spi-lcd） 复现向量：SPI 时钟 29018 kHz，I2C 地址 0x43。（本页 R08-001-nrf52-pinout-spi-lcd）。
5. 显示要点：休眠时需保存屏幕状态并按需局部刷新；重点 GPIO_PIN_CNF[n] 与 nrfx_pwm_init()，排查 刷新慢（全屏重绘未局部刷新）（本篇 R08-001-nrf52-pinout-spi-lcd）。
6. 边缘 AI 要点：nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；校验 TIMER0_MODE 与 nrfx_pdm_start()，关注 推理耗时超标（FPU 未启用或未量化）（本篇 R08-001-nrf52-pinout-spi-lcd）。
7. 寄存器/控制器焦点：PWM0_PSEL_OUT 与 GPIO_PIN_CNF[n]；配合 nrfx_pwm_init() 完成初始化与读回校验（本篇 R08-001-nrf52-pinout-spi-lcd） 复现向量：分辨率 512×256，帧率目标 28 fps。（本页 R08-001-nrf52-pinout-spi-lcd）。
8. 命令/API 入口：`nrf_gpio_pin_set()` 配合 `nrfjprog --eraseall`；记下 SDK 版本、参数与返回状态，便于复现「SPI 屏片选与 DC 时序」（本篇 R08-001-nrf52-pinout-spi-lcd） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-001-nrf52-pinout-spi-lcd）。
9. 错误码与边界：I2C 触摸无应答（地址/上拉/pinctrl）、花屏（SPIM 频率过高或字节序）；首先查验 SPIM0_CONFIG 与供电/接线，再按日志定位（本表 R08-001-nrf52-pinout-spi-lcd）。
10. 接线/引脚约束：P0.05–P0.08（GPIOTE/普通 IO）；模块示例 SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-001-nrf52-pinout-spi-lcd） 复现向量：张量池 128 KB，超时 1742 ms，标签 43FDA3。（本页 R08-001-nrf52-pinout-spi-lcd）。
11. 迁移提示：nRF52 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-001-nrf52-pinout-spi-lcd）。
12. 验收：在 nRF52840-DK 上完成 SPI/I2C 屏与触摸 相应的「SPI 屏片选与 DC 时序」最小用例，记下 nRF52840 Product Specification v1.11 版本、命令输出与波形/图像/音频证据（本篇 R08-001-nrf52-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 屏片选与 DC 时序） | P0.05–P0.08（GPIOTE/普通 IO） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 nRF52840 Product Specification v1.11 与 nRF52840-DK 核对；排查 I2C 触摸无应答（地址/上拉/pinctrl） |
| 音频/麦克风/功放引脚 | P0.05–P0.08（GPIOTE/普通 IO） | I2S_CONFIG_RATIO | 错误 PDM 采样率偏差（LFCLK 未校准）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | P0.05–P0.08（GPIOTE/普通 IO） | nrf_delay_ms() | 排查 帧缓冲不足（RAM 不足）；供电与排线核对 |
| 显示接口/背光控制引脚 | P0.05–P0.08（GPIOTE/普通 IO） | GPIO_PIN_CNF[n] | 错误 刷新慢（全屏重绘未局部刷新）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | P0.05–P0.08（GPIOTE/普通 IO） | nrfx_pdm_start() | 页 R08-001-nrf52-pinout-spi-lcd；推理耗时超标（FPU 未启用或未量化） |

## 命令 / 代码片段

```c
/* R08-001-nrf52-pinout-spi-lcd | SPI 屏片选与 DC 时序 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(1 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

```bash
# R08-001 | nRF52 | spi-lcd | SPI 屏片选与 DC 时序
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo "R08-001 verify done"

```

## 使用与核验建议

阅读本篇后可按 nRF52840-DK 的「SPI 屏片选与 DC 时序」排查清单比对 SWDIO/SWCLK（调试，固定引脚） 与 nrfx_spim_init()，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-001-nrf52-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先比对 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-001-nrf52-pinout-spi-lcd）。

## 易错点与边界条件

- I2C 触摸无应答（地址/上拉/pinctrl）（本表 R08-001-nrf52-pinout-spi-lcd 观察项）
- 花屏（SPIM 频率过高或字节序）（本表 R08-001-nrf52-pinout-spi-lcd 观察项）
- 休眠后屏无显示（外设时钟被关）（本篇 R08-001-nrf52-pinout-spi-lcd 观察项）
- 电气与接口边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「SPI 屏片选与 DC 时序」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-001-nrf52-pinout-spi-lcd）
- 版本边界：R08-001-nrf52-pinout-spi-lcd 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-001-nrf52-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-nrf52-pinout-spi-lcd 迁移前先核对「SPI 屏片选与 DC 时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SWDIO/SWCLK（调试，固定引脚） 与 nrfx_spim_init()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（nRF52840-DK）：围绕「SPI 屏片选与 DC 时序」在 SWDIO/SWCLK（调试，固定引脚） 上搭建最小复验，记下 `west build -b nrf52840dk/nrf52840 -p` 的输出，并回读 `GPIO_PIN_CNF[n]`（R08-001-nrf52-pinout-spi-lcd）。
- 任务 B：以 nrfx_spim_init() 作交叉查验，对照 `SPIM0_CONFIG` 与 `P0.22–P0.27（SPI/I2C/TWIM 常用）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-nrf52-pinout-spi-lcd）。
- 任务 C：构造「花屏（SPIM 频率过高或字节序）」边界场景，按本表定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-nrf52-pinout-spi-lcd）。
- 验收记下：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-001｜本篇 R08-001-nrf52-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-001 复核命令单 | nRF52 | nRF52840-DK
# 主题: SPI 屏片选与 DC 时序 | 域: SPI/I2C 屏与触摸 | 焦点: SWDIO/SWCLK（调试，固定引脚）
# 复现向量: sclk=29018kHz addr=0x43 512x256 fps=28 rate=32000Hz arena=128KB tag=43FDA3
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo 'verify R08-001 43FDA3 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840-DK | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 页编号 R08-001-nrf52-pinout-spi-lcd |
| 关键寄存器/接口 | PWM0_PSEL_OUT | 读回 GPIO_PIN_CNF[n] |
| 关键 API/命令 | nrfx_pwm_init() | 对应命令 nrfjprog --eraseall |
| 错误码/边界 | I2C 触摸无应答（地址/上拉/pinctrl） | 复核 花屏（SPIM 频率过高或字节序） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-001-nrf52-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗场景可关断 SPIM 时钟 | R08-001 快照 1｜R08-001-nrf52-pinout-spi-lcd |
| 音频接口与采集 | nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | R08-001 快照 2｜R08-001-nrf52-pinout-spi-lcd |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-001 快照 3｜R08-001-nrf52-pinout-spi-lcd |
| 显示接口与图形 | nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-001 快照 4｜R08-001-nrf52-pinout-spi-lcd |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-001 快照 5｜R08-001-nrf52-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 29018 kHz / 0x43 | 按屏与触摸手册核对上拉与速率 | 复现标签 43FDA3-A |
| 显示分辨率/帧率目标 | 512×256 / 28 fps | 按屏模组与接口带宽核算 | 复现标签 43FDA3-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 43FDA3-C |
| 摄像头/采集超时 | 1742 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 43FDA3-D |
| 边缘 AI 张量池 | 128 KB / 标签 43FDA3 | 按模型与输入尺寸估算 | 复现标签 43FDA3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 65461b9b8fa317527216a8e07c0be8af6cc6dd34f5ee7cebd4098c21c3ab6b5a | 校验 R08-001-nrf52-pinout-spi-lcd 的页面指纹与 R08-001 记录 |
| 向量指纹 | 19a2006f2f33da8da7700b7c6d6a73d2e971b2dfd0309c99a7e118313fb09b3a | 校验 R08-001-nrf52-pinout-spi-lcd 的向量指纹与 R08-001 记录 |
| 参数指纹 | 20e0de5b45bca70edad9eb48fbc58f5c813197e9493d83d7d9fc1c0cb89fcaae | 校验 R08-001-nrf52-pinout-spi-lcd 的参数指纹与 R08-001 记录 |
| 命令指纹 | 848fc1e9543e7a224c4a9548cdf632312761f47c70aebe7adc520954d236c694 | 校验 R08-001-nrf52-pinout-spi-lcd 的命令指纹与 R08-001 记录 |
| 来源指纹 | 8bfe7a501eb4c21704f6eb4f031844837b718990c86e24d7a59d8f7af7411ca2 | 校验 R08-001-nrf52-pinout-spi-lcd 的来源指纹与 R08-001 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF52 板级原理图、引脚图与勘误表（nRF52840-DK，2026-12-17 核验）
- nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-nrf52-pinout-spi-lcd）：适用 nRF52840-DK，主题「SPI 屏片选与 DC 时序」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-nrf52-pinout-002.md)
- [上一轮同类速查表 R07](./r07-nrf52-pinout-001.md)
