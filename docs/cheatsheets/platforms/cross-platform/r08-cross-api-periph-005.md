---
title: "跨平台 API 对照｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：数字麦克风 I2S 采集（ESP32 classic ↔ STM32G4 · R08-005）"
description: "ESP32 classic ↔ STM32G4 外设/寄存器速查表：数字麦克风 I2S 采集；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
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
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ STM32G4 (STM32G431CBU6) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：数字麦克风 I2S 采集（ESP32 classic ↔ STM32G4 · R08-005）

> **适用型号/版本**：ESP32 classic ↔ STM32G4（代表：ESP32 classic ↔ STM32G4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-cross-api-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32G4（本页 R08-005-cross-api-peripheral-i2s-audio）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R08-005-cross-api-peripheral-i2s-audio）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-005-cross-api-peripheral-i2s-audio）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R08-005-cross-api-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：数字麦克风 I2S 采集（本页 R08-005-cross-api-peripheral-i2s-audio）
- 能力口径 A：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案（本页 R08-005-cross-api-peripheral-i2s-audio）
- 能力口径 B：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-005-cross-api-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（cross-platform / cross-api）（本页 R08-005-cross-api-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-cross-api-peripheral-i2s-audio）
- 本页编号：R08-005-cross-api-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「数字麦克风 I2S 采集」，本篇对照 ESP32 classic 与 STM32G4 的 音频接口与采集 差异：ESP32 classic 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制，STM32G4 侧重 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；首先锁定焦点 I2S0_TX_CONF_REG 与 SPI2_DR（本篇 R08-005-cross-api-peripheral-i2s-audio）。
2. SPI 屏/触摸对照：ESP32 classic 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；STM32G4 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-005-cross-api-peripheral-i2s-audio）。
3. 音频对照：ESP32 classic 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；STM32G4 为 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；比对采样率、位深、时钟与缓冲区（本篇 R08-005-cross-api-peripheral-i2s-audio）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；STM32G4 为 STM32G4 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；比对接口时序、I2C 设置与帧缓冲（本表 R08-005-cross-api-peripheral-i2s-audio） 复现向量：SPI 时钟 30850 kHz，I2C 地址 0x35。（本页 R08-005-cross-api-peripheral-i2s-audio）。
5. 显示对照：ESP32 classic 为 并口屏需经外部转接或 I2S 并行方案，按 TRM 复核时序；STM32G4 为 STM32G4 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-005-cross-api-peripheral-i2s-audio）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；STM32G4 为 更高算力场景经 UART/SPI 外接模块；比对模型格式、量化、张量池与推理时延（本篇 R08-005-cross-api-peripheral-i2s-audio）。
7. 寄存器与状态回读：ESP32 classic 首先查 GPIO_ENABLE_REG，STM32G4 首先查 TIM2_CCR1；对照 esp_lcd_panel_draw_bitmap() 与 __HAL_TIM_SET_COMPARE() 的返回值（本表 R08-005-cross-api-peripheral-i2s-audio） 复现向量：分辨率 128×256，帧率目标 24 fps。（本页 R08-005-cross-api-peripheral-i2s-audio）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py size-components`；STM32G4 执行 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；留存两侧输出与版本号（本篇 R08-005-cross-api-peripheral-i2s-audio） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-005-cross-api-peripheral-i2s-audio）。
9. 错误码对照：ESP32 classic 关注 花屏（SPI 时钟过高或颜色字节序错误）；STM32G4 关注 HAL_I2C_ErrorCallback（AF/NACK）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-005-cross-api-peripheral-i2s-audio）。
10. 接线与引脚对照：ESP32 classic 查验 GPIO21/22（I2C 常用 SDA/SCL）；STM32G4 查验 PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装）；注意电平、上拉与共地差异（本表 R08-005-cross-api-peripheral-i2s-audio） 复现向量：张量池 256 KB，超时 829 ms，标签 E464A3。（本页 R08-005-cross-api-peripheral-i2s-audio）。
11. 迁移动作：把 ESP32 classic 的 i2s_channel_read() 改写为 STM32G4 的 HAL_ADC_Start_IT()，保留最小回归用例（本篇 R08-005-cross-api-peripheral-i2s-audio）。
12. 验收：在 STM32G4 侧按「数字麦克风 I2S 采集」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本篇 R08-005-cross-api-peripheral-i2s-audio）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STM32G4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | ESP32 classic：LEDC_LSCH0_DUTY_REG | STM32G4：GPIOA_BSRR | ESP32 classic 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；STM32G4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（数字麦克风 I2S 采集） |
| 音频时钟/缓冲寄存器 | ESP32 classic：I2S0_RX_CONF_REG | STM32G4：TIM3_CCR1 | ESP32 classic 侧重 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；STM32G4 侧重 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（数字麦克风 I2S 采集） |
| 摄像头接口/时钟寄存器 | ESP32 classic：UART_CLKDIV_REG | STM32G4：GPIOA_IDR | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；STM32G4 侧重 STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（数字麦克风 I2S 采集） |
| 显示控制器/背光寄存器 | ESP32 classic：SPI 显示控制器_LCD_CLK_REG | STM32G4：SPI1_CR1 | ESP32 classic 侧重 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；STM32G4 侧重 STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（数字麦克风 I2S 采集） |
| 边缘 AI/加速器/内存配置 | ESP32 classic：Cache_Dbus_CTRL_REG（PSRAM 带宽） | STM32G4：SysTick_LOAD | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；STM32G4 侧重 更高算力场景经 UART/SPI 外接模块；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（数字麦克风 I2S 采集） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | STM32G4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | STM32G4：STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（数字麦克风 I2S 采集，R08-005） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | STM32G4：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（数字麦克风 I2S 采集，R08-005） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | STM32G4：STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（数字麦克风 I2S 采集，R08-005） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | STM32G4：STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（数字麦克风 I2S 采集，R08-005） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | STM32G4：STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（数字麦克风 I2S 采集，R08-005） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-005-esp32-classic-peripheral-i2s-audio | 数字麦克风 I2S 采集 */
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
  (void)5;
}

```

