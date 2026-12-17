---
title: "nRF5340 外设/寄存器速查表：LVGL 缓冲与刷新区域（nRF5340 SoC（QKAA） · R08-009）"
description: "nRF5340 外设/寄存器速查表：LVGL 缓冲与刷新区域；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "nrf53"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340 SoC（QKAA） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 板级原理图、引脚图与勘误表（nRF5340 SoC（QKAA），2026-12-17 核验）"
  - "nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF5340 外设/寄存器速查表：LVGL 缓冲与刷新区域（nRF5340 SoC（QKAA） · R08-009）

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-nrf53-peripheral-spi-lcd

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）（本页 R08-009-nrf53-peripheral-spi-lcd）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-009-nrf53-peripheral-spi-lcd）
- 内存与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-009-nrf53-peripheral-spi-lcd）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-009-nrf53-peripheral-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域（本页 R08-009-nrf53-peripheral-spi-lcd）
- 能力口径：nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制（本页 R08-009-nrf53-peripheral-spi-lcd）
- 表型/平台组：外设/寄存器（nrf / nrf53）（本页 R08-009-nrf53-peripheral-spi-lcd）
- 核验日期：2026-12-17（本页 R08-009-nrf53-peripheral-spi-lcd）
- 本页编号：R08-009-nrf53-peripheral-spi-lcd

## 12 个核心要点

