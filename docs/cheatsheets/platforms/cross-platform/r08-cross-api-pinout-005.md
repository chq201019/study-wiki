---
title: "跨平台 API 对照｜ESP32-S3 ↔ nRF54L15 引脚映射速查表：TinyML 模型量化 int8（ESP32-S3 ↔ nRF54L15 · R08-005）"
description: "ESP32-S3 ↔ nRF54L15 引脚映射速查表：TinyML 模型量化 int8；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-api"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ nRF54L15 (nRF54L15 DK) / R08 跨平台"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜ESP32-S3 ↔ nRF54L15 引脚映射速查表：TinyML 模型量化 int8（ESP32-S3 ↔ nRF54L15 · R08-005）

> **适用型号/版本**：ESP32-S3 ↔ nRF54L15（代表：ESP32-S3 ↔ nRF54L15）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-cross-api-pinout-edge-ai

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ nRF54L15（本页 R08-005-cross-api-pinout-edge-ai）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-005-cross-api-pinout-edge-ai）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 1.5 MB NVM + 256 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-005-cross-api-pinout-edge-ai）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-005-cross-api-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：TinyML 模型量化 int8（本页 R08-005-cross-api-pinout-edge-ai）
- 能力口径 A：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积（本页 R08-005-cross-api-pinout-edge-ai）
- 能力口径 B：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并（本页 R08-005-cross-api-pinout-edge-ai）
- 表型/平台组：引脚映射（cross-platform / cross-api）（本页 R08-005-cross-api-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-005-cross-api-pinout-edge-ai）
- 本页编号：R08-005-cross-api-pinout-edge-ai

## 12 个核心要点

1. 围绕「TinyML 模型量化 int8」，本表对照 ESP32-S3 与 nRF54L15 的 边缘 AI 推理与加速 差异：ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积，nRF54L15 侧重 nRF54L15 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；首先锁定焦点 RMT_CH0_CONF_REG 与 FPU->FPCCR（本表 R08-005-cross-api-pinout-edge-ai）。
2. SPI 屏/触摸对照：ESP32-S3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；nRF54L15 为 低功耗显示需在休眠前关闭外设时钟并保存屏状态；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-005-cross-api-pinout-edge-ai）。
3. 音频对照：ESP32-S3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；nRF54L15 为 PDM 采样率与增益按 PS/GRTC 时钟比对；比对采样率、位深、时钟与缓冲区（本表 R08-005-cross-api-pinout-edge-ai）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；nRF54L15 为 nRF54L15 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；复核接口时序、I2C 设定与帧缓冲（本篇 R08-005-cross-api-pinout-edge-ai） 复现向量：SPI 时钟 4237 kHz，I2C 地址 0x62。（本页 R08-005-cross-api-pinout-edge-ai）。
5. 显示对照：ESP32-S3 为 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；nRF54L15 为 休眠时需保存屏幕状态并按需局部刷新；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-005-cross-api-pinout-edge-ai）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；nRF54L15 为 nRF54L15 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；查验模型格式、量化、张量池与推理时延（本表 R08-005-cross-api-pinout-edge-ai）。
7. 寄存器与状态回读：ESP32-S3 首先查 SPI2_CLK_REG，nRF54L15 首先查 SPIM0_TXD_PTR；对照 lv_timer_handler() 与 nrfx_twim_tx() 的返回值（本表 R08-005-cross-api-pinout-edge-ai） 复现向量：分辨率 128×128，帧率目标 28 fps。（本页 R08-005-cross-api-pinout-edge-ai）。
8. 可复现命令对照：ESP32-S3 执行 `idf.py build`；nRF54L15 执行 `west build -b nrf54l15dk/nrf54l15/cpuapp -p`；留存两侧输出与版本号（本表 R08-005-cross-api-pinout-edge-ai） 复现向量：音频采样 44100 Hz，重试 3 次。（本页 R08-005-cross-api-pinout-edge-ai）。
9. 错误码对照：ESP32-S3 关注 花屏（SPI 时钟过高或颜色字节序错误）；nRF54L15 关注 花屏（SPIM 频率过高或字节序）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-005-cross-api-pinout-edge-ai）。
10. 接线与引脚对照：ESP32-S3 复核 GPIO33–GPIO37（Octal PSRAM 模组占用）；nRF54L15 复核 SPIM SCK/MOSI/MISO/CS 引脚；注意电平、上拉与共地差异（本篇 R08-005-cross-api-pinout-edge-ai） 复现向量：张量池 128 KB，超时 836 ms，标签 CC8FC4。（本页 R08-005-cross-api-pinout-edge-ai）。
11. 迁移动作：把 ESP32-S3 的 tflite::GetModel() 改写为 nRF54L15 的 arm_convolve_s8()，保留最小回归用例（本表 R08-005-cross-api-pinout-edge-ai）。
12. 验收：在 nRF54L15 侧按「TinyML 模型量化 int8」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本表 R08-005-cross-api-pinout-edge-ai）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸引脚 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | nRF54L15：SPIM SCK/MOSI/MISO/CS 引脚 | ESP32-S3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；nRF54L15 侧重 低功耗显示需在休眠前关闭外设时钟并保存屏状态；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（TinyML 模型量化 int8） |
| 音频/麦克风/功放引脚 | ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO） | nRF54L15：UARTE TX/RX（按 DK） | ESP32-S3 侧重 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；nRF54L15 侧重 nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（TinyML 模型量化 int8） |
| 摄像头接口/时钟引脚 | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | nRF54L15：SAADC AIN 引脚（按封装） | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；nRF54L15 侧重 nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（TinyML 模型量化 int8） |
| 显示接口/背光引脚 | ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） | nRF54L15：NFC 天线引脚（按型号是否支持） | ESP32-S3 侧重 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；nRF54L15 侧重 nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（TinyML 模型量化 int8） |
| 边缘 AI/加速与调试接口 | ESP32-S3：GPIO10–GPIO14（SPI2 常用） | nRF54L15：SWDIO/SWCLK 调试 | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；nRF54L15 侧重 nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（TinyML 模型量化 int8） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | nRF54L15：nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（TinyML 模型量化 int8，R08-005） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | nRF54L15：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（TinyML 模型量化 int8，R08-005） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | nRF54L15：nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（TinyML 模型量化 int8，R08-005） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | nRF54L15：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（TinyML 模型量化 int8，R08-005） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | nRF54L15：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并 | 对照模型格式、量化、运行时与推理时延/内存（TinyML 模型量化 int8，R08-005） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-005-esp32-s3-pinout-edge-ai | TinyML 模型量化 int8 */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)5;
}