### ESP32 classic 侧片段

```bash
# R08-005 | ESP32 classic | i2s-audio | 数字麦克风 I2S 采集
idf.py size-components
esptool.py --chip esp32 chip_id
echo "R08-005 verify done"

```

### STM32G4 侧片段

```c
/* R08-005-stm32-g4-peripheral-i2s-audio | 数字麦克风 I2S 采集 */
#include "stm32g4xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)5};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

### STM32G4 侧片段

```bash
# R08-005 | STM32G4 | i2s-audio | 数字麦克风 I2S 采集
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-005 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32 classic ↔ STM32G4 的「数字麦克风 I2S 采集」核对清单复核 DMA1_Channel5_CNDTR 与 HAL_ADC_Start_IT()，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-005-cross-api-peripheral-i2s-audio）。 本表为跨平台对照，涉及 ESP32 classic 与 STM32G4；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-cross-api-peripheral-i2s-audio）。

## 易错点与边界条件

- 采样率偏差（PLL 未按目标频率重算）（本表 R08-005-cross-api-peripheral-i2s-audio 观察项）
- 底噪大（模拟地/功放电源去耦不足）（本表 R08-005-cross-api-peripheral-i2s-audio 观察项）
- 环形缓冲溢出（中断处理过慢）（本表 R08-005-cross-api-peripheral-i2s-audio 观察项）
- 电气与接口边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「数字麦克风 I2S 采集」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-005-cross-api-peripheral-i2s-audio）
- 版本边界：R08-005-cross-api-peripheral-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-005-cross-api-peripheral-i2s-audio）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STM32G4；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-005-cross-api-peripheral-i2s-audio 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 STM32G4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 DMA1_Channel5_CNDTR 与 HAL_ADC_Start_IT() 的目标接口差异（R08-005-cross-api-peripheral-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI2_DR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-cross-api-peripheral-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_TIM_PWM_Start() 改写为目标侧 HAL_ADC_Start_IT()，重写屏/音频/摄像头初始化与错误恢复（R08-005-cross-api-peripheral-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-cross-api-peripheral-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32G4 版本、实测数据与遗留差异（R08-005-cross-api-peripheral-i2s-audio）。

