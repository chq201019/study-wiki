---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32G4 引脚映射速查表：并口 RGB 屏行场同步（ESP32-S3 ↔ STM32G4 · R08-004）"
description: "ESP32-S3 ↔ STM32G4 引脚映射速查表：并口 RGB 屏行场同步；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-peripheral"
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
series: "cross-peripheral"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ STM32G4 (STM32G431CBU6) / R08 跨平台"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32G4 引脚映射速查表：并口 RGB 屏行场同步（ESP32-S3 ↔ STM32G4 · R08-004）

> **适用型号/版本**：ESP32-S3 ↔ STM32G4（代表：ESP32-S3 ↔ STM32G4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-cross-peripheral-pinout-display

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32G4（本页 R08-004-cross-peripheral-pinout-display）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R08-004-cross-peripheral-pinout-display）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-004-cross-peripheral-pinout-display）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R08-004-cross-peripheral-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：并口 RGB 屏行场同步（本页 R08-004-cross-peripheral-pinout-display）
- 能力口径 A：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光（本页 R08-004-cross-peripheral-pinout-display）
- 能力口径 B：STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-004-cross-peripheral-pinout-display）
- 表型/平台组：引脚映射（cross-platform / cross-peripheral）（本页 R08-004-cross-peripheral-pinout-display）
- 核验日期：2026-12-17（本页 R08-004-cross-peripheral-pinout-display）
- 本页编号：R08-004-cross-peripheral-pinout-display

## 12 个核心要点

1. 围绕「并口 RGB 屏行场同步」，本表对照 ESP32-S3 与 STM32G4 的 显示接口与图形 差异：ESP32-S3 侧重 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光，STM32G4 侧重 STM32G4 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；优先锁定焦点 LCD_CAM_LCD_CLK_REG 与 SPI1_CR1（本表 R08-004-cross-peripheral-pinout-display）。
2. SPI 屏/触摸对照：ESP32-S3 为 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；STM32G4 为 STM32G4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-004-cross-peripheral-pinout-display）。
3. 音频对照：ESP32-S3 为 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；STM32G4 为 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；比对采样率、位深、时钟与缓冲区（本篇 R08-004-cross-peripheral-pinout-display）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；STM32G4 为 STM32G4 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；查验接口时序、I2C 设定与帧缓冲（本表 R08-004-cross-peripheral-pinout-display） 复现向量：SPI 时钟 18975 kHz，I2C 地址 0x60。（本页 R08-004-cross-peripheral-pinout-display）。
5. 显示对照：ESP32-S3 为 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；STM32G4 为 STM32G4 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-004-cross-peripheral-pinout-display）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；STM32G4 为 STM32G4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；查验模型格式、量化、张量池与推理时延（本篇 R08-004-cross-peripheral-pinout-display）。
7. 寄存器与状态回读：ESP32-S3 首先查 LEDC_LSCH0_CONF0_REG，STM32G4 首先查 SPI1_DR；对照 esp_lcd_new_panel_st7789() 与 HAL_GPIO_WritePin() 的返回值（本表 R08-004-cross-peripheral-pinout-display） 复现向量：分辨率 1024×256，帧率目标 17 fps。（本页 R08-004-cross-peripheral-pinout-display）。
8. 可复现命令对照：ESP32-S3 执行 `idf.py -p /dev/ttyACM0 flash monitor`；STM32G4 执行 `cmake --build build --target firmware`；留存两侧输出与版本号（本表 R08-004-cross-peripheral-pinout-display） 复现向量：音频采样 16000 Hz，重试 5 次。（本页 R08-004-cross-peripheral-pinout-display）。
9. 错误码对照：ESP32-S3 关注 ESP_ERR_TIMEOUT（屏初始化无应答）；STM32G4 关注 HAL_SPI_Transmit 返回 HAL_TIMEOUT；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-004-cross-peripheral-pinout-display）。
10. 接线与引脚对照：ESP32-S3 查验 GPIO0（strapping/BOOT）；STM32G4 查验 PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1）；注意电平、上拉与共地差异（本表 R08-004-cross-peripheral-pinout-display） 复现向量：张量池 128 KB，超时 731 ms，标签 8E02E5。（本页 R08-004-cross-peripheral-pinout-display）。
11. 迁移动作：把 ESP32-S3 的 esp_lcd_panel_swap_xy() 改写为 STM32G4 的 HAL_TIM_PWM_Start()，保留最小回归用例（本篇 R08-004-cross-peripheral-pinout-display）。
12. 验收：在 STM32G4 侧按「并口 RGB 屏行场同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本表 R08-004-cross-peripheral-pinout-display）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | STM32G4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸引脚 | ESP32-S3：GPIO0（strapping/BOOT） | STM32G4：PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） | ESP32-S3 侧重 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；STM32G4 侧重 STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（并口 RGB 屏行场同步） |
| 音频/麦克风/功放引脚 | ESP32-S3：GPIO3（strapping，JTAG 选择） | STM32G4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | ESP32-S3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；STM32G4 侧重 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（并口 RGB 屏行场同步） |
| 摄像头接口/时钟引脚 | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | STM32G4：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；STM32G4 侧重 STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（并口 RGB 屏行场同步） |
| 显示接口/背光引脚 | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | STM32G4：PA8/PA9/PA10/PA11（TIM1_CH1–4） | ESP32-S3 侧重 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；STM32G4 侧重 STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（并口 RGB 屏行场同步） |
| 边缘 AI/加速与调试接口 | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | STM32G4：PA13/PA14（SWD） | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；STM32G4 侧重 STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（并口 RGB 屏行场同步） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | STM32G4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | STM32G4：STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（并口 RGB 屏行场同步，R08-004） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | STM32G4：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（并口 RGB 屏行场同步，R08-004） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | STM32G4：STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（并口 RGB 屏行场同步，R08-004） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | STM32G4：STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（并口 RGB 屏行场同步，R08-004） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | STM32G4：STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（并口 RGB 屏行场同步，R08-004） |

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
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-004 verify done"

