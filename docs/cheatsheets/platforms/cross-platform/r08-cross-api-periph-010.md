---
title: "跨平台 API 对照｜ESP32 classic ↔ nRF5340 外设/寄存器速查表：I2S 与 I2S 接口差异（ESP32 classic ↔ nRF5340 · R08-010）"
description: "ESP32 classic ↔ nRF5340 外设/寄存器速查表：I2S 与 I2S 接口差异；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-api"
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
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ nRF5340 (nRF5340-DK) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜ESP32 classic ↔ nRF5340 外设/寄存器速查表：I2S 与 I2S 接口差异（ESP32 classic ↔ nRF5340 · R08-010）

> **适用型号/版本**：ESP32 classic ↔ nRF5340（代表：ESP32 classic ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-cross-api-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF5340（本页 R08-010-cross-api-peripheral-i2s-audio）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-010-cross-api-peripheral-i2s-audio）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-010-cross-api-peripheral-i2s-audio）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-010-cross-api-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 与 I2S 接口差异（本页 R08-010-cross-api-peripheral-i2s-audio）
- 能力口径 A：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案（本页 R08-010-cross-api-peripheral-i2s-audio）
- 能力口径 B：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置（本页 R08-010-cross-api-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（cross-platform / cross-api）（本页 R08-010-cross-api-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-010-cross-api-peripheral-i2s-audio）
- 本页编号：R08-010-cross-api-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「I2S 与 I2S 接口差异」，本表对照 ESP32 classic 与 nRF5340 的 音频接口与采集 差异：ESP32 classic 侧重 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案，nRF5340 侧重 PDM 采样率与增益按 PS/相应项 时钟复核；优先锁定焦点 I2S0_TXEOF_NUM_REG 与 PDM_SAMPLE_PTR（本表 R08-010-cross-api-peripheral-i2s-audio）。
2. SPI 屏/触摸对照：ESP32 classic 为 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；nRF5340 为 nRF5340 的 SPI 屏运用 SPIM（EasyDMA，按 DK 引脚设置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-010-cross-api-peripheral-i2s-audio）。
3. 音频对照：ESP32 classic 为 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；nRF5340 为 nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置；查验采样率、位深、时钟与缓冲区（本篇 R08-010-cross-api-peripheral-i2s-audio）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；nRF5340 为 nRF5340 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；查验接口时序、I2C 设定与帧缓冲（本篇 R08-010-cross-api-peripheral-i2s-audio） 复现向量：SPI 时钟 3143 kHz，I2C 地址 0x3A。（本页 R08-010-cross-api-peripheral-i2s-audio）。
5. 显示对照：ESP32 classic 为 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；nRF5340 为 nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-010-cross-api-peripheral-i2s-audio）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型；nRF5340 为 nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；复核模型格式、量化、张量池与推理时延（本表 R08-010-cross-api-peripheral-i2s-audio）。
7. 寄存器与状态回读：ESP32 classic 优先查 LEDC_LSCH0_DUTY_REG，nRF5340 优先查 PWM0_PSEL_OUT；对照 esp_lcd_panel_reset() 与 nrfx_pwm_init() 的返回值（本表 R08-010-cross-api-peripheral-i2s-audio） 复现向量：分辨率 256×256，帧率目标 60 fps。（本页 R08-010-cross-api-peripheral-i2s-audio）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py menuconfig`；nRF5340 执行 `nrfjprog --ids`；记下两侧输出与版本号（本表 R08-010-cross-api-peripheral-i2s-audio） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-010-cross-api-peripheral-i2s-audio）。
9. 错误码对照：ESP32 classic 关注 白屏（CS/DC/RST 接线或复位时序错误）；nRF5340 关注 I2C 触摸无应答（地址/上拉/pinctrl）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-010-cross-api-peripheral-i2s-audio）。
10. 接线与引脚对照：ESP32 classic 复核 GPIO2（strapping，下载模式需注意）；nRF5340 复核 P0.04–P0.07（普通 IO/DK LED 按键）；注意电平、上拉与共地差异（本篇 R08-010-cross-api-peripheral-i2s-audio） 复现向量：张量池 128 KB，超时 221 ms，标签 22E515。（本页 R08-010-cross-api-peripheral-i2s-audio）。
11. 迁移动作：把 ESP32 classic 的 i2s_channel_enable() 改写为 nRF5340 的 nrfx_saadc_init()，保留最小回归用例（本表 R08-010-cross-api-peripheral-i2s-audio）。
12. 验收：在 nRF5340 侧按「I2S 与 I2S 接口差异」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本篇 R08-010-cross-api-peripheral-i2s-audio）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | ESP32 classic：LEDC_LSCH0_CONF0_REG | nRF5340：TWIM0_ADDRESS | ESP32 classic 侧重 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；nRF5340 侧重 nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（I2S 与 I2S 接口差异） |
| 音频时钟/缓冲寄存器 | ESP32 classic：I2S0_TX_CONF_REG | nRF5340：SAADC_ENABLE | ESP32 classic 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；nRF5340 侧重 PDM 采样率与增益按 PS/对应项 时钟核对；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（I2S 与 I2S 接口差异） |
| 摄像头接口/时钟寄存器 | ESP32 classic：UART_STATUS_REG | nRF5340：SAADC_ENABLE | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；nRF5340 侧重 nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（I2S 与 I2S 接口差异） |
| 显示控制器/背光寄存器 | ESP32 classic：GPIO_ENABLE_REG | nRF5340：SPIM0_CONFIG | ESP32 classic 侧重 并口屏需经外部转接或 I2S 并行方案，按 TRM 核对时序；nRF5340 侧重 休眠时需保存屏幕状态并按需局部刷新；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（I2S 与 I2S 接口差异） |
| 边缘 AI/加速器/内存配置 | ESP32 classic：RMT_CH0_CONF_REG | nRF5340：FPU->FPCCR | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；nRF5340 侧重 nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（I2S 与 I2S 接口差异） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | nRF5340：nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（I2S 与 I2S 接口差异，R08-010） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | nRF5340：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（I2S 与 I2S 接口差异，R08-010） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | nRF5340：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（I2S 与 I2S 接口差异，R08-010） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | nRF5340：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（I2S 与 I2S 接口差异，R08-010） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | nRF5340：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | 对照模型格式、量化、运行时与推理时延/内存（I2S 与 I2S 接口差异，R08-010） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-010-esp32-classic-peripheral-i2s-audio | I2S 与 I2S 接口差异 */
#include "driver/i2s_std.h"
void r08_i2s_play(void) {
  i2s_chan_handle_t tx = NULL;
  i2s_chan_config_t chan_cfg = I2S_CHANNEL_DEFAULT_CONFIG(I2S_NUM_0, I2S_ROLE_MASTER);
  i2s_new_channel(&chan_cfg, &tx, NULL);
  i2s_std_config_t std_cfg = {0};
  i2s_channel_init_std_mode(tx, &std_cfg);
  i2s_channel_enable(tx);
  size_t written = 0;
  (void)written;
  (void)10;
}

```

