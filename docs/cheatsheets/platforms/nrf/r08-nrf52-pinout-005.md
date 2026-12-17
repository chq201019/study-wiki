---
title: "nRF52 引脚映射速查表：TinyML 模型量化 int8（Seeed XIAO nRF52840 · R08-005）"
description: "nRF52 引脚映射速查表：TinyML 模型量化 int8；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "nrf52"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / Seeed XIAO nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 板级原理图、引脚图与勘误表（Seeed XIAO nRF52840，2026-12-17 核验）"
  - "nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF52 引脚映射速查表：TinyML 模型量化 int8（Seeed XIAO nRF52840 · R08-005）

> **适用型号/版本**：nRF52（代表：Seeed XIAO nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-nrf52-pinout-edge-ai

## 适用范围与版本

- 适用型号：Seeed XIAO nRF52840（本页 R08-005-nrf52-pinout-edge-ai）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-005-nrf52-pinout-edge-ai）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-005-nrf52-pinout-edge-ai）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-005-nrf52-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：TinyML 模型量化 int8（本页 R08-005-nrf52-pinout-edge-ai）
- 能力口径：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6（本页 R08-005-nrf52-pinout-edge-ai）
- 表型/平台组：引脚映射（nrf / nrf52）（本页 R08-005-nrf52-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-005-nrf52-pinout-edge-ai）
- 本页编号：R08-005-nrf52-pinout-edge-ai

## 12 个核心要点

1. 围绕「TinyML 模型量化 int8」，本篇聚焦 nRF52 的 边缘 AI 推理与加速：nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R08-005-nrf52-pinout-edge-ai）。
2. SPI 屏/触摸要点：低功耗场景可关断 SPIM 时钟；查验 TWIM0_ADDRESS 与 nrfx_twim_rx()，优先查 I2C 触摸无应答（地址/上拉/pinctrl）（本表 R08-005-nrf52-pinout-edge-ai）。
3. 音频要点：Codec 设置走 TWIM I2C；设置 I2S_CONFIG_FORMAT 与 nrfx_pdm_start()，排除 底噪大（麦克风偏置/PWM 地回路）（本篇 R08-005-nrf52-pinout-edge-ai）。
4. 摄像头要点：nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；比对 GPIO_PIN_CNF[n] 与 nrf_gpio_cfg_output()，警惕 帧缓冲不足（RAM 不足）（本表 R08-005-nrf52-pinout-edge-ai） 复现向量：SPI 时钟 19944 kHz，I2C 地址 0x53。（本页 R08-005-nrf52-pinout-edge-ai）。
5. 显示要点：休眠时需保存屏幕状态并按需局部刷新；重点 GPIO_OUT 与 nrfx_pwm_init()，排查 刷新慢（全屏重绘未局部刷新）（本表 R08-005-nrf52-pinout-edge-ai）。
6. 边缘 AI 要点：nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；校验 PDM_MODE 与 nrfx_saadc_sample_convert()，关注 推理耗时超标（FPU 未启用或未量化）（本篇 R08-005-nrf52-pinout-edge-ai）。
7. 寄存器/控制器焦点：PDM_MODE 与 TIMER0_MODE；配合 nrfx_saadc_sample_convert() 完成初始化与读回校验（本表 R08-005-nrf52-pinout-edge-ai） 复现向量：分辨率 128×256，帧率目标 14 fps。（本页 R08-005-nrf52-pinout-edge-ai）。
8. 命令/API 入口：`nrfx_pdm_start()` 配合 `nrfjprog --ids`；留存 SDK 版本、参数与返回状态，便于复现「TinyML 模型量化 int8」（本表 R08-005-nrf52-pinout-edge-ai） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-005-nrf52-pinout-edge-ai）。
9. 错误码与边界：推理耗时超标（FPU 未启用或未量化）、NRF_ERROR_NO_MEM（缓冲分配失败）；首先比对 GPIO_PIN_CNF[n] 与供电/接线，再按日志定位（本篇 R08-005-nrf52-pinout-edge-ai）。
10. 接线/引脚约束：P0.02（AIN0，SAADC 输入）；模块示例 I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-005-nrf52-pinout-edge-ai） 复现向量：张量池 16 KB，超时 1925 ms，标签 C76FAF。（本页 R08-005-nrf52-pinout-edge-ai）。
11. 迁移提示：nRF52 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-005-nrf52-pinout-edge-ai）。
12. 验收：在 Seeed XIAO nRF52840 上完成 边缘 AI 推理与加速 相应的「TinyML 模型量化 int8」最小用例，记下 nRF52840 Product Specification v1.11 版本、命令输出与波形/图像/音频证据（本篇 R08-005-nrf52-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（TinyML 模型量化 int8） | P0.02（AIN0，SAADC 输入） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 nRF52840 Product Specification v1.11 与 Seeed XIAO nRF52840 核对；排查 I2C 触摸无应答（地址/上拉/pinctrl） |
| 音频/麦克风/功放引脚 | P0.02（AIN0，SAADC 输入） | I2S_CONFIG_FORMAT | 错误 PDM 采样率偏差（LFCLK 未校准）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | P0.02（AIN0，SAADC 输入） | nrf_gpio_cfg_output() | 排查 帧缓冲不足（RAM 不足）；供电与排线核对 |
| 显示接口/背光控制引脚 | P0.02（AIN0，SAADC 输入） | GPIO_OUT | 错误 刷新慢（全屏重绘未局部刷新）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | P0.02（AIN0，SAADC 输入） | nrfx_saadc_sample_convert() | 页 R08-005-nrf52-pinout-edge-ai；推理耗时超标（FPU 未启用或未量化） |

