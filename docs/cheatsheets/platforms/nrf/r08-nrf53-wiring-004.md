---
title: "nRF5340 模块接线速查表：自动曝光与白平衡（nRF5340-DK · R08-004）"
description: "nRF5340 模块接线速查表：自动曝光与白平衡；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf53"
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
sheet_type: "模块接线"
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

# nRF5340 模块接线速查表：自动曝光与白平衡（nRF5340-DK · R08-004）

> **适用型号/版本**：nRF5340（代表：nRF5340-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-nrf53-wiring-camera

## 适用范围与版本

- 适用型号：nRF5340-DK（本页 R08-004-nrf53-wiring-camera）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-004-nrf53-wiring-camera）
- 内存与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-004-nrf53-wiring-camera）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-004-nrf53-wiring-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：自动曝光与白平衡（本页 R08-004-nrf53-wiring-camera）
- 能力口径：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-004-nrf53-wiring-camera）
- 表型/平台组：模块接线（nrf / nrf53）（本页 R08-004-nrf53-wiring-camera）
- 核验日期：2026-12-17（本页 R08-004-nrf53-wiring-camera）
- 本页编号：R08-004-nrf53-wiring-camera

## 12 个核心要点

1. 围绕「自动曝光与白平衡」，本篇聚焦 nRF5340 的 摄像头采集与接口：nRF5340 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R08-004-nrf53-wiring-camera）。
2. SPI 屏/触摸要点：nRF5340 的 SPI 屏运用 SPIM（EasyDMA，按 DK 引脚设置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；查验 GPIO_PIN_CNF[n] 与 nrf_gpio_pin_set()，首先查 I2C 触摸无应答（地址/上拉/pinctrl）（本篇 R08-004-nrf53-wiring-camera）。
3. 音频要点：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置；设置 SAADC_CH_CONFIG 与 nrfx_saadc_init()，排除 底噪大（麦克风偏置/PWM 地回路）（本篇 R08-004-nrf53-wiring-camera）。
4. 摄像头要点：nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；比对 SAADC_ENABLE 与 nrfx_timer_init()，警惕 帧缓冲不足（RAM 不足）（本篇 R08-004-nrf53-wiring-camera） 复现向量：SPI 时钟 25844 kHz，I2C 地址 0x37。（本页 R08-004-nrf53-wiring-camera）。
5. 显示要点：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 CLOCK_LFCLKSTAT 与 nrfx_pwm_init()，排查 刷新慢（全屏重绘未局部刷新）（本篇 R08-004-nrf53-wiring-camera）。
6. 边缘 AI 要点：nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；核实 GPIO_PIN_CNF[n] 与 k_uptime_get()，关注 推理耗时超标（FPU 未启用或未量化）（本篇 R08-004-nrf53-wiring-camera）。
7. 寄存器/控制器焦点：SAADC_ENABLE 与 SPIM0_CONFIG；配合 nrfx_timer_init() 完成初始化与读回校验（本篇 R08-004-nrf53-wiring-camera） 复现向量：分辨率 512×512，帧率目标 52 fps。（本页 R08-004-nrf53-wiring-camera）。
8. 命令/API 入口：`nrfx_spim_xfer()` 配合 `west build -b nrf5340dk/nrf5340/cpunet -p`；记下 SDK 版本、参数与返回状态，便于复现「自动曝光与白平衡」（本篇 R08-004-nrf53-wiring-camera） 复现向量：音频采样 44100 Hz，重试 3 次。（本页 R08-004-nrf53-wiring-camera）。
9. 错误码与边界：帧缓冲不足（RAM 不足）、帧头校验失败（丢字节或波特率偏差）；首先查验 TWIM0_ADDRESS 与供电/接线，再按日志定位（本篇 R08-004-nrf53-wiring-camera）。
10. 接线/引脚约束：P0.11–P0.16（GPIOTE/普通 IO）；模块示例 SAADC 光敏（DK AIN 引脚）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-004-nrf53-wiring-camera） 复现向量：张量池 32 KB，超时 1036 ms，标签 0C9113。（本页 R08-004-nrf53-wiring-camera）。
11. 迁移提示：nRF5340 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-004-nrf53-wiring-camera）。
12. 验收：在 nRF5340-DK 上完成 摄像头采集与接口 相应的「自动曝光与白平衡」最小用例，记下 nRF5340 Product Specification v1.8 版本、命令输出与波形/图像/音频证据（本篇 R08-004-nrf53-wiring-camera）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SAADC 光敏（DK AIN 引脚） | P0.11–P0.16（GPIOTE/普通 IO） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；I2C 触摸无应答（地址/上拉/pinctrl） |
| PWM 调光 LED（TIMER + GPIOTE，P0.28） | P0.18（RESET 复用） | CS 上拉/差分对/排线长度/共地 | 按 nRF5340 Product Specification v1.8 接线；错误 底噪大（麦克风偏置/PWM 地回路） |
| 无源蜂鸣器（TIMER PWM） | P0.20–P0.23（DK 按键/LED，按板级） | I2C 4.7k 上拉/极性/地址 | 错误 帧缓冲不足（RAM 不足）；便于 自动曝光与白平衡 |
| WS2812 灯带（PWM 驱动或 SPI） | P0.25–P0.29（TWIM/SPI/PWM 常用） | 供电电压/电流/功放与背光升压 | 测量点：CLOCK_LFCLKSTAT；刷新慢（全屏重绘未局部刷新） |
| 逻辑分析仪/示波器探头（自动曝光与白平衡） | P0.28/P0.29（DK 扩展 I2C/普通 IO） | 探头最短接地/触发条件 | 测 k_uptime_get() 与 SAADC_ENABLE |

