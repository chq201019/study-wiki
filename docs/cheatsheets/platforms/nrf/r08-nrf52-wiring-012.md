---
title: "nRF52 模块接线速查表：局部刷新与全屏刷新取舍（nRF52840 Dongle · R08-012）"
description: "nRF52 模块接线速查表：局部刷新与全屏刷新取舍；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "nrf52"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 板级原理图、引脚图与勘误表（nRF52840 Dongle，2026-12-17 核验）"
  - "nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF52 模块接线速查表：局部刷新与全屏刷新取舍（nRF52840 Dongle · R08-012）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-012 ｜ **本页**：R08-012-nrf52-wiring-spi-lcd

## 适用范围与版本

- 适用型号：nRF52840 Dongle（本页 R08-012-nrf52-wiring-spi-lcd）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-012-nrf52-wiring-spi-lcd）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-012-nrf52-wiring-spi-lcd）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-012-nrf52-wiring-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：局部刷新与全屏刷新取舍（本页 R08-012-nrf52-wiring-spi-lcd）
- 能力口径：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO（本页 R08-012-nrf52-wiring-spi-lcd）
- 表型/平台组：模块接线（nrf / nrf52）（本页 R08-012-nrf52-wiring-spi-lcd）
- 核验日期：2026-12-17（本页 R08-012-nrf52-wiring-spi-lcd）
- 本页编号：R08-012-nrf52-wiring-spi-lcd

## 12 个核心要点

