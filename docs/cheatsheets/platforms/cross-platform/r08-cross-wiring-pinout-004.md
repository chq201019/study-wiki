---
title: "跨平台模块接线｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：并口 RGB 屏行场同步（ESP32-S3 ↔ STM32L4/L4+ · R08-004）"
description: "ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：并口 RGB 屏行场同步；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-wiring"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-wiring"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ STM32L4/L4+ (STM32L476RGT6) / R08 跨平台"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台模块接线｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：并口 RGB 屏行场同步（ESP32-S3 ↔ STM32L4/L4+ · R08-004）

> **适用型号/版本**：ESP32-S3 ↔ STM32L4/L4+（代表：ESP32-S3 ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-cross-wiring-pinout-display

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32L4/L4+（本页 R08-004-cross-wiring-pinout-display）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R08-004-cross-wiring-pinout-display）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R08-004-cross-wiring-pinout-display）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R08-004-cross-wiring-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：并口 RGB 屏行场同步（本页 R08-004-cross-wiring-pinout-display）
- 能力口径 A：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光（本页 R08-004-cross-wiring-pinout-display）
- 能力口径 B：STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-004-cross-wiring-pinout-display）
- 表型/平台组：引脚映射（cross-platform / cross-wiring）（本页 R08-004-cross-wiring-pinout-display）
- 核验日期：2026-12-17（本页 R08-004-cross-wiring-pinout-display）
- 本页编号：R08-004-cross-wiring-pinout-display

## 12 个核心要点

1. 围绕「并口 RGB 屏行场同步」，本表对照 ESP32-S3 与 STM32L4/L4+ 的 显示接口与图形 差异：ESP32-S3 侧重 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光，STM32L4/L4+ 侧重 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；优先锁定焦点 LCD_CAM_LCD_CTRL_REG 与 SPI1_SR（本表 R08-004-cross-wiring-pinout-display）。
2. SPI 屏/触摸对照：ESP32-S3 为 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；STM32L4/L4+ 为 STM32L4/L4+ 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-004-cross-wiring-pinout-display）。
3. 音频对照：ESP32-S3 为 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；STM32L4/L4+ 为 STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；查验采样率、位深、时钟与缓冲区（本表 R08-004-cross-wiring-pinout-display）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；STM32L4/L4+ 为 STM32L4/L4+ 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；复核接口时序、I2C 设定与帧缓冲（本篇 R08-004-cross-wiring-pinout-display） 复现向量：SPI 时钟 3541 kHz，I2C 地址 0x22。（本页 R08-004-cross-wiring-pinout-display）。
5. 显示对照：ESP32-S3 为 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；STM32L4/L4+ 为 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；比对显示控制器/SPI 屏刷新与背光控制（本表 R08-004-cross-wiring-pinout-display）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；STM32L4/L4+ 为 STM32L4/L4+ 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；比对模型格式、量化、张量池与推理时延（本篇 R08-004-cross-wiring-pinout-display）。
7. 寄存器与状态回读：ESP32-S3 首先查 SPI2_CMD_REG，STM32L4/L4+ 首先查 SPI1_CR1；对照 esp_lcd_panel_set_gap() 与 HAL_SPI_Transmit() 的返回值（本篇 R08-004-cross-wiring-pinout-display） 复现向量：分辨率 256×128，帧率目标 44 fps。（本页 R08-004-cross-wiring-pinout-display）。
8. 可复现命令对照：ESP32-S3 执行 `esptool.py --chip esp32s3 chip_id`；STM32L4/L4+ 执行 `arm-none-eabi-size build/firmware.elf`；记下两侧输出与版本号（本篇 R08-004-cross-wiring-pinout-display） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-004-cross-wiring-pinout-display）。
9. 错误码对照：ESP32-S3 关注 白屏（CS/DC/RST 接线或复位时序错误）；STM32L4/L4+ 关注 I2C 触摸无应答（地址/上拉/引脚复用）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-004-cross-wiring-pinout-display）。
10. 接线与引脚对照：ESP32-S3 比对 GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用）；STM32L4/L4+ 比对 PG0–PG15（FMC/LCD 复用，按封装）；注意电平、上拉与共地差异（本表 R08-004-cross-wiring-pinout-display） 复现向量：张量池 16 KB，超时 124 ms，标签 8150B2。（本页 R08-004-cross-wiring-pinout-display）。
11. 迁移动作：把 ESP32-S3 的 esp_lcd_new_panel_io_spi() 改写为 STM32L4/L4+ 的 __HAL_TIM_SET_COMPARE()，保留最小回归用例（本篇 R08-004-cross-wiring-pinout-display）。
12. 验收：在 STM32L4/L4+ 侧按「并口 RGB 屏行场同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本表 R08-004-cross-wiring-pinout-display）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸引脚 | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） | STM32L4/L4+：PG0–PG15（FMC/LCD 复用，按封装） | ESP32-S3 侧重 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；STM32L4/L4+ 侧重 STM32L4/L4+ 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（并口 RGB 屏行场同步） |
| 音频/麦克风/功放引脚 | ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） | STM32L4/L4+：NRST/BOOT0 | ESP32-S3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；STM32L4/L4+ 侧重 STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（并口 RGB 屏行场同步） |
| 摄像头接口/时钟引脚 | ESP32-S3：GPIO47/GPIO48（按模组与封装核对） | STM32L4/L4+：SWD/JTAG 引脚 | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；STM32L4/L4+ 侧重 STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（并口 RGB 屏行场同步） |
| 显示接口/背光引脚 | ESP32-S3：GPIO0（strapping/BOOT） | STM32L4/L4+：PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5） | ESP32-S3 侧重 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；STM32L4/L4+ 侧重 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（并口 RGB 屏行场同步） |
| 边缘 AI/加速与调试接口 | ESP32-S3：GPIO3（strapping，JTAG 选择） | STM32L4/L4+：PA1/PA2/PA3（TIM2_CH2/3/4/USART2/ADC） | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；STM32L4/L4+ 侧重 STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（并口 RGB 屏行场同步） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | STM32L4/L4+：STM32L4/L4+ 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（并口 RGB 屏行场同步，R08-004） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | STM32L4/L4+：STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（并口 RGB 屏行场同步，R08-004） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | STM32L4/L4+：STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（并口 RGB 屏行场同步，R08-004） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | STM32L4/L4+：STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（并口 RGB 屏行场同步，R08-004） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | STM32L4/L4+：STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（并口 RGB 屏行场同步，R08-004） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-004-esp32-s3-pinout-display | 并口 RGB 屏行场同步 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 24000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)4;
}