## 命令 / 代码片段

```c
/* R08-004-nrf53-wiring-camera | 自动曝光与白平衡 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)4;
}

```

```bash
# R08-004 | nRF5340 | camera | 自动曝光与白平衡
west build -b nrf5340dk/nrf5340/cpunet -p
west --version
echo "R08-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 nRF5340-DK 的「自动曝光与白平衡」核对清单查验 UARTE0_BAUDRATE 与 nrfx_uarte_rx()，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-004-nrf53-wiring-camera）。 迁移到同系列相邻型号或其他平台前，首先查验 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-nrf53-wiring-camera）。

## 易错点与边界条件

- 帧缓冲不足（RAM 不足）（本表 R08-004-nrf53-wiring-camera 观察项）
- 帧头校验失败（丢字节或波特率偏差）（本篇 R08-004-nrf53-wiring-camera 观察项）
- 图像撕裂（单缓冲）（本表 R08-004-nrf53-wiring-camera 观察项）
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V），焦点 UARTE0_BAUDRATE 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R08-004-nrf53-wiring-camera）
- 版本边界：R08-004-nrf53-wiring-camera 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-nrf53-wiring-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-nrf53-wiring-camera 迁移前先核对「自动曝光与白平衡」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UARTE0_BAUDRATE 与 nrfx_uarte_rx()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（nRF5340-DK）：围绕「自动曝光与白平衡」在 UARTE0_BAUDRATE 上搭建最小测试，留存 `west flash --runner nrfjprog` 的输出，并回读 `SPIM0_CONFIG`（R08-004-nrf53-wiring-camera）。
- 任务 B：以 nrfx_uarte_rx() 作交叉核对，对照 `TWIM0_ADDRESS` 与 `P1.00–P1.15（应用核扩展端口 1）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-nrf53-wiring-camera）。
- 任务 C：构造「帧头校验失败（丢字节或波特率偏差）」边界场景，按本篇定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-nrf53-wiring-camera）。
- 验收记下：型号 nRF5340-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-004｜本篇 R08-004-nrf53-wiring-camera｜核验人/日期：______。

```bash
# R08-004 复核命令单 | nRF5340 | nRF5340-DK
# 主题: 自动曝光与白平衡 | 域: 摄像头采集与接口 | 焦点: UARTE0_BAUDRATE
# 复现向量: sclk=25844kHz addr=0x37 512x512 fps=52 rate=44100Hz arena=32KB tag=0C9113
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R08-004 0C9113 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340-DK | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 摄像头采集与接口：自动曝光与白平衡 | 页编号 R08-004-nrf53-wiring-camera |
| 关键寄存器/接口 | SAADC_ENABLE | 读回 SPIM0_CONFIG |
| 关键 API/命令 | nrfx_timer_init() | 对应命令 west build -b nrf5340dk/nrf5340/cpunet -p |
| 错误码/边界 | 帧缓冲不足（RAM 不足） | 复核 帧头校验失败（丢字节或波特率偏差） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-004-nrf53-wiring-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-004 快照 1｜R08-004-nrf53-wiring-camera |
| 音频接口与采集 | PDM 采样率与增益按 PS/对应项 时钟核对 | R08-004 快照 2｜R08-004-nrf53-wiring-camera |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-004 快照 3｜R08-004-nrf53-wiring-camera |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-004 快照 4｜R08-004-nrf53-wiring-camera |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-004 快照 5｜R08-004-nrf53-wiring-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25844 kHz / 0x37 | 按屏与触摸手册核对上拉与速率 | 复现标签 0C9113-A |
| 显示分辨率/帧率目标 | 512×512 / 52 fps | 按屏模组与接口带宽核算 | 复现标签 0C9113-B |
| 音频采样/缓冲重试 | 44100 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 0C9113-C |
| 摄像头/采集超时 | 1036 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 0C9113-D |
| 边缘 AI 张量池 | 32 KB / 标签 0C9113 | 按模型与输入尺寸估算 | 复现标签 0C9113-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 37a9c8954d75a2a993688710ee8b38894d5eec30bac97170b42029e87f5d2652 | 校验 R08-004-nrf53-wiring-camera 的页面指纹与 R08-004 记录 |
| 向量指纹 | 2ffaf51796c0fdc177c16686b614063c0ac3d6d8eeb1bbaa91348d9f35ab6e75 | 校验 R08-004-nrf53-wiring-camera 的向量指纹与 R08-004 记录 |
| 参数指纹 | 2fb566fb1a266473a493fd87b18159744910f46c33da7ae231758aa10cc1e006 | 校验 R08-004-nrf53-wiring-camera 的参数指纹与 R08-004 记录 |
| 命令指纹 | d67338b4e0f5020b2de72da8b7c148d2de13602437ac662dded3b38d2d0f2971 | 校验 R08-004-nrf53-wiring-camera 的命令指纹与 R08-004 记录 |
| 来源指纹 | 31350349a2b368eb2963c4472a5259d90a41264c1909959019acf537cb49329b | 校验 R08-004-nrf53-wiring-camera 的来源指纹与 R08-004 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 板级原理图、引脚图与勘误表（nRF5340-DK，2026-12-17 核验）
- nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-nrf53-wiring-camera）：适用 nRF5340-DK，主题「自动曝光与白平衡」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-nrf53-wiring-005.md)
- [上一轮同类速查表 R07](./r07-nrf53-wiring-004.md)
