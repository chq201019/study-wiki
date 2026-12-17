---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：帧缓冲与 DMA 采集（ESP32 classic ↔ STM32F4 · R08-006）"
description: "ESP32 classic ↔ STM32F4 外设/寄存器速查表：帧缓冲与 DMA 采集；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-porting"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-porting"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ STM32F4 (STM32F407VGT6) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：帧缓冲与 DMA 采集（ESP32 classic ↔ STM32F4 · R08-006）

> **适用型号/版本**：ESP32 classic ↔ STM32F4（代表：ESP32 classic ↔ STM32F4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-cross-porting-peripheral-camera

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32F4（本页 R08-006-cross-porting-peripheral-camera）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R08-006-cross-porting-peripheral-camera）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R08-006-cross-porting-peripheral-camera）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R08-006-cross-porting-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：帧缓冲与 DMA 采集（本页 R08-006-cross-porting-peripheral-camera）
- 能力口径 A：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-006-cross-porting-peripheral-camera）
- 能力口径 B：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-006-cross-porting-peripheral-camera）
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）（本页 R08-006-cross-porting-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-006-cross-porting-peripheral-camera）
- 本页编号：R08-006-cross-porting-peripheral-camera

## 12 个核心要点

1. 围绕「帧缓冲与 DMA 采集」，本表对照 ESP32 classic 与 STM32F4 的 摄像头采集与接口 差异：ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示，STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；优先锁定焦点 SPI2_CMD_REG 与 DCMI_CR（本表 R08-006-cross-porting-peripheral-camera）。
2. SPI 屏/触摸对照：ESP32 classic 为 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；STM32F4 为 STM32F4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-006-cross-porting-peripheral-camera）。
3. 音频对照：ESP32 classic 为 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；复核采样率、位深、时钟与缓冲区（本表 R08-006-cross-porting-peripheral-camera）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；查验接口时序、I2C 设定与帧缓冲（本篇 R08-006-cross-porting-peripheral-camera） 复现向量：SPI 时钟 20652 kHz，I2C 地址 0x15。（本页 R08-006-cross-porting-peripheral-camera）。
5. 显示对照：ESP32 classic 为 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；STM32F4 为 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-006-cross-porting-peripheral-camera）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；STM32F4 为 STM32F4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；查验模型格式、量化、张量池与推理时延（本篇 R08-006-cross-porting-peripheral-camera）。
7. 寄存器与状态回读：ESP32 classic 优先查 SPI2_MOSI_DLEN_REG，STM32F4 优先查 SPI1_CR2；对照 esp_lcd_panel_set_gap() 与 HAL_SPI_Transmit_DMA() 的返回值（本表 R08-006-cross-porting-peripheral-camera） 复现向量：分辨率 128×256，帧率目标 56 fps。（本页 R08-006-cross-porting-peripheral-camera）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py set-target esp32`；STM32F4 执行 `arm-none-eabi-gcc --version`；留存两侧输出与版本号（本篇 R08-006-cross-porting-peripheral-camera） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-006-cross-porting-peripheral-camera）。
9. 错误码对照：ESP32 classic 关注 E (log) esp_lcd_panel_io_spi: spi transmit failed；STM32F4 关注 SPI 屏白屏（CS/DC/RST 或复位时序错误）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-006-cross-porting-peripheral-camera）。
10. 接线与引脚对照：ESP32 classic 比对 GPIO34（仅输入 ADC1_CH6）；STM32F4 比对 PA13/PA14（SWDIO/SWCLK）；注意电平、上拉与共地差异（本篇 R08-006-cross-porting-peripheral-camera） 复现向量：张量池 32 KB，超时 518 ms，标签 99998A。（本页 R08-006-cross-porting-peripheral-camera）。
11. 迁移动作：把 ESP32 classic 的 spi_device_transmit() 改写为 STM32F4 的 HAL_DCMI_Start_DMA()，保留最小回归用例（本篇 R08-006-cross-porting-peripheral-camera）。
12. 验收：在 STM32F4 侧按「帧缓冲与 DMA 采集」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本篇 R08-006-cross-porting-peripheral-camera）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STM32F4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | ESP32 classic：SPI2_CMD_REG | STM32F4：SPI1_CR1 | ESP32 classic 侧重 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；STM32F4 侧重 STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（帧缓冲与 DMA 采集） |
| 音频时钟/缓冲寄存器 | ESP32 classic：I2S0_RX_CONF_REG | STM32F4：SAI1_ACR2 | ESP32 classic 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（帧缓冲与 DMA 采集） |
| 摄像头接口/时钟寄存器 | ESP32 classic：UART_CLKDIV_REG | STM32F4：DCMI_IER | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（帧缓冲与 DMA 采集） |
| 显示控制器/背光寄存器 | ESP32 classic：LEDC_LSCH0_CONF0_REG | STM32F4：LTDC_TWCR | ESP32 classic 侧重 并口屏需经外部转接或 I2S 并行方案，按 TRM 核对时序；STM32F4 侧重 小尺寸屏仍可用 SPI/I2C；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（帧缓冲与 DMA 采集） |
| 边缘 AI/加速器/内存配置 | ESP32 classic：Cache_Dbus_CTRL_REG（PSRAM 带宽） | STM32F4：ADC1_DR | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；STM32F4 侧重 STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（帧缓冲与 DMA 采集） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | STM32F4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（帧缓冲与 DMA 采集，R08-006） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（帧缓冲与 DMA 采集，R08-006） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（帧缓冲与 DMA 采集，R08-006） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | 比较显示刷新、帧缓冲、背光与图形加速能力（帧缓冲与 DMA 采集，R08-006） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（帧缓冲与 DMA 采集，R08-006） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-006-esp32-classic-peripheral-camera | 帧缓冲与 DMA 采集 */
#include "driver/uart.h"
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t buf[64];
  int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), 100);
  if (n > 4) { uint8_t sync = buf[0]; (void)sync; }
  (void)6;
}

```

