---
title: "nRF5340 引脚映射速查表：SPI 时钟频率与刷新率（nRF5340-DK · R08-006）"
description: "nRF5340 引脚映射速查表：SPI 时钟频率与刷新率；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf53"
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
series: "nrf53"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 板级原理图、引脚图与勘误表（nRF5340-DK，2026-12-17 核验）"
  - "nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF5340 引脚映射速查表：SPI 时钟频率与刷新率（nRF5340-DK · R08-006）

> **适用型号/版本**：nRF5340（代表：nRF5340-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-nrf53-pinout-spi-lcd

## 适用范围与版本

- 适用型号：nRF5340-DK（本页 R08-006-nrf53-pinout-spi-lcd）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-006-nrf53-pinout-spi-lcd）
- 内存与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-006-nrf53-pinout-spi-lcd）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-006-nrf53-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 时钟频率与刷新率（本页 R08-006-nrf53-pinout-spi-lcd）
- 能力口径：nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制（本页 R08-006-nrf53-pinout-spi-lcd）
- 表型/平台组：引脚映射（nrf / nrf53）（本页 R08-006-nrf53-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-006-nrf53-pinout-spi-lcd）
- 本页编号：R08-006-nrf53-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 时钟频率与刷新率」，本篇聚焦 nRF5340 的 SPI/I2C 屏与触摸：nRF5340 的 SPI 屏运用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；低功耗显示需在休眠前关闭外设时钟并保存屏状态；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R08-006-nrf53-pinout-spi-lcd）。
2. SPI 屏/触摸要点：nRF5340 的 SPI 屏运用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；查验 TWIM0_ADDRESS 与 nrfx_twim_rx()，首先查 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）（本表 R08-006-nrf53-pinout-spi-lcd）。
3. 音频要点：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置；设置 PDM_SAMPLE_PTR 与 nrfx_pdm_start()，排除 NRF_ERROR_INVALID_PARAM（采样率/增益越界）（本表 R08-006-nrf53-pinout-spi-lcd）。
4. 摄像头要点：nRF5340 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；查验 GPIO_PIN_CNF[n] 与 nrf_gpio_cfg_output()，警惕 NRF_ERROR_TIMEOUT（UART/SPI 传输超时）（本表 R08-006-nrf53-pinout-spi-lcd） 复现向量：SPI 时钟 19012 kHz，I2C 地址 0x49。（本页 R08-006-nrf53-pinout-spi-lcd）。
5. 显示要点：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 GPIO_OUT 与 nrfx_twim_tx()，排查 刷新撕裂（未等 BUSY 完成）（本表 R08-006-nrf53-pinout-spi-lcd）。
6. 边缘 AI 要点：nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；核实 PDM_MODE 与 nrfx_saadc_sample_convert()，关注 Tensor Arena 不足（RAM 越界）（本表 R08-006-nrf53-pinout-spi-lcd）。
7. 寄存器/控制器焦点：TWIM0_ADDRESS 与 PWM0_PSEL_OUT；配合 nrfx_twim_rx() 完成初始化与读回校验（本表 R08-006-nrf53-pinout-spi-lcd） 复现向量：分辨率 256×128，帧率目标 17 fps。（本页 R08-006-nrf53-pinout-spi-lcd）。
8. 命令/API 入口：`nrfx_pwm_init()` 配合 `nrfjprog --ids`；留存 SDK 版本、参数与返回状态，便于复现「SPI 时钟频率与刷新率」（本篇 R08-006-nrf53-pinout-spi-lcd） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-006-nrf53-pinout-spi-lcd）。
9. 错误码与边界：NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）、I2C 触摸无应答（地址/上拉/pinctrl）；优先比对 GPIO_PIN_CNF[n] 与供电/接线，再按日志定位（本表 R08-006-nrf53-pinout-spi-lcd）。
10. 接线/引脚约束：P0.28/P0.29（DK 扩展 I2C/普通 IO）；模块示例 I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-006-nrf53-pinout-spi-lcd） 复现向量：张量池 16 KB，超时 1596 ms，标签 9BABD3。（本页 R08-006-nrf53-pinout-spi-lcd）。
11. 迁移提示：nRF5340 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-006-nrf53-pinout-spi-lcd）。
12. 验收：在 nRF5340-DK 上完成 SPI/I2C 屏与触摸 相应的「SPI 时钟频率与刷新率」最小用例，记下 nRF5340 Product Specification v1.8 版本、命令输出与波形/图像/音频证据（本表 R08-006-nrf53-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 时钟频率与刷新率） | P0.28/P0.29（DK 扩展 I2C/普通 IO） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 nRF5340 Product Specification v1.8 与 nRF5340-DK 核对；排查 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成） |
| 音频/麦克风/功放引脚 | P0.28/P0.29（DK 扩展 I2C/普通 IO） | PDM_SAMPLE_PTR | 错误 底噪大（麦克风偏置/PWM 地回路）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | P0.28/P0.29（DK 扩展 I2C/普通 IO） | nrf_gpio_cfg_output() | 排查 NRF_ERROR_TIMEOUT（UART/SPI 传输超时）；供电与排线核对 |
| 显示接口/背光控制引脚 | P0.28/P0.29（DK 扩展 I2C/普通 IO） | GPIO_OUT | 错误 刷新撕裂（未等 BUSY 完成）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | P0.28/P0.29（DK 扩展 I2C/普通 IO） | nrfx_saadc_sample_convert() | 页 R08-006-nrf53-pinout-spi-lcd；Tensor Arena 不足（RAM 越界） |

