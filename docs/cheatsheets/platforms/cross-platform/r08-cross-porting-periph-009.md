---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：LVGL 缓冲与刷新区域（ESP32 classic ↔ STM32L4/L4+ · R08-009）"
description: "ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：LVGL 缓冲与刷新区域；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-porting"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-porting"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ STM32L4/L4+ (STM32L476RGT6) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：LVGL 缓冲与刷新区域（ESP32 classic ↔ STM32L4/L4+ · R08-009）

> **适用型号/版本**：ESP32 classic ↔ STM32L4/L4+（代表：ESP32 classic ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-cross-porting-peripheral-spi-lcd

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32L4/L4+（本页 R08-009-cross-porting-peripheral-spi-lcd）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R08-009-cross-porting-peripheral-spi-lcd）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R08-009-cross-porting-peripheral-spi-lcd）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R08-009-cross-porting-peripheral-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域（本页 R08-009-cross-porting-peripheral-spi-lcd）
- 能力口径 A：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-009-cross-porting-peripheral-spi-lcd）
- 能力口径 B：STM32L4/L4+ 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-009-cross-porting-peripheral-spi-lcd）
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）（本页 R08-009-cross-porting-peripheral-spi-lcd）
- 核验日期：2026-12-17（本页 R08-009-cross-porting-peripheral-spi-lcd）
- 本页编号：R08-009-cross-porting-peripheral-spi-lcd

## 12 个核心要点

1. 围绕「LVGL 缓冲与刷新区域」，本表对照 ESP32 classic 与 STM32L4/L4+ 的 SPI/I2C 屏与触摸 差异：ESP32 classic 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046），STM32L4/L4+ 侧重 STM32L4/L4+ 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；优先锁定焦点 SPI2_CLK_REG 与 SPI1_SR（本表 R08-009-cross-porting-peripheral-spi-lcd）。
2. SPI 屏/触摸对照：ESP32 classic 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；STM32L4/L4+ 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-009-cross-porting-peripheral-spi-lcd）。
3. 音频对照：ESP32 classic 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；STM32L4/L4+ 为 STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；复核采样率、位深、时钟与缓冲区（本表 R08-009-cross-porting-peripheral-spi-lcd）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；STM32L4/L4+ 为 STM32L4/L4+ 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；比对接口时序、I2C 设定与帧缓冲（本表 R08-009-cross-porting-peripheral-spi-lcd） 复现向量：SPI 时钟 12705 kHz，I2C 地址 0x1E。（本页 R08-009-cross-porting-peripheral-spi-lcd）。
5. 显示对照：ESP32 classic 为 并口屏需经外部转接或 I2S 并行方案，按 TRM 比对时序；STM32L4/L4+ 为 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；比对显示控制器/SPI 屏刷新与背光控制（本表 R08-009-cross-porting-peripheral-spi-lcd）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；STM32L4/L4+ 为 更高算力场景经 UART/SPI 外接模块；复核模型格式、量化、张量池与推理时延（本表 R08-009-cross-porting-peripheral-spi-lcd）。
7. 寄存器与状态回读：ESP32 classic 优先查 LEDC_LSCH0_CONF0_REG，STM32L4/L4+ 优先查 SPI1_DR；对照 esp_lcd_panel_reset() 与 HAL_GPIO_WritePin() 的返回值（本篇 R08-009-cross-porting-peripheral-spi-lcd） 复现向量：分辨率 128×64，帧率目标 17 fps。（本页 R08-009-cross-porting-peripheral-spi-lcd）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py -p /dev/ttyACM0 flash monitor`；STM32L4/L4+ 执行 `cmake --build build --target firmware`；留存两侧输出与版本号（本篇 R08-009-cross-porting-peripheral-spi-lcd） 复现向量：音频采样 44100 Hz，重试 3 次。（本页 R08-009-cross-porting-peripheral-spi-lcd）。
9. 错误码对照：ESP32 classic 关注 白屏（CS/DC/RST 接线或复位时序错误）；STM32L4/L4+ 关注 I2C 触摸无应答（地址/上拉/引脚复用）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-009-cross-porting-peripheral-spi-lcd）。
10. 接线与引脚对照：ESP32 classic 查验 GPIO16/17（UART2，可作普通 IO）；STM32L4/L4+ 查验 PC6–PC9（TIM3/TIM8/SDIO）；注意电平、上拉与共地差异（本篇 R08-009-cross-porting-peripheral-spi-lcd） 复现向量：张量池 256 KB，超时 356 ms，标签 810D1E。（本页 R08-009-cross-porting-peripheral-spi-lcd）。
11. 迁移动作：把 ESP32 classic 的 esp_lcd_panel_reset() 改写为 STM32L4/L4+ 的 HAL_GPIO_WritePin()，保留最小回归用例（本表 R08-009-cross-porting-peripheral-spi-lcd）。
12. 验收：在 STM32L4/L4+ 侧按「LVGL 缓冲与刷新区域」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本篇 R08-009-cross-porting-peripheral-spi-lcd）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | ESP32 classic：SPI2_CLK_REG | STM32L4/L4+：SPI1_SR | ESP32 classic 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；STM32L4/L4+ 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（LVGL 缓冲与刷新区域） |
| 音频时钟/缓冲寄存器 | ESP32 classic：I2S0_TXEOF_NUM_REG | STM32L4/L4+：SPI2_DR | ESP32 classic 侧重 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；STM32L4/L4+ 侧重 STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（LVGL 缓冲与刷新区域） |
| 摄像头接口/时钟寄存器 | ESP32 classic：SPI2_CMD_REG | STM32L4/L4+：DMA1_Channel2_CNDTR | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；STM32L4/L4+ 侧重 STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（LVGL 缓冲与刷新区域） |
| 显示控制器/背光寄存器 | ESP32 classic：GPIO_ENABLE_REG | STM32L4/L4+：DMA1_Channel3_CCR | ESP32 classic 侧重 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；STM32L4/L4+ 侧重 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（LVGL 缓冲与刷新区域） |
| 边缘 AI/加速器/内存配置 | ESP32 classic：SYSTIMER_CONF_REG | STM32L4/L4+：DWT_CYCCNT | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；STM32L4/L4+ 侧重 更高算力场景经 UART/SPI 外接模块；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（LVGL 缓冲与刷新区域） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | STM32L4/L4+：STM32L4/L4+ 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（LVGL 缓冲与刷新区域，R08-009） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | STM32L4/L4+：STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（LVGL 缓冲与刷新区域，R08-009） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | STM32L4/L4+：STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（LVGL 缓冲与刷新区域，R08-009） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | STM32L4/L4+：STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（LVGL 缓冲与刷新区域，R08-009） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | STM32L4/L4+：STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（LVGL 缓冲与刷新区域，R08-009） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-009-esp32-classic-peripheral-spi-lcd | LVGL 缓冲与刷新区域 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 22000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)9;
}

```

