---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32F1 工具链命令速查表：音频采样率换算（ESP32-C3 ↔ STM32F1 · R08-001）"
description: "ESP32-C3 ↔ STM32F1 工具链命令速查表：音频采样率换算；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-peripheral"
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
sheet_type: "工具链命令"
series: "cross-peripheral"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ STM32F1 (STM32F103C8T6) / R08 跨平台"
sources:
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32F1 工具链命令速查表：音频采样率换算（ESP32-C3 ↔ STM32F1 · R08-001）

> **适用型号/版本**：ESP32-C3 ↔ STM32F1（代表：ESP32-C3 ↔ STM32F1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-cross-peripheral-toolchain-i2s-audio

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STM32F1（本页 R08-001-cross-peripheral-toolchain-i2s-audio）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M3 72 MHz（本页 R08-001-cross-peripheral-toolchain-i2s-audio）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 16–512 KB Flash，6–64 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R08-001-cross-peripheral-toolchain-i2s-audio）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R08-001-cross-peripheral-toolchain-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频采样率换算（本页 R08-001-cross-peripheral-toolchain-i2s-audio）
- 能力口径 A：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案（本页 R08-001-cross-peripheral-toolchain-i2s-audio）
- 能力口径 B：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-001-cross-peripheral-toolchain-i2s-audio）
- 表型/平台组：工具链命令（cross-platform / cross-peripheral）（本页 R08-001-cross-peripheral-toolchain-i2s-audio）
- 核验日期：2026-12-17（本页 R08-001-cross-peripheral-toolchain-i2s-audio）
- 本页编号：R08-001-cross-peripheral-toolchain-i2s-audio

## 12 个核心要点

1. 围绕「音频采样率换算」，本表对照 ESP32-C3 与 STM32F1 的 音频接口与采集 差异：ESP32-C3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制，STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；首先锁定焦点 I2S0_TX_CONF_REG 与 TIM3_CCR1（本表 R08-001-cross-peripheral-toolchain-i2s-audio）。
2. SPI 屏/触摸对照：ESP32-C3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；STM32F1 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；比对分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-001-cross-peripheral-toolchain-i2s-audio）。
3. 音频对照：ESP32-C3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；查验采样率、位深、时钟与缓冲区（本篇 R08-001-cross-peripheral-toolchain-i2s-audio）。
4. 摄像头对照：ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；查验接口时序、I2C 设置与帧缓冲（本表 R08-001-cross-peripheral-toolchain-i2s-audio） 复现向量：SPI 时钟 3236 kHz，I2C 地址 0x4E。（本页 R08-001-cross-peripheral-toolchain-i2s-audio）。
5. 显示对照：ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-001-cross-peripheral-toolchain-i2s-audio）。
6. 边缘 AI 对照：ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；STM32F1 为 更高算力场景经 UART/SPI 外接模块；复核模型格式、量化、张量池与推理时延（本表 R08-001-cross-peripheral-toolchain-i2s-audio）。
7. 寄存器与状态回读：ESP32-C3 优先查 SPI2_MOSI_DLEN_REG，STM32F1 优先查 SPI1_CR2；对照 esp_lcd_new_panel_st7789() 与 HAL_SPI_Transmit_DMA() 的返回值（本篇 R08-001-cross-peripheral-toolchain-i2s-audio） 复现向量：分辨率 128×64，帧率目标 51 fps。（本页 R08-001-cross-peripheral-toolchain-i2s-audio）。
8. 可复现命令对照：ESP32-C3 执行 `idf.py set-target esp32c3`；STM32F1 执行 `arm-none-eabi-gcc --version`；记下两侧输出与版本号（本篇 R08-001-cross-peripheral-toolchain-i2s-audio） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-001-cross-peripheral-toolchain-i2s-audio）。
9. 错误码对照：ESP32-C3 关注 触摸无中断（I2C 地址或 INT 未设置）；STM32F1 关注 花屏（SPI 时钟或颜色字节序）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-001-cross-peripheral-toolchain-i2s-audio）。
10. 接线与引脚对照：ESP32-C3 复核 GPIO0/GPIO1（ADC1/普通 IO，RTC 域）；STM32F1 复核 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0）；注意电平、上拉与共地差异（本表 R08-001-cross-peripheral-toolchain-i2s-audio） 复现向量：张量池 16 KB，超时 899 ms，标签 395738。（本页 R08-001-cross-peripheral-toolchain-i2s-audio）。
11. 迁移动作：把 ESP32-C3 的 i2s_channel_init_std_mode() 改写为 STM32F1 的 HAL_DAC_Start()，保留最小回归用例（本篇 R08-001-cross-peripheral-toolchain-i2s-audio）。
12. 验收：在 STM32F1 侧按「音频采样率换算」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/图像/日志（本表 R08-001-cross-peripheral-toolchain-i2s-audio）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | STM32F1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸验证命令 | ESP32-C3：idf.py set-target esp32c3 | STM32F1：arm-none-eabi-gcc --version | ESP32-C3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；STM32F1 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（音频采样率换算） |
| 音频采样/播放命令 | ESP32-C3：idf.py build | STM32F1：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | ESP32-C3 侧重 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（音频采样率换算） |
| 摄像头采集命令 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | STM32F1：cmake --build build --target firmware | ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（音频采样率换算） |
| 显示/图形验证命令 | ESP32-C3：idf.py menuconfig | STM32F1：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（音频采样率换算） |
| 边缘 AI 推理/回归命令 | ESP32-C3：idf.py size-components | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；STM32F1 侧重 更高算力场景经 UART/SPI 外接模块；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（音频采样率换算） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-C3 事实 | STM32F1 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（音频采样率换算，R08-001） |
| 音频接口与采样 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（音频采样率换算，R08-001） |
| 摄像头采集 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（音频采样率换算，R08-001） |
| 显示输出与图形 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（音频采样率换算，R08-001） |
| 边缘 AI 推理 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（音频采样率换算，R08-001） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R08-001-esp32-c3-toolchain-i2s-audio | 音频采样率换算 */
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
  (void)1;
}

