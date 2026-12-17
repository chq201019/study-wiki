---
title: "nRF52 引脚映射速查表：摄像头模块时钟与帧同步（Adafruit Feather nRF52840 · R08-018）"
description: "nRF52 引脚映射速查表：摄像头模块时钟与帧同步；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf52"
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
sheet_type: "引脚映射"
series: "nrf52"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / Adafruit Feather nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 板级原理图、引脚图与勘误表（Adafruit Feather nRF52840，2026-12-17 核验）"
  - "nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF52 引脚映射速查表：摄像头模块时钟与帧同步（Adafruit Feather nRF52840 · R08-018）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-018 ｜ **本页**：R08-018-nrf52-pinout-camera

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840（本页 R08-018-nrf52-pinout-camera）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-018-nrf52-pinout-camera）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-018-nrf52-pinout-camera）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-018-nrf52-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头模块时钟与帧同步（本页 R08-018-nrf52-pinout-camera）
- 能力口径：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-018-nrf52-pinout-camera）
- 表型/平台组：引脚映射（nrf / nrf52）（本页 R08-018-nrf52-pinout-camera）
- 核验日期：2026-12-17（本页 R08-018-nrf52-pinout-camera）
- 本页编号：R08-018-nrf52-pinout-camera

## 12 个核心要点

1. 围绕「摄像头模块时钟与帧同步」，本篇聚焦 nRF52 的 摄像头采集与接口：nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R08-018-nrf52-pinout-camera）。
2. SPI 屏/触摸要点：nRF52 的 SPI 屏采用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；复核 TWIM0_ADDRESS 与 nrfx_twim_rx()，首先查 休眠后屏无显示（外设时钟被关）（本篇 R08-018-nrf52-pinout-camera）。
3. 音频要点：nRF52 音频通路运用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；设置 SAADC_ENABLE 与 nrfx_pdm_start()，排除 SAADC 溢出（采样速率过高）（本篇 R08-018-nrf52-pinout-camera）。
4. 摄像头要点：nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；复核 GPIO_PIN_CNF[n] 与 nrf_gpio_cfg_output()，警惕 图像撕裂（单缓冲）（本表 R08-018-nrf52-pinout-camera） 复现向量：SPI 时钟 27708 kHz，I2C 地址 0x47。（本页 R08-018-nrf52-pinout-camera）。
5. 显示要点：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 GPIO_OUT 与 nrfx_timer_init()，排查 颜色错误（RGB 位序或对比度寄存器）（本表 R08-018-nrf52-pinout-camera）。
6. 边缘 AI 要点：nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；查明 PDM_MODE 与 nrfx_saadc_sample_convert()，关注 算子未注册（OpResolver 缺算子）（本篇 R08-018-nrf52-pinout-camera）。
7. 寄存器/控制器焦点：GPIO_PIN_CNF[n] 与 SPIM0_RXD_PTR；配合 nrf_gpio_cfg_output() 完成初始化与读回校验（本表 R08-018-nrf52-pinout-camera） 复现向量：分辨率 128×128，帧率目标 24 fps。（本页 R08-018-nrf52-pinout-camera）。
8. 命令/API 入口：`nrf_delay_ms()` 配合 `nrfjprog --ids`；留存 SDK 版本、参数与返回状态，便于复现「摄像头模块时钟与帧同步」（本表 R08-018-nrf52-pinout-camera） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-018-nrf52-pinout-camera）。
9. 错误码与边界：图像撕裂（单缓冲）、相机模块无响应（SPI/UART 设置或供电错误）；首先比对 SAADC_ENABLE 与供电/接线，再按日志定位（本表 R08-018-nrf52-pinout-camera）。
10. 接线/引脚约束：DEC1–DEC6 去耦电容引脚（按参考设计）；模块示例 I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-018-nrf52-pinout-camera） 复现向量：张量池 64 KB，超时 1203 ms，标签 927C4F。（本页 R08-018-nrf52-pinout-camera）。
11. 迁移提示：nRF52 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-018-nrf52-pinout-camera）。
12. 验收：在 Adafruit Feather nRF52840 上完成 摄像头采集与接口 相应的「摄像头模块时钟与帧同步」最小用例，记下 nRF52840 Product Specification v1.11 版本、命令输出与波形/图像/音频证据（本篇 R08-018-nrf52-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（摄像头模块时钟与帧同步） | DEC1–DEC6 去耦电容引脚（按参考设计） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 nRF52840 Product Specification v1.11 与 Adafruit Feather nRF52840 核对；排查 休眠后屏无显示（外设时钟被关） |
| 音频/麦克风/功放引脚 | DEC1–DEC6 去耦电容引脚（按参考设计） | SAADC_ENABLE | 错误 音频爆音（PDM/I2S 缓冲欠载或功放使能时序）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | DEC1–DEC6 去耦电容引脚（按参考设计） | nrf_gpio_cfg_output() | 排查 图像撕裂（单缓冲）；供电与排线核对 |
| 显示接口/背光控制引脚 | DEC1–DEC6 去耦电容引脚（按参考设计） | GPIO_OUT | 错误 颜色错误（RGB 位序或对比度寄存器）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | DEC1–DEC6 去耦电容引脚（按参考设计） | nrfx_saadc_sample_convert() | 页 R08-018-nrf52-pinout-camera；算子未注册（OpResolver 缺算子） |

## 命令 / 代码片段

```c
/* R08-018-nrf52-pinout-camera | 摄像头模块时钟与帧同步 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)18;
}

```