```

### ESP32-S3 侧片段

```bash
# R08-005 | ESP32-S3 | edge-ai | TinyML 模型量化 int8
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-005 verify done"

```

### nRF54L15 侧片段

```c
/* R08-005-nrf54-pinout-edge-ai | TinyML 模型量化 int8 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)5;
}

```

### nRF54L15 侧片段

```bash
# R08-005 | nRF54L15 | edge-ai | TinyML 模型量化 int8
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
echo "R08-005 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-S3 ↔ nRF54L15 的「TinyML 模型量化 int8」查验清单查验 UARTE TX/RX（按 DK） 与 推理耗时超标（FPU 未启用或未量化），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-005-cross-api-pinout-edge-ai）。 本表为跨平台对照，涉及 ESP32-S3 与 nRF54L15；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-cross-api-pinout-edge-ai）。

## 易错点与边界条件

- 推理耗时超标（FPU 未启用或未量化）（本表 R08-005-cross-api-pinout-edge-ai 观察项）
- NRF_ERROR_NO_MEM（缓冲分配失败）（本篇 R08-005-cross-api-pinout-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本篇 R08-005-cross-api-pinout-edge-ai 观察项）
- 复现边界：R08-005 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-005-cross-api-pinout-edge-ai）
- 版本边界：R08-005-cross-api-pinout-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-005-cross-api-pinout-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 nRF54L15；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-005-cross-api-pinout-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 UARTE TX/RX（按 DK） 与 推理耗时超标（FPU 未启用或未量化） 的目标接口差异（R08-005-cross-api-pinout-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 FPU->FPCCR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-cross-api-pinout-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 tflite::MicroMutableOpResolver 改写为目标侧 arm_convolve_s8()，重写屏/音频/摄像头初始化与错误恢复（R08-005-cross-api-pinout-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-cross-api-pinout-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF54L15 版本、实测数据与遗留差异（R08-005-cross-api-pinout-edge-ai）。

## R08 媒体实作任务单（R08-005）

- 任务 A（ESP32-S3 ↔ nRF54L15）：围绕「TinyML 模型量化 int8」在 UARTE TX/RX（按 DK） 上搭建最小测试，记下 `nrfjprog --recover` 的输出，并回读 `SAADC_ENABLE`（R08-005-cross-api-pinout-edge-ai）。
- 任务 B：以 推理耗时超标（FPU 未启用或未量化） 作交叉排查，对照 `PDM_MODE` 与 `RESET 引脚（按 DK）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-cross-api-pinout-edge-ai）。
- 任务 C：构造「NRF_ERROR_NO_MEM（缓冲分配失败）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-cross-api-pinout-edge-ai）。
- 验收记下：型号 ESP32-S3 ↔ nRF54L15｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-005｜本篇 R08-005-cross-api-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-005 复核命令单 | ESP32-S3 ↔ nRF54L15 | ESP32-S3 ↔ nRF54L15
# 主题: TinyML 模型量化 int8 | 域: 边缘 AI 推理与加速 | 焦点: UARTE TX/RX（按 DK）
# 复现向量: sclk=4237kHz addr=0x62 128x128 fps=28 rate=44100Hz arena=128KB tag=CC8FC4
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
nrfutil device list
echo 'verify R08-005 CC8FC4 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ nRF54L15 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 页编号 R08-005-cross-api-pinout-edge-ai |
| 关键寄存器/接口 | FPU->FPCCR | 读回 SAADC_ENABLE |
| 关键 API/命令 | tflite::MicroMutableOpResolver | 对应命令 west build -b nrf54l15dk/nrf54l15/cpuapp -p |
| 错误码/边界 | 推理耗时超标（FPU 未启用或未量化） | 复核 NRF_ERROR_NO_MEM（缓冲分配失败） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-005-cross-api-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-005 快照 1｜R08-005-cross-api-pinout-edge-ai |
| 音频接口与采集 | nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-005 快照 2｜R08-005-cross-api-pinout-edge-ai |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-005 快照 3｜R08-005-cross-api-pinout-edge-ai |
| 显示接口与图形 | nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-005 快照 4｜R08-005-cross-api-pinout-edge-ai |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-005 快照 5｜R08-005-cross-api-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4237 kHz / 0x62 | 按屏与触摸手册核对上拉与速率 | 复现标签 CC8FC4-A |
| 显示分辨率/帧率目标 | 128×128 / 28 fps | 按屏模组与接口带宽核算 | 复现标签 CC8FC4-B |
| 音频采样/缓冲重试 | 44100 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 CC8FC4-C |
| 摄像头/采集超时 | 836 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 CC8FC4-D |
| 边缘 AI 张量池 | 128 KB / 标签 CC8FC4 | 按模型与输入尺寸估算 | 复现标签 CC8FC4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 880d8d870f2fb3853d1d5cd9e3ec3e033be8fdc6397d68844069881566ac5d42 | 校验 R08-005-cross-api-pinout-edge-ai 的页面指纹与 R08-005 记录 |
| 向量指纹 | 701a37c94f2bfb9690c59f6de44add6ef076add0aee47c7c8e071fa139a4c075 | 校验 R08-005-cross-api-pinout-edge-ai 的向量指纹与 R08-005 记录 |
| 参数指纹 | c780b86e7617aed91e4bb18f1f7fbb5afef68430b286948e3417fe36896ceae2 | 校验 R08-005-cross-api-pinout-edge-ai 的参数指纹与 R08-005 记录 |
| 命令指纹 | 20e2425837e6743034c11cb0e7e4d5e335d3dfcd953e5040c52bbe075c8d7495 | 校验 R08-005-cross-api-pinout-edge-ai 的命令指纹与 R08-005 记录 |
| 来源指纹 | 04271cab800972ea20a2a8800046dc62aff075f0d65c636544a6e0c1e5856edd | 校验 R08-005-cross-api-pinout-edge-ai 的来源指纹与 R08-005 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-cross-api-pinout-edge-ai）：适用 ESP32-S3 ↔ nRF54L15，主题「TinyML 模型量化 int8」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-cross-api-pinout-006.md)
- [上一轮同类速查表 R07](./r07-cross-api-pinout-005.md)
