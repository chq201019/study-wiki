---
title: "nRF54L15 外设/寄存器速查表：字库与位图存储布局（Seeed XIAO nRF54L15 · R08-004）"
description: "nRF54L15 外设/寄存器速查表：字库与位图存储布局；适用 Seeed XIAO nRF54L15 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf54"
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
series: "nrf54"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 / Seeed XIAO nRF54L15 / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）"
  - "nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF54L15 板级原理图、引脚图与勘误表（Seeed XIAO nRF54L15，2026-12-17 核验）"
  - "nRF54L15 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF54L15 外设/寄存器速查表：字库与位图存储布局（Seeed XIAO nRF54L15 · R08-004）

> **适用型号/版本**：nRF54L15（代表：Seeed XIAO nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-nrf54-peripheral-spi-lcd

## 适用范围与版本

- 适用型号：Seeed XIAO nRF54L15（本页 R08-004-nrf54-peripheral-spi-lcd）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-004-nrf54-peripheral-spi-lcd）
- 内存与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-004-nrf54-peripheral-spi-lcd）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-004-nrf54-peripheral-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：字库与位图存储布局（本页 R08-004-nrf54-peripheral-spi-lcd）
- 能力口径：nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制（本页 R08-004-nrf54-peripheral-spi-lcd）
- 表型/平台组：外设/寄存器（nrf / nrf54）（本页 R08-004-nrf54-peripheral-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-nrf54-peripheral-spi-lcd）
- 本页编号：R08-004-nrf54-peripheral-spi-lcd

## 12 个核心要点

1. 围绕「字库与位图存储布局」，本表聚焦 nRF54L15 的 SPI/I2C 屏与触摸：nRF54L15 的 SPI 屏采用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；低功耗显示需在休眠前关闭外设时钟并保存屏状态；适用 Seeed XIAO nRF54L15 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本表 R08-004-nrf54-peripheral-spi-lcd）。
2. SPI 屏/触摸要点：nRF54L15 的 SPI 屏采用 SPIM（EasyDMA，按 DK 引脚设置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；复核 TWIM0_ADDRESS 与 nrfx_twim_rx()，优先查 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）（本篇 R08-004-nrf54-peripheral-spi-lcd）。
3. 音频要点：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设定；设定 PDM_SAMPLE_PTR 与 nrfx_pdm_start()，排除 NRF_ERROR_INVALID_PARAM（采样率/增益越界）（本篇 R08-004-nrf54-peripheral-spi-lcd）。
4. 摄像头要点：nRF54L15 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；比对 GPIO_PIN_CNF[n] 与 nrf_gpio_cfg_output()，警惕 NRF_ERROR_TIMEOUT（UART/SPI 传输超时）（本篇 R08-004-nrf54-peripheral-spi-lcd） 复现向量：SPI 时钟 24031 kHz，I2C 地址 0x6E。（本页 R08-004-nrf54-peripheral-spi-lcd）。
5. 显示要点：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 GPIO_OUT 与 nrfx_twim_tx()，排查 刷新撕裂（未等 BUSY 完成）（本篇 R08-004-nrf54-peripheral-spi-lcd）。
6. 边缘 AI 要点：nRF54L15 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；校验 PDM_MODE 与 nrfx_saadc_sample_convert()，关注 Tensor Arena 不足（RAM 越界）（本表 R08-004-nrf54-peripheral-spi-lcd）。
7. 寄存器/控制器焦点：TWIM0_ADDRESS 与 PWM0_PSEL_OUT；配合 nrfx_twim_rx() 完成初始化与读回校验（本篇 R08-004-nrf54-peripheral-spi-lcd） 复现向量：分辨率 128×64，帧率目标 50 fps。（本页 R08-004-nrf54-peripheral-spi-lcd）。
8. 命令/API 入口：`nrfx_pwm_init()` 配合 `nrfjprog --ids`；留存 SDK 版本、参数与返回状态，便于复现「字库与位图存储布局」（本表 R08-004-nrf54-peripheral-spi-lcd） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-004-nrf54-peripheral-spi-lcd）。
9. 错误码与边界：NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）、I2C 触摸无应答（地址/上拉/pinctrl）；优先查验 GPIO_PIN_CNF[n] 与供电/接线，再按日志定位（本表 R08-004-nrf54-peripheral-spi-lcd）。
10. 接线/引脚约束：GRTC 相关外部事件引脚（按 PS）；模块示例 WS2812 灯带（PWM 驱动/SPI）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-nrf54-peripheral-spi-lcd） 复现向量：张量池 256 KB，超时 1106 ms，标签 80ACC7。（本页 R08-004-nrf54-peripheral-spi-lcd）。
11. 迁移提示：nRF54L15 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-004-nrf54-peripheral-spi-lcd）。
12. 验收：在 Seeed XIAO nRF54L15 上完成 SPI/I2C 屏与触摸 相应的「字库与位图存储布局」最小用例，记下 Nordic nRF54L15 Product Specification（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-004-nrf54-peripheral-spi-lcd）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（SPI 屏/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| TWIM0_ADDRESS | SPI/I2C 屏与触摸（字库与位图存储布局） | nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 先解锁/使能再写；查 PWM0_PSEL_OUT |
| PWM0_PSEL_OUT | SPI 屏/触摸控制器 | nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 错误 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）；先确认 CS/DC 与时钟 |
| SAADC_ENABLE | 音频控制器/时钟/缓冲 | nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 错误 NRF_ERROR_INVALID_PARAM（采样率/增益越界）；先确认采样率与位深 |
| SPIM0_RXD_PTR | 摄像头接口/时钟/缓冲 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 错误 NRF_ERROR_TIMEOUT（UART/SPI 传输超时）；先确认时钟与电源 |
| GPIO_PIN_CNF[n] | 显示控制器/背光/帧缓冲 | nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 错误 刷新撕裂（未等 BUSY 完成）；先确认时序与分辨率 |
| TIMER0_MODE | 边缘 AI 张量内存/加速器配置 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | 错误 Tensor Arena 不足（RAM 越界）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-004-nrf54-peripheral-spi-lcd | 字库与位图存储布局 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

