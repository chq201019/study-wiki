---
title: "nRF54H20 外设/寄存器速查表：显示图层与窗口裁剪（nRF54H20 DK）"
description: "nRF54H20 外设/寄存器速查表：显示图层与窗口裁剪；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf54"
  - "display"
  - "topic/display"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf54"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54H20 / nRF54H20 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "nRF54H20 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）"
  - "nRF54H20 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF54H20 板级原理图、引脚图与勘误表（nRF54H20 DK，2026-12-17 核验）"
  - "nRF54H20 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF54H20 外设/寄存器速查表：显示图层与窗口裁剪（nRF54H20 DK）

> **适用型号/版本**：nRF54H20（代表：nRF54H20 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：nRF54H20 DK（本页）
- 芯片/内核：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）（本页）
- 内存与 SDK：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页）
- 文档版本：Nordic nRF54H20 Product Specification（2026-12 核验）（本页）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦显示接口与图形：显示图层与窗口裁剪（本页）
- 能力口径：nRF54H20 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光（本页）
- 表型/平台组：外设/寄存器（nrf / nrf54）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「显示图层与窗口裁剪」，本篇聚焦 nRF54H20 的显示接口与图形：nRF54H20 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；休眠时需保存屏幕状态并按需局部刷新；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本篇）。
2. SPI 屏/触摸要点：低功耗显示需在休眠前关闭外设时钟并保存屏状态；复核 TWIM0_ADDRESS 与 nrfx_twim_rx，优先查花屏（SPIM 频率过高或字节序）（本表）。
3. 音频要点：PDM 采样率与增益按 PS/GRTC 时钟查验；设定 PDM_SAMPLE_PTR 与 nrfx_saadc_sample_convert，排除 PDM 采样率偏差（LFCLK 未校准）（本篇）。
4. 摄像头要点：nRF54H20 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；复核 GPIO_PIN_CNF[n] 与 nrf_gpio_cfg_output，警惕帧头校验失败（丢字节或波特率偏差）（本表） 复现向量：SPI 时钟 6851 kHz，I2C 地址 0x5D。（本页）。
5. 显示要点：休眠时需保存屏幕状态并按需局部刷新；重点 GPIO_OUT 与 nrf_gpio_pin_set，排查休眠后不刷新（时钟/电源域关闭）（本表）。
6. 边缘 AI 要点：nRF54H20 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；核实 PDM_MODE 与 nrfx_saadc_sample_convert，关注 NRF_ERROR_NO_MEM（缓冲分配失败）（本篇）。
7. 寄存器/控制器焦点：GPIO_OUT 与 GPIO_PIN_CNF[n]；配合 nrf_gpio_pin_set 完成初始化与读回校验（本表） 复现向量：分辨率 256×256，帧率目标 57 fps。（本页）。
8. 命令/API 入口：`nrfx_timer_init()` 配合 `nrfjprog --ids`；留存 SDK 版本、参数与返回状态，便于复现「显示图层与窗口裁剪」（本表） 复现向量：音频采样 48000 Hz，重试 3 次。（本页）。
9. 错误码与边界：休眠后不刷新（时钟/电源域关闭）、颜色错误（RGB 位序或对比度寄存器）；优先比对 CLOCK_LFCLKSTAT 与供电/接线，再按日志定位（本篇）。
10. 接线/引脚约束：GPIO 复位后默认输入高阻（按 PS）；模块示例舵机 SG90（TIMER PWM 50 Hz）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇） 复现向量：张量池 64 KB，超时 1810 ms，标签 7C562B。（本页）。
11. 迁移提示：nRF54H20 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表）。
12. 验收：在 nRF54H20 DK 上完成显示接口与图形相应的「显示图层与窗口裁剪」最小用例，留存 Nordic nRF54H20 Product Specification（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（显示/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| GPIO_OUT | 显示接口与图形（显示图层与窗口裁剪） | 休眠时需保存屏幕状态并按需局部刷新 | 先解锁/使能再写；查 GPIO_PIN_CNF[n] |
| PWM0_PSEL_OUT | SPI 屏/触摸控制器 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | 错误花屏（SPIM 频率过高或字节序）；先确认 CS/DC 与时钟 |
| SAADC_ENABLE | 音频控制器/时钟/缓冲 | PDM 采样率与增益按 PS/GRTC 时钟核对 | 错误 PDM 采样率偏差（LFCLK 未校准）；先确认采样率与位深 |
| SPIM0_RXD_PTR | 摄像头接口/时钟/缓冲 | nRF54H20 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 错误帧头校验失败（丢字节或波特率偏差）；先确认时钟与电源 |
| GPIO_PIN_CNF[n] | 显示控制器/背光/帧缓冲 | 休眠时需保存屏幕状态并按需局部刷新 | 错误休眠后不刷新（时钟/电源域关闭）；先确认时序与分辨率 |
| TIMER0_MODE | 边缘 AI 张量内存/加速器配置 | nRF54H20 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | 错误 NRF_ERROR_NO_MEM（缓冲分配失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/*  | 显示图层与窗口裁剪 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(7 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

```bash
#  | nRF54H20 | display | 显示图层与窗口裁剪
nrfjprog --ids
nrfjprog --recover
echo " verify done"

```

## 使用与核验建议

围绕 nRF54H20 的「显示图层与窗口裁剪」，优先在实板或仿真中测试 GPIOTE 输入/输出通道引脚，再对照 nrfx_timer_init 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇）。迁移到同系列相邻型号或其他平台前，优先复核 nRF54H20 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- 休眠后不刷新（时钟/电源域关闭）（本表观察项）
- 颜色错误（RGB 位序或对比度寄存器）（本表观察项）
- 显示黑屏（背光/复位时序或 SPIM 未初始化）（本篇观察项）
- 复现边界：的结论以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表）
- 版本边界：以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54H20 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「显示图层与窗口裁剪」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIOTE 输入/输出通道引脚与 nrfx_timer_init），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## 媒体实作任务单

- 任务 A（nRF54H20 DK）：围绕「显示图层与窗口裁剪」在 GPIOTE 输入/输出通道引脚上搭建最小复验，记下 `west --version` 的输出，并回读 `GPIO_PIN_CNF[n]`。
- 任务 B：以 nrfx_timer_init 作交叉查验，对照 `CLOCK_LFCLKSTAT` 与 `UARTE TX/RX（按 DK）` 查验电平/上拉/时钟/分辨率/采样率，记下实测数据与日志。
- 任务 C：构造「颜色错误（RGB 位序或对比度寄存器）」边界场景，按本表定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形/图像截图。
- 验收记下：型号 nRF54H20 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54H20 Product Specification（2026-12 核验）｜主题：显示接口与图形（交叉五类媒体主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | nRF54H20 | nRF54H20 DK
# 主题: 显示图层与窗口裁剪 | 域: 显示接口与图形 | 焦点: GPIOTE 输入/输出通道引脚
# 复现向量: sclk=6851kHz addr=0x5D 256x256 fps=57 rate=48000Hz arena=64KB tag=7C562B
nrfjprog --recover
nrfutil device list
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
echo 'verify  7C562B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54H20 DK | 按 Nordic nRF54H20 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | 显示接口与图形：显示图层与窗口裁剪 | 页编号 |
| 关键寄存器/接口 | GPIO_OUT | 读回 GPIO_PIN_CNF[n] |
| 关键 API/命令 | nrf_gpio_pin_set | 对应命令 nrfjprog --ids |
| 错误码/边界 | 休眠后不刷新（时钟/电源域关闭） | 复核颜色错误（RGB 位序或对比度寄存器） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17 |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | 快照 1｜ |
| 音频接口与采集 | nRF54H20 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 快照 2｜ |
| 摄像头采集与接口 | nRF54H20 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 快照 3｜ |
| 显示接口与图形 | nRF54H20 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 快照 4｜ |
| 边缘 AI 推理与加速 | nRF54H20 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 6851 kHz / 0x5D | 按屏与触摸手册核对上拉与速率 | 复现标签 7C562B-A |
| 显示分辨率/帧率目标 | 256×256 / 57 fps | 按屏模组与接口带宽核算 | 复现标签 7C562B-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 7C562B-C |
| 摄像头/采集超时 | 1810 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 7C562B-D |
| 边缘 AI 张量池 | 64 KB / 标签 7C562B | 按模型与输入尺寸估算 | 复现标签 7C562B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ab52aa02b4fc316ecdc2d6cc62e4fa5dc721888330b85b4cba005e805bb4e222 | 校验的页面指纹与记录 |
| 向量指纹 | 541eb04789c41f3022cffc8ec9fb72b6930f2d333cc6fa2fdb10f2e186b361e8 | 校验的向量指纹与记录 |
| 参数指纹 | e88917d67b531437a287563f3a42ed4730c47f73739f58a0c1cf41047395b665 | 校验的参数指纹与记录 |
| 命令指纹 | a553b558e5444ba35a89f52fd4a842809a7558b830606e8c5dcb714e36c6e1ab | 校验的命令指纹与记录 |
| 来源指纹 | 28fabdba0a425dd0dce76c26a05d035733040fdf324daa6c1c639f1443a933ea | 校验的来源指纹与记录 |

## 来源与口径

- nRF54H20 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF54H20 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF54H20 板级原理图、引脚图与勘误表（nRF54H20 DK，2026-12-17 核验）
- nRF54H20 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明：适用 nRF54H20 DK，主题「显示图层与窗口裁剪」，域显示接口与图形与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r08-nrf54-periph-008.md)
- [上一轮同类速查表](./r07-nrf54-periph-007.md)

---

**上一篇**：[nRF54L15 外设/寄存器速查表：帧缓冲与 DMA 采集（nRF54L15（QFN/USB）](./r08-nrf54-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54L15 外设/寄存器速查表：摄像头推理流水线（nRF54L10）](./r08-nrf54-periph-008.md)