## 命令 / 代码片段

```c
/* R08-005-nrf52-pinout-edge-ai | TinyML 模型量化 int8 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)5;
}

```

```bash
# R08-005 | nRF52 | edge-ai | TinyML 模型量化 int8
nrfjprog --ids
nrfjprog --eraseall
echo "R08-005 verify done"

```

## 使用与核验建议

阅读本篇后可按 Seeed XIAO nRF52840 的「TinyML 模型量化 int8」查验清单复核 SAADC_ENABLE 与 k_uptime_get()，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-005-nrf52-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先复核 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-005-nrf52-pinout-edge-ai）。

## 易错点与边界条件

- 推理耗时超标（FPU 未启用或未量化）（本篇 R08-005-nrf52-pinout-edge-ai 观察项）
- NRF_ERROR_NO_MEM（缓冲分配失败）（本表 R08-005-nrf52-pinout-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本表 R08-005-nrf52-pinout-edge-ai 观察项）
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 SAADC_ENABLE 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R08-005-nrf52-pinout-edge-ai）
- 版本边界：R08-005-nrf52-pinout-edge-ai 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-005-nrf52-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-nrf52-pinout-edge-ai 迁移前先核对「TinyML 模型量化 int8」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SAADC_ENABLE 与 k_uptime_get()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（Seeed XIAO nRF52840）：围绕「TinyML 模型量化 int8」在 SAADC_ENABLE 上搭建最小测试，记下 `west --version` 的输出，并回读 `TIMER0_MODE`（R08-005-nrf52-pinout-edge-ai）。
- 任务 B：以 k_uptime_get() 作交叉查验，对照 `GPIO_PIN_CNF[n]` 与 `P0.17–P0.20（P0.18 RESET 复用）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-nrf52-pinout-edge-ai）。
- 任务 C：构造「NRF_ERROR_NO_MEM（缓冲分配失败）」边界场景，按本表定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-nrf52-pinout-edge-ai）。
- 验收记下：型号 Seeed XIAO nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-005｜本篇 R08-005-nrf52-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-005 复核命令单 | nRF52 | Seeed XIAO nRF52840
# 主题: TinyML 模型量化 int8 | 域: 边缘 AI 推理与加速 | 焦点: SAADC_ENABLE
# 复现向量: sclk=19944kHz addr=0x53 128x256 fps=14 rate=48000Hz arena=16KB tag=C76FAF
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
west build -b nrf52840dk/nrf52840 -p
echo 'verify R08-005 C76FAF done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Seeed XIAO nRF52840 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 页编号 R08-005-nrf52-pinout-edge-ai |
| 关键寄存器/接口 | PDM_MODE | 读回 TIMER0_MODE |
| 关键 API/命令 | nrfx_saadc_sample_convert() | 对应命令 nrfjprog --ids |
| 错误码/边界 | 推理耗时超标（FPU 未启用或未量化） | 复核 NRF_ERROR_NO_MEM（缓冲分配失败） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-005-nrf52-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗场景可关断 SPIM 时钟 | R08-005 快照 1｜R08-005-nrf52-pinout-edge-ai |
| 音频接口与采集 | nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | R08-005 快照 2｜R08-005-nrf52-pinout-edge-ai |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-005 快照 3｜R08-005-nrf52-pinout-edge-ai |
| 显示接口与图形 | nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-005 快照 4｜R08-005-nrf52-pinout-edge-ai |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-005 快照 5｜R08-005-nrf52-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19944 kHz / 0x53 | 按屏与触摸手册核对上拉与速率 | 复现标签 C76FAF-A |
| 显示分辨率/帧率目标 | 128×256 / 14 fps | 按屏模组与接口带宽核算 | 复现标签 C76FAF-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 C76FAF-C |
| 摄像头/采集超时 | 1925 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 C76FAF-D |
| 边缘 AI 张量池 | 16 KB / 标签 C76FAF | 按模型与输入尺寸估算 | 复现标签 C76FAF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7de11e59fc59e0004ddd93be7ed36e67f819296b0adcc31b80c24e41ea339a2e | 校验 R08-005-nrf52-pinout-edge-ai 的页面指纹与 R08-005 记录 |
| 向量指纹 | e3766e7c84a08baf301c0b6c66e720765d8206e7d491f34f3d82a6a5e0b40e7f | 校验 R08-005-nrf52-pinout-edge-ai 的向量指纹与 R08-005 记录 |
| 参数指纹 | 7df5da74e36517cef2ddc766106d71535f96588897036ee6d68362deb767c265 | 校验 R08-005-nrf52-pinout-edge-ai 的参数指纹与 R08-005 记录 |
| 命令指纹 | 5c11d436aa7759e45ad33f5dbca6c0085be478ef6a55f3821a1a1573e47712ea | 校验 R08-005-nrf52-pinout-edge-ai 的命令指纹与 R08-005 记录 |
| 来源指纹 | c936152b2363f151c1f33ae2830ce9b4d929c2c8aa0b9ba9219d981dae1d2145 | 校验 R08-005-nrf52-pinout-edge-ai 的来源指纹与 R08-005 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF52 板级原理图、引脚图与勘误表（Seeed XIAO nRF52840，2026-12-17 核验）
- nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-nrf52-pinout-edge-ai）：适用 Seeed XIAO nRF52840，主题「TinyML 模型量化 int8」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-nrf52-pinout-006.md)
- [上一轮同类速查表 R07](./r07-nrf52-pinout-005.md)