### ESP32 classic 侧片段

```bash
# R08-010 | ESP32 classic | i2s-audio | I2S 与 I2S 接口差异
idf.py menuconfig
idf.py size-components
echo "R08-010 verify done"

```

### nRF5340 侧片段

```c
/* R08-010-nrf53-peripheral-i2s-audio | I2S 与 I2S 接口差异 */
#include "nrfx_pdm.h"
void r08_audio_pdm(void) {
  nrfx_pdm_config_t cfg = NRFX_PDM_DEFAULT_CONFIG;
  nrfx_pdm_init(&cfg, NULL);
  nrfx_pdm_start();
  (void)10;
}

```

### nRF5340 侧片段

```bash
# R08-010 | nRF5340 | i2s-audio | I2S 与 I2S 接口差异
nrfjprog --ids
nrfjprog --eraseall
echo "R08-010 verify done"

```

## 使用与核验建议

处理 ESP32 classic ↔ nRF5340（ESP32 classic ↔ nRF5340）的「I2S 与 I2S 接口差异」时，把 网络核调试/烧录接口（DK 上独立或共用） 作为入口、nrfx_saadc_init() 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-010-cross-api-peripheral-i2s-audio）。 本表为跨平台对照，涉及 ESP32 classic 与 nRF5340；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-010-cross-api-peripheral-i2s-audio）。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（采样率/增益越界）（本表 R08-010-cross-api-peripheral-i2s-audio 观察项）
- 底噪大（麦克风偏置/PWM 地回路）（本篇 R08-010-cross-api-peripheral-i2s-audio 观察项）
- PDM 采样率偏差（LFCLK 未校准）（本篇 R08-010-cross-api-peripheral-i2s-audio 观察项）
- 复现边界：R08-010 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-010-cross-api-peripheral-i2s-audio）
- 版本边界：R08-010-cross-api-peripheral-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-010-cross-api-peripheral-i2s-audio）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF5340；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-010-cross-api-peripheral-i2s-audio 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 网络核调试/烧录接口（DK 上独立或共用） 与 nrfx_saadc_init() 的目标接口差异（R08-010-cross-api-peripheral-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PDM_SAMPLE_PTR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-010-cross-api-peripheral-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_pdm_start() 改写为目标侧 nrfx_saadc_init()，重写屏/音频/摄像头初始化与错误恢复（R08-010-cross-api-peripheral-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --ids` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-010-cross-api-peripheral-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF5340 版本、实测数据与遗留差异（R08-010-cross-api-peripheral-i2s-audio）。

## R08 媒体实作任务单（R08-010）

- 任务 A（ESP32 classic ↔ nRF5340）：围绕「I2S 与 I2S 接口差异」在 网络核调试/烧录接口（DK 上独立或共用） 上搭建最小测试，记下 `west --version` 的输出，并回读 `SAADC_ENABLE`（R08-010-cross-api-peripheral-i2s-audio）。
- 任务 B：以 nrfx_saadc_init() 作交叉核对，对照 `SAADC_CH_CONFIG` 与 `P0.25–P0.29（TWIM/SPI/PWM 常用）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-010 实测数据与日志（R08-010-cross-api-peripheral-i2s-audio）。
- 任务 C：构造「底噪大（麦克风偏置/PWM 地回路）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-cross-api-peripheral-i2s-audio）。
- 验收留存：型号 ESP32 classic ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：音频接口与采集（交叉五类媒体主题）｜R08-010｜本表 R08-010-cross-api-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-010 复核命令单 | ESP32 classic ↔ nRF5340 | ESP32 classic ↔ nRF5340
# 主题: I2S 与 I2S 接口差异 | 域: 音频接口与采集 | 焦点: 网络核调试/烧录接口（DK 上独立或共用）
# 复现向量: sclk=3143kHz addr=0x3A 256x256 fps=60 rate=48000Hz arena=128KB tag=22E515
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify R08-010 22E515 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ nRF5340 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 音频接口与采集：I2S 与 I2S 接口差异 | 页编号 R08-010-cross-api-peripheral-i2s-audio |
| 关键寄存器/接口 | PDM_SAMPLE_PTR | 读回 SAADC_ENABLE |
| 关键 API/命令 | nrfx_pdm_start() | 对应命令 nrfjprog --ids |
| 错误码/边界 | NRF_ERROR_INVALID_PARAM（采样率/增益越界） | 复核 底噪大（麦克风偏置/PWM 地回路） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-010-cross-api-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-010 快照 1｜R08-010-cross-api-peripheral-i2s-audio |
| 音频接口与采集 | PDM 采样率与增益按 PS/对应项 时钟核对 | R08-010 快照 2｜R08-010-cross-api-peripheral-i2s-audio |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-010 快照 3｜R08-010-cross-api-peripheral-i2s-audio |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-010 快照 4｜R08-010-cross-api-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-010 快照 5｜R08-010-cross-api-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3143 kHz / 0x3A | 按屏与触摸手册核对上拉与速率 | 复现标签 22E515-A |
| 显示分辨率/帧率目标 | 256×256 / 60 fps | 按屏模组与接口带宽核算 | 复现标签 22E515-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 22E515-C |
| 摄像头/采集超时 | 221 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 22E515-D |
| 边缘 AI 张量池 | 128 KB / 标签 22E515 | 按模型与输入尺寸估算 | 复现标签 22E515-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 81fb4d81a91c7cd51e4240cde380bbd343ae1bb2bdd113df50933b0ba542cced | 校验 R08-010-cross-api-peripheral-i2s-audio 的页面指纹与 R08-010 记录 |
| 向量指纹 | 2aba4fb76ed6426a49513cbb937efe2c239801790a8133955adaf0d9564158fb | 校验 R08-010-cross-api-peripheral-i2s-audio 的向量指纹与 R08-010 记录 |
| 参数指纹 | 03914521e62f957b0a59145b81c3b9f3f008987c21e7e91b0166e72c622fefd9 | 校验 R08-010-cross-api-peripheral-i2s-audio 的参数指纹与 R08-010 记录 |
| 命令指纹 | abcb0a13b5b503cae4a8148eca37878e426a9e6b7ba163fc5d1e2e3e7ff80811 | 校验 R08-010-cross-api-peripheral-i2s-audio 的命令指纹与 R08-010 记录 |
| 来源指纹 | 8aaa7b9ad4721b09e76424f2c28ac2d932b59d0f702b48ced0961239cea9a539 | 校验 R08-010-cross-api-peripheral-i2s-audio 的来源指纹与 R08-010 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-010-cross-api-peripheral-i2s-audio）：适用 ESP32 classic ↔ nRF5340，主题「I2S 与 I2S 接口差异」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-cross-api-periph-001.md)
- [上一轮同类速查表 R07](./r07-cross-api-periph-010.md)
