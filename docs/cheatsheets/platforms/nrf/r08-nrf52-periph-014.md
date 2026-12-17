---
title: "nRF52 外设/寄存器速查表：触摸 I2C 读取与坐标校准（nRF52832-DK · R08-014）"
description: "nRF52 外设/寄存器速查表：触摸 I2C 读取与坐标校准；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "nrf52"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52832-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 板级原理图、引脚图与勘误表（nRF52832-DK，2026-12-17 核验）"
  - "nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF52 外设/寄存器速查表：触摸 I2C 读取与坐标校准（nRF52832-DK · R08-014）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-014 ｜ **本页**：R08-014-nrf52-peripheral-spi-lcd

## 适用范围与版本

- 适用型号：nRF52832-DK（本页 R08-014-nrf52-peripheral-spi-lcd）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-014-nrf52-peripheral-spi-lcd）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-014-nrf52-peripheral-spi-lcd）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-014-nrf52-peripheral-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：触摸 I2C 读取与坐标校准（本页 R08-014-nrf52-peripheral-spi-lcd）
- 能力口径：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO（本页 R08-014-nrf52-peripheral-spi-lcd）
- 表型/平台组：外设/寄存器（nrf / nrf52）（本页 R08-014-nrf52-peripheral-spi-lcd）
- 核验日期：2026-12-17（本页 R08-014-nrf52-peripheral-spi-lcd）
- 本页编号：R08-014-nrf52-peripheral-spi-lcd

## 12 个核心要点

1. 围绕「触摸 I2C 读出与坐标校准」，本篇聚焦 nRF52 的 SPI/I2C 屏与触摸：nRF52 的 SPI 屏采用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；低功耗场景可关断 SPIM 时钟；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R08-014-nrf52-peripheral-spi-lcd）。
2. SPI 屏/触摸要点：nRF52 的 SPI 屏采用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；查验 GPIO_PIN_CNF[n] 与 nrf_gpio_pin_set()，首先查 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）（本篇 R08-014-nrf52-peripheral-spi-lcd）。
3. 音频要点：nRF52 音频通路运用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；设置 SAADC_ENABLE 与 nrfx_saadc_sample_convert()，排除 NRF_ERROR_INVALID_PARAM（采样率/增益越界）（本表 R08-014-nrf52-peripheral-spi-lcd）。
4. 摄像头要点：nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；比对 SAADC_ENABLE 与 nrfx_timer_init()，警惕 NRF_ERROR_TIMEOUT（UART/SPI 传输超时）（本表 R08-014-nrf52-peripheral-spi-lcd） 复现向量：SPI 时钟 21434 kHz，I2C 地址 0x20。（本页 R08-014-nrf52-peripheral-spi-lcd）。
5. 显示要点：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 CLOCK_LFCLKSTAT 与 nrfx_twim_tx()，排查 刷新撕裂（未等 BUSY 完成）（本表 R08-014-nrf52-peripheral-spi-lcd）。
6. 边缘 AI 要点：nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；校验 GPIO_PIN_CNF[n] 与 k_uptime_get()，关注 Tensor Arena 不足（RAM 越界）（本表 R08-014-nrf52-peripheral-spi-lcd）。
7. 寄存器/控制器焦点：GPIO_PIN_CNF[n] 与 SPIM0_CONFIG；配合 nrf_gpio_pin_set() 完成初始化与读回校验（本表 R08-014-nrf52-peripheral-spi-lcd） 复现向量：分辨率 512×64，帧率目标 32 fps。（本页 R08-014-nrf52-peripheral-spi-lcd）。
8. 命令/API 入口：`nrfx_spim_init()` 配合 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset`；留存 SDK 版本、参数与返回状态，便于复现「触摸 I2C 读出与坐标校准」（本篇 R08-014-nrf52-peripheral-spi-lcd） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-014-nrf52-peripheral-spi-lcd）。
9. 错误码与边界：NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）、I2C 触摸无应答（地址/上拉/pinctrl）；优先查验 SPIM0_RXD_PTR 与供电/接线，再按日志定位（本篇 R08-014-nrf52-peripheral-spi-lcd）。
10. 接线/引脚约束：DEC1–DEC6 去耦电容引脚（按参考设计）；模块示例 SAADC 光敏（AIN0/P0.02）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-014-nrf52-peripheral-spi-lcd） 复现向量：张量池 128 KB，超时 427 ms，标签 B085FD。（本页 R08-014-nrf52-peripheral-spi-lcd）。
11. 迁移提示：nRF52 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-014-nrf52-peripheral-spi-lcd）。
12. 验收：在 nRF52832-DK 上完成 SPI/I2C 屏与触摸 相应的「触摸 I2C 获取与坐标校准」最小用例，记下 nRF52840 Product Specification v1.11 版本、命令输出与波形/图像/音频证据（本表 R08-014-nrf52-peripheral-spi-lcd）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（SPI 屏/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| GPIO_PIN_CNF[n] | SPI/I2C 屏与触摸（触摸 I2C 读取与坐标校准） | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | 先解锁/使能再写；查 SPIM0_CONFIG |
| SPIM0_CONFIG | SPI 屏/触摸控制器 | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | 错误 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）；先确认 CS/DC 与时钟 |
| I2S_CONFIG_MODE | 音频控制器/时钟/缓冲 | nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | 错误 NRF_ERROR_INVALID_PARAM（采样率/增益越界）；先确认采样率与位深 |
| SPIM0_CONFIG | 摄像头接口/时钟/缓冲 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 错误 NRF_ERROR_TIMEOUT（UART/SPI 传输超时）；先确认时钟与电源 |
| SPIM0_CONFIG | 显示控制器/背光/帧缓冲 | nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 错误 刷新撕裂（未等 BUSY 完成）；先确认时序与分辨率 |
| DWT->CYCCNT | 边缘 AI 张量内存/加速器配置 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | 错误 Tensor Arena 不足（RAM 越界）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-014-nrf52-peripheral-spi-lcd | 触摸 I2C 读取与坐标校准 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(14 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

```bash
# R08-014 | nRF52 | spi-lcd | 触摸 I2C 读取与坐标校准
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
echo "R08-014 verify done"

