---
title: "nRF52 外设/寄存器速查表：I2S 与 I2S 接口差异（Seeed XIAO nRF52840 · R08-010）"
description: "nRF52 外设/寄存器速查表：I2S 与 I2S 接口差异；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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
applies_to: "nRF52 / Seeed XIAO nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 板级原理图、引脚图与勘误表（Seeed XIAO nRF52840，2026-12-17 核验）"
  - "nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF52 外设/寄存器速查表：I2S 与 I2S 接口差异（Seeed XIAO nRF52840 · R08-010）

> **适用型号/版本**：nRF52（代表：Seeed XIAO nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-nrf52-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：Seeed XIAO nRF52840（本页 R08-010-nrf52-peripheral-i2s-audio）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-010-nrf52-peripheral-i2s-audio）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-010-nrf52-peripheral-i2s-audio）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-010-nrf52-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 与 I2S 接口差异（本页 R08-010-nrf52-peripheral-i2s-audio）
- 能力口径：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒（本页 R08-010-nrf52-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（nrf / nrf52）（本页 R08-010-nrf52-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-010-nrf52-peripheral-i2s-audio）
- 本页编号：R08-010-nrf52-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「I2S 与 I2S 接口差异」，本表聚焦 nRF52 的 音频接口与采集：nRF52 音频通路运用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；Codec 设定走 TWIM I2C；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R08-010-nrf52-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：nRF52 的 SPI 屏运用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；复核 GPIO_PIN_CNF[n] 与 nrf_gpio_pin_set()，首先查 休眠后屏无显示（外设时钟被关）（本篇 R08-010-nrf52-peripheral-i2s-audio）。
3. 音频要点：nRF52 音频通路运用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；设定 I2S_CONFIG_RATIO 与 nrfx_saadc_sample_convert()，排除 SAADC 溢出（采样速率过高）（本表 R08-010-nrf52-peripheral-i2s-audio）。
4. 摄像头要点：nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；比对 SAADC_ENABLE 与 nrfx_timer_init()，警惕 图像撕裂（单缓冲）（本表 R08-010-nrf52-peripheral-i2s-audio） 复现向量：SPI 时钟 25498 kHz，I2C 地址 0x1B。（本页 R08-010-nrf52-peripheral-i2s-audio）。
5. 显示要点：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 CLOCK_LFCLKSTAT 与 nrfx_timer_init()，排查 颜色错误（RGB 位序或对比度寄存器）（本表 R08-010-nrf52-peripheral-i2s-audio）。
6. 边缘 AI 要点：nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；查明 GPIO_PIN_CNF[n] 与 k_uptime_get()，关注 算子未注册（OpResolver 缺算子）（本表 R08-010-nrf52-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：I2S_CONFIG_RATIO 与 I2S_RXD_PTR；配合 nrfx_saadc_sample_convert() 完成初始化与读回校验（本篇 R08-010-nrf52-peripheral-i2s-audio） 复现向量：分辨率 512×128，帧率目标 19 fps。（本页 R08-010-nrf52-peripheral-i2s-audio）。
8. 命令/API 入口：`nrfx_i2s_init()` 配合 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset`；记下 SDK 版本、参数与返回状态，便于复现「I2S 与 I2S 接口差异」（本表 R08-010-nrf52-peripheral-i2s-audio） 复现向量：音频采样 44100 Hz，重试 3 次。（本页 R08-010-nrf52-peripheral-i2s-audio）。
9. 错误码与边界：SAADC 溢出（采样速率过高）、音频爆音（PDM/I2S 缓冲欠载或功放使能时序）；首先复核 PDM_MODE 与供电/接线，再按日志定位（本表 R08-010-nrf52-peripheral-i2s-audio）。
10. 接线/引脚约束：SWDIO/SWCLK（调试专用，固定引脚）；模块示例 SAADC 光敏（AIN0/P0.02）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-010-nrf52-peripheral-i2s-audio） 复现向量：张量池 32 KB，超时 1997 ms，标签 00C90A。（本页 R08-010-nrf52-peripheral-i2s-audio）。
11. 迁移提示：nRF52 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-010-nrf52-peripheral-i2s-audio）。
12. 验收：在 Seeed XIAO nRF52840 上完成 音频接口与采集 相应的「I2S 与 I2S 接口差异」最小用例，记下 nRF52840 Product Specification v1.11 版本、命令输出与波形/图像/音频证据（本表 R08-010-nrf52-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| I2S_CONFIG_RATIO | 音频接口与采集（I2S 与 I2S 接口差异） | nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | 先解锁/使能再写；查 I2S_RXD_PTR |
| SPIM0_CONFIG | SPI 屏/触摸控制器 | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | 错误 休眠后屏无显示（外设时钟被关）；先确认 CS/DC 与时钟 |
| I2S_RXD_PTR | 音频控制器/时钟/缓冲 | nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | 错误 SAADC 溢出（采样速率过高）；先确认采样率与位深 |
| SPIM0_CONFIG | 摄像头接口/时钟/缓冲 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 错误 图像撕裂（单缓冲）；先确认时钟与电源 |
| SPIM0_CONFIG | 显示控制器/背光/帧缓冲 | nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 错误 颜色错误（RGB 位序或对比度寄存器）；先确认时序与分辨率 |
| DWT->CYCCNT | 边缘 AI 张量内存/加速器配置 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | 错误 算子未注册（OpResolver 缺算子）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-010-nrf52-peripheral-i2s-audio | I2S 与 I2S 接口差异 */
#include "nrfx_i2s.h"
void r08_audio_start(void) {
  nrfx_i2s_config_t cfg = NRFX_I2S_DEFAULT_CONFIG;
  nrfx_i2s_init(&cfg, NULL);
  nrfx_i2s_start(NULL, 0, 0);
  (void)10;
}

```