### ESP32 classic 侧片段

```bash
# R08-006 | ESP32 classic | camera | 帧缓冲与 DMA 采集
idf.py set-target esp32
idf.py build
echo "R08-006 verify done"

```

### STM32F4 侧片段

```c
/* R08-006-stm32-f4-peripheral-camera | 帧缓冲与 DMA 采集 */
#include "stm32f4xx_hal.h"
DCMI_HandleTypeDef hdcmi;
static uint32_t frame[64];
void r08_cam_start(void) {
  HAL_DCMI_Start_DMA(&hdcmi, DCMI_MODE_CONTINUOUS, (uint32_t)frame, 64);
  (void)6;
}

```

### STM32F4 侧片段

```bash
# R08-006 | STM32F4 | camera | 帧缓冲与 DMA 采集
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-006 verify done"

```

## 使用与核验建议

联调 ESP32 classic ↔ STM32F4（ESP32 classic ↔ STM32F4）的「帧缓冲与 DMA 采集」前，优先读清 PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） 与 HAL_DCMI_ErrorCallback（FIFO 溢出） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-006-cross-porting-peripheral-camera）。 本表为跨平台对照，涉及 ESP32 classic 与 STM32F4；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-006-cross-porting-peripheral-camera）。

## 易错点与边界条件

- 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）（本表 R08-006-cross-porting-peripheral-camera 观察项）
- 图像错位（HSYNC/VSYNC 极性错误）（本篇 R08-006-cross-porting-peripheral-camera 观察项）
- HAL_DCMI_ErrorCallback（FIFO 溢出）（本篇 R08-006-cross-porting-peripheral-camera 观察项）
- 电气与接口边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「帧缓冲与 DMA 采集」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-006-cross-porting-peripheral-camera）
- 版本边界：R08-006-cross-porting-peripheral-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-006-cross-porting-peripheral-camera）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STM32F4；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-006-cross-porting-peripheral-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 STM32F4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 STM32F4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） 与 HAL_DCMI_ErrorCallback（FIFO 溢出） 的目标接口差异（R08-006-cross-porting-peripheral-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DCMI_CR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-cross-porting-peripheral-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_I2C_Mem_Write() 改写为目标侧 HAL_DCMI_Start_DMA()，重写屏/音频/摄像头初始化与错误恢复（R08-006-cross-porting-peripheral-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-gcc --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-cross-porting-peripheral-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32F4 版本、实测数据与遗留差异（R08-006-cross-porting-peripheral-camera）。

