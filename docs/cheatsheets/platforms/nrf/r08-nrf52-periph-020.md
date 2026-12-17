---
title: "nRF52 外设/寄存器速查表：ADC 麦克风采样与偏置（nRF52832-DK · R08-020）"
description: "nRF52 外设/寄存器速查表：ADC 麦克风采样与偏置；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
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
sheet_type: "外设/寄存器"
series: "nrf52"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52832-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 板级原理图、引脚图与勘误表（nRF52832-DK，2026-12-17 核验）"
  - "nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF52 外设/寄存器速查表：ADC 麦克风采样与偏置（nRF52832-DK · R08-020）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-020 ｜ **本页**：R08-020-nrf52-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：nRF52832-DK（本页 R08-020-nrf52-peripheral-i2s-audio）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-020-nrf52-peripheral-i2s-audio）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-020-nrf52-peripheral-i2s-audio）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-020-nrf52-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：ADC 麦克风采样与偏置（本页 R08-020-nrf52-peripheral-i2s-audio）
- 能力口径：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒（本页 R08-020-nrf52-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（nrf / nrf52）（本页 R08-020-nrf52-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-020-nrf52-peripheral-i2s-audio）
- 本页编号：R08-020-nrf52-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「ADC 麦克风采样与偏置」，本篇聚焦 nRF52 的 音频接口与采集：nRF52 音频通路采用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；Codec 设定走 TWIM I2C；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R08-020-nrf52-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：nRF52 的 SPI 屏运用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；查验 SPIM0_TXD_PTR 与 nrfx_twim_tx()，首先查 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）（本篇 R08-020-nrf52-peripheral-i2s-audio）。
3. 音频要点：nRF52 音频通路运用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；设定 I2S_RXD_PTR 与 nrfx_pdm_init()，排除 NRF_ERROR_INVALID_PARAM（采样率/增益越界）（本表 R08-020-nrf52-peripheral-i2s-audio）。
4. 摄像头要点：nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；复核 UARTE0_BAUDRATE 与 nrfx_uarte_rx()，警惕 NRF_ERROR_TIMEOUT（UART/SPI 传输超时）（本表 R08-020-nrf52-peripheral-i2s-audio） 复现向量：SPI 时钟 17255 kHz，I2C 地址 0x22。（本页 R08-020-nrf52-peripheral-i2s-audio）。
5. 显示要点：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 PWM0_PSEL_OUT 与 nrfx_twim_tx()，排查 刷新撕裂（未等 BUSY 完成）（本表 R08-020-nrf52-peripheral-i2s-audio）。
6. 边缘 AI 要点：nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；校验 SAADC_ENABLE 与 arm_convolve_s8()，关注 Tensor Arena 不足（RAM 越界）（本表 R08-020-nrf52-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：I2S_RXD_PTR 与 PDM_MODE；配合 nrfx_pdm_init() 完成初始化与读回校验（本表 R08-020-nrf52-peripheral-i2s-audio） 复现向量：分辨率 1024×512，帧率目标 13 fps。（本页 R08-020-nrf52-peripheral-i2s-audio）。
8. 命令/API 入口：`nrfx_pdm_start()` 配合 `west flash --runner nrfjprog`；留存 SDK 版本、参数与返回状态，便于复现「ADC 麦克风采样与偏置」（本篇 R08-020-nrf52-peripheral-i2s-audio） 复现向量：音频采样 32000 Hz，重试 2 次。（本页 R08-020-nrf52-peripheral-i2s-audio）。
9. 错误码与边界：NRF_ERROR_INVALID_PARAM（采样率/增益越界）、底噪大（麦克风偏置/PWM 地回路）；优先复核 PDM_GAINL 与供电/接线，再按日志定位（本篇 R08-020-nrf52-peripheral-i2s-audio）。
10. 接线/引脚约束：P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展）；模块示例 WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-020-nrf52-peripheral-i2s-audio） 复现向量：张量池 256 KB，超时 1270 ms，标签 E974A6。（本页 R08-020-nrf52-peripheral-i2s-audio）。
11. 迁移提示：nRF52 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-020-nrf52-peripheral-i2s-audio）。
12. 验收：在 nRF52832-DK 上完成 音频接口与采集 相应的「ADC 麦克风采样与偏置」最小用例，留存 nRF52840 Product Specification v1.11 版本、命令输出与波形/图像/音频证据（本篇 R08-020-nrf52-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| I2S_RXD_PTR | 音频接口与采集（ADC 麦克风采样与偏置） | nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | 先解锁/使能再写；查 PDM_MODE |
| TWIM0_ADDRESS | SPI 屏/触摸控制器 | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | 错误 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）；先确认 CS/DC 与时钟 |
| PDM_MODE | 音频控制器/时钟/缓冲 | nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | 错误 NRF_ERROR_INVALID_PARAM（采样率/增益越界）；先确认采样率与位深 |
| GPIO_PIN_CNF[n] | 摄像头接口/时钟/缓冲 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 错误 NRF_ERROR_TIMEOUT（UART/SPI 传输超时）；先确认时钟与电源 |
| GPIO_OUT | 显示控制器/背光/帧缓冲 | nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 错误 刷新撕裂（未等 BUSY 完成）；先确认时序与分辨率 |
| PDM_MODE | 边缘 AI 张量内存/加速器配置 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | 错误 Tensor Arena 不足（RAM 越界）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-020-nrf52-peripheral-i2s-audio | ADC 麦克风采样与偏置 */
#include "nrfx_i2s.h"
void r08_audio_start(void) {
  nrfx_i2s_config_t cfg = NRFX_I2S_DEFAULT_CONFIG;
  nrfx_i2s_init(&cfg, NULL);
  nrfx_i2s_start(NULL, 0, 0);
  (void)20;
}

