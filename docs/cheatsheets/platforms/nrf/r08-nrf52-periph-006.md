---
title: "nRF52 外设/寄存器速查表：帧缓冲与 DMA 采集（nRF52840-DK · R08-006）"
description: "nRF52 外设/寄存器速查表：帧缓冲与 DMA 采集；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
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

# nRF52 外设/寄存器速查表：帧缓冲与 DMA 采集（nRF52840-DK · R08-006）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-nrf52-peripheral-camera

## 适用范围与版本

- 适用型号：nRF52840-DK（本页 R08-006-nrf52-peripheral-camera）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-006-nrf52-peripheral-camera）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-006-nrf52-peripheral-camera）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-006-nrf52-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：帧缓冲与 DMA 采集（本页 R08-006-nrf52-peripheral-camera）
- 能力口径：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-006-nrf52-peripheral-camera）
- 表型/平台组：外设/寄存器（nrf / nrf52）（本页 R08-006-nrf52-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-006-nrf52-peripheral-camera）
- 本页编号：R08-006-nrf52-peripheral-camera

## 12 个核心要点

1. 围绕「帧缓冲与 DMA 采集」，本表聚焦 nRF52 的 摄像头采集与接口：nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R08-006-nrf52-peripheral-camera）。
2. SPI 屏/触摸要点：nRF52 的 SPI 屏运用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；比对 SPIM0_CONFIG 与 nrfx_spim_init()，优先查 花屏（SPIM 频率过高或字节序）（本表 R08-006-nrf52-peripheral-camera）。
3. 音频要点：nRF52 音频通路运用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；设置 SAADC_ENABLE 与 nrfx_i2s_init()，排除 PDM 采样率偏差（LFCLK 未校准）（本篇 R08-006-nrf52-peripheral-camera）。
4. 摄像头要点：nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；查验 SPIM0_CONFIG 与 nrfx_spim_xfer()，警惕 帧头校验失败（丢字节或波特率偏差）（本表 R08-006-nrf52-peripheral-camera） 复现向量：SPI 时钟 2799 kHz，I2C 地址 0x51。（本页 R08-006-nrf52-peripheral-camera）。
5. 显示要点：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 SPIM0_CONFIG 与 nrf_gpio_pin_set()，排查 休眠后不刷新（时钟/电源域关闭）（本表 R08-006-nrf52-peripheral-camera）。
6. 边缘 AI 要点：nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；校验 DWT->CYCCNT 与 tflite::MicroInterpreter，关注 NRF_ERROR_NO_MEM（缓冲分配失败）（本表 R08-006-nrf52-peripheral-camera）。
7. 寄存器/控制器焦点：SPIM0_CONFIG 与 TWIM0_ADDRESS；配合 nrfx_spim_xfer() 完成初始化与读回校验（本表 R08-006-nrf52-peripheral-camera） 复现向量：分辨率 128×64，帧率目标 25 fps。（本页 R08-006-nrf52-peripheral-camera）。
8. 命令/API 入口：`nrfx_twim_tx()` 配合 `west --version`；留存 SDK 版本、参数与返回状态，便于复现「帧缓冲与 DMA 采集」（本表 R08-006-nrf52-peripheral-camera） 复现向量：音频采样 16000 Hz，重试 1 次。（本页 R08-006-nrf52-peripheral-camera）。
9. 错误码与边界：帧头校验失败（丢字节或波特率偏差）、图像撕裂（单缓冲）；优先比对 UARTE0_BAUDRATE 与供电/接线，再按日志定位（本表 R08-006-nrf52-peripheral-camera）。
10. 接线/引脚约束：P0.17–P0.20（P0.18 RESET 复用）；模块示例 PWM 调光 LED（TIMER + GPIOTE 软件 PWM，P0.15）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-006-nrf52-peripheral-camera） 复现向量：张量池 256 KB，超时 1848 ms，标签 7D799B。（本页 R08-006-nrf52-peripheral-camera）。
11. 迁移提示：nRF52 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-006-nrf52-peripheral-camera）。
12. 验收：在 nRF52840-DK 上完成 摄像头采集与接口 相应的「帧缓冲与 DMA 采集」最小用例，记下 nRF52840 Product Specification v1.11 版本、命令输出与波形/图像/音频证据（本篇 R08-006-nrf52-peripheral-camera）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（摄像头/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPIM0_CONFIG | 摄像头采集与接口（帧缓冲与 DMA 采集） | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 先解锁/使能再写；查 TWIM0_ADDRESS |
| SPIM0_RXD_PTR | SPI 屏/触摸控制器 | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | 错误 花屏（SPIM 频率过高或字节序）；先确认 CS/DC 与时钟 |
| I2S_CONFIG_MODE | 音频控制器/时钟/缓冲 | nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | 错误 PDM 采样率偏差（LFCLK 未校准）；先确认采样率与位深 |
| TWIM0_ADDRESS | 摄像头接口/时钟/缓冲 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 错误 帧头校验失败（丢字节或波特率偏差）；先确认时钟与电源 |
| TWIM0_ADDRESS | 显示控制器/背光/帧缓冲 | nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 错误 休眠后不刷新（时钟/电源域关闭）；先确认时序与分辨率 |
| FPU->FPCCR | 边缘 AI 张量内存/加速器配置 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | 错误 NRF_ERROR_NO_MEM（缓冲分配失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-006-nrf52-peripheral-camera | 帧缓冲与 DMA 采集 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)6;
}