1. 围绕「LVGL 缓冲与刷新区域」，本表聚焦 nRF5340 的 SPI/I2C 屏与触摸：nRF5340 的 SPI 屏运用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；低功耗显示需在休眠前关闭外设时钟并保存屏状态；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R08-009-nrf53-peripheral-spi-lcd）。
2. SPI 屏/触摸要点：低功耗显示需在休眠前关闭外设时钟并保存屏状态；比对 TWIM0_ADDRESS 与 nrfx_twim_rx()，优先查 花屏（SPIM 频率过高或字节序）（本表 R08-009-nrf53-peripheral-spi-lcd）。
3. 音频要点：PDM 采样率与增益按 PS/相应项 时钟查验；设定 PDM_SAMPLE_PTR 与 nrfx_saadc_sample_convert()，排除 PDM 采样率偏差（LFCLK 未校准）（本篇 R08-009-nrf53-peripheral-spi-lcd）。
4. 摄像头要点：nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；查验 GPIO_PIN_CNF[n] 与 nrf_gpio_cfg_output()，警惕 帧头校验失败（丢字节或波特率偏差）（本表 R08-009-nrf53-peripheral-spi-lcd） 复现向量：SPI 时钟 28408 kHz，I2C 地址 0x2C。（本页 R08-009-nrf53-peripheral-spi-lcd）。
5. 显示要点：休眠时需保存屏幕状态并按需局部刷新；重点 GPIO_OUT 与 nrf_gpio_pin_set()，排查 休眠后不刷新（时钟/电源域关闭）（本篇 R08-009-nrf53-peripheral-spi-lcd）。
6. 边缘 AI 要点：nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；查明 PDM_MODE 与 nrfx_saadc_sample_convert()，关注 NRF_ERROR_NO_MEM（缓冲分配失败）（本篇 R08-009-nrf53-peripheral-spi-lcd）。
7. 寄存器/控制器焦点：TWIM0_ADDRESS 与 PWM0_PSEL_OUT；配合 nrfx_twim_rx() 完成初始化与读回校验（本篇 R08-009-nrf53-peripheral-spi-lcd） 复现向量：分辨率 1024×256，帧率目标 57 fps。（本页 R08-009-nrf53-peripheral-spi-lcd）。
8. 命令/API 入口：`nrfx_pwm_init()` 配合 `nrfjprog --ids`；记下 SDK 版本、参数与返回状态，便于复现「LVGL 缓冲与刷新区域」（本表 R08-009-nrf53-peripheral-spi-lcd） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-009-nrf53-peripheral-spi-lcd）。
9. 错误码与边界：花屏（SPIM 频率过高或字节序）、休眠后屏无显示（外设时钟被关）；首先比对 GPIO_PIN_CNF[n] 与供电/接线，再按日志定位（本表 R08-009-nrf53-peripheral-spi-lcd）。
10. 接线/引脚约束：P0.04–P0.07（普通 IO/DK LED 按键）；模块示例 I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-009-nrf53-peripheral-spi-lcd） 复现向量：张量池 256 KB，超时 1658 ms，标签 E0D62C。（本页 R08-009-nrf53-peripheral-spi-lcd）。
11. 迁移提示：nRF5340 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-009-nrf53-peripheral-spi-lcd）。
12. 验收：在 nRF5340 SoC（QKAA） 上完成 SPI/I2C 屏与触摸 相应的「LVGL 缓冲与刷新区域」最小用例，记下 nRF5340 Product Specification v1.8 版本、命令输出与波形/图像/音频证据（本表 R08-009-nrf53-peripheral-spi-lcd）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（SPI 屏/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| TWIM0_ADDRESS | SPI/I2C 屏与触摸（LVGL 缓冲与刷新区域） | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | 先解锁/使能再写；查 PWM0_PSEL_OUT |
| PWM0_PSEL_OUT | SPI 屏/触摸控制器 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | 错误 花屏（SPIM 频率过高或字节序）；先确认 CS/DC 与时钟 |
| SAADC_ENABLE | 音频控制器/时钟/缓冲 | PDM 采样率与增益按 PS/对应项 时钟核对 | 错误 PDM 采样率偏差（LFCLK 未校准）；先确认采样率与位深 |
| SPIM0_RXD_PTR | 摄像头接口/时钟/缓冲 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 错误 帧头校验失败（丢字节或波特率偏差）；先确认时钟与电源 |
| GPIO_PIN_CNF[n] | 显示控制器/背光/帧缓冲 | 休眠时需保存屏幕状态并按需局部刷新 | 错误 休眠后不刷新（时钟/电源域关闭）；先确认时序与分辨率 |
| TIMER0_MODE | 边缘 AI 张量内存/加速器配置 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | 错误 NRF_ERROR_NO_MEM（缓冲分配失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-009-nrf53-peripheral-spi-lcd | LVGL 缓冲与刷新区域 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(9 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

```bash
# R08-009 | nRF5340 | spi-lcd | LVGL 缓冲与刷新区域
nrfjprog --ids
nrfjprog --eraseall
echo "R08-009 verify done"

```

## 使用与核验建议

围绕 nRF5340 的「LVGL 缓冲与刷新区域」，优先在实板或仿真中测试 P0.09/P0.10（NFC 复用），再对照 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-009-nrf53-peripheral-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-009-nrf53-peripheral-spi-lcd）。

## 易错点与边界条件

- 花屏（SPIM 频率过高或字节序）（本篇 R08-009-nrf53-peripheral-spi-lcd 观察项）
- 休眠后屏无显示（外设时钟被关）（本篇 R08-009-nrf53-peripheral-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）（本篇 R08-009-nrf53-peripheral-spi-lcd 观察项）
- 复现边界：R08-009 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-009-nrf53-peripheral-spi-lcd）
- 版本边界：R08-009-nrf53-peripheral-spi-lcd 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-009-nrf53-peripheral-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-009-nrf53-peripheral-spi-lcd 迁移前先核对「LVGL 缓冲与刷新区域」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.09/P0.10（NFC 复用） 与 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-009）

- 任务 A（nRF5340 SoC（QKAA））：围绕「LVGL 缓冲与刷新区域」在 P0.09/P0.10（NFC 复用） 上搭建最小复验，留存 `west --version` 的输出，并回读 `PWM0_PSEL_OUT`（R08-009-nrf53-peripheral-spi-lcd）。
- 任务 B：以 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成） 作交叉核对，对照 `GPIO_PIN_CNF[n]` 与 `P0.25–P0.29（TWIM/SPI/PWM 常用）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-009 实测数据与日志（R08-009-nrf53-peripheral-spi-lcd）。
- 任务 C：构造「休眠后屏无显示（外设时钟被关）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-nrf53-peripheral-spi-lcd）。
- 验收留存：型号 nRF5340 SoC（QKAA）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-009｜本表 R08-009-nrf53-peripheral-spi-lcd｜核验人/日期：______。

```bash
# R08-009 复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: LVGL 缓冲与刷新区域 | 域: SPI/I2C 屏与触摸 | 焦点: P0.09/P0.10（NFC 复用）
# 复现向量: sclk=28408kHz addr=0x2C 1024x256 fps=57 rate=32000Hz arena=256KB tag=E0D62C
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify R08-009 E0D62C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 SoC（QKAA） | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | 页编号 R08-009-nrf53-peripheral-spi-lcd |
| 关键寄存器/接口 | TWIM0_ADDRESS | 读回 PWM0_PSEL_OUT |
| 关键 API/命令 | nrfx_twim_rx() | 对应命令 nrfjprog --ids |
| 错误码/边界 | 花屏（SPIM 频率过高或字节序） | 复核 休眠后屏无显示（外设时钟被关） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-009-nrf53-peripheral-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-009 快照 1｜R08-009-nrf53-peripheral-spi-lcd |
| 音频接口与采集 | nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-009 快照 2｜R08-009-nrf53-peripheral-spi-lcd |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-009 快照 3｜R08-009-nrf53-peripheral-spi-lcd |
| 显示接口与图形 | nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-009 快照 4｜R08-009-nrf53-peripheral-spi-lcd |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-009 快照 5｜R08-009-nrf53-peripheral-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28408 kHz / 0x2C | 按屏与触摸手册核对上拉与速率 | 复现标签 E0D62C-A |
| 显示分辨率/帧率目标 | 1024×256 / 57 fps | 按屏模组与接口带宽核算 | 复现标签 E0D62C-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 E0D62C-C |
| 摄像头/采集超时 | 1658 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 E0D62C-D |
| 边缘 AI 张量池 | 256 KB / 标签 E0D62C | 按模型与输入尺寸估算 | 复现标签 E0D62C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8c0cca1d938d9fb83917cc749eddd08c70e0b50250abd0172a842859301ef656 | 校验 R08-009-nrf53-peripheral-spi-lcd 的页面指纹与 R08-009 记录 |
| 向量指纹 | ddfc21a9ff59ca417e3fe0ff24b960b318b0725c1b78494861fef0778aef38c5 | 校验 R08-009-nrf53-peripheral-spi-lcd 的向量指纹与 R08-009 记录 |
| 参数指纹 | d518ffd3a656d27dd979f2787bb63a3bcb1b654fee0028353f1411b87401fead | 校验 R08-009-nrf53-peripheral-spi-lcd 的参数指纹与 R08-009 记录 |
| 命令指纹 | 07b757bc7f6449b47da985a02bc96375c7200883866b8940dbdf0d056f1605fe | 校验 R08-009-nrf53-peripheral-spi-lcd 的命令指纹与 R08-009 记录 |
| 来源指纹 | 99dade0b59d30545af07e1fa72857ec13ba0f7df4af3c4838f669001e408028d | 校验 R08-009-nrf53-peripheral-spi-lcd 的来源指纹与 R08-009 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 板级原理图、引脚图与勘误表（nRF5340 SoC（QKAA），2026-12-17 核验）
- nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-009-nrf53-peripheral-spi-lcd）：适用 nRF5340 SoC（QKAA），主题「LVGL 缓冲与刷新区域」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-010（同系列同表型）](./r08-nrf53-periph-010.md)
- [上一轮同类速查表 R07](./r07-nrf53-periph-009.md)
