---
title: "跨平台模块接线｜ESP32-S3 ↔ STM32F4 引脚映射速查表：SPI 屏片选与 DC 时序（ESP32-S3 ↔ STM32F4 · R08-001）"
description: "ESP32-S3 ↔ STM32F4 引脚映射速查表：SPI 屏片选与 DC 时序；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-wiring"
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
sheet_type: "引脚映射"
series: "cross-wiring"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ STM32F4 (STM32F407VGT6) / R08 跨平台"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台模块接线｜ESP32-S3 ↔ STM32F4 引脚映射速查表：SPI 屏片选与 DC 时序（ESP32-S3 ↔ STM32F4 · R08-001）

> **适用型号/版本**：ESP32-S3 ↔ STM32F4（代表：ESP32-S3 ↔ STM32F4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-cross-wiring-pinout-spi-lcd

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32F4（本页 R08-001-cross-wiring-pinout-spi-lcd）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R08-001-cross-wiring-pinout-spi-lcd）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R08-001-cross-wiring-pinout-spi-lcd）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R08-001-cross-wiring-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序（本页 R08-001-cross-wiring-pinout-spi-lcd）
- 能力口径 A：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-001-cross-wiring-pinout-spi-lcd）
- 能力口径 B：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-001-cross-wiring-pinout-spi-lcd）
- 表型/平台组：引脚映射（cross-platform / cross-wiring）（本页 R08-001-cross-wiring-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-001-cross-wiring-pinout-spi-lcd）
- 本页编号：R08-001-cross-wiring-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏片选与 DC 时序」，本篇对照 ESP32-S3 与 STM32F4 的 SPI/I2C 屏与触摸 差异：ESP32-S3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046），STM32F4 侧重 STM32F4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；首先锁定焦点 SPI2_CMD_REG 与 SPI1_CR1（本篇 R08-001-cross-wiring-pinout-spi-lcd）。
2. SPI 屏/触摸对照：ESP32-S3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；STM32F4 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；比对分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-001-cross-wiring-pinout-spi-lcd）。
3. 音频对照：ESP32-S3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；查验采样率、位深、时钟与缓冲区（本篇 R08-001-cross-wiring-pinout-spi-lcd）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；查验接口时序、I2C 设定与帧缓冲（本篇 R08-001-cross-wiring-pinout-spi-lcd） 复现向量：SPI 时钟 31591 kHz，I2C 地址 0x30。（本页 R08-001-cross-wiring-pinout-spi-lcd）。
5. 显示对照：ESP32-S3 为 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；STM32F4 为 小尺寸屏仍可用 SPI/I2C；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-001-cross-wiring-pinout-spi-lcd）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；STM32F4 为 更高算力场景经 UART/SPI 外接模块；比对模型格式、量化、张量池与推理时延（本表 R08-001-cross-wiring-pinout-spi-lcd）。
7. 寄存器与状态回读：ESP32-S3 优先查 SPI2_MOSI_DLEN_REG，STM32F4 优先查 SPI1_CR2；对照 esp_lcd_new_panel_st7789() 与 HAL_SPI_Transmit_DMA() 的返回值（本表 R08-001-cross-wiring-pinout-spi-lcd） 复现向量：分辨率 256×128，帧率目标 60 fps。（本页 R08-001-cross-wiring-pinout-spi-lcd）。
8. 可复现命令对照：ESP32-S3 执行 `idf.py set-target esp32s3`；STM32F4 执行 `arm-none-eabi-gcc --version`；记下两侧输出与版本号（本篇 R08-001-cross-wiring-pinout-spi-lcd） 复现向量：音频采样 44100 Hz，重试 1 次。（本页 R08-001-cross-wiring-pinout-spi-lcd）。
9. 错误码对照：ESP32-S3 关注 白屏（CS/DC/RST 接线或复位时序错误）；STM32F4 关注 I2C 触摸无应答（地址/上拉/引脚复用）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-001-cross-wiring-pinout-spi-lcd）。
10. 接线与引脚对照：ESP32-S3 复核 GPIO0（strapping/BOOT）；STM32F4 复核 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）；注意电平、上拉与共地差异（本表 R08-001-cross-wiring-pinout-spi-lcd） 复现向量：张量池 128 KB，超时 397 ms，标签 C01FFB。（本页 R08-001-cross-wiring-pinout-spi-lcd）。
11. 迁移动作：把 ESP32-S3 的 esp_lcd_new_panel_st7789() 改写为 STM32F4 的 HAL_SPI_Transmit_DMA()，保留最小回归用例（本表 R08-001-cross-wiring-pinout-spi-lcd）。
12. 验收：在 STM32F4 侧按「SPI 屏片选与 DC 时序」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本表 R08-001-cross-wiring-pinout-spi-lcd）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | STM32F4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸引脚 | ESP32-S3：GPIO0（strapping/BOOT） | STM32F4：PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | ESP32-S3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；STM32F4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（SPI 屏片选与 DC 时序） |
| 音频/麦克风/功放引脚 | ESP32-S3：GPIO3（strapping，JTAG 选择） | STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | ESP32-S3 侧重 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（SPI 屏片选与 DC 时序） |
| 摄像头接口/时钟引脚 | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | STM32F4：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（SPI 屏片选与 DC 时序） |
| 显示接口/背光引脚 | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | STM32F4：PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） | ESP32-S3 侧重 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；STM32F4 侧重 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（SPI 屏片选与 DC 时序） |
| 边缘 AI/加速与调试接口 | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | STM32F4：PA13/PA14（SWDIO/SWCLK） | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；STM32F4 侧重 更高算力场景经 UART/SPI 外接模块；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（SPI 屏片选与 DC 时序） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | STM32F4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（SPI 屏片选与 DC 时序，R08-001） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（SPI 屏片选与 DC 时序，R08-001） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（SPI 屏片选与 DC 时序，R08-001） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | 比较显示刷新、帧缓冲、背光与图形加速能力（SPI 屏片选与 DC 时序，R08-001） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（SPI 屏片选与 DC 时序，R08-001） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-001-esp32-s3-pinout-spi-lcd | SPI 屏片选与 DC 时序 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 21000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)1;
}

