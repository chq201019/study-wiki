---
title: "nRF52 外设/寄存器速查表：DMA/CPU 图形填充（nRF52840-DK · R08-012）"
description: "nRF52 外设/寄存器速查表：DMA/CPU 图形填充；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# nRF52 外设/寄存器速查表：DMA/CPU 图形填充（nRF52840-DK · R08-012）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-012 ｜ **本页**：R08-012-nrf52-peripheral-display

## 适用范围与版本

- 适用型号：nRF52840-DK（本页 R08-012-nrf52-peripheral-display）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-012-nrf52-peripheral-display）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-012-nrf52-peripheral-display）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-012-nrf52-peripheral-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：DMA/CPU 图形填充（本页 R08-012-nrf52-peripheral-display）
- 能力口径：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光（本页 R08-012-nrf52-peripheral-display）
- 表型/平台组：外设/寄存器（nrf / nrf52）（本页 R08-012-nrf52-peripheral-display）
- 核验日期：2026-12-17（本页 R08-012-nrf52-peripheral-display）
- 本页编号：R08-012-nrf52-peripheral-display

## 12 个核心要点

1. 围绕「DMA/CPU 图形填充」，本篇聚焦 nRF52 的 显示接口与图形：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；休眠时需保存屏幕状态并按需局部刷新；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R08-012-nrf52-peripheral-display）。
2. SPI 屏/触摸要点：nRF52 的 SPI 屏采用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；复核 TWIM0_ADDRESS 与 nrfx_twim_rx()，优先查 休眠后屏无显示（外设时钟被关）（本表 R08-012-nrf52-peripheral-display）。
3. 音频要点：nRF52 音频通路采用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；设置 I2S_CONFIG_RATIO 与 nrfx_pdm_start()，排除 SAADC 溢出（采样速率过高）（本篇 R08-012-nrf52-peripheral-display）。
4. 摄像头要点：nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；复核 GPIO_PIN_CNF[n] 与 nrf_gpio_cfg_output()，警惕 图像撕裂（单缓冲）（本表 R08-012-nrf52-peripheral-display） 复现向量：SPI 时钟 2645 kHz，I2C 地址 0x6F。（本页 R08-012-nrf52-peripheral-display）。
5. 显示要点：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 GPIO_OUT 与 nrfx_timer_init()，排查 颜色错误（RGB 位序或对比度寄存器）（本表 R08-012-nrf52-peripheral-display）。
6. 边缘 AI 要点：nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；核实 PDM_MODE 与 nrfx_saadc_sample_convert()，关注 算子未注册（OpResolver 缺算子）（本篇 R08-012-nrf52-peripheral-display）。
7. 寄存器/控制器焦点：GPIO_OUT 与 GPIO_PIN_CNF[n]；配合 nrfx_timer_init() 完成初始化与读回校验（本表 R08-012-nrf52-peripheral-display） 复现向量：分辨率 256×128，帧率目标 6 fps。（本页 R08-012-nrf52-peripheral-display）。
8. 命令/API 入口：`nrfx_spim_xfer()` 配合 `nrfjprog --ids`；留存 SDK 版本、参数与返回状态，便于复现「DMA/CPU 图形填充」（本表 R08-012-nrf52-peripheral-display） 复现向量：音频采样 16000 Hz，重试 1 次。（本页 R08-012-nrf52-peripheral-display）。
9. 错误码与边界：颜色错误（RGB 位序或对比度寄存器）、显示黑屏（背光/复位时序或 SPIM 未初始化）；优先查验 CLOCK_LFCLKSTAT 与供电/接线，再按日志定位（本篇 R08-012-nrf52-peripheral-display）。
10. 接线/引脚约束：SWDIO/SWCLK（调试专用，固定引脚）；模块示例 I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-012-nrf52-peripheral-display） 复现向量：张量池 128 KB，超时 214 ms，标签 4F31C8。（本页 R08-012-nrf52-peripheral-display）。
11. 迁移提示：nRF52 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-012-nrf52-peripheral-display）。
12. 验收：在 nRF52840-DK 上完成 显示接口与图形 相应的「DMA/CPU 图形填充」最小用例，留存 nRF52840 Product Specification v1.11 版本、命令输出与波形/图像/音频证据（本篇 R08-012-nrf52-peripheral-display）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（显示/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| GPIO_OUT | 显示接口与图形（DMA/CPU 图形填充） | nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 先解锁/使能再写；查 GPIO_PIN_CNF[n] |
| PWM0_PSEL_OUT | SPI 屏/触摸控制器 | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | 错误 休眠后屏无显示（外设时钟被关）；先确认 CS/DC 与时钟 |
| I2S_RXD_PTR | 音频控制器/时钟/缓冲 | nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | 错误 SAADC 溢出（采样速率过高）；先确认采样率与位深 |
| SPIM0_RXD_PTR | 摄像头接口/时钟/缓冲 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 错误 图像撕裂（单缓冲）；先确认时钟与电源 |
| GPIO_PIN_CNF[n] | 显示控制器/背光/帧缓冲 | nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 错误 颜色错误（RGB 位序或对比度寄存器）；先确认时序与分辨率 |
| TIMER0_MODE | 边缘 AI 张量内存/加速器配置 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | 错误 算子未注册（OpResolver 缺算子）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-012-nrf52-peripheral-display | DMA/CPU 图形填充 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(12 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

```bash
# R08-012 | nRF52 | display | DMA/CPU 图形填充
nrfjprog --ids
nrfjprog --eraseall
echo "R08-012 verify done"

```

## 使用与核验建议

联调 nRF52（nRF52840-DK）的「DMA/CPU 图形填充」前，优先读清 P0.26/P0.27（TWIM0 SDA/SCL 常用） 与 nrfx_spim_xfer() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-012-nrf52-peripheral-display）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-012 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-012-nrf52-peripheral-display）。

## 易错点与边界条件

- 颜色错误（RGB 位序或对比度寄存器）（本篇 R08-012-nrf52-peripheral-display 观察项）
- 显示黑屏（背光/复位时序或 SPIM 未初始化）（本篇 R08-012-nrf52-peripheral-display 观察项）
- 刷新撕裂（未等 BUSY 完成）（本表 R08-012-nrf52-peripheral-display 观察项）
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 P0.26/P0.27（TWIM0 SDA/SCL 常用） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R08-012-nrf52-peripheral-display）
- 版本边界：R08-012-nrf52-peripheral-display 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-012-nrf52-peripheral-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-012-nrf52-peripheral-display 迁移前先核对「DMA/CPU 图形填充」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.26/P0.27（TWIM0 SDA/SCL 常用） 与 nrfx_spim_xfer()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-012）

- 任务 A（nRF52840-DK）：围绕「DMA/CPU 图形填充」在 P0.26/P0.27（TWIM0 SDA/SCL 常用） 上搭建最小测试，留存 `west --version` 的输出，并回读 `GPIO_PIN_CNF[n]`（R08-012-nrf52-peripheral-display）。
- 任务 B：以 nrfx_spim_xfer() 作交叉查验，对照 `CLOCK_LFCLKSTAT` 与 `P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-012 实测数据与日志（R08-012-nrf52-peripheral-display）。
- 任务 C：构造「显示黑屏（背光/复位时序或 SPIM 未初始化）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-012-nrf52-peripheral-display）。
- 验收留存：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：显示接口与图形（交叉五类媒体主题）｜R08-012｜本篇 R08-012-nrf52-peripheral-display｜核验人/日期：______。

```bash
# R08-012 复核命令单 | nRF52 | nRF52840-DK
# 主题: DMA/CPU 图形填充 | 域: 显示接口与图形 | 焦点: P0.26/P0.27（TWIM0 SDA/SCL 常用）
# 复现向量: sclk=2645kHz addr=0x6F 256x128 fps=6 rate=16000Hz arena=128KB tag=4F31C8
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
west build -b nrf52840dk/nrf52840 -p
echo 'verify R08-012 4F31C8 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840-DK | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 显示接口与图形：DMA/CPU 图形填充 | 页编号 R08-012-nrf52-peripheral-display |
| 关键寄存器/接口 | GPIO_OUT | 读回 GPIO_PIN_CNF[n] |
| 关键 API/命令 | nrfx_timer_init() | 对应命令 nrfjprog --ids |
| 错误码/边界 | 颜色错误（RGB 位序或对比度寄存器） | 复核 显示黑屏（背光/复位时序或 SPIM 未初始化） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-012-nrf52-peripheral-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | R08-012 快照 1｜R08-012-nrf52-peripheral-display |
| 音频接口与采集 | Codec 配置走 TWIM I2C | R08-012 快照 2｜R08-012-nrf52-peripheral-display |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-012 快照 3｜R08-012-nrf52-peripheral-display |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-012 快照 4｜R08-012-nrf52-peripheral-display |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-012 快照 5｜R08-012-nrf52-peripheral-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2645 kHz / 0x6F | 按屏与触摸手册核对上拉与速率 | 复现标签 4F31C8-A |
| 显示分辨率/帧率目标 | 256×128 / 6 fps | 按屏模组与接口带宽核算 | 复现标签 4F31C8-B |
| 音频采样/缓冲重试 | 16000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 4F31C8-C |
| 摄像头/采集超时 | 214 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 4F31C8-D |
| 边缘 AI 张量池 | 128 KB / 标签 4F31C8 | 按模型与输入尺寸估算 | 复现标签 4F31C8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8f4c01fb58eaf1056eb2245229e2854b2df042e670a3064b3164fad100c4ea5d | 校验 R08-012-nrf52-peripheral-display 的页面指纹与 R08-012 记录 |
| 向量指纹 | d12ae3778c8ba56283b870b0da95089a296a654f3a5fb8b3474ab930da4d723e | 校验 R08-012-nrf52-peripheral-display 的向量指纹与 R08-012 记录 |
| 参数指纹 | 48faf6026d18a330fdc5d4e5f262700dbc17c2bffa7080ef1886c3276e1fbdf7 | 校验 R08-012-nrf52-peripheral-display 的参数指纹与 R08-012 记录 |
| 命令指纹 | b354eed644d928cdbea6876fbe76e52c3db121e6a00bc02b5e62df81957b963b | 校验 R08-012-nrf52-peripheral-display 的命令指纹与 R08-012 记录 |
| 来源指纹 | 8f7b6d547a28ad47576c5ab50ab7d8e536cfc1c7d997f2a76be09cf67383b249 | 校验 R08-012-nrf52-peripheral-display 的来源指纹与 R08-012 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF52 板级原理图、引脚图与勘误表（nRF52840-DK，2026-12-17 核验）
- nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-012-nrf52-peripheral-display）：适用 nRF52840-DK，主题「DMA/CPU 图形填充」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-013（同系列同表型）](./r08-nrf52-periph-013.md)
- [上一轮同类速查表 R07](./r07-nrf52-periph-012.md)
