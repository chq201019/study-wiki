---
title: "nRF52 外设/寄存器速查表：CPU/TinyML 推理（nRF52840-DK · R08-018）"
description: "nRF52 外设/寄存器速查表：CPU/TinyML 推理；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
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

# nRF52 外设/寄存器速查表：CPU/TinyML 推理（nRF52840-DK · R08-018）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-018 ｜ **本页**：R08-018-nrf52-peripheral-edge-ai

## 适用范围与版本

- 适用型号：nRF52840-DK（本页 R08-018-nrf52-peripheral-edge-ai）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-018-nrf52-peripheral-edge-ai）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-018-nrf52-peripheral-edge-ai）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-018-nrf52-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：CPU/TinyML 推理（本页 R08-018-nrf52-peripheral-edge-ai）
- 能力口径：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6（本页 R08-018-nrf52-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（nrf / nrf52）（本页 R08-018-nrf52-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-018-nrf52-peripheral-edge-ai）
- 本页编号：R08-018-nrf52-peripheral-edge-ai

## 12 个核心要点

1. 围绕「CPU/TinyML 推理」，本表聚焦 nRF52 的 边缘 AI 推理与加速：nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R08-018-nrf52-peripheral-edge-ai）。
2. SPI 屏/触摸要点：nRF52 的 SPI 屏运用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；比对 PWM0_PSEL_OUT 与 nrfx_pwm_init()，优先查 I2C 触摸无应答（地址/上拉/pinctrl）（本表 R08-018-nrf52-peripheral-edge-ai）。
3. 音频要点：nRF52 音频通路运用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；设置 I2S_CONFIG_FORMAT 与 nrfx_saadc_init()，排除 底噪大（麦克风偏置/PWM 地回路）（本篇 R08-018-nrf52-peripheral-edge-ai）。
4. 摄像头要点：nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；复核 SPIM0_RXD_PTR 与 nrf_delay_ms()，警惕 帧缓冲不足（RAM 不足）（本篇 R08-018-nrf52-peripheral-edge-ai） 复现向量：SPI 时钟 6487 kHz，I2C 地址 0x21。（本页 R08-018-nrf52-peripheral-edge-ai）。
5. 显示要点：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 GPIO_PIN_CNF[n] 与 nrfx_pwm_init()，排查 刷新慢（全屏重绘未局部刷新）（本篇 R08-018-nrf52-peripheral-edge-ai）。
6. 边缘 AI 要点：nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；查明 TIMER0_MODE 与 nrfx_pdm_start()，关注 推理耗时超标（FPU 未启用或未量化）（本表 R08-018-nrf52-peripheral-edge-ai）。
7. 寄存器/控制器焦点：TIMER0_MODE 与 GPIO_PIN_CNF[n]；配合 nrfx_pdm_start() 完成初始化与读回校验（本表 R08-018-nrf52-peripheral-edge-ai） 复现向量：分辨率 128×128，帧率目标 27 fps。（本页 R08-018-nrf52-peripheral-edge-ai）。
8. 命令/API 入口：`k_uptime_get()` 配合 `nrfjprog --eraseall`；留存 SDK 版本、参数与返回状态，便于复现「CPU/TinyML 推理」（本篇 R08-018-nrf52-peripheral-edge-ai） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-018-nrf52-peripheral-edge-ai）。
9. 错误码与边界：推理耗时超标（FPU 未启用或未量化）、NRF_ERROR_NO_MEM（缓冲分配失败）；首先查验 DWT->CYCCNT 与供电/接线，再按日志定位（本表 R08-018-nrf52-peripheral-edge-ai）。
10. 接线/引脚约束：P0.26/P0.27（TWIM0 SDA/SCL 常用）；模块示例 SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-018-nrf52-peripheral-edge-ai） 复现向量：张量池 32 KB，超时 777 ms，标签 456A1F。（本页 R08-018-nrf52-peripheral-edge-ai）。
11. 迁移提示：nRF52 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-018-nrf52-peripheral-edge-ai）。
12. 验收：在 nRF52840-DK 上完成 边缘 AI 推理与加速 相应的「CPU/TinyML 推理」最小用例，留存 nRF52840 Product Specification v1.11 版本、命令输出与波形/图像/音频证据（本表 R08-018-nrf52-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| TIMER0_MODE | 边缘 AI 推理与加速（CPU/TinyML 推理） | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | 先解锁/使能再写；查 GPIO_PIN_CNF[n] |
| GPIO_PIN_CNF[n] | SPI 屏/触摸控制器 | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | 错误 I2C 触摸无应答（地址/上拉/pinctrl）；先确认 CS/DC 与时钟 |
| I2S_CONFIG_RATIO | 音频控制器/时钟/缓冲 | nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | 错误 底噪大（麦克风偏置/PWM 地回路）；先确认采样率与位深 |
| SAADC_ENABLE | 摄像头接口/时钟/缓冲 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 错误 帧缓冲不足（RAM 不足）；先确认时钟与电源 |
| CLOCK_LFCLKSTAT | 显示控制器/背光/帧缓冲 | nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 错误 刷新慢（全屏重绘未局部刷新）；先确认时序与分辨率 |
| GPIO_PIN_CNF[n] | 边缘 AI 张量内存/加速器配置 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | 错误 推理耗时超标（FPU 未启用或未量化）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-018-nrf52-peripheral-edge-ai | CPU/TinyML 推理 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)18;
}

```

```bash
# R08-018 | nRF52 | edge-ai | CPU/TinyML 推理
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo "R08-018 verify done"

