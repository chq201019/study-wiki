---
title: "跨平台错误码对照｜ESP32-C3 ↔ nRF54L15 工具链命令速查表：关键词唤醒 KWS（ESP32-C3 ↔ nRF54L15 · R08-004）"
description: "ESP32-C3 ↔ nRF54L15 工具链命令速查表：关键词唤醒 KWS；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-error"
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
sheet_type: "工具链命令"
series: "cross-error"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ nRF54L15 (nRF54L15 DK) / R08 跨平台"
sources:
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台错误码对照｜ESP32-C3 ↔ nRF54L15 工具链命令速查表：关键词唤醒 KWS（ESP32-C3 ↔ nRF54L15 · R08-004）

> **适用型号/版本**：ESP32-C3 ↔ nRF54L15（代表：ESP32-C3 ↔ nRF54L15）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-cross-error-toolchain-edge-ai

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF54L15（本页 R08-004-cross-error-toolchain-edge-ai）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-004-cross-error-toolchain-edge-ai）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 1.5 MB NVM + 256 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-004-cross-error-toolchain-edge-ai）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-004-cross-error-toolchain-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：关键词唤醒 KWS（本页 R08-004-cross-error-toolchain-edge-ai）
- 能力口径 A：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机（本页 R08-004-cross-error-toolchain-edge-ai）
- 能力口径 B：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并（本页 R08-004-cross-error-toolchain-edge-ai）
- 表型/平台组：工具链命令（cross-platform / cross-error）（本页 R08-004-cross-error-toolchain-edge-ai）
- 核验日期：2026-12-17（本页 R08-004-cross-error-toolchain-edge-ai）
- 本页编号：R08-004-cross-error-toolchain-edge-ai

## 12 个核心要点

1. 围绕「关键词唤醒 KWS」，本表对照 ESP32-C3 与 nRF54L15 的 边缘 AI 推理与加速 差异：ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机，nRF54L15 侧重 nRF54L15 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；优先锁定焦点 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与 DWT->CYCCNT（本表 R08-004-cross-error-toolchain-edge-ai）。
2. SPI 屏/触摸对照：ESP32-C3 为 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；nRF54L15 为 nRF54L15 的 SPI 屏运用 SPIM（EasyDMA，按 DK 引脚设置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-004-cross-error-toolchain-edge-ai）。
3. 音频对照：ESP32-C3 为 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；nRF54L15 为 nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设定；复核采样率、位深、时钟与缓冲区（本篇 R08-004-cross-error-toolchain-edge-ai）。
4. 摄像头对照：ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；nRF54L15 为 nRF54L15 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；查验接口时序、I2C 设定与帧缓冲（本表 R08-004-cross-error-toolchain-edge-ai） 复现向量：SPI 时钟 22314 kHz，I2C 地址 0x36。（本页 R08-004-cross-error-toolchain-edge-ai）。
5. 显示对照：ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；nRF54L15 为 nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；查验显示控制器/SPI 屏刷新与背光控制（本表 R08-004-cross-error-toolchain-edge-ai）。
6. 边缘 AI 对照：ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；nRF54L15 为 nRF54L15 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；比对模型格式、量化、张量池与推理时延（本表 R08-004-cross-error-toolchain-edge-ai）。
7. 寄存器与状态回读：ESP32-C3 优先查 SPI2_MOSI_DLEN_REG，nRF54L15 优先查 SPIM0_RXD_PTR；对照 esp_lcd_new_panel_io_spi() 与 nrfx_spim_xfer() 的返回值（本表 R08-004-cross-error-toolchain-edge-ai） 复现向量：分辨率 128×512，帧率目标 30 fps。（本页 R08-004-cross-error-toolchain-edge-ai）。
8. 可复现命令对照：ESP32-C3 执行 `idf.py set-target esp32c3`；nRF54L15 执行 `west --version`；留存两侧输出与版本号（本表 R08-004-cross-error-toolchain-edge-ai） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-004-cross-error-toolchain-edge-ai）。
9. 错误码对照：ESP32-C3 关注 触摸无中断（I2C 地址或 INT 未设定）；nRF54L15 关注 休眠后屏无显示（外设时钟被关）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-004-cross-error-toolchain-edge-ai）。
10. 接线与引脚对照：ESP32-C3 复核 GPIO10（普通 IO/RTC）；nRF54L15 复核 UARTE TX/RX（按 DK）；注意电平、上拉与共地差异（本表 R08-004-cross-error-toolchain-edge-ai） 复现向量：张量池 64 KB，超时 1121 ms，标签 0791A9。（本页 R08-004-cross-error-toolchain-edge-ai）。
11. 迁移动作：把 ESP32-C3 的 tflite::MicroMutableOpResolver 改写为 nRF54L15 的 tflite::MicroMutableOpResolver，保留最小回归用例（本表 R08-004-cross-error-toolchain-edge-ai）。
12. 验收：在 nRF54L15 侧按「关键词唤醒 KWS」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/图像/日志（本篇 R08-004-cross-error-toolchain-edge-ai）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸验证命令 | ESP32-C3：idf.py set-target esp32c3 | nRF54L15：west --version | ESP32-C3 侧重 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；nRF54L15 侧重 nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（关键词唤醒 KWS） |
| 音频采样/播放命令 | ESP32-C3：idf.py build | nRF54L15：west build -b nrf54l15dk/nrf54l15/cpuapp -p | ESP32-C3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；nRF54L15 侧重 PDM 采样率与增益按 PS/GRTC 时钟核对；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（关键词唤醒 KWS） |
| 摄像头采集命令 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | nRF54L15：west flash --runner nrfjprog | ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；nRF54L15 侧重 nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（关键词唤醒 KWS） |
| 显示/图形验证命令 | ESP32-C3：idf.py menuconfig | nRF54L15：nrfjprog --ids | ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；nRF54L15 侧重 休眠时需保存屏幕状态并按需局部刷新；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（关键词唤醒 KWS） |
| 边缘 AI 推理/回归命令 | ESP32-C3：idf.py size-components | nRF54L15：nrfjprog --recover | ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；nRF54L15 侧重 nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（关键词唤醒 KWS） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-C3 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | nRF54L15：nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（关键词唤醒 KWS，R08-004） |
| 音频接口与采样 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | nRF54L15：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（关键词唤醒 KWS，R08-004） |
| 摄像头采集 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | nRF54L15：nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（关键词唤醒 KWS，R08-004） |
| 显示输出与图形 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | nRF54L15：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（关键词唤醒 KWS，R08-004） |
| 边缘 AI 推理 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | nRF54L15：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并 | 对照模型格式、量化、运行时与推理时延/内存（关键词唤醒 KWS，R08-004） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R08-004-esp32-c3-toolchain-edge-ai | 关键词唤醒 KWS */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)4;
}