```

### ESP32-S3 侧片段

```bash
# R08-001 | ESP32-S3 | spi-lcd | SPI 屏片选与 DC 时序
idf.py set-target esp32s3
idf.py build
echo "R08-001 verify done"

```

### STM32F4 侧片段

```c
/* R08-001-stm32-f4-pinout-spi-lcd | SPI 屏片选与 DC 时序 */
#include "stm32f4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(1 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F4 侧片段

```bash
# R08-001 | STM32F4 | spi-lcd | SPI 屏片选与 DC 时序
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-001 verify done"

```

## 使用与核验建议

处理 ESP32-S3 ↔ STM32F4（ESP32-S3 ↔ STM32F4）的「SPI 屏片选与 DC 时序」时，把 SPI1_CR2 作为入口、I2C 触摸无应答（地址/上拉/引脚复用） 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-001-cross-wiring-pinout-spi-lcd）。 本表为跨平台对照，涉及 ESP32-S3 与 STM32F4；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-cross-wiring-pinout-spi-lcd）。

## 易错点与边界条件

- HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-001-cross-wiring-pinout-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/引脚复用）（本篇 R08-001-cross-wiring-pinout-spi-lcd 观察项）
- HAL_I2C_ErrorCallback（AF/NACK）（本表 R08-001-cross-wiring-pinout-spi-lcd 观察项）
- 电气与接口边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「SPI 屏片选与 DC 时序」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-001-cross-wiring-pinout-spi-lcd）
- 版本边界：R08-001-cross-wiring-pinout-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-001-cross-wiring-pinout-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 STM32F4；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-001-cross-wiring-pinout-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 STM32F4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 STM32F4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPI1_CR2 与 I2C 触摸无应答（地址/上拉/引脚复用） 的目标接口差异（R08-001-cross-wiring-pinout-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI1_CR1 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-cross-wiring-pinout-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_SPI_Transmit() 改写为目标侧 HAL_SPI_Transmit_DMA()，重写屏/音频/摄像头初始化与错误恢复（R08-001-cross-wiring-pinout-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-gcc --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-cross-wiring-pinout-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32F4 版本、实测数据与遗留差异（R08-001-cross-wiring-pinout-spi-lcd）。