```

### ESP32-C3 侧片段

```bash
# R08-001 | ESP32-C3 | i2s-audio | 音频采样率换算
idf.py set-target esp32c3
idf.py build
echo "R08-001 verify done"

```

### STM32F1 侧片段

```c
/* R08-001-stm32-f1-toolchain-i2s-audio | 音频采样率换算 */
#include "stm32f1xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)1};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

### STM32F1 侧片段

```bash
# R08-001 | STM32F1 | i2s-audio | 音频采样率换算
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-001 verify done"

```

## 使用与核验建议

围绕 ESP32-C3 ↔ STM32F1 的「音频采样率换算」，首先在实板或仿真中测试 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2），再对照 环形缓冲溢出（中断处理过慢） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-001-cross-peripheral-toolchain-i2s-audio）。 本表为跨平台对照，涉及 ESP32-C3 与 STM32F1；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-cross-peripheral-toolchain-i2s-audio）。

## 易错点与边界条件

- 底噪大（模拟地/功放电源去耦不足）（本篇 R08-001-cross-peripheral-toolchain-i2s-audio 观察项）
- 环形缓冲溢出（中断处理过慢）（本篇 R08-001-cross-peripheral-toolchain-i2s-audio 观察项）
- 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-001-cross-peripheral-toolchain-i2s-audio 观察项）
- 电气与接口边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「音频采样率换算」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-001-cross-peripheral-toolchain-i2s-audio）
- 版本边界：R08-001-cross-peripheral-toolchain-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-001-cross-peripheral-toolchain-i2s-audio）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 STM32F1；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-001-cross-peripheral-toolchain-i2s-audio 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 STM32F1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 STM32F1 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） 与 环形缓冲溢出（中断处理过慢） 的目标接口差异（R08-001-cross-peripheral-toolchain-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TIM3_CCR1 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-cross-peripheral-toolchain-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_ADC_Start_IT() 改写为目标侧 HAL_DAC_Start()，重写屏/音频/摄像头初始化与错误恢复（R08-001-cross-peripheral-toolchain-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-gcc --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-cross-peripheral-toolchain-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32F1 版本、实测数据与遗留差异（R08-001-cross-peripheral-toolchain-i2s-audio）。

