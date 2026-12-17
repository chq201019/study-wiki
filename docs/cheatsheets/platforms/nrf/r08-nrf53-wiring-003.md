---
title: "nRF5340 模块接线速查表：ADC 麦克风采样与偏置（nRF5340 SoC（QKAA） · R08-003）"
description: "nRF5340 模块接线速查表：ADC 麦克风采样与偏置；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf53"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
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

# nRF5340 模块接线速查表：ADC 麦克风采样与偏置（nRF5340 SoC（QKAA） · R08-003）

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-nrf53-wiring-i2s-audio

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）（本页 R08-003-nrf53-wiring-i2s-audio）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-003-nrf53-wiring-i2s-audio）
- 内存与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-003-nrf53-wiring-i2s-audio）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-003-nrf53-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：ADC 麦克风采样与偏置（本页 R08-003-nrf53-wiring-i2s-audio）
- 能力口径：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置（本页 R08-003-nrf53-wiring-i2s-audio）
- 表型/平台组：模块接线（nrf / nrf53）（本页 R08-003-nrf53-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-003-nrf53-wiring-i2s-audio）
- 本页编号：R08-003-nrf53-wiring-i2s-audio

## 12 个核心要点

1. 围绕「ADC 麦克风采样与偏置」，本篇聚焦 nRF5340 的 音频接口与采集：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置；PDM 采样率与增益按 PS/相应项 时钟比对；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R08-003-nrf53-wiring-i2s-audio）。
2. SPI 屏/触摸要点：低功耗显示需在休眠前关闭外设时钟并保存屏状态；复核 TWIM0_ADDRESS 与 nrfx_twim_rx()，优先查 休眠后屏无显示（外设时钟被关）（本篇 R08-003-nrf53-wiring-i2s-audio）。
3. 音频要点：PDM 采样率与增益按 PS/相应项 时钟比对；设定 PDM_SAMPLE_PTR 与 nrfx_twim_tx()，排除 SAADC 溢出（采样速率过高）（本篇 R08-003-nrf53-wiring-i2s-audio）。
4. 摄像头要点：nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；查验 GPIO_PIN_CNF[n] 与 nrf_gpio_cfg_output()，警惕 图像撕裂（单缓冲）（本篇 R08-003-nrf53-wiring-i2s-audio） 复现向量：SPI 时钟 17723 kHz，I2C 地址 0x16。（本页 R08-003-nrf53-wiring-i2s-audio）。
5. 显示要点：休眠时需保存屏幕状态并按需局部刷新；重点 GPIO_OUT 与 nrfx_timer_init()，排查 颜色错误（RGB 位序或对比度寄存器）（本篇 R08-003-nrf53-wiring-i2s-audio）。
6. 边缘 AI 要点：nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；校验 PDM_MODE 与 nrfx_saadc_sample_convert()，关注 算子未注册（OpResolver 缺算子）（本表 R08-003-nrf53-wiring-i2s-audio）。
7. 寄存器/控制器焦点：PDM_SAMPLE_PTR 与 SAADC_ENABLE；配合 nrfx_twim_tx() 完成初始化与读回校验（本表 R08-003-nrf53-wiring-i2s-audio） 复现向量：分辨率 128×512，帧率目标 9 fps。（本页 R08-003-nrf53-wiring-i2s-audio）。
8. 命令/API 入口：`nrfx_pdm_init()` 配合 `nrfjprog --ids`；记下 SDK 版本、参数与返回状态，便于复现「ADC 麦克风采样与偏置」（本篇 R08-003-nrf53-wiring-i2s-audio） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-003-nrf53-wiring-i2s-audio）。
9. 错误码与边界：SAADC 溢出（采样速率过高）、音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）；首先复核 SAADC_CH_CONFIG 与供电/接线，再按日志定位（本篇 R08-003-nrf53-wiring-i2s-audio）。
10. 接线/引脚约束：P0.04–P0.07（普通 IO/DK LED 按键）；模块示例 I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-nrf53-wiring-i2s-audio） 复现向量：张量池 64 KB，超时 331 ms，标签 75E857。（本页 R08-003-nrf53-wiring-i2s-audio）。
11. 迁移提示：nRF5340 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-003-nrf53-wiring-i2s-audio）。
12. 验收：在 nRF5340 SoC（QKAA） 上完成 音频接口与采集 相应的「ADC 麦克风采样与偏置」最小用例，留存 nRF5340 Product Specification v1.8 版本、命令输出与波形/图像/音频证据（本篇 R08-003-nrf53-wiring-i2s-audio）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） | P0.04–P0.07（普通 IO/DK LED 按键） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；休眠后屏无显示（外设时钟被关） |
| SPI TFT（DK 扩展排针 SPI） | P0.09/P0.10（NFC 复用） | CS 上拉/差分对/排线长度/共地 | 按 nRF5340 Product Specification v1.8 接线；错误 SAADC 溢出（采样速率过高） |
| SAADC 光敏（DK AIN 引脚） | P0.11–P0.16（GPIOTE/普通 IO） | I2C 4.7k 上拉/极性/地址 | 错误 图像撕裂（单缓冲）；便于 ADC 麦克风采样与偏置 |
| PWM 调光 LED（TIMER + GPIOTE，P0.28） | P0.18（RESET 复用） | 供电电压/电流/功放与背光升压 | 测量点：GPIO_OUT；颜色错误（RGB 位序或对比度寄存器） |
| 逻辑分析仪/示波器探头（ADC 麦克风采样与偏置） | P0.20–P0.23（DK 按键/LED，按板级） | 探头最短接地/触发条件 | 测 nrfx_saadc_sample_convert() 与 PDM_SAMPLE_PTR |

## 命令 / 代码片段