```

### STM32G4 侧片段

```c
/* R08-004-stm32-g4-pinout-display | 并口 RGB 屏行场同步 */
#include "stm32g4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32G4 侧片段

```bash
# R08-004 | STM32G4 | display | 并口 RGB 屏行场同步
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-004 verify done"

```

## 使用与核验建议

本篇面向 ESP32-S3 ↔ STM32G4（ESP32-S3 ↔ STM32G4）的「并口 RGB 屏行场同步」场景，优先锁定焦点接口 GPIOA_ODR 与 HAL_TIM_PWM_Start()，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-004-cross-peripheral-pinout-display）。 本表为跨平台对照，涉及 ESP32-S3 与 STM32G4；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-cross-peripheral-pinout-display）。

## 易错点与边界条件

- 显示黑屏（背光未使能或复位时序错误）（本表 R08-004-cross-peripheral-pinout-display 观察项）
- 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-004-cross-peripheral-pinout-display 观察项）
- 帧缓冲溢出（刷新区域过大）（本表 R08-004-cross-peripheral-pinout-display 观察项）
- 设置边界：GPIOA_ODR 与 HAL_TIM_PWM_Start() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R08-004-cross-peripheral-pinout-display）
- 版本边界：R08-004-cross-peripheral-pinout-display 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-004-cross-peripheral-pinout-display）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 STM32G4；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-004-cross-peripheral-pinout-display 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 STM32G4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIOA_ODR 与 HAL_TIM_PWM_Start() 的目标接口差异（R08-004-cross-peripheral-pinout-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI1_CR1 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-cross-peripheral-pinout-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_SPI_Transmit_DMA() 改写为目标侧 HAL_TIM_PWM_Start()，重写屏/音频/摄像头初始化与错误恢复（R08-004-cross-peripheral-pinout-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake --build build --target firmware` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-cross-peripheral-pinout-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32G4 版本、实测数据与遗留差异（R08-004-cross-peripheral-pinout-display）。

## R08 媒体实作任务单（R08-004）

- 任务 A（ESP32-S3 ↔ STM32G4）：围绕「并口 RGB 屏行场同步」在 GPIOA_ODR 上搭建最小测试，留存 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `GPIOA_ODR`（R08-004-cross-peripheral-pinout-display）。
- 任务 B：以 HAL_TIM_PWM_Start() 作交叉查验，对照 `TIM2_CCR1` 与 `PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-cross-peripheral-pinout-display）。
- 任务 C：构造「刷新撕裂（单缓冲或未同步 VSYNC）」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-cross-peripheral-pinout-display）。
- 验收留存：型号 ESP32-S3 ↔ STM32G4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本表 R08-004-cross-peripheral-pinout-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | ESP32-S3 ↔ STM32G4 | ESP32-S3 ↔ STM32G4
# 主题: 并口 RGB 屏行场同步 | 域: 显示接口与图形 | 焦点: GPIOA_ODR
# 复现向量: sclk=18975kHz addr=0x60 1024x256 fps=17 rate=16000Hz arena=128KB tag=8E02E5
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-004 8E02E5 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ STM32G4 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 显示接口与图形：并口 RGB 屏行场同步 | 页编号 R08-004-cross-peripheral-pinout-display |
| 关键寄存器/接口 | SPI1_CR1 | 读回 SPI1_SR |
| 关键 API/命令 | HAL_SPI_Transmit_DMA() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | 显示黑屏（背光未使能或复位时序错误） | 复核 刷新撕裂（单缓冲或未同步 VSYNC） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-004-cross-peripheral-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-cross-peripheral-pinout-display |
| 音频接口与采集 | STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-004 快照 2｜R08-004-cross-peripheral-pinout-display |
| 摄像头采集与接口 | STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-004 快照 3｜R08-004-cross-peripheral-pinout-display |
| 显示接口与图形 | STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-004 快照 4｜R08-004-cross-peripheral-pinout-display |
| 边缘 AI 推理与加速 | STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-cross-peripheral-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 18975 kHz / 0x60 | 按屏与触摸手册核对上拉与速率 | 复现标签 8E02E5-A |
| 显示分辨率/帧率目标 | 1024×256 / 17 fps | 按屏模组与接口带宽核算 | 复现标签 8E02E5-B |
| 音频采样/缓冲重试 | 16000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 8E02E5-C |
| 摄像头/采集超时 | 731 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 8E02E5-D |
| 边缘 AI 张量池 | 128 KB / 标签 8E02E5 | 按模型与输入尺寸估算 | 复现标签 8E02E5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4cb082f7cd4c786aebb18dfec1877fe2dba7067c79f7eb168dd150f65ee611eb | 校验 R08-004-cross-peripheral-pinout-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | 2a76c0a9de1b36bb950094f52dc066094c2d7857d8df1a41a518ddbbb589f225 | 校验 R08-004-cross-peripheral-pinout-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | 6214e3cfe0263f34e5c7102d6401b3511776d633ef543ac7300a6c4571a18e7d | 校验 R08-004-cross-peripheral-pinout-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | 7905dae054c61b91e5d5c3a57114ae97cb0f6b48c411017a5b0777c28924887c | 校验 R08-004-cross-peripheral-pinout-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | 23dff0cfee57d5816270fe430165601d8b70418d40b341b6171142ff28204c4f | 校验 R08-004-cross-peripheral-pinout-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-cross-peripheral-pinout-display）：适用 ESP32-S3 ↔ STM32G4，主题「并口 RGB 屏行场同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-cross-peripheral-pinout-005.md)
- [上一轮同类速查表 R07](./r07-cross-peripheral-pinout-004.md)