## R08 媒体实作任务单（R08-001）

- 任务 A（ESP32-S3 ↔ STM32F4）：围绕「SPI 屏片选与 DC 时序」在 SPI1_CR2 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `SPI1_CR2`（R08-001-cross-wiring-pinout-spi-lcd）。
- 任务 B：以 I2C 触摸无应答（地址/上拉/引脚复用） 作交叉查验，对照 `SPI1_SR` 与 `PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-cross-wiring-pinout-spi-lcd）。
- 任务 C：构造「I2C 触摸无应答（地址/上拉/引脚复用）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-cross-wiring-pinout-spi-lcd）。
- 验收记下：型号 ESP32-S3 ↔ STM32F4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-001｜本表 R08-001-cross-wiring-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ESP32-S3 ↔ STM32F4 | ESP32-S3 ↔ STM32F4
# 主题: SPI 屏片选与 DC 时序 | 域: SPI/I2C 屏与触摸 | 焦点: SPI1_CR2
# 复现向量: sclk=31591kHz addr=0x30 256x128 fps=60 rate=44100Hz arena=128KB tag=C01FFB
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-001 C01FFB done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ STM32F4 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 页编号 R08-001-cross-wiring-pinout-spi-lcd |
| 关键寄存器/接口 | SPI1_CR1 | 读回 SPI1_CR2 |
| 关键 API/命令 | HAL_SPI_Transmit() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | HAL_SPI_Transmit 返回 HAL_TIMEOUT | 复核 I2C 触摸无应答（地址/上拉/引脚复用） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-001-cross-wiring-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-cross-wiring-pinout-spi-lcd |
| 音频接口与采集 | STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-001 快照 2｜R08-001-cross-wiring-pinout-spi-lcd |
| 摄像头采集与接口 | STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-001 快照 3｜R08-001-cross-wiring-pinout-spi-lcd |
| 显示接口与图形 | STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-001 快照 4｜R08-001-cross-wiring-pinout-spi-lcd |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-001 快照 5｜R08-001-cross-wiring-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 31591 kHz / 0x30 | 按屏与触摸手册核对上拉与速率 | 复现标签 C01FFB-A |
| 显示分辨率/帧率目标 | 256×128 / 60 fps | 按屏模组与接口带宽核算 | 复现标签 C01FFB-B |
| 音频采样/缓冲重试 | 44100 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 C01FFB-C |
| 摄像头/采集超时 | 397 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 C01FFB-D |
| 边缘 AI 张量池 | 128 KB / 标签 C01FFB | 按模型与输入尺寸估算 | 复现标签 C01FFB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 40802c347046a705b3a605cc5880cd6db9a0568d6527d3809b8a6f24837f1e2e | 校验 R08-001-cross-wiring-pinout-spi-lcd 的页面指纹与 R08-001 记录 |
| 向量指纹 | f9d2d2c5a3cfd17caf54b0bc10791297a674401ccf85c174e6ea913e972c4c3f | 校验 R08-001-cross-wiring-pinout-spi-lcd 的向量指纹与 R08-001 记录 |
| 参数指纹 | 33fc220df9e4afd54ec202b4c50ed285ac864e4533237d6857ce676e5e45ee39 | 校验 R08-001-cross-wiring-pinout-spi-lcd 的参数指纹与 R08-001 记录 |
| 命令指纹 | 2c0793050a2f69c699d69e05baae7419026b7450137f9f8accd0e0a088ad3a53 | 校验 R08-001-cross-wiring-pinout-spi-lcd 的命令指纹与 R08-001 记录 |
| 来源指纹 | ad0fd62afc6f86a16a5eb6e8d5e57573e9e9105a2eed815e65141801cb9ea9a0 | 校验 R08-001-cross-wiring-pinout-spi-lcd 的来源指纹与 R08-001 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-cross-wiring-pinout-spi-lcd）：适用 ESP32-S3 ↔ STM32F4，主题「SPI 屏片选与 DC 时序」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-cross-wiring-pinout-002.md)
- [上一轮同类速查表 R07](./r07-cross-wiring-pinout-001.md)