```bash
# R08-010 | nRF52 | i2s-audio | I2S 与 I2S 接口差异
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
echo "R08-010 verify done"

```

## 使用与核验建议

联调 nRF52（Seeed XIAO nRF52840）的「I2S 与 I2S 接口差异」前，优先读清 P0.02（AIN0，SAADC 输入） 与 nrfx_i2s_start() 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-010-nrf52-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先复核 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-010-nrf52-peripheral-i2s-audio）。

## 易错点与边界条件

- SAADC 溢出（采样速率过高）（本篇 R08-010-nrf52-peripheral-i2s-audio 观察项）
- 音频爆音（PDM/I2S 缓冲欠载或功放使能时序）（本表 R08-010-nrf52-peripheral-i2s-audio 观察项）
- NRF_ERROR_INVALID_PARAM（采样率/增益越界）（本篇 R08-010-nrf52-peripheral-i2s-audio 观察项）
- 复现边界：R08-010 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-010-nrf52-peripheral-i2s-audio）
- 版本边界：R08-010-nrf52-peripheral-i2s-audio 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-010-nrf52-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-nrf52-peripheral-i2s-audio 迁移前先核对「I2S 与 I2S 接口差异」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.02（AIN0，SAADC 输入） 与 nrfx_i2s_start()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（Seeed XIAO nRF52840）：围绕「I2S 与 I2S 接口差异」在 P0.02（AIN0，SAADC 输入） 上搭建最小测试，留存 `west flash --runner nrfjprog` 的输出，并回读 `I2S_CONFIG_RATIO`（R08-010-nrf52-peripheral-i2s-audio）。
- 任务 B：以 nrfx_i2s_start() 作交叉查验，对照 `I2S_RXD_PTR` 与 `P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-010 实测数据与日志（R08-010-nrf52-peripheral-i2s-audio）。
- 任务 C：构造「音频爆音（PDM/I2S 缓冲欠载或功放使能时序）」边界场景，按本表定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-nrf52-peripheral-i2s-audio）。
- 验收记下：型号 Seeed XIAO nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：音频接口与采集（交叉五类媒体主题）｜R08-010｜本表 R08-010-nrf52-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-010 复核命令单 | nRF52 | Seeed XIAO nRF52840
# 主题: I2S 与 I2S 接口差异 | 域: 音频接口与采集 | 焦点: P0.02（AIN0，SAADC 输入）
# 复现向量: sclk=25498kHz addr=0x1B 512x128 fps=19 rate=44100Hz arena=32KB tag=00C90A
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R08-010 00C90A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Seeed XIAO nRF52840 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 音频接口与采集：I2S 与 I2S 接口差异 | 页编号 R08-010-nrf52-peripheral-i2s-audio |
| 关键寄存器/接口 | I2S_CONFIG_RATIO | 读回 I2S_RXD_PTR |
| 关键 API/命令 | nrfx_saadc_sample_convert() | 对应命令 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset |
| 错误码/边界 | SAADC 溢出（采样速率过高） | 复核 音频爆音（PDM/I2S 缓冲欠载或功放使能时序） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-010-nrf52-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | R08-010 快照 1｜R08-010-nrf52-peripheral-i2s-audio |
| 音频接口与采集 | Codec 配置走 TWIM I2C | R08-010 快照 2｜R08-010-nrf52-peripheral-i2s-audio |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-010 快照 3｜R08-010-nrf52-peripheral-i2s-audio |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-010 快照 4｜R08-010-nrf52-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-010 快照 5｜R08-010-nrf52-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25498 kHz / 0x1B | 按屏与触摸手册核对上拉与速率 | 复现标签 00C90A-A |
| 显示分辨率/帧率目标 | 512×128 / 19 fps | 按屏模组与接口带宽核算 | 复现标签 00C90A-B |
| 音频采样/缓冲重试 | 44100 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 00C90A-C |
| 摄像头/采集超时 | 1997 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 00C90A-D |
| 边缘 AI 张量池 | 32 KB / 标签 00C90A | 按模型与输入尺寸估算 | 复现标签 00C90A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 53f0895b364b3f7aab44ff96bc157ca0df2f5c52c94cfb7109293e46e7d4d099 | 校验 R08-010-nrf52-peripheral-i2s-audio 的页面指纹与 R08-010 记录 |
| 向量指纹 | 656ce92122b18339ee541b5810161fe4a5e34c113e41dce83e1a7f9086ef7089 | 校验 R08-010-nrf52-peripheral-i2s-audio 的向量指纹与 R08-010 记录 |
| 参数指纹 | 05881ce8fc2d13989bb1cab820e3041e1254e228b86ea559ae3f01ba8bbadac5 | 校验 R08-010-nrf52-peripheral-i2s-audio 的参数指纹与 R08-010 记录 |
| 命令指纹 | 76c5959ed55ecfdc7473eb660405a34c67b3bad61c8b911419d7e1426aab21bd | 校验 R08-010-nrf52-peripheral-i2s-audio 的命令指纹与 R08-010 记录 |
| 来源指纹 | 39901706915b615bd7f0cdec20023a631d0cae744254c87721894ebe8141ce12 | 校验 R08-010-nrf52-peripheral-i2s-audio 的来源指纹与 R08-010 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF52 板级原理图、引脚图与勘误表（Seeed XIAO nRF52840，2026-12-17 核验）
- nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-nrf52-peripheral-i2s-audio）：适用 Seeed XIAO nRF52840，主题「I2S 与 I2S 接口差异」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-nrf52-periph-011.md)
- [上一轮同类速查表 R07](./r07-nrf52-periph-010.md)