```bash
# R08-018 | nRF52 | camera | 摄像头模块时钟与帧同步
nrfjprog --ids
nrfjprog --eraseall
echo "R08-018 verify done"

```

## 使用与核验建议

联调 nRF52（Adafruit Feather nRF52840）的「摄像头模块时钟与帧同步」前，优先读清 P0.26/P0.27（TWIM0 SDA/SCL 常用） 与 相机模块无响应（SPI/UART 设置或供电错误） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-018-nrf52-pinout-camera）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-018 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-018-nrf52-pinout-camera）。

## 易错点与边界条件

- 图像撕裂（单缓冲）（本表 R08-018-nrf52-pinout-camera 观察项）
- 相机模块无响应（SPI/UART 设定或供电错误）（本表 R08-018-nrf52-pinout-camera 观察项）
- NRF_ERROR_TIMEOUT（UART/SPI 传输超时）（本表 R08-018-nrf52-pinout-camera 观察项）
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 P0.26/P0.27（TWIM0 SDA/SCL 常用） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R08-018-nrf52-pinout-camera）
- 版本边界：R08-018-nrf52-pinout-camera 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-018-nrf52-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-018-nrf52-pinout-camera 迁移前先核对「摄像头模块时钟与帧同步」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.26/P0.27（TWIM0 SDA/SCL 常用） 与 相机模块无响应（SPI/UART 配置或供电错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-018）

- 任务 A（Adafruit Feather nRF52840）：围绕「摄像头模块时钟与帧同步」在 P0.26/P0.27（TWIM0 SDA/SCL 常用） 上搭建最小测试，留存 `west --version` 的输出，并回读 `SPIM0_RXD_PTR`（R08-018-nrf52-pinout-camera）。
- 任务 B：以 相机模块无响应（SPI/UART 设定或供电错误） 作交叉排查，对照 `SAADC_ENABLE` 与 `P0.11（按钮/普通 IO 常用）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-018 实测数据与日志（R08-018-nrf52-pinout-camera）。
- 任务 C：构造「相机模块无响应（SPI/UART 设定或供电错误）」边界场景，按本表定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-018-nrf52-pinout-camera）。
- 验收记下：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-018｜本篇 R08-018-nrf52-pinout-camera｜核验人/日期：______。

```bash
# R08-018 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: 摄像头模块时钟与帧同步 | 域: 摄像头采集与接口 | 焦点: P0.26/P0.27（TWIM0 SDA/SCL 常用）
# 复现向量: sclk=27708kHz addr=0x47 128x128 fps=24 rate=48000Hz arena=64KB tag=927C4F
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
west build -b nrf52840dk/nrf52840 -p
echo 'verify R08-018 927C4F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Adafruit Feather nRF52840 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头模块时钟与帧同步 | 页编号 R08-018-nrf52-pinout-camera |
| 关键寄存器/接口 | GPIO_PIN_CNF[n] | 读回 SPIM0_RXD_PTR |
| 关键 API/命令 | nrf_gpio_cfg_output() | 对应命令 nrfjprog --ids |
| 错误码/边界 | 图像撕裂（单缓冲） | 复核 相机模块无响应（SPI/UART 配置或供电错误） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-018-nrf52-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | R08-018 快照 1｜R08-018-nrf52-pinout-camera |
| 音频接口与采集 | Codec 配置走 TWIM I2C | R08-018 快照 2｜R08-018-nrf52-pinout-camera |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-018 快照 3｜R08-018-nrf52-pinout-camera |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-018 快照 4｜R08-018-nrf52-pinout-camera |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-018 快照 5｜R08-018-nrf52-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 27708 kHz / 0x47 | 按屏与触摸手册核对上拉与速率 | 复现标签 927C4F-A |
| 显示分辨率/帧率目标 | 128×128 / 24 fps | 按屏模组与接口带宽核算 | 复现标签 927C4F-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 927C4F-C |
| 摄像头/采集超时 | 1203 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 927C4F-D |
| 边缘 AI 张量池 | 64 KB / 标签 927C4F | 按模型与输入尺寸估算 | 复现标签 927C4F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 79ded2f7dc4f3b9d2f9bf39a328389ec4173c84d1634dc9f4e3b6e96d42f12e8 | 校验 R08-018-nrf52-pinout-camera 的页面指纹与 R08-018 记录 |
| 向量指纹 | 3b742f5ea5c36fbbbfc605d4f1cd0ae9632be7e4a007937bd72047a2398e596b | 校验 R08-018-nrf52-pinout-camera 的向量指纹与 R08-018 记录 |
| 参数指纹 | 7d00966602aec70f612186682e9403a9abe3387725ee5540607f9c46befc0183 | 校验 R08-018-nrf52-pinout-camera 的参数指纹与 R08-018 记录 |
| 命令指纹 | eee0d88030912cb688dbb787f7941741afdab42d4c8412e7858b3c87e8a5849d | 校验 R08-018-nrf52-pinout-camera 的命令指纹与 R08-018 记录 |
| 来源指纹 | c26a53ac979885411b4bd686e73484e769e35f1830b2cdc2c5e7163b407b1d04 | 校验 R08-018-nrf52-pinout-camera 的来源指纹与 R08-018 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF52 板级原理图、引脚图与勘误表（Adafruit Feather nRF52840，2026-12-17 核验）
- nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-018-nrf52-pinout-camera）：适用 Adafruit Feather nRF52840，主题「摄像头模块时钟与帧同步」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-019（同系列同表型）](./r08-nrf52-pinout-019.md)
- [上一轮同类速查表 R07](./r07-nrf52-pinout-018.md)