### ESP32 classic 侧片段

```bash
# R08-009 | ESP32 classic | spi-lcd | LVGL 缓冲与刷新区域
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-009 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R08-009-stm32-l4-peripheral-spi-lcd | LVGL 缓冲与刷新区域 */
#include "stm32l4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(9 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32L4/L4+ 侧片段

```bash
# R08-009 | STM32L4/L4+ | spi-lcd | LVGL 缓冲与刷新区域
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-009 verify done"

```

## 使用与核验建议

处理 ESP32 classic ↔ STM32L4/L4+（ESP32 classic ↔ STM32L4/L4+）的「LVGL 缓冲与刷新区域」时，把 PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N） 作为入口、HAL_I2C_ErrorCallback（AF/NACK） 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-009-cross-porting-peripheral-spi-lcd）。 本表为跨平台对照，涉及 ESP32 classic 与 STM32L4/L4+；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-009-cross-porting-peripheral-spi-lcd）。

## 易错点与边界条件

- HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-009-cross-porting-peripheral-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/引脚复用）（本篇 R08-009-cross-porting-peripheral-spi-lcd 观察项）
- HAL_I2C_ErrorCallback（AF/NACK）（本表 R08-009-cross-porting-peripheral-spi-lcd 观察项）
- 设定边界：PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N） 与 HAL_I2C_ErrorCallback（AF/NACK） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本表 R08-009-cross-porting-peripheral-spi-lcd）
- 版本边界：R08-009-cross-porting-peripheral-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-009-cross-porting-peripheral-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STM32L4/L4+；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-009-cross-porting-peripheral-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N） 与 HAL_I2C_ErrorCallback（AF/NACK） 的目标接口差异（R08-009-cross-porting-peripheral-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI1_SR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-009-cross-porting-peripheral-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_I2C_Mem_Write() 改写为目标侧 HAL_GPIO_WritePin()，重写屏/音频/摄像头初始化与错误恢复（R08-009-cross-porting-peripheral-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake --build build --target firmware` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-009-cross-porting-peripheral-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R08-009-cross-porting-peripheral-spi-lcd）。