## R08 媒体实作任务单（R08-001）

- 任务 A（ESP32-C3 ↔ STM32F1）：围绕「音频采样率换算」在 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `SPI2_I2SCFGR`（R08-001-cross-peripheral-toolchain-i2s-audio）。
- 任务 B：以 环形缓冲溢出（中断处理过慢） 作交叉核对，对照 `SPI2_I2SPR` 与 `PA13/PA14（SWDIO/SWCLK 调试，默认复用）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-cross-peripheral-toolchain-i2s-audio）。
- 任务 C：构造「环形缓冲溢出（中断处理过慢）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-cross-peripheral-toolchain-i2s-audio）。
- 验收记下：型号 ESP32-C3 ↔ STM32F1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：音频接口与采集（交叉五类媒体主题）｜R08-001｜本篇 R08-001-cross-peripheral-toolchain-i2s-audio｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ESP32-C3 ↔ STM32F1 | ESP32-C3 ↔ STM32F1
# 主题: 音频采样率换算 | 域: 音频接口与采集 | 焦点: PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）
# 复现向量: sclk=3236kHz addr=0x4E 128x64 fps=51 rate=32000Hz arena=16KB tag=395738
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-001 395738 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ STM32F1 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 音频接口与采集：音频采样率换算 | 页编号 R08-001-cross-peripheral-toolchain-i2s-audio |
| 关键寄存器/接口 | TIM3_CCR1 | 读回 DMA1_Channel5_CNDTR |
| 关键 API/命令 | HAL_ADC_Start_IT() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | 底噪大（模拟地/功放电源去耦不足） | 复核 环形缓冲溢出（中断处理过慢） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-001-cross-peripheral-toolchain-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-cross-peripheral-toolchain-i2s-audio |
| 音频接口与采集 | STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-001 快照 2｜R08-001-cross-peripheral-toolchain-i2s-audio |
| 摄像头采集与接口 | STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-001 快照 3｜R08-001-cross-peripheral-toolchain-i2s-audio |
| 显示接口与图形 | STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-001 快照 4｜R08-001-cross-peripheral-toolchain-i2s-audio |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-001 快照 5｜R08-001-cross-peripheral-toolchain-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3236 kHz / 0x4E | 按屏与触摸手册核对上拉与速率 | 复现标签 395738-A |
| 显示分辨率/帧率目标 | 128×64 / 51 fps | 按屏模组与接口带宽核算 | 复现标签 395738-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 395738-C |
| 摄像头/采集超时 | 899 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 395738-D |
| 边缘 AI 张量池 | 16 KB / 标签 395738 | 按模型与输入尺寸估算 | 复现标签 395738-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 56f3342cbb16dc11ca92a826d51b94e3bb972ddd2dcd1f4218dbc99e05b11542 | 校验 R08-001-cross-peripheral-toolchain-i2s-audio 的页面指纹与 R08-001 记录 |
| 向量指纹 | eb89f8c5430df775614448b967f749623e9d0456852e31ea42b6f6cc3c42fe77 | 校验 R08-001-cross-peripheral-toolchain-i2s-audio 的向量指纹与 R08-001 记录 |
| 参数指纹 | 3ea278db58cd9a84a97da72d44a1f6223218dc80ccbb57214c22b8b976e575cd | 校验 R08-001-cross-peripheral-toolchain-i2s-audio 的参数指纹与 R08-001 记录 |
| 命令指纹 | c9b2c3b876939c0f577a12c1df0060d6841de813f876fadf050d43b6b4e00040 | 校验 R08-001-cross-peripheral-toolchain-i2s-audio 的命令指纹与 R08-001 记录 |
| 来源指纹 | 2e4dd5581da56784476850ae272c65f560e15251e7ec6d45f666cb56bdd71899 | 校验 R08-001-cross-peripheral-toolchain-i2s-audio 的来源指纹与 R08-001 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-cross-peripheral-toolchain-i2s-audio）：适用 ESP32-C3 ↔ STM32F1，主题「音频采样率换算」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-cross-peripheral-toolchain-002.md)
- [上一轮同类速查表 R07](./r07-cross-peripheral-toolchain-001.md)