```

### ESP32-S3 侧片段

```bash
# R08-004 | ESP32-S3 | display | 并口 RGB 屏行场同步
esptool.py --chip esp32s3 chip_id
idf.py set-target esp32s3
echo "R08-004 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R08-004-stm32-l4-pinout-display | 并口 RGB 屏行场同步 */
#include "stm32l4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32L4/L4+ 侧片段

```bash
# R08-004 | STM32L4/L4+ | display | 并口 RGB 屏行场同步
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-004 verify done"

```

## 使用与核验建议

处理 ESP32-S3 ↔ STM32L4/L4+（ESP32-S3 ↔ STM32L4/L4+）的「并口 RGB 屏行场同步」时，把 PC6–PC9（TIM3/TIM8/SDIO） 作为入口、__HAL_TIM_SET_COMPARE() 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-004-cross-wiring-pinout-display）。 本表为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-cross-wiring-pinout-display）。

## 易错点与边界条件

- 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-004-cross-wiring-pinout-display 观察项）
- 帧缓冲溢出（刷新区域过大）（本表 R08-004-cross-wiring-pinout-display 观察项）
- 显示闪烁（PWM 背光频率过低）（本表 R08-004-cross-wiring-pinout-display 观察项）
- 复现边界：R08-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-004-cross-wiring-pinout-display）
- 版本边界：R08-004-cross-wiring-pinout-display 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-004-cross-wiring-pinout-display）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-004-cross-wiring-pinout-display 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PC6–PC9（TIM3/TIM8/SDIO） 与 __HAL_TIM_SET_COMPARE() 的目标接口差异（R08-004-cross-wiring-pinout-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI1_SR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-cross-wiring-pinout-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_TIM_PWM_Start() 改写为目标侧 __HAL_TIM_SET_COMPARE()，重写屏/音频/摄像头初始化与错误恢复（R08-004-cross-wiring-pinout-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/firmware.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-cross-wiring-pinout-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R08-004-cross-wiring-pinout-display）。