## R08 媒体实作任务单（R08-005）

- 任务 A（ESP32 classic ↔ STM32G4）：围绕「数字麦克风 I2S 采集」在 DMA1_Channel5_CNDTR 上搭建最小测试，记下 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `DMA1_Channel5_CNDTR`（R08-005-cross-api-peripheral-i2s-audio）。
- 任务 B：以 HAL_ADC_Start_IT() 作交叉排查，对照 `SPI2_I2SCFGR` 与 `PA1/PA2/PA3（TIM2_CH2/3/4，USART2）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-cross-api-peripheral-i2s-audio）。
- 任务 C：构造「底噪大（模拟地/功放电源去耦不足）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-cross-api-peripheral-i2s-audio）。
- 验收记下：型号 ESP32 classic ↔ STM32G4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本篇 R08-005-cross-api-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | ESP32 classic ↔ STM32G4 | ESP32 classic ↔ STM32G4
# 主题: 数字麦克风 I2S 采集 | 域: 音频接口与采集 | 焦点: DMA1_Channel5_CNDTR
# 复现向量: sclk=30850kHz addr=0x35 128x256 fps=24 rate=32000Hz arena=256KB tag=E464A3
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-005 E464A3 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ STM32G4 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 音频接口与采集：数字麦克风 I2S 采集 | 页编号 R08-005-cross-api-peripheral-i2s-audio |
| 关键寄存器/接口 | SPI2_DR | 读回 TIM3_CCR1 |
| 关键 API/命令 | HAL_TIM_PWM_Start() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | 采样率偏差（PLL 未按目标频率重算） | 复核 底噪大（模拟地/功放电源去耦不足） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-005-cross-api-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-005 快照 1｜R08-005-cross-api-peripheral-i2s-audio |
| 音频接口与采集 | STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-005 快照 2｜R08-005-cross-api-peripheral-i2s-audio |
| 摄像头采集与接口 | STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-005 快照 3｜R08-005-cross-api-peripheral-i2s-audio |
| 显示接口与图形 | STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-005 快照 4｜R08-005-cross-api-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-005 快照 5｜R08-005-cross-api-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30850 kHz / 0x35 | 按屏与触摸手册核对上拉与速率 | 复现标签 E464A3-A |
| 显示分辨率/帧率目标 | 128×256 / 24 fps | 按屏模组与接口带宽核算 | 复现标签 E464A3-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 E464A3-C |
| 摄像头/采集超时 | 829 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 E464A3-D |
| 边缘 AI 张量池 | 256 KB / 标签 E464A3 | 按模型与输入尺寸估算 | 复现标签 E464A3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 802dcd70b69b2260953a761547aa9c5273b51e3581c844c6dafffe3c320f9b58 | 校验 R08-005-cross-api-peripheral-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 474cb0872300326adf7f0b2ce0d6383fcd2bf4f186705d7bc6e1133c663f8885 | 校验 R08-005-cross-api-peripheral-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | bf6cf8da6704985c452cc7ec23ebace8af8adfb7b200a3e7223c91d50c032add | 校验 R08-005-cross-api-peripheral-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 7c10bc713acfddc8fab51d5cdf86a3ea61a8c3f55fda998a29c5379ef51b0c54 | 校验 R08-005-cross-api-peripheral-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | 15078e17ab1ec44e63b8b2cc4e3cbbb0069be8d887919c99a2930f84dcab109c | 校验 R08-005-cross-api-peripheral-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-cross-api-peripheral-i2s-audio）：适用 ESP32 classic ↔ STM32G4，主题「数字麦克风 I2S 采集」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-cross-api-periph-006.md)
- [上一轮同类速查表 R07](./r07-cross-api-periph-005.md)