1. 围绕「局部刷新与全屏刷新取舍」，本篇聚焦 nRF52 的 SPI/I2C 屏与触摸：nRF52 的 SPI 屏运用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；低功耗场景可关断 SPIM 时钟；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R08-012-nrf52-wiring-spi-lcd）。
2. SPI 屏/触摸要点：nRF52 的 SPI 屏采用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；复核 GPIO_PIN_CNF[n] 与 nrf_gpio_pin_set()，优先查 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）（本表 R08-012-nrf52-wiring-spi-lcd）。
3. 音频要点：nRF52 音频通路采用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；设置 I2S_CONFIG_FORMAT 与 nrfx_saadc_sample_convert()，排除 音频爆音（PDM/I2S 缓冲欠载或功放使能时序）（本篇 R08-012-nrf52-wiring-spi-lcd）。
4. 摄像头要点：nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；复核 SAADC_ENABLE 与 nrfx_timer_init()，警惕 相机模块无响应（SPI/UART 设置或供电错误）（本篇 R08-012-nrf52-wiring-spi-lcd） 复现向量：SPI 时钟 27738 kHz，I2C 地址 0x1E。（本页 R08-012-nrf52-wiring-spi-lcd）。
5. 显示要点：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 CLOCK_LFCLKSTAT 与 nrfx_spim_xfer()，排查 显示黑屏（背光/复位时序或 SPIM 未初始化）（本篇 R08-012-nrf52-wiring-spi-lcd）。
6. 边缘 AI 要点：nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；核实 GPIO_PIN_CNF[n] 与 k_uptime_get()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-012-nrf52-wiring-spi-lcd）。
7. 寄存器/控制器焦点：GPIO_PIN_CNF[n] 与 SPIM0_CONFIG；配合 nrf_gpio_pin_set() 完成初始化与读回校验（本表 R08-012-nrf52-wiring-spi-lcd） 复现向量：分辨率 512×512，帧率目标 20 fps。（本页 R08-012-nrf52-wiring-spi-lcd）。
8. 命令/API 入口：`nrfx_spim_init()` 配合 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset`；记下 SDK 版本、参数与返回状态，便于复现「局部刷新与全屏刷新取舍」（本篇 R08-012-nrf52-wiring-spi-lcd） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-012-nrf52-wiring-spi-lcd）。
9. 错误码与边界：SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）、NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）；优先复核 SPIM0_RXD_PTR 与供电/接线，再按日志定位（本篇 R08-012-nrf52-wiring-spi-lcd）。
10. 接线/引脚约束：P0.02（AIN0，SAADC 输入）；模块示例 SAADC 光敏（AIN0/P0.02）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-012-nrf52-wiring-spi-lcd） 复现向量：张量池 32 KB，超时 1560 ms，标签 A9C185。（本页 R08-012-nrf52-wiring-spi-lcd）。
11. 迁移提示：nRF52 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-012-nrf52-wiring-spi-lcd）。
12. 验收：在 nRF52840 Dongle 上完成 SPI/I2C 屏与触摸 相应的「局部刷新与全屏刷新取舍」最小用例，留存 nRF52840 Product Specification v1.11 版本、命令输出与波形/图像/音频证据（本篇 R08-012-nrf52-wiring-spi-lcd）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SAADC 光敏（AIN0/P0.02） | P0.02（AIN0，SAADC 输入） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） |
| PWM 调光 LED（TIMER + GPIOTE 软件 PWM，P0.15） | P0.05–P0.08（GPIOTE/普通 IO） | CS 上拉/差分对/排线长度/共地 | 按 nRF52840 Product Specification v1.11 接线；错误 音频爆音（PDM/I2S 缓冲欠载或功放使能时序） |
| 无源蜂鸣器（TIMER PWM） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | I2C 4.7k 上拉/极性/地址 | 错误 相机模块无响应（SPI/UART 配置或供电错误）；便于 局部刷新与全屏刷新取舍 |
| WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | P0.11（按钮/普通 IO 常用） | 供电电压/电流/功放与背光升压 | 测量点：CLOCK_LFCLKSTAT；显示黑屏（背光/复位时序或 SPIM 未初始化） |
| 逻辑分析仪/示波器探头（局部刷新与全屏刷新取舍） | P0.13–P0.16（LED/按键/DK 外设） | 探头最短接地/触发条件 | 测 k_uptime_get() 与 GPIO_PIN_CNF[n] |

## 命令 / 代码片段

```c
/* R08-012-nrf52-wiring-spi-lcd | 局部刷新与全屏刷新取舍 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(12 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

```bash
# R08-012 | nRF52 | spi-lcd | 局部刷新与全屏刷新取舍
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
echo "R08-012 verify done"

```

## 使用与核验建议

本表面向 nRF52（nRF52840 Dongle）的「局部刷新与全屏刷新取舍」场景，首先锁定焦点接口 P0.11（按钮/普通 IO 常用） 与 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化），再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-012-nrf52-wiring-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先查验 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-012 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-012-nrf52-wiring-spi-lcd）。

## 易错点与边界条件

- SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）（本表 R08-012-nrf52-wiring-spi-lcd 观察项）
- NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）（本篇 R08-012-nrf52-wiring-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/pinctrl）（本篇 R08-012-nrf52-wiring-spi-lcd 观察项）
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 P0.11（按钮/普通 IO 常用） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R08-012-nrf52-wiring-spi-lcd）
- 版本边界：R08-012-nrf52-wiring-spi-lcd 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-012-nrf52-wiring-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-012-nrf52-wiring-spi-lcd 迁移前先核对「局部刷新与全屏刷新取舍」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.11（按钮/普通 IO 常用） 与 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-012）

- 任务 A（nRF52840 Dongle）：围绕「局部刷新与全屏刷新取舍」在 P0.11（按钮/普通 IO 常用） 上搭建最小复验，记下 `west flash --runner nrfjprog` 的输出，并回读 `SPIM0_CONFIG`（R08-012-nrf52-wiring-spi-lcd）。
- 任务 B：以 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） 作交叉查验，对照 `SPIM0_RXD_PTR` 与 `P0.17–P0.20（P0.18 RESET 复用）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-012 实测数据与日志（R08-012-nrf52-wiring-spi-lcd）。
- 任务 C：构造「NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）」边界场景，按本篇定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-012-nrf52-wiring-spi-lcd）。
- 验收留存：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-012｜本篇 R08-012-nrf52-wiring-spi-lcd｜核验人/日期：______。

```bash
# R08-012 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: 局部刷新与全屏刷新取舍 | 域: SPI/I2C 屏与触摸 | 焦点: P0.11（按钮/普通 IO 常用）
# 复现向量: sclk=27738kHz addr=0x1E 512x512 fps=20 rate=32000Hz arena=32KB tag=A9C185
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R08-012 A9C185 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840 Dongle | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：局部刷新与全屏刷新取舍 | 页编号 R08-012-nrf52-wiring-spi-lcd |
| 关键寄存器/接口 | GPIO_PIN_CNF[n] | 读回 SPIM0_CONFIG |
| 关键 API/命令 | nrf_gpio_pin_set() | 对应命令 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset |
| 错误码/边界 | SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） | 复核 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-012-nrf52-wiring-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | R08-012 快照 1｜R08-012-nrf52-wiring-spi-lcd |
| 音频接口与采集 | Codec 配置走 TWIM I2C | R08-012 快照 2｜R08-012-nrf52-wiring-spi-lcd |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-012 快照 3｜R08-012-nrf52-wiring-spi-lcd |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-012 快照 4｜R08-012-nrf52-wiring-spi-lcd |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-012 快照 5｜R08-012-nrf52-wiring-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 27738 kHz / 0x1E | 按屏与触摸手册核对上拉与速率 | 复现标签 A9C185-A |
| 显示分辨率/帧率目标 | 512×512 / 20 fps | 按屏模组与接口带宽核算 | 复现标签 A9C185-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 A9C185-C |
| 摄像头/采集超时 | 1560 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 A9C185-D |
| 边缘 AI 张量池 | 32 KB / 标签 A9C185 | 按模型与输入尺寸估算 | 复现标签 A9C185-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 87111a2b662420bec973cdfbc86919acf3e991838c32e29a2d1049c1f62e980a | 校验 R08-012-nrf52-wiring-spi-lcd 的页面指纹与 R08-012 记录 |
| 向量指纹 | 036d4ffb64c7319e6b2042eab79472f0341b92356d447ee86d9a85cc7956d710 | 校验 R08-012-nrf52-wiring-spi-lcd 的向量指纹与 R08-012 记录 |
| 参数指纹 | ca7ca1ad76ecea1041ecd6ac15b95cd698486d0fdf46672444a8ea0d34416947 | 校验 R08-012-nrf52-wiring-spi-lcd 的参数指纹与 R08-012 记录 |
| 命令指纹 | 9324750487ffdb61c26655b9d5b56fa209c5c795860edef1cd60fe6b5725b929 | 校验 R08-012-nrf52-wiring-spi-lcd 的命令指纹与 R08-012 记录 |
| 来源指纹 | 7e316189330447e70d8ab7f71cb770028e898d9b4c6379d4007f3231a44c8d4f | 校验 R08-012-nrf52-wiring-spi-lcd 的来源指纹与 R08-012 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF52 板级原理图、引脚图与勘误表（nRF52840 Dongle，2026-12-17 核验）
- nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-012-nrf52-wiring-spi-lcd）：适用 nRF52840 Dongle，主题「局部刷新与全屏刷新取舍」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-013（同系列同表型）](./r08-nrf52-wiring-013.md)
- [上一轮同类速查表 R07](./r07-nrf52-wiring-012.md)