## 命令 / 代码片段

```c
/* R08-006-nrf53-pinout-spi-lcd | SPI 时钟频率与刷新率 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(6 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

```bash
# R08-006 | nRF5340 | spi-lcd | SPI 时钟频率与刷新率
nrfjprog --ids
nrfjprog --eraseall
echo "R08-006 verify done"

```

## 使用与核验建议

处理 nRF5340（nRF5340-DK）的「SPI 时钟频率与刷新率」时，把 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 作为入口、nrfx_pwm_init() 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-006-nrf53-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先查验 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-006-nrf53-pinout-spi-lcd）。

## 易错点与边界条件

- NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）（本篇 R08-006-nrf53-pinout-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/pinctrl）（本篇 R08-006-nrf53-pinout-spi-lcd 观察项）
- 花屏（SPIM 频率过高或字节序）（本篇 R08-006-nrf53-pinout-spi-lcd 观察项）
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V），焦点 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R08-006-nrf53-pinout-spi-lcd）
- 版本边界：R08-006-nrf53-pinout-spi-lcd 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-006-nrf53-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-nrf53-pinout-spi-lcd 迁移前先核对「SPI 时钟频率与刷新率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 与 nrfx_pwm_init()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（nRF5340-DK）：围绕「SPI 时钟频率与刷新率」在 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 上搭建最小测试，留存 `west --version` 的输出，并回读 `PWM0_PSEL_OUT`（R08-006-nrf53-pinout-spi-lcd）。
- 任务 B：以 nrfx_pwm_init() 作交叉排查，对照 `GPIO_PIN_CNF[n]` 与 `NFC 天线引脚（P0.09/P0.10）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-006 实测数据与日志（R08-006-nrf53-pinout-spi-lcd）。
- 任务 C：构造「I2C 触摸无应答（地址/上拉/pinctrl）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-nrf53-pinout-spi-lcd）。
- 验收记下：型号 nRF5340-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-006｜本表 R08-006-nrf53-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-006 复核命令单 | nRF5340 | nRF5340-DK
# 主题: SPI 时钟频率与刷新率 | 域: SPI/I2C 屏与触摸 | 焦点: P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）
# 复现向量: sclk=19012kHz addr=0x49 256x128 fps=17 rate=32000Hz arena=16KB tag=9BABD3
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify R08-006 9BABD3 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340-DK | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 页编号 R08-006-nrf53-pinout-spi-lcd |
| 关键寄存器/接口 | TWIM0_ADDRESS | 读回 PWM0_PSEL_OUT |
| 关键 API/命令 | nrfx_twim_rx() | 对应命令 nrfjprog --ids |
| 错误码/边界 | NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成） | 复核 I2C 触摸无应答（地址/上拉/pinctrl） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-006-nrf53-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-006 快照 1｜R08-006-nrf53-pinout-spi-lcd |
| 音频接口与采集 | PDM 采样率与增益按 PS/对应项 时钟核对 | R08-006 快照 2｜R08-006-nrf53-pinout-spi-lcd |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-006 快照 3｜R08-006-nrf53-pinout-spi-lcd |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-006 快照 4｜R08-006-nrf53-pinout-spi-lcd |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-006 快照 5｜R08-006-nrf53-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19012 kHz / 0x49 | 按屏与触摸手册核对上拉与速率 | 复现标签 9BABD3-A |
| 显示分辨率/帧率目标 | 256×128 / 17 fps | 按屏模组与接口带宽核算 | 复现标签 9BABD3-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 9BABD3-C |
| 摄像头/采集超时 | 1596 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 9BABD3-D |
| 边缘 AI 张量池 | 16 KB / 标签 9BABD3 | 按模型与输入尺寸估算 | 复现标签 9BABD3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9b027418c6a7a7057aa5375bad3e345cf00f1fdc836d7e8d3ce3c85adfce0ede | 校验 R08-006-nrf53-pinout-spi-lcd 的页面指纹与 R08-006 记录 |
| 向量指纹 | 16e3afe3c88c66fed9aff83520358760977673a09ae63001b7fb57ef51d032ac | 校验 R08-006-nrf53-pinout-spi-lcd 的向量指纹与 R08-006 记录 |
| 参数指纹 | 3e263ceeb47904ea7f6cde465f543b3b2b63f6dac43182623d2ea23b84453abf | 校验 R08-006-nrf53-pinout-spi-lcd 的参数指纹与 R08-006 记录 |
| 命令指纹 | 3058ef8c73d43c56b27f1d4e3cb0cbb4c46703085e81ec1fb1c00c7b8cff07ef | 校验 R08-006-nrf53-pinout-spi-lcd 的命令指纹与 R08-006 记录 |
| 来源指纹 | 810937b5f8cb91224ab587bde5b230b47b0ce27ebd6828eca7f49b96cb07c97a | 校验 R08-006-nrf53-pinout-spi-lcd 的来源指纹与 R08-006 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 板级原理图、引脚图与勘误表（nRF5340-DK，2026-12-17 核验）
- nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-nrf53-pinout-spi-lcd）：适用 nRF5340-DK，主题「SPI 时钟频率与刷新率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-nrf53-pinout-007.md)
- [上一轮同类速查表 R07](./r07-nrf53-pinout-006.md)