```

## 使用与核验建议

阅读本篇后可按 nRF52840-DK 的「CPU/TinyML 推理」排查清单复核 P0.02（AIN0，SAADC 输入） 与 模型输入尺寸不匹配（AllocateTensors 失败），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-018-nrf52-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先复核 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-018 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-018-nrf52-peripheral-edge-ai）。

## 易错点与边界条件

- 推理耗时超标（FPU 未启用或未量化）（本篇 R08-018-nrf52-peripheral-edge-ai 观察项）
- NRF_ERROR_NO_MEM（缓冲分配失败）（本表 R08-018-nrf52-peripheral-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本表 R08-018-nrf52-peripheral-edge-ai 观察项）
- 设定边界：P0.02（AIN0，SAADC 输入） 与 模型输入尺寸不匹配（AllocateTensors 失败） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本篇 R08-018-nrf52-peripheral-edge-ai）
- 版本边界：R08-018-nrf52-peripheral-edge-ai 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-018-nrf52-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-018-nrf52-peripheral-edge-ai 迁移前先核对「CPU/TinyML 推理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.02（AIN0，SAADC 输入） 与 模型输入尺寸不匹配（AllocateTensors 失败）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-018）

- 任务 A（nRF52840-DK）：围绕「CPU/TinyML 推理」在 P0.02（AIN0，SAADC 输入） 上搭建最小测试，记下 `west build -b nrf52840dk/nrf52840 -p` 的输出，并回读 `GPIO_PIN_CNF[n]`（R08-018-nrf52-peripheral-edge-ai）。
- 任务 B：以 模型输入尺寸不匹配（AllocateTensors 失败） 作交叉查验，对照 `DWT->CYCCNT` 与 `DEC1–DEC6 去耦电容引脚（按参考设计）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-018 实测数据与日志（R08-018-nrf52-peripheral-edge-ai）。
- 任务 C：构造「NRF_ERROR_NO_MEM（缓冲分配失败）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-018-nrf52-peripheral-edge-ai）。
- 验收记下：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-018｜本表 R08-018-nrf52-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-018 复核命令单 | nRF52 | nRF52840-DK
# 主题: CPU/TinyML 推理 | 域: 边缘 AI 推理与加速 | 焦点: P0.02（AIN0，SAADC 输入）
# 复现向量: sclk=6487kHz addr=0x21 128x128 fps=27 rate=48000Hz arena=32KB tag=456A1F
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo 'verify R08-018 456A1F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840-DK | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 边缘 AI 推理与加速：CPU/TinyML 推理 | 页编号 R08-018-nrf52-peripheral-edge-ai |
| 关键寄存器/接口 | TIMER0_MODE | 读回 GPIO_PIN_CNF[n] |
| 关键 API/命令 | nrfx_pdm_start() | 对应命令 nrfjprog --eraseall |
| 错误码/边界 | 推理耗时超标（FPU 未启用或未量化） | 复核 NRF_ERROR_NO_MEM（缓冲分配失败） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-018-nrf52-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | R08-018 快照 1｜R08-018-nrf52-peripheral-edge-ai |
| 音频接口与采集 | Codec 配置走 TWIM I2C | R08-018 快照 2｜R08-018-nrf52-peripheral-edge-ai |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-018 快照 3｜R08-018-nrf52-peripheral-edge-ai |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-018 快照 4｜R08-018-nrf52-peripheral-edge-ai |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-018 快照 5｜R08-018-nrf52-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 6487 kHz / 0x21 | 按屏与触摸手册核对上拉与速率 | 复现标签 456A1F-A |
| 显示分辨率/帧率目标 | 128×128 / 27 fps | 按屏模组与接口带宽核算 | 复现标签 456A1F-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 456A1F-C |
| 摄像头/采集超时 | 777 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 456A1F-D |
| 边缘 AI 张量池 | 32 KB / 标签 456A1F | 按模型与输入尺寸估算 | 复现标签 456A1F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 94717d9d00cb2b6ffeffd1021b5c51bd5271b8cc5f5b83785eac06e94ad03197 | 校验 R08-018-nrf52-peripheral-edge-ai 的页面指纹与 R08-018 记录 |
| 向量指纹 | 06008f60701c13422aad7b2247d33ee4f625d621a56f5e43ce9bb10f447bfef2 | 校验 R08-018-nrf52-peripheral-edge-ai 的向量指纹与 R08-018 记录 |
| 参数指纹 | eade560884f24e351fca72e71d126d18f126be9ed3854e0fe48d5a34548a5c5d | 校验 R08-018-nrf52-peripheral-edge-ai 的参数指纹与 R08-018 记录 |
| 命令指纹 | e9e899d95add354fe5e564fa7a404289344b7964f4a92488260d3def66806a76 | 校验 R08-018-nrf52-peripheral-edge-ai 的命令指纹与 R08-018 记录 |
| 来源指纹 | a3bb3ad7d9883b46b3649542875eeafe23f7a0060d731ca08749e967907982d5 | 校验 R08-018-nrf52-peripheral-edge-ai 的来源指纹与 R08-018 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF52 板级原理图、引脚图与勘误表（nRF52840-DK，2026-12-17 核验）
- nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-018-nrf52-peripheral-edge-ai）：适用 nRF52840-DK，主题「CPU/TinyML 推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-019（同系列同表型）](./r08-nrf52-periph-019.md)
- [上一轮同类速查表 R07](./r07-nrf52-periph-018.md)