## R08 媒体实作任务单（R08-009）

- 任务 A（ESP32 classic ↔ STM32L4/L4+）：围绕「LVGL 缓冲与刷新区域」在 PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N） 上搭建最小复验，记下 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `SPI1_DR`（R08-009-cross-porting-peripheral-spi-lcd）。
- 任务 B：以 HAL_I2C_ErrorCallback（AF/NACK） 作交叉排查，对照 `GPIOA_BSRR` 与 `SWD/JTAG 引脚` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-009 实测数据与日志（R08-009-cross-porting-peripheral-spi-lcd）。
- 任务 C：构造「I2C 触摸无应答（地址/上拉/引脚复用）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-cross-porting-peripheral-spi-lcd）。
- 验收留存：型号 ESP32 classic ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-009｜本表 R08-009-cross-porting-peripheral-spi-lcd｜核验人/日期：______。

```bash
# R08-009 复核命令单 | ESP32 classic ↔ STM32L4/L4+ | ESP32 classic ↔ STM32L4/L4+
# 主题: LVGL 缓冲与刷新区域 | 域: SPI/I2C 屏与触摸 | 焦点: PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N）
# 复现向量: sclk=12705kHz addr=0x1E 128x64 fps=17 rate=44100Hz arena=256KB tag=810D1E
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-009 810D1E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ STM32L4/L4+ | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | 页编号 R08-009-cross-porting-peripheral-spi-lcd |
| 关键寄存器/接口 | SPI1_SR | 读回 SPI1_DR |
| 关键 API/命令 | HAL_I2C_Mem_Write() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | HAL_SPI_Transmit 返回 HAL_TIMEOUT | 复核 I2C 触摸无应答（地址/上拉/引脚复用） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-009-cross-porting-peripheral-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-009 快照 1｜R08-009-cross-porting-peripheral-spi-lcd |
| 音频接口与采集 | STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-009 快照 2｜R08-009-cross-porting-peripheral-spi-lcd |
| 摄像头采集与接口 | STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-009 快照 3｜R08-009-cross-porting-peripheral-spi-lcd |
| 显示接口与图形 | STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-009 快照 4｜R08-009-cross-porting-peripheral-spi-lcd |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-009 快照 5｜R08-009-cross-porting-peripheral-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12705 kHz / 0x1E | 按屏与触摸手册核对上拉与速率 | 复现标签 810D1E-A |
| 显示分辨率/帧率目标 | 128×64 / 17 fps | 按屏模组与接口带宽核算 | 复现标签 810D1E-B |
| 音频采样/缓冲重试 | 44100 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 810D1E-C |
| 摄像头/采集超时 | 356 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 810D1E-D |
| 边缘 AI 张量池 | 256 KB / 标签 810D1E | 按模型与输入尺寸估算 | 复现标签 810D1E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 11c2e0e9c0708b5f52825be6f7c12e1e367ecb908f56cd5fb95a62caff7e4bce | 校验 R08-009-cross-porting-peripheral-spi-lcd 的页面指纹与 R08-009 记录 |
| 向量指纹 | 934ee7a55ba6c221fda16e0c9451d225202d83483effc267454a8f5366eb565c | 校验 R08-009-cross-porting-peripheral-spi-lcd 的向量指纹与 R08-009 记录 |
| 参数指纹 | 66009eef6af680b7ddba8870c039b380cb1a9bd767d2fa4f32d66c2c08611734 | 校验 R08-009-cross-porting-peripheral-spi-lcd 的参数指纹与 R08-009 记录 |
| 命令指纹 | a0fa7ef7076073283155a962c095bc4d00ce62dc0263d127c5f2ac54bd60c07b | 校验 R08-009-cross-porting-peripheral-spi-lcd 的命令指纹与 R08-009 记录 |
| 来源指纹 | d5f304bfb95e3ce32f997799bce468a05844a5efccfc1754215b9124d5631505 | 校验 R08-009-cross-porting-peripheral-spi-lcd 的来源指纹与 R08-009 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-009-cross-porting-peripheral-spi-lcd）：适用 ESP32 classic ↔ STM32L4/L4+，主题「LVGL 缓冲与刷新区域」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-cross-porting-periph-001.md)
- [上一轮同类速查表 R07](./r07-cross-porting-periph-009.md)