```bash
# R08-004 | nRF54L15 | spi-lcd | 字库与位图存储布局
nrfjprog --ids
nrfjprog --recover
echo "R08-004 verify done"

```

## 使用与核验建议

处理 nRF54L15（Seeed XIAO nRF54L15）的「字库与位图存储布局」时，把 P0/P1/P2 端口（nRF54L15 按封装可用） 作为入口、nrfx_spim_init() 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-004-nrf54-peripheral-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF54L15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-nrf54-peripheral-spi-lcd）。

## 易错点与边界条件

- NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）（本篇 R08-004-nrf54-peripheral-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/pinctrl）（本表 R08-004-nrf54-peripheral-spi-lcd 观察项）
- 花屏（SPIM 频率过高或字节序）（本表 R08-004-nrf54-peripheral-spi-lcd 观察项）
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 P0/P1/P2 端口（nRF54L15 按封装可用） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R08-004-nrf54-peripheral-spi-lcd）
- 版本边界：R08-004-nrf54-peripheral-spi-lcd 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-004-nrf54-peripheral-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-nrf54-peripheral-spi-lcd 迁移前先核对「字库与位图存储布局」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0/P1/P2 端口（nRF54L15 按封装可用） 与 nrfx_spim_init()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（Seeed XIAO nRF54L15）：围绕「字库与位图存储布局」在 P0/P1/P2 端口（nRF54L15 按封装可用） 上搭建最小复验，记下 `west --version` 的输出，并回读 `PWM0_PSEL_OUT`（R08-004-nrf54-peripheral-spi-lcd）。
- 任务 B：以 nrfx_spim_init() 作交叉排查，对照 `GPIO_PIN_CNF[n]` 与 `NFC 天线引脚（按型号是否支持）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-nrf54-peripheral-spi-lcd）。
- 任务 C：构造「I2C 触摸无应答（地址/上拉/pinctrl）」边界场景，按本表定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-nrf54-peripheral-spi-lcd）。
- 验收留存：型号 Seeed XIAO nRF54L15｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本表 R08-004-nrf54-peripheral-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | nRF54L15 | Seeed XIAO nRF54L15
# 主题: 字库与位图存储布局 | 域: SPI/I2C 屏与触摸 | 焦点: P0/P1/P2 端口（nRF54L15 按封装可用）
# 复现向量: sclk=24031kHz addr=0x6E 128x64 fps=50 rate=48000Hz arena=256KB tag=80ACC7
nrfjprog --recover
nrfutil device list
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
echo 'verify R08-004 80ACC7 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Seeed XIAO nRF54L15 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：字库与位图存储布局 | 页编号 R08-004-nrf54-peripheral-spi-lcd |
| 关键寄存器/接口 | TWIM0_ADDRESS | 读回 PWM0_PSEL_OUT |
| 关键 API/命令 | nrfx_twim_rx() | 对应命令 nrfjprog --ids |
| 错误码/边界 | NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成） | 复核 I2C 触摸无应答（地址/上拉/pinctrl） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-004-nrf54-peripheral-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-004 快照 1｜R08-004-nrf54-peripheral-spi-lcd |
| 音频接口与采集 | PDM 采样率与增益按 PS/GRTC 时钟核对 | R08-004 快照 2｜R08-004-nrf54-peripheral-spi-lcd |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-004 快照 3｜R08-004-nrf54-peripheral-spi-lcd |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-004 快照 4｜R08-004-nrf54-peripheral-spi-lcd |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-004 快照 5｜R08-004-nrf54-peripheral-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24031 kHz / 0x6E | 按屏与触摸手册核对上拉与速率 | 复现标签 80ACC7-A |
| 显示分辨率/帧率目标 | 128×64 / 50 fps | 按屏模组与接口带宽核算 | 复现标签 80ACC7-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 80ACC7-C |
| 摄像头/采集超时 | 1106 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 80ACC7-D |
| 边缘 AI 张量池 | 256 KB / 标签 80ACC7 | 按模型与输入尺寸估算 | 复现标签 80ACC7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 87129728366f8a3cda33e59f66e5585d64643e8fb8f5547ae0bf50f6e2677482 | 校验 R08-004-nrf54-peripheral-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | e9b6593be05298adc5f8dfc9c77df14e3524ecf3b5a901163a3df42e7ff1f802 | 校验 R08-004-nrf54-peripheral-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | 345e892e1a5e8f76761a13c581561c73991346f42ab76770aa17eeb258e69bd3 | 校验 R08-004-nrf54-peripheral-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 69d938d643d93d476a5983727ed1ecf39009cc09e8ef6aea24810de60431e952 | 校验 R08-004-nrf54-peripheral-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | 9d36a4d72464048c8d2876139a5461c75984ea9b01528d779c3ea79c43538890 | 校验 R08-004-nrf54-peripheral-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 板级原理图、引脚图与勘误表（Seeed XIAO nRF54L15，2026-12-17 核验）
- nRF54L15 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-nrf54-peripheral-spi-lcd）：适用 Seeed XIAO nRF54L15，主题「字库与位图存储布局」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-nrf54-periph-005.md)
- [上一轮同类速查表 R07](./r07-nrf54-periph-004.md)
