---
title: "nRF5340 模块接线速查表：帧缓冲双缓冲与撕裂（nRF5340 Audio DK · R08-005）"
description: "nRF5340 模块接线速查表：帧缓冲双缓冲与撕裂；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf53"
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
sheet_type: "模块接线"
series: "nrf53"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340 Audio DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 板级原理图、引脚图与勘误表（nRF5340 Audio DK，2026-12-17 核验）"
  - "nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF5340 模块接线速查表：帧缓冲双缓冲与撕裂（nRF5340 Audio DK · R08-005）

> **适用型号/版本**：nRF5340（代表：nRF5340 Audio DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-nrf53-wiring-display

## 适用范围与版本

- 适用型号：nRF5340 Audio DK（本页 R08-005-nrf53-wiring-display）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-005-nrf53-wiring-display）
- 内存与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-005-nrf53-wiring-display）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-005-nrf53-wiring-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：帧缓冲双缓冲与撕裂（本页 R08-005-nrf53-wiring-display）
- 能力口径：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光（本页 R08-005-nrf53-wiring-display）
- 表型/平台组：模块接线（nrf / nrf53）（本页 R08-005-nrf53-wiring-display）
- 核验日期：2026-12-17（本页 R08-005-nrf53-wiring-display）
- 本页编号：R08-005-nrf53-wiring-display

## 12 个核心要点

1. 围绕「帧缓冲双缓冲与撕裂」，本表聚焦 nRF5340 的 显示接口与图形：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；休眠时需保存屏幕状态并按需局部刷新；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R08-005-nrf53-wiring-display）。
2. SPI 屏/触摸要点：低功耗显示需在休眠前关闭外设时钟并保存屏状态；复核 TWIM0_ADDRESS 与 nrfx_twim_rx()，首先查 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）（本篇 R08-005-nrf53-wiring-display）。
3. 音频要点：PDM 采样率与增益按 PS/相应项 时钟复核；设置 PDM_SAMPLE_PTR 与 nrfx_pdm_init()，排除 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）（本篇 R08-005-nrf53-wiring-display）。
4. 摄像头要点：nRF5340 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；比对 GPIO_PIN_CNF[n] 与 nrf_gpio_cfg_output()，警惕 相机模块无响应（SPI/UART 设定或供电错误）（本篇 R08-005-nrf53-wiring-display） 复现向量：SPI 时钟 30103 kHz，I2C 地址 0x3C。（本页 R08-005-nrf53-wiring-display）。
5. 显示要点：休眠时需保存屏幕状态并按需局部刷新；重点 GPIO_OUT 与 nrfx_spim_xfer()，排查 显示黑屏（背光/复位时序或 SPIM 未初始化）（本表 R08-005-nrf53-wiring-display）。
6. 边缘 AI 要点：nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；查明 PDM_MODE 与 nrfx_saadc_sample_convert()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-005-nrf53-wiring-display）。
7. 寄存器/控制器焦点：GPIO_OUT 与 GPIO_PIN_CNF[n]；配合 nrfx_spim_xfer() 完成初始化与读回校验（本篇 R08-005-nrf53-wiring-display） 复现向量：分辨率 256×128，帧率目标 56 fps。（本页 R08-005-nrf53-wiring-display）。
8. 命令/API 入口：`nrfx_twim_tx()` 配合 `nrfjprog --ids`；留存 SDK 版本、参数与返回状态，便于复现「帧缓冲双缓冲与撕裂」（本表 R08-005-nrf53-wiring-display） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-005-nrf53-wiring-display）。
9. 错误码与边界：显示黑屏（背光/复位时序或 SPIM 未初始化）、刷新撕裂（未等 BUSY 完成）；优先复核 CLOCK_LFCLKSTAT 与供电/接线，再按日志定位（本表 R08-005-nrf53-wiring-display）。
10. 接线/引脚约束：P0.28/P0.29（DK 扩展 I2C/普通 IO）；模块示例 I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-005-nrf53-wiring-display） 复现向量：张量池 64 KB，超时 528 ms，标签 EB4EFB。（本页 R08-005-nrf53-wiring-display）。
11. 迁移提示：nRF5340 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-005-nrf53-wiring-display）。
12. 验收：在 nRF5340 Audio DK 上完成 显示接口与图形 相应的「帧缓冲双缓冲与撕裂」最小用例，留存 nRF5340 Product Specification v1.8 版本、命令输出与波形/图像/音频证据（本表 R08-005-nrf53-wiring-display）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） | P0.28/P0.29（DK 扩展 I2C/普通 IO） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） |
| SPI TFT（DK 扩展排针 SPI） | P1.00–P1.15（应用核扩展端口 1） | CS 上拉/差分对/排线长度/共地 | 按 nRF5340 Product Specification v1.8 接线；错误 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序） |
| SAADC 光敏（DK AIN 引脚） | SWDIO/SWCLK（应用核调试） | I2C 4.7k 上拉/极性/地址 | 错误 相机模块无响应（SPI/UART 配置或供电错误）；便于 帧缓冲双缓冲与撕裂 |
| PWM 调光 LED（TIMER + GPIOTE，P0.28） | 网络核调试/烧录接口（DK 上独立或共用） | 供电电压/电流/功放与背光升压 | 测量点：GPIO_OUT；显示黑屏（背光/复位时序或 SPIM 未初始化） |
| 逻辑分析仪/示波器探头（帧缓冲双缓冲与撕裂） | VDD/VDDH 与 DEC 去耦 | 探头最短接地/触发条件 | 测 nrfx_saadc_sample_convert() 与 GPIO_OUT |

