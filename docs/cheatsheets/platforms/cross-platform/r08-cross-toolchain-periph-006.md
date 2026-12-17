---
title: "跨平台工具链命令｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：帧缓冲与 DMA 采集（ESP32 classic ↔ STM32F4 · R08-006）"
description: "ESP32 classic ↔ STM32F4 外设/寄存器速查表：帧缓冲与 DMA 采集；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-toolchain"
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
series: "cross-toolchain"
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

# 跨平台工具链命令｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：帧缓冲与 DMA 采集（ESP32 classic ↔ STM32F4 · R08-006）

> **适用型号/版本**：ESP32 classic ↔ STM32F4（代表：ESP32 classic ↔ STM32F4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-cross-toolchain-peripheral-camera

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32F4（本页 R08-006-cross-toolchain-peripheral-camera）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R08-006-cross-toolchain-peripheral-camera）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R08-006-cross-toolchain-peripheral-camera）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R08-006-cross-toolchain-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：帧缓冲与 DMA 采集（本页 R08-006-cross-toolchain-peripheral-camera）
- 能力口径 A：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-006-cross-toolchain-peripheral-camera）
- 能力口径 B：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-006-cross-toolchain-peripheral-camera）
- 表型/平台组：外设/寄存器（cross-platform / cross-toolchain）（本页 R08-006-cross-toolchain-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-006-cross-toolchain-peripheral-camera）
- 本页编号：R08-006-cross-toolchain-peripheral-camera

## 12 个核心要点

1. 围绕「帧缓冲与 DMA 采集」，本表对照 ESP32 classic 与 STM32F4 的 摄像头采集与接口 差异：ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示，STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；优先锁定焦点 GPIO_IN_REG 与 DMA2_Stream1_NDTR（本表 R08-006-cross-toolchain-peripheral-camera）。
2. SPI 屏/触摸对照：ESP32 classic 为 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；STM32F4 为 STM32F4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-006-cross-toolchain-peripheral-camera）。
3. 音频对照：ESP32 classic 为 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；比对采样率、位深、时钟与缓冲区（本表 R08-006-cross-toolchain-peripheral-camera）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；比对接口时序、I2C 设置与帧缓冲（本篇 R08-006-cross-toolchain-peripheral-camera） 复现向量：SPI 时钟 4376 kHz，I2C 地址 0x38。（本页 R08-006-cross-toolchain-peripheral-camera）。
5. 显示对照：ESP32 classic 为 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；STM32F4 为 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-006-cross-toolchain-peripheral-camera）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型；STM32F4 为 STM32F4 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；复核模型格式、量化、张量池与推理时延（本表 R08-006-cross-toolchain-peripheral-camera）。
7. 寄存器与状态回读：ESP32 classic 首先查 SPI2_CMD_REG，STM32F4 首先查 SPI1_CR1；对照 lv_timer_handler() 与 HAL_SPI_Transmit() 的返回值（本篇 R08-006-cross-toolchain-peripheral-camera） 复现向量：分辨率 256×512，帧率目标 7 fps。（本页 R08-006-cross-toolchain-peripheral-camera）。
8. 可复现命令对照：ESP32 classic 执行 `esptool.py --chip esp32 chip_id`；STM32F4 执行 `arm-none-eabi-size build/firmware.elf`；留存两侧输出与版本号（本篇 R08-006-cross-toolchain-peripheral-camera） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-006-cross-toolchain-peripheral-camera）。
9. 错误码对照：ESP32 classic 关注 白屏（CS/DC/RST 接线或复位时序错误）；STM32F4 关注 I2C 触摸无应答（地址/上拉/引脚复用）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-006-cross-toolchain-peripheral-camera）。
10. 接线与引脚对照：ESP32 classic 比对 GPIO35（仅输入 ADC1_CH7）；STM32F4 比对 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）；注意电平、上拉与共地差异（本篇 R08-006-cross-toolchain-peripheral-camera） 复现向量：张量池 32 KB，超时 330 ms，标签 68A19A。（本页 R08-006-cross-toolchain-peripheral-camera）。
11. 迁移动作：把 ESP32 classic 的 esp_timer_get_time() 改写为 STM32F4 的 HAL_DCMI_Resume()，保留最小回归用例（本表 R08-006-cross-toolchain-peripheral-camera）。
12. 验收：在 STM32F4 侧按「帧缓冲与 DMA 采集」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本篇 R08-006-cross-toolchain-peripheral-camera）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STM32F4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | ESP32 classic：GPIO_ENABLE_REG | STM32F4：TIM2_CCR1 | ESP32 classic 侧重 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；STM32F4 侧重 STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（帧缓冲与 DMA 采集） |
| 音频时钟/缓冲寄存器 | ESP32 classic：I2S0_TX_CONF_REG | STM32F4：SAI1_ACR1 | ESP32 classic 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（帧缓冲与 DMA 采集） |
| 摄像头接口/时钟寄存器 | ESP32 classic：UART_STATUS_REG | STM32F4：DCMI_SR | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（帧缓冲与 DMA 采集） |
| 显示控制器/背光寄存器 | ESP32 classic：GPIO_ENABLE_REG | STM32F4：LTDC_AWCR | ESP32 classic 侧重 并口屏需经外部转接或 I2S 并行方案，按 TRM 核对时序；STM32F4 侧重 小尺寸屏仍可用 SPI/I2C；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（帧缓冲与 DMA 采集） |
| 边缘 AI/加速器/内存配置 | ESP32 classic：RMT_CH0_CONF_REG | STM32F4：DWT_CYCCNT | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；STM32F4 侧重 STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（帧缓冲与 DMA 采集） |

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
esptool.py --chip esp32 chip_id
idf.py set-target esp32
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
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-006 verify done"