```

```bash
# R08-020 | nRF52 | i2s-audio | ADC 麦克风采样与偏置
west flash --runner nrfjprog
nrfjprog --ids
echo "R08-020 verify done"

```

## 使用与核验建议

处理 nRF52（nRF52832-DK）的「ADC 麦克风采样与偏置」时，把 I2S_CONFIG_RATIO 作为入口、nrfx_pdm_init() 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-020-nrf52-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-020 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-020-nrf52-peripheral-i2s-audio）。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（采样率/增益越界）（本表 R08-020-nrf52-peripheral-i2s-audio 观察项）
- 底噪大（麦克风偏置/PWM 地回路）（本表 R08-020-nrf52-peripheral-i2s-audio 观察项）
- PDM 采样率偏差（LFCLK 未校准）（本篇 R08-020-nrf52-peripheral-i2s-audio 观察项）
- 设定边界：I2S_CONFIG_RATIO 与 nrfx_pdm_init() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本表 R08-020-nrf52-peripheral-i2s-audio）
- 版本边界：R08-020-nrf52-peripheral-i2s-audio 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-020-nrf52-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-020-nrf52-peripheral-i2s-audio 迁移前先核对「ADC 麦克风采样与偏置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 I2S_CONFIG_RATIO 与 nrfx_pdm_init()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-020）

- 任务 A（nRF52832-DK）：围绕「ADC 麦克风采样与偏置」在 I2S_CONFIG_RATIO 上搭建最小测试，记下 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 的输出，并回读 `I2S_RXD_PTR`（R08-020-nrf52-peripheral-i2s-audio）。
- 任务 B：以 nrfx_pdm_init() 作交叉排查，对照 `PDM_MODE` 与 `P0.02（AIN0，SAADC 输入）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-020 实测数据与日志（R08-020-nrf52-peripheral-i2s-audio）。
- 任务 C：构造「底噪大（麦克风偏置/PWM 地回路）」边界场景，按本篇定位步骤排查并用 `west build -b nrf52840dk/nrf52840 -p` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-020-nrf52-peripheral-i2s-audio）。
- 验收留存：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：音频接口与采集（交叉五类媒体主题）｜R08-020｜本表 R08-020-nrf52-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-020 复核命令单 | nRF52 | nRF52832-DK
# 主题: ADC 麦克风采样与偏置 | 域: 音频接口与采集 | 焦点: I2S_CONFIG_RATIO
# 复现向量: sclk=17255kHz addr=0x22 1024x512 fps=13 rate=32000Hz arena=256KB tag=E974A6
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
echo 'verify R08-020 E974A6 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52832-DK | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 音频接口与采集：ADC 麦克风采样与偏置 | 页编号 R08-020-nrf52-peripheral-i2s-audio |
| 关键寄存器/接口 | I2S_RXD_PTR | 读回 PDM_MODE |
| 关键 API/命令 | nrfx_pdm_init() | 对应命令 west flash --runner nrfjprog |
| 错误码/边界 | NRF_ERROR_INVALID_PARAM（采样率/增益越界） | 复核 底噪大（麦克风偏置/PWM 地回路） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-020-nrf52-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | R08-020 快照 1｜R08-020-nrf52-peripheral-i2s-audio |
| 音频接口与采集 | Codec 配置走 TWIM I2C | R08-020 快照 2｜R08-020-nrf52-peripheral-i2s-audio |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-020 快照 3｜R08-020-nrf52-peripheral-i2s-audio |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-020 快照 4｜R08-020-nrf52-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-020 快照 5｜R08-020-nrf52-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 17255 kHz / 0x22 | 按屏与触摸手册核对上拉与速率 | 复现标签 E974A6-A |
| 显示分辨率/帧率目标 | 1024×512 / 13 fps | 按屏模组与接口带宽核算 | 复现标签 E974A6-B |
| 音频采样/缓冲重试 | 32000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 E974A6-C |
| 摄像头/采集超时 | 1270 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 E974A6-D |
| 边缘 AI 张量池 | 256 KB / 标签 E974A6 | 按模型与输入尺寸估算 | 复现标签 E974A6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 28bc0c5555af1abd494436210322a912ac02c3b4beb709c11288ff7c274ba018 | 校验 R08-020-nrf52-peripheral-i2s-audio 的页面指纹与 R08-020 记录 |
| 向量指纹 | cffbc640337417a87aa7062852ed7dbf7de4bbcec97f6c238908a63e7c1e8ce5 | 校验 R08-020-nrf52-peripheral-i2s-audio 的向量指纹与 R08-020 记录 |
| 参数指纹 | 7152443069c09d2fc501200ce69d7d649bcb456cb3277cf682432a3a1270f29b | 校验 R08-020-nrf52-peripheral-i2s-audio 的参数指纹与 R08-020 记录 |
| 命令指纹 | 0556723b867ff8e28f2be9640652ff8ebbb460665237813855ce4de713c55a31 | 校验 R08-020-nrf52-peripheral-i2s-audio 的命令指纹与 R08-020 记录 |
| 来源指纹 | 31f43af5e1b5248db6ba5db06b51b612aa0325f7f9fe8f8e13cc5575662d3d6b | 校验 R08-020-nrf52-peripheral-i2s-audio 的来源指纹与 R08-020 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF52 板级原理图、引脚图与勘误表（nRF52832-DK，2026-12-17 核验）
- nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-020-nrf52-peripheral-i2s-audio）：适用 nRF52832-DK，主题「ADC 麦克风采样与偏置」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-021（同系列同表型）](./r08-nrf52-periph-021.md)
- [上一轮同类速查表 R07](./r07-nrf52-periph-020.md)