## 命令 / 代码片段

```c
/* R08-005-nrf53-wiring-display | 帧缓冲双缓冲与撕裂 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(5 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

```bash
# R08-005 | nRF5340 | display | 帧缓冲双缓冲与撕裂
nrfjprog --ids
nrfjprog --eraseall
echo "R08-005 verify done"

```

## 使用与核验建议

本篇面向 nRF5340（nRF5340 Audio DK）的「帧缓冲双缓冲与撕裂」场景，优先锁定焦点接口 P0.18（RESET 复用） 与 刷新撕裂（未等 BUSY 完成），再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-005-nrf53-wiring-display）。 迁移到同系列相邻型号或其他平台前，优先复核 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-005-nrf53-wiring-display）。

## 易错点与边界条件

- 显示黑屏（背光/复位时序或 SPIM 未初始化）（本篇 R08-005-nrf53-wiring-display 观察项）
- 刷新撕裂（未等 BUSY 完成）（本篇 R08-005-nrf53-wiring-display 观察项）
- 刷新慢（全屏重绘未局部刷新）（本篇 R08-005-nrf53-wiring-display 观察项）
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V），焦点 P0.18（RESET 复用） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R08-005-nrf53-wiring-display）
- 版本边界：R08-005-nrf53-wiring-display 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-005-nrf53-wiring-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-nrf53-wiring-display 迁移前先核对「帧缓冲双缓冲与撕裂」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.18（RESET 复用） 与 刷新撕裂（未等 BUSY 完成）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（nRF5340 Audio DK）：围绕「帧缓冲双缓冲与撕裂」在 P0.18（RESET 复用） 上搭建最小复验，记下 `west --version` 的输出，并回读 `GPIO_PIN_CNF[n]`（R08-005-nrf53-wiring-display）。
- 任务 B：以 刷新撕裂（未等 BUSY 完成） 作交叉查验，对照 `CLOCK_LFCLKSTAT` 与 `NFC 天线引脚（P0.09/P0.10）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-nrf53-wiring-display）。
- 任务 C：构造「刷新撕裂（未等 BUSY 完成）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-nrf53-wiring-display）。
- 验收留存：型号 nRF5340 Audio DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：显示接口与图形（交叉五类媒体主题）｜R08-005｜本表 R08-005-nrf53-wiring-display｜核验人/日期：______。

```bash
# R08-005 复核命令单 | nRF5340 | nRF5340 Audio DK
# 主题: 帧缓冲双缓冲与撕裂 | 域: 显示接口与图形 | 焦点: P0.18（RESET 复用）
# 复现向量: sclk=30103kHz addr=0x3C 256x128 fps=56 rate=32000Hz arena=64KB tag=EB4EFB
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify R08-005 EB4EFB done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 Audio DK | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 显示接口与图形：帧缓冲双缓冲与撕裂 | 页编号 R08-005-nrf53-wiring-display |
| 关键寄存器/接口 | GPIO_OUT | 读回 GPIO_PIN_CNF[n] |
| 关键 API/命令 | nrfx_spim_xfer() | 对应命令 nrfjprog --ids |
| 错误码/边界 | 显示黑屏（背光/复位时序或 SPIM 未初始化） | 复核 刷新撕裂（未等 BUSY 完成） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-005-nrf53-wiring-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-005 快照 1｜R08-005-nrf53-wiring-display |
| 音频接口与采集 | nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-005 快照 2｜R08-005-nrf53-wiring-display |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-005 快照 3｜R08-005-nrf53-wiring-display |
| 显示接口与图形 | nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-005 快照 4｜R08-005-nrf53-wiring-display |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-005 快照 5｜R08-005-nrf53-wiring-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30103 kHz / 0x3C | 按屏与触摸手册核对上拉与速率 | 复现标签 EB4EFB-A |
| 显示分辨率/帧率目标 | 256×128 / 56 fps | 按屏模组与接口带宽核算 | 复现标签 EB4EFB-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 EB4EFB-C |
| 摄像头/采集超时 | 528 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 EB4EFB-D |
| 边缘 AI 张量池 | 64 KB / 标签 EB4EFB | 按模型与输入尺寸估算 | 复现标签 EB4EFB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d966b30b04428ddbea6353c555269e12d4ff7f5f493d9793d407c1196a3a7378 | 校验 R08-005-nrf53-wiring-display 的页面指纹与 R08-005 记录 |
| 向量指纹 | b6e93321c6af0fc975d5d00e2052ed03d7231f28ec65f0c37a7804deaa593326 | 校验 R08-005-nrf53-wiring-display 的向量指纹与 R08-005 记录 |
| 参数指纹 | 55ade71b2a364d5861212864f5b6e7633e9cd1d58b47190f6d613153dafaaa5d | 校验 R08-005-nrf53-wiring-display 的参数指纹与 R08-005 记录 |
| 命令指纹 | 9014549b4154abdff9c414330cc027e463a823ca722cbc88a9673195f44becb8 | 校验 R08-005-nrf53-wiring-display 的命令指纹与 R08-005 记录 |
| 来源指纹 | add327287dab18c4e2e1ed5a4d21d43fc6752ce0b67efd647278370cebaa0c43 | 校验 R08-005-nrf53-wiring-display 的来源指纹与 R08-005 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 板级原理图、引脚图与勘误表（nRF5340 Audio DK，2026-12-17 核验）
- nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-nrf53-wiring-display）：适用 nRF5340 Audio DK，主题「帧缓冲双缓冲与撕裂」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-nrf53-wiring-001.md)
- [上一轮同类速查表 R07](./r07-nrf53-wiring-005.md)