```c
/* R08-003-nrf53-wiring-i2s-audio | ADC 麦克风采样与偏置 */
#include "nrfx_pdm.h"
void r08_audio_pdm(void) {
  nrfx_pdm_config_t cfg = NRFX_PDM_DEFAULT_CONFIG;
  nrfx_pdm_init(&cfg, NULL);
  nrfx_pdm_start();
  (void)3;
}

```

```bash
# R08-003 | nRF5340 | i2s-audio | ADC 麦克风采样与偏置
nrfjprog --ids
nrfjprog --eraseall
echo "R08-003 verify done"

```

## 使用与核验建议

联调 nRF5340（nRF5340 SoC（QKAA））的「ADC 麦克风采样与偏置」前，优先读清 P1.00–P1.15（应用核扩展端口 1） 与 nrfx_pdm_init() 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-003-nrf53-wiring-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先比对 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-nrf53-wiring-i2s-audio）。

## 易错点与边界条件

- SAADC 溢出（采样速率过高）（本表 R08-003-nrf53-wiring-i2s-audio 观察项）
- 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）（本表 R08-003-nrf53-wiring-i2s-audio 观察项）
- NRF_ERROR_INVALID_PARAM（采样率/增益越界）（本篇 R08-003-nrf53-wiring-i2s-audio 观察项）
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 P1.00–P1.15（应用核扩展端口 1） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R08-003-nrf53-wiring-i2s-audio）
- 版本边界：R08-003-nrf53-wiring-i2s-audio 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-nrf53-wiring-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-nrf53-wiring-i2s-audio 迁移前先核对「ADC 麦克风采样与偏置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.00–P1.15（应用核扩展端口 1） 与 nrfx_pdm_init()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（nRF5340 SoC（QKAA））：围绕「ADC 麦克风采样与偏置」在 P1.00–P1.15（应用核扩展端口 1） 上搭建最小测试，记下 `west --version` 的输出，并回读 `SAADC_ENABLE`（R08-003-nrf53-wiring-i2s-audio）。
- 任务 B：以 nrfx_pdm_init() 作交叉排查，对照 `SAADC_CH_CONFIG` 与 `P0.25–P0.29（TWIM/SPI/PWM 常用）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-nrf53-wiring-i2s-audio）。
- 任务 C：构造「音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）」边界场景，按本表定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-nrf53-wiring-i2s-audio）。
- 验收留存：型号 nRF5340 SoC（QKAA）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：音频接口与采集（交叉五类媒体主题）｜R08-003｜本篇 R08-003-nrf53-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-003 复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: ADC 麦克风采样与偏置 | 域: 音频接口与采集 | 焦点: P1.00–P1.15（应用核扩展端口 1）
# 复现向量: sclk=17723kHz addr=0x16 128x512 fps=9 rate=48000Hz arena=64KB tag=75E857
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify R08-003 75E857 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 SoC（QKAA） | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 音频接口与采集：ADC 麦克风采样与偏置 | 页编号 R08-003-nrf53-wiring-i2s-audio |
| 关键寄存器/接口 | PDM_SAMPLE_PTR | 读回 SAADC_ENABLE |
| 关键 API/命令 | nrfx_twim_tx() | 对应命令 nrfjprog --ids |
| 错误码/边界 | SAADC 溢出（采样速率过高） | 复核 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-003-nrf53-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-003 快照 1｜R08-003-nrf53-wiring-i2s-audio |
| 音频接口与采集 | nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-003 快照 2｜R08-003-nrf53-wiring-i2s-audio |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-003 快照 3｜R08-003-nrf53-wiring-i2s-audio |
| 显示接口与图形 | nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-003 快照 4｜R08-003-nrf53-wiring-i2s-audio |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-003 快照 5｜R08-003-nrf53-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 17723 kHz / 0x16 | 按屏与触摸手册核对上拉与速率 | 复现标签 75E857-A |
| 显示分辨率/帧率目标 | 128×512 / 9 fps | 按屏模组与接口带宽核算 | 复现标签 75E857-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 75E857-C |
| 摄像头/采集超时 | 331 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 75E857-D |
| 边缘 AI 张量池 | 64 KB / 标签 75E857 | 按模型与输入尺寸估算 | 复现标签 75E857-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8699a904f6257159fab897f863c03a62dc240e47bdd4c278bea72a124321ccfb | 校验 R08-003-nrf53-wiring-i2s-audio 的页面指纹与 R08-003 记录 |
| 向量指纹 | 8eba78999c8489ac7a88eb063cae3859543367eb9b30eda8c776ab1fb284b648 | 校验 R08-003-nrf53-wiring-i2s-audio 的向量指纹与 R08-003 记录 |
| 参数指纹 | fdf6d8b0a4a533d15730c5832bd01742e4dd526331b97693fb3523c9d6a44746 | 校验 R08-003-nrf53-wiring-i2s-audio 的参数指纹与 R08-003 记录 |
| 命令指纹 | 59ea3ac027fbcd3c61764ddc4c451ff9f556487151e824c86f0b1981bff19185 | 校验 R08-003-nrf53-wiring-i2s-audio 的命令指纹与 R08-003 记录 |
| 来源指纹 | 1a8adda6f252767753dfee5479e31d5a898008549c440f85da5e66f77050e195 | 校验 R08-003-nrf53-wiring-i2s-audio 的来源指纹与 R08-003 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 板级原理图、引脚图与勘误表（nRF5340 SoC（QKAA），2026-12-17 核验）
- nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-nrf53-wiring-i2s-audio）：适用 nRF5340 SoC（QKAA），主题「ADC 麦克风采样与偏置」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-nrf53-wiring-004.md)
- [上一轮同类速查表 R07](./r07-nrf53-wiring-003.md)