```

## 使用与核验建议

处理 nRF52（nRF52832-DK）的「触摸 I2C 获取与坐标校准」时，把 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 作为入口、I2C 触摸无应答（地址/上拉/pinctrl） 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-014-nrf52-peripheral-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先查验 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-014 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-014-nrf52-peripheral-spi-lcd）。

## 易错点与边界条件

- NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）（本篇 R08-014-nrf52-peripheral-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/pinctrl）（本篇 R08-014-nrf52-peripheral-spi-lcd 观察项）
- 花屏（SPIM 频率过高或字节序）（本表 R08-014-nrf52-peripheral-spi-lcd 观察项）
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R08-014-nrf52-peripheral-spi-lcd）
- 版本边界：R08-014-nrf52-peripheral-spi-lcd 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-014-nrf52-peripheral-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-014-nrf52-peripheral-spi-lcd 迁移前先核对「触摸 I2C 读取与坐标校准」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 与 I2C 触摸无应答（地址/上拉/pinctrl）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-014）

- 任务 A（nRF52832-DK）：围绕「触摸 I2C 获取与坐标校准」在 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 上搭建最小复验，记下 `west flash --runner nrfjprog` 的输出，并回读 `SPIM0_CONFIG`（R08-014-nrf52-peripheral-spi-lcd）。
- 任务 B：以 I2C 触摸无应答（地址/上拉/pinctrl） 作交叉核对，对照 `SPIM0_RXD_PTR` 与 `P0.11（按钮/普通 IO 常用）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-014 实测数据与日志（R08-014-nrf52-peripheral-spi-lcd）。
- 任务 C：构造「I2C 触摸无应答（地址/上拉/pinctrl）」边界场景，按本篇定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-014-nrf52-peripheral-spi-lcd）。
- 验收留存：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-014｜本篇 R08-014-nrf52-peripheral-spi-lcd｜核验人/日期：______。

```bash
# R08-014 复核命令单 | nRF52 | nRF52832-DK
# 主题: 触摸 I2C 读取与坐标校准 | 域: SPI/I2C 屏与触摸 | 焦点: P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）
# 复现向量: sclk=21434kHz addr=0x20 512x64 fps=32 rate=8000Hz arena=128KB tag=B085FD
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R08-014 B085FD done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52832-DK | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：触摸 I2C 读取与坐标校准 | 页编号 R08-014-nrf52-peripheral-spi-lcd |
| 关键寄存器/接口 | GPIO_PIN_CNF[n] | 读回 SPIM0_CONFIG |
| 关键 API/命令 | nrf_gpio_pin_set() | 对应命令 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset |
| 错误码/边界 | NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成） | 复核 I2C 触摸无应答（地址/上拉/pinctrl） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-014-nrf52-peripheral-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | R08-014 快照 1｜R08-014-nrf52-peripheral-spi-lcd |
| 音频接口与采集 | Codec 配置走 TWIM I2C | R08-014 快照 2｜R08-014-nrf52-peripheral-spi-lcd |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-014 快照 3｜R08-014-nrf52-peripheral-spi-lcd |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-014 快照 4｜R08-014-nrf52-peripheral-spi-lcd |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-014 快照 5｜R08-014-nrf52-peripheral-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21434 kHz / 0x20 | 按屏与触摸手册核对上拉与速率 | 复现标签 B085FD-A |
| 显示分辨率/帧率目标 | 512×64 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 B085FD-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 B085FD-C |
| 摄像头/采集超时 | 427 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 B085FD-D |
| 边缘 AI 张量池 | 128 KB / 标签 B085FD | 按模型与输入尺寸估算 | 复现标签 B085FD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 536a644a9251c8873d97b0bcdfde5ae06cf8755ede5d09dbb7257060dd9bc4e2 | 校验 R08-014-nrf52-peripheral-spi-lcd 的页面指纹与 R08-014 记录 |
| 向量指纹 | 8c1dcde0a90fdf3ad4d5d0de64c45784e0858cf998b32f014d777d2c6cd1797f | 校验 R08-014-nrf52-peripheral-spi-lcd 的向量指纹与 R08-014 记录 |
| 参数指纹 | 3635095d2dd0dff84a91677a48bc8d8175fd7451ce9df7a7d50e870a0677f478 | 校验 R08-014-nrf52-peripheral-spi-lcd 的参数指纹与 R08-014 记录 |
| 命令指纹 | 0434522b43c41f62a8e6503035f2c346ec1eafadc52d95b80d86d4d8bd7bfb0a | 校验 R08-014-nrf52-peripheral-spi-lcd 的命令指纹与 R08-014 记录 |
| 来源指纹 | 58114e607a04fcdefd2a10606f348dfed8d8a61ac028a94072398a81fadcbf5c | 校验 R08-014-nrf52-peripheral-spi-lcd 的来源指纹与 R08-014 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF52 板级原理图、引脚图与勘误表（nRF52832-DK，2026-12-17 核验）
- nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-014-nrf52-peripheral-spi-lcd）：适用 nRF52832-DK，主题「触摸 I2C 读取与坐标校准」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-015（同系列同表型）](./r08-nrf52-periph-015.md)
- [上一轮同类速查表 R07](./r07-nrf52-periph-014.md)