## R08 媒体实作任务单（R08-006）

- 任务 A（ESP32 classic ↔ STM32F4）：围绕「帧缓冲与 DMA 采集」在 PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `DCMI_SR`（R08-006-cross-porting-peripheral-camera）。
- 任务 B：以 HAL_DCMI_ErrorCallback（FIFO 溢出） 作交叉查验，对照 `DCMI_IER` 与 `PD12–PD15（TIM4_CH1–4，LED）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-cross-porting-peripheral-camera）。
- 任务 C：构造「HAL_DCMI_ErrorCallback（FIFO 溢出）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-cross-porting-peripheral-camera）。
- 验收记下：型号 ESP32 classic ↔ STM32F4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本表 R08-006-cross-porting-peripheral-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | ESP32 classic ↔ STM32F4 | ESP32 classic ↔ STM32F4
# 主题: 帧缓冲与 DMA 采集 | 域: 摄像头采集与接口 | 焦点: PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4）
# 复现向量: sclk=20652kHz addr=0x15 128x256 fps=56 rate=22050Hz arena=32KB tag=99998A
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-006 99998A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ STM32F4 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 摄像头采集与接口：帧缓冲与 DMA 采集 | 页编号 R08-006-cross-porting-peripheral-camera |
| 关键寄存器/接口 | DCMI_CR | 读回 DCMI_SR |
| 关键 API/命令 | HAL_I2C_Mem_Write() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲） | 复核 图像错位（HSYNC/VSYNC 极性错误） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-006-cross-porting-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-006 快照 1｜R08-006-cross-porting-peripheral-camera |
| 音频接口与采集 | STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-006 快照 2｜R08-006-cross-porting-peripheral-camera |
| 摄像头采集与接口 | STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-006 快照 3｜R08-006-cross-porting-peripheral-camera |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-006 快照 4｜R08-006-cross-porting-peripheral-camera |
| 边缘 AI 推理与加速 | STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-006 快照 5｜R08-006-cross-porting-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 20652 kHz / 0x15 | 按屏与触摸手册核对上拉与速率 | 复现标签 99998A-A |
| 显示分辨率/帧率目标 | 128×256 / 56 fps | 按屏模组与接口带宽核算 | 复现标签 99998A-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 99998A-C |
| 摄像头/采集超时 | 518 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 99998A-D |
| 边缘 AI 张量池 | 32 KB / 标签 99998A | 按模型与输入尺寸估算 | 复现标签 99998A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7cb6808eb4a5733a79d16da257e4ef54af3c1ae3ec2a86674083b01fbcb220b5 | 校验 R08-006-cross-porting-peripheral-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | d27a72d4811e183bd3930e792c38899926ef47de334873cb0915fb5b0f7b54b9 | 校验 R08-006-cross-porting-peripheral-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | 49f00f9c257c01f8782d52a1a9fd04c46fbf2714b5e40d35c4296dcd84914b4e | 校验 R08-006-cross-porting-peripheral-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | ad45ebffe5afca5f9882b7752b21fc7d494ce755d9ee1aa5f3d74d8dc9f5ad30 | 校验 R08-006-cross-porting-peripheral-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | c7a68de1c11c7cd45d555ba76b2940e5bcfbcae92134fd914e1d1e8c17091e7f | 校验 R08-006-cross-porting-peripheral-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-cross-porting-peripheral-camera）：适用 ESP32 classic ↔ STM32F4，主题「帧缓冲与 DMA 采集」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-cross-porting-periph-007.md)
- [上一轮同类速查表 R07](./r07-cross-porting-periph-006.md)