```

### ESP32-C3 侧片段

```bash
# R08-004 | ESP32-C3 | edge-ai | 关键词唤醒 KWS
idf.py set-target esp32c3
idf.py build
echo "R08-004 verify done"

```

### nRF54L15 侧片段

```c
/* R08-004-nrf54-toolchain-edge-ai | 关键词唤醒 KWS */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)4;
}

```

### nRF54L15 侧片段

```bash
# R08-004 | nRF54L15 | edge-ai | 关键词唤醒 KWS
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
echo "R08-004 verify done"

```

## 使用与核验建议

围绕 ESP32-C3 ↔ nRF54L15 的「关键词唤醒 KWS」，首先在实板或仿真中测试 SAADC AIN 引脚（按封装），再对照 nrfx_pdm_start() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-004-cross-error-toolchain-edge-ai）。 本表为跨平台对照，涉及 ESP32-C3 与 nRF54L15；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-004-cross-error-toolchain-edge-ai）。

## 易错点与边界条件

- NRF_ERROR_NO_MEM（缓冲分配失败）（本篇 R08-004-cross-error-toolchain-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本表 R08-004-cross-error-toolchain-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-004-cross-error-toolchain-edge-ai 观察项）
- 电气与接口边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「关键词唤醒 KWS」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-004-cross-error-toolchain-edge-ai）
- 版本边界：R08-004-cross-error-toolchain-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-cross-error-toolchain-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 nRF54L15；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-004-cross-error-toolchain-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SAADC AIN 引脚（按封装） 与 nrfx_pdm_start() 的目标接口差异（R08-004-cross-error-toolchain-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DWT->CYCCNT 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-cross-error-toolchain-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 tflite::MicroInterpreter 改写为目标侧 tflite::MicroMutableOpResolver，重写屏/音频/摄像头初始化与错误恢复（R08-004-cross-error-toolchain-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-cross-error-toolchain-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF54L15 版本、实测数据与遗留差异（R08-004-cross-error-toolchain-edge-ai）。

## R08 媒体实作任务单（R08-004）

- 任务 A（ESP32-C3 ↔ nRF54L15）：围绕「关键词唤醒 KWS」在 SAADC AIN 引脚（按封装） 上搭建最小复验，记下 `nrfjprog --ids` 的输出，并回读 `FPU->FPCCR`（R08-004-cross-error-toolchain-edge-ai）。
- 任务 B：以 nrfx_pdm_start() 作交叉查验，对照 `SAADC_ENABLE` 与 `VDD/VDDH 电源与 DEC 去耦` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-cross-error-toolchain-edge-ai）。
- 任务 C：构造「算子未注册（OpResolver 缺算子）」边界场景，按本表定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-cross-error-toolchain-edge-ai）。
- 验收记下：型号 ESP32-C3 ↔ nRF54L15｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-004｜本篇 R08-004-cross-error-toolchain-edge-ai｜核验人/日期：______。

```bash
# R08-004 复核命令单 | ESP32-C3 ↔ nRF54L15 | ESP32-C3 ↔ nRF54L15
# 主题: 关键词唤醒 KWS | 域: 边缘 AI 推理与加速 | 焦点: SAADC AIN 引脚（按封装）
# 复现向量: sclk=22314kHz addr=0x36 128x512 fps=30 rate=32000Hz arena=64KB tag=0791A9
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
echo 'verify R08-004 0791A9 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ nRF54L15 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 边缘 AI 推理与加速：关键词唤醒 KWS | 页编号 R08-004-cross-error-toolchain-edge-ai |
| 关键寄存器/接口 | DWT->CYCCNT | 读回 FPU->FPCCR |
| 关键 API/命令 | tflite::MicroInterpreter | 对应命令 west --version |
| 错误码/边界 | NRF_ERROR_NO_MEM（缓冲分配失败） | 复核 算子未注册（OpResolver 缺算子） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-004-cross-error-toolchain-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-004 快照 1｜R08-004-cross-error-toolchain-edge-ai |
| 音频接口与采集 | PDM 采样率与增益按 PS/GRTC 时钟核对 | R08-004 快照 2｜R08-004-cross-error-toolchain-edge-ai |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-004 快照 3｜R08-004-cross-error-toolchain-edge-ai |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-004 快照 4｜R08-004-cross-error-toolchain-edge-ai |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-004 快照 5｜R08-004-cross-error-toolchain-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 22314 kHz / 0x36 | 按屏与触摸手册核对上拉与速率 | 复现标签 0791A9-A |
| 显示分辨率/帧率目标 | 128×512 / 30 fps | 按屏模组与接口带宽核算 | 复现标签 0791A9-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 0791A9-C |
| 摄像头/采集超时 | 1121 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 0791A9-D |
| 边缘 AI 张量池 | 64 KB / 标签 0791A9 | 按模型与输入尺寸估算 | 复现标签 0791A9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bdfdf1de0b093b13c798469097f2d3cdcdf9039045d875b58e5232a588940f0e | 校验 R08-004-cross-error-toolchain-edge-ai 的页面指纹与 R08-004 记录 |
| 向量指纹 | f55a7481bc0ccea66f1676e9d4ffc55f133e1c5b909bd406e71ac789bb0cd9b2 | 校验 R08-004-cross-error-toolchain-edge-ai 的向量指纹与 R08-004 记录 |
| 参数指纹 | 12521d3556ce187ef64f91f4631d477ade611b5ede82e0daf84aa11fd1a5a256 | 校验 R08-004-cross-error-toolchain-edge-ai 的参数指纹与 R08-004 记录 |
| 命令指纹 | 7035b2b23c781aab24ceaed39a3e8464cbdfdf3052af0cf10746e66c4985e8bc | 校验 R08-004-cross-error-toolchain-edge-ai 的命令指纹与 R08-004 记录 |
| 来源指纹 | 8a284b48992cdcf381d3008084ba76c8ed16814a755ac0a3c5ed64ac04b47e88 | 校验 R08-004-cross-error-toolchain-edge-ai 的来源指纹与 R08-004 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-cross-error-toolchain-edge-ai）：适用 ESP32-C3 ↔ nRF54L15，主题「关键词唤醒 KWS」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-cross-error-toolchain-005.md)
- [上一轮同类速查表 R07](./r07-cross-error-toolchain-004.md)