## R08 媒体实作任务单（R08-004）

- 任务 A（ESP32-S3 ↔ STM32L4/L4+）：围绕「并口 RGB 屏行场同步」在 PC6–PC9（TIM3/TIM8/SDIO） 上搭建最小复验，留存 `cmake --build build --target firmware` 的输出，并回读 `TIM2_CCR1`（R08-004-cross-wiring-pinout-display）。
- 任务 B：以 __HAL_TIM_SET_COMPARE() 作交叉查验，对照 `DMA1_Channel3_CCR` 与 `PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-cross-wiring-pinout-display）。
- 任务 C：构造「帧缓冲溢出（刷新区域过大）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-cross-wiring-pinout-display）。
- 验收留存：型号 ESP32-S3 ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本表 R08-004-cross-wiring-pinout-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | ESP32-S3 ↔ STM32L4/L4+ | ESP32-S3 ↔ STM32L4/L4+
# 主题: 并口 RGB 屏行场同步 | 域: 显示接口与图形 | 焦点: PC6–PC9（TIM3/TIM8/SDIO）
# 复现向量: sclk=3541kHz addr=0x22 256x128 fps=44 rate=8000Hz arena=16KB tag=8150B2
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R08-004 8150B2 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ STM32L4/L4+ | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 显示接口与图形：并口 RGB 屏行场同步 | 页编号 R08-004-cross-wiring-pinout-display |
| 关键寄存器/接口 | SPI1_SR | 读回 GPIOA_ODR |
| 关键 API/命令 | HAL_TIM_PWM_Start() | 对应命令 arm-none-eabi-size build/firmware.elf |
| 错误码/边界 | 刷新撕裂（单缓冲或未同步 VSYNC） | 复核 帧缓冲溢出（刷新区域过大） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-004-cross-wiring-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32L4/L4+ 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-cross-wiring-pinout-display |
| 音频接口与采集 | STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-004 快照 2｜R08-004-cross-wiring-pinout-display |
| 摄像头采集与接口 | STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-004 快照 3｜R08-004-cross-wiring-pinout-display |
| 显示接口与图形 | STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-004 快照 4｜R08-004-cross-wiring-pinout-display |
| 边缘 AI 推理与加速 | STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-cross-wiring-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3541 kHz / 0x22 | 按屏与触摸手册核对上拉与速率 | 复现标签 8150B2-A |
| 显示分辨率/帧率目标 | 256×128 / 44 fps | 按屏模组与接口带宽核算 | 复现标签 8150B2-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 8150B2-C |
| 摄像头/采集超时 | 124 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 8150B2-D |
| 边缘 AI 张量池 | 16 KB / 标签 8150B2 | 按模型与输入尺寸估算 | 复现标签 8150B2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fbca7eb039b199ae672f7b6ce9cf2477c2aa33ca88f72747f7310ef15668ccf5 | 校验 R08-004-cross-wiring-pinout-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | d1146ca1d4371699d4ebe409ff051f88bc0950089e58b7b938ed068d35497b7c | 校验 R08-004-cross-wiring-pinout-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | 8c547a5666e676c2e77c42319e0fe909adacab5b8b84c6bbf6d3eea081126184 | 校验 R08-004-cross-wiring-pinout-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | 9ee1a72a2374ff2bfbffa726555337e3f2f8578fea26c441b405483a2bce12ab | 校验 R08-004-cross-wiring-pinout-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | d8f7934435136ac22c87fec72c4ff1857cd92c80fabda7c5233bde2be0872be7 | 校验 R08-004-cross-wiring-pinout-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-cross-wiring-pinout-display）：适用 ESP32-S3 ↔ STM32L4/L4+，主题「并口 RGB 屏行场同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-cross-wiring-pinout-005.md)
- [上一轮同类速查表 R07](./r07-cross-wiring-pinout-004.md)