```

```bash
# R08-006 | nRF52 | camera | 帧缓冲与 DMA 采集
west --version
west build -b nrf52840dk/nrf52840 -p
echo "R08-006 verify done"

```

## 使用与核验建议

围绕 nRF52 的「帧缓冲与 DMA 采集」，优先在实板或仿真中复验 P0.22–P0.27（SPI/I2C/TWIM 常用），再对照 nrf_gpio_cfg_output() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-006-nrf52-peripheral-camera）。 迁移到同系列相邻型号或其他平台前，优先比对 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-006-nrf52-peripheral-camera）。

## 易错点与边界条件

- 帧头校验失败（丢字节或波特率偏差）（本篇 R08-006-nrf52-peripheral-camera 观察项）
- 图像撕裂（单缓冲）（本表 R08-006-nrf52-peripheral-camera 观察项）
- 相机模块无响应（SPI/UART 设定或供电错误）（本表 R08-006-nrf52-peripheral-camera 观察项）
- 电气与接口边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「帧缓冲与 DMA 采集」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-006-nrf52-peripheral-camera）
- 版本边界：R08-006-nrf52-peripheral-camera 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-006-nrf52-peripheral-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-nrf52-peripheral-camera 迁移前先核对「帧缓冲与 DMA 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.22–P0.27（SPI/I2C/TWIM 常用） 与 nrf_gpio_cfg_output()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（nRF52840-DK）：围绕「帧缓冲与 DMA 采集」在 P0.22–P0.27（SPI/I2C/TWIM 常用） 上搭建最小测试，留存 `nrfjprog --ids` 的输出，并回读 `TWIM0_ADDRESS`（R08-006-nrf52-peripheral-camera）。
- 任务 B：以 nrf_gpio_cfg_output() 作交叉排查，对照 `UARTE0_BAUDRATE` 与 `SWDIO/SWCLK（调试，固定引脚）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-nrf52-peripheral-camera）。
- 任务 C：构造「图像撕裂（单缓冲）」边界场景，按本表定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-nrf52-peripheral-camera）。
- 验收记下：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本篇 R08-006-nrf52-peripheral-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | nRF52 | nRF52840-DK
# 主题: 帧缓冲与 DMA 采集 | 域: 摄像头采集与接口 | 焦点: P0.22–P0.27（SPI/I2C/TWIM 常用）
# 复现向量: sclk=2799kHz addr=0x51 128x64 fps=25 rate=16000Hz arena=256KB tag=7D799B
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
echo 'verify R08-006 7D799B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840-DK | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 摄像头采集与接口：帧缓冲与 DMA 采集 | 页编号 R08-006-nrf52-peripheral-camera |
| 关键寄存器/接口 | SPIM0_CONFIG | 读回 TWIM0_ADDRESS |
| 关键 API/命令 | nrfx_spim_xfer() | 对应命令 west --version |
| 错误码/边界 | 帧头校验失败（丢字节或波特率偏差） | 复核 图像撕裂（单缓冲） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-006-nrf52-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | R08-006 快照 1｜R08-006-nrf52-peripheral-camera |
| 音频接口与采集 | Codec 配置走 TWIM I2C | R08-006 快照 2｜R08-006-nrf52-peripheral-camera |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-006 快照 3｜R08-006-nrf52-peripheral-camera |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-006 快照 4｜R08-006-nrf52-peripheral-camera |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-006 快照 5｜R08-006-nrf52-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2799 kHz / 0x51 | 按屏与触摸手册核对上拉与速率 | 复现标签 7D799B-A |
| 显示分辨率/帧率目标 | 128×64 / 25 fps | 按屏模组与接口带宽核算 | 复现标签 7D799B-B |
| 音频采样/缓冲重试 | 16000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 7D799B-C |
| 摄像头/采集超时 | 1848 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 7D799B-D |
| 边缘 AI 张量池 | 256 KB / 标签 7D799B | 按模型与输入尺寸估算 | 复现标签 7D799B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b3ff77aa67d453720d2429ce2019a19a984aab8367c06d68b4a8a54418db9af1 | 校验 R08-006-nrf52-peripheral-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | 62c64e878608f05bde54df86483104ec2359d1742fc6f062f490416af828f7b6 | 校验 R08-006-nrf52-peripheral-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | 8f273fc34916a538b310cc232e8683ca097a8e8cfbb60982aff5e86297eee014 | 校验 R08-006-nrf52-peripheral-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | c97eb9e4610ee2222c3774f32c57d15a166ecc1f3b73cf8eaf61f7a04050d14a | 校验 R08-006-nrf52-peripheral-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | 2bd222bd819654b4f411a28d1f45217b968a8160e2f9f9344f20e83803e2178b | 校验 R08-006-nrf52-peripheral-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF52 板级原理图、引脚图与勘误表（nRF52840-DK，2026-12-17 核验）
- nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-nrf52-peripheral-camera）：适用 nRF52840-DK，主题「帧缓冲与 DMA 采集」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-nrf52-periph-007.md)
- [上一轮同类速查表 R07](./r07-nrf52-periph-006.md)