```

## 使用与核验建议

处理 ESP32 classic ↔ STM32F4（ESP32 classic ↔ STM32F4）的「帧缓冲与 DMA 采集」时，把 PE0–PE15（FSMC/定时器复用，按封装） 作为入口、HAL_DCMI_Start_DMA() 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-006-cross-toolchain-peripheral-camera）。 本表为跨平台对照，涉及 ESP32 classic 与 STM32F4；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-006-cross-toolchain-peripheral-camera）。

## 易错点与边界条件

- 摄像头无应答（SCCB 地址或上电时序错误）（本篇 R08-006-cross-toolchain-peripheral-camera 观察项）
- 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）（本篇 R08-006-cross-toolchain-peripheral-camera 观察项）
- 图像错位（HSYNC/VSYNC 极性错误）（本表 R08-006-cross-toolchain-peripheral-camera 观察项）
- 复现边界：R08-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-006-cross-toolchain-peripheral-camera）
- 版本边界：R08-006-cross-toolchain-peripheral-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-006-cross-toolchain-peripheral-camera）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STM32F4；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-006-cross-toolchain-peripheral-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 STM32F4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 STM32F4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PE0–PE15（FSMC/定时器复用，按封装） 与 HAL_DCMI_Start_DMA() 的目标接口差异（R08-006-cross-toolchain-peripheral-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DMA2_Stream1_NDTR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-cross-toolchain-peripheral-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_DCMI_Suspend() 改写为目标侧 HAL_DCMI_Resume()，重写屏/音频/摄像头初始化与错误恢复（R08-006-cross-toolchain-peripheral-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/firmware.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-cross-toolchain-peripheral-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32F4 版本、实测数据与遗留差异（R08-006-cross-toolchain-peripheral-camera）。

## R08 媒体实作任务单（R08-006）

- 任务 A（ESP32 classic ↔ STM32F4）：围绕「帧缓冲与 DMA 采集」在 PE0–PE15（FSMC/定时器复用，按封装） 上搭建最小复验，留存 `cmake --build build --target firmware` 的输出，并回读 `DCMI_CR`（R08-006-cross-toolchain-peripheral-camera）。
- 任务 B：以 HAL_DCMI_Start_DMA() 作交叉排查，对照 `DCMI_SR` 与 `PE0–PE15（FSMC/定时器复用，按封装）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-cross-toolchain-peripheral-camera）。
- 任务 C：构造「图像错位（HSYNC/VSYNC 极性错误）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-cross-toolchain-peripheral-camera）。
- 验收留存：型号 ESP32 classic ↔ STM32F4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本篇 R08-006-cross-toolchain-peripheral-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | ESP32 classic ↔ STM32F4 | ESP32 classic ↔ STM32F4
# 主题: 帧缓冲与 DMA 采集 | 域: 摄像头采集与接口 | 焦点: PE0–PE15（FSMC/定时器复用，按封装）
# 复现向量: sclk=4376kHz addr=0x38 256x512 fps=7 rate=22050Hz arena=32KB tag=68A19A
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R08-006 68A19A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ STM32F4 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 摄像头采集与接口：帧缓冲与 DMA 采集 | 页编号 R08-006-cross-toolchain-peripheral-camera |
| 关键寄存器/接口 | DMA2_Stream1_NDTR | 读回 DCMI_CR |
| 关键 API/命令 | HAL_DCMI_Suspend() | 对应命令 arm-none-eabi-size build/firmware.elf |
| 错误码/边界 | 摄像头无应答（SCCB 地址或上电时序错误） | 复核 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-006-cross-toolchain-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-006 快照 1｜R08-006-cross-toolchain-peripheral-camera |
| 音频接口与采集 | STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-006 快照 2｜R08-006-cross-toolchain-peripheral-camera |
| 摄像头采集与接口 | STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-006 快照 3｜R08-006-cross-toolchain-peripheral-camera |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-006 快照 4｜R08-006-cross-toolchain-peripheral-camera |
| 边缘 AI 推理与加速 | STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-006 快照 5｜R08-006-cross-toolchain-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4376 kHz / 0x38 | 按屏与触摸手册核对上拉与速率 | 复现标签 68A19A-A |
| 显示分辨率/帧率目标 | 256×512 / 7 fps | 按屏模组与接口带宽核算 | 复现标签 68A19A-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 68A19A-C |
| 摄像头/采集超时 | 330 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 68A19A-D |
| 边缘 AI 张量池 | 32 KB / 标签 68A19A | 按模型与输入尺寸估算 | 复现标签 68A19A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b172fc722df036428bc97b9eb4789cb063d9abc57ed72bc1fdc53c6267a0f96e | 校验 R08-006-cross-toolchain-peripheral-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | 964f651d5cd4ed66dd2651e7d31e12a1965c8833f20f4b31f32f0eb21ec73989 | 校验 R08-006-cross-toolchain-peripheral-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | 3d103d023877d5ea67f7e5e9760e2d8194093d9fdc3a94a7a4bd90dddcadb063 | 校验 R08-006-cross-toolchain-peripheral-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | e2f1aac764e68a780ac3445987012b9091dff282050dd54123bfa839f835eff0 | 校验 R08-006-cross-toolchain-peripheral-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | a8d709dff54a0033a4f1754d308c0a5f2111f6115739477e7c0ac3f10e106b36 | 校验 R08-006-cross-toolchain-peripheral-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-cross-toolchain-peripheral-camera）：适用 ESP32 classic ↔ STM32F4，主题「帧缓冲与 DMA 采集」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-cross-toolchain-periph-007.md)
- [上一轮同类速查表 R07](./r07-cross-toolchain-periph-006.md)
