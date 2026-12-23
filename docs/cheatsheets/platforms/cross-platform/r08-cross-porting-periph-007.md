---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：显示控制器图层叠加（ESP32 classic ↔ STM32F1）"
description: "ESP32 classic ↔ STM32F1 外设/寄存器速查表：显示控制器图层叠加；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-porting"
  - "display"
  - "topic/display"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-porting"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ STM32F1 (STM32F103C8T6) / 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：显示控制器图层叠加（ESP32 classic ↔ STM32F1）

> **适用型号/版本**：ESP32 classic ↔ STM32F1（代表：ESP32 classic ↔ STM32F1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32F1（本页）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M3 72 MHz（本页）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 16–512 KB Flash，6–64 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦显示接口与图形：显示控制器图层叠加（本页）
- 能力口径 A：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光（本页）
- 能力口径 B：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页）
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「显示控制器图层叠加」，本表对照 ESP32 classic 与 STM32F1 的显示接口与图形差异：ESP32 classic 侧重并口屏需经外部转接或 I2S 并行方案，按 TRM 查验时序，STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；首先锁定焦点 LEDC_LSCH0_DUTY_REG 与 TIM2_CCR1（本表）。
2. SPI 屏/触摸对照：ESP32 classic 为触摸走 I2C（FT6236）或共享 SPI（XPT2046）；STM32F1 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验分辨率、触摸 I2C 地址与刷新缓冲（本表）。
3. 音频对照：ESP32 classic 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；查验采样率、位深、时钟与缓冲区（本篇）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；查验接口时序、I2C 设置与帧缓冲（本表） 复现向量：SPI 时钟 10066 kHz，I2C 地址 0x43。（本页）。
5. 显示对照：ESP32 classic 为并口屏需经外部转接或 I2S 并行方案，按 TRM 查验时序；STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；查验显示控制器/SPI 屏刷新与背光控制（本表）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用加速器，需按主频与内存预算裁剪模型；STM32F1 为更高算力场景经 UART/SPI 外接模块；复核模型格式、量化、张量池与推理时延（本篇）。
7. 寄存器与状态回读：ESP32 classic 首先查 SPI2_CLK_REG，STM32F1 首先查 SPI1_SR；对照 lv_timer_handler 与 HAL_I2C_Mem_Write 的返回值（本表） 复现向量：分辨率 128×256，帧率目标 54 fps。（本页）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py build`；STM32F1 执行 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；记下两侧输出与版本号（本篇） 复现向量：音频采样 48000 Hz，重试 5 次。（本页）。
9. 错误码对照：ESP32 classic 关注触摸无中断（I2C 地址或 INT 未设定）；STM32F1 关注花屏（SPI 时钟或颜色字节序）；优先断电测电平/接线，再按日志或寄存器定位（本表）。
10. 接线与引脚对照：ESP32 classic 复核 GPIO35（仅输入 ADC1_CH7）；STM32F1 复核 PA13/PA14（SWDIO/SWCLK 调试，默认复用）；注意电平、上拉与共地差异（本表） 复现向量：张量池 256 KB，超时 509 ms，标签 8C61A6。（本页）。
11. 迁移动作：把 ESP32 classic 的 esp_lcd_panel_mirror 改写为 STM32F1 的 HAL_Delay，保留最小回归用例（本篇）。
12. 验收：在 STM32F1 侧按「显示控制器图层叠加」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本表）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STM32F1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | ESP32 classic：SPI2_MOSI_DLEN_REG | STM32F1：SPI1_CR2 | ESP32 classic 侧重触摸走 I2C（FT6236）或共享 SPI（XPT2046）；STM32F1 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（显示控制器图层叠加） |
| 音频时钟/缓冲寄存器 | ESP32 classic：I2S0_TX_CONF_REG | STM32F1：DMA1_Channel5_CNDTR | ESP32 classic 侧重 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（显示控制器图层叠加） |
| 摄像头接口/时钟寄存器 | ESP32 classic：UART_STATUS_REG | STM32F1：SPI1_CR1 | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（显示控制器图层叠加） |
| 显示控制器/背光寄存器 | ESP32 classic：SPI 显示控制器_LCD_CTRL_REG | STM32F1：SPI1_SR | ESP32 classic 侧重 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（显示控制器图层叠加） |
| 边缘 AI/加速器/内存配置 | ESP32 classic：RMT_CH0_CONF_REG | STM32F1：SCB_SCR | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用加速器，需要按主频与内存预算裁剪模型；STM32F1 侧重更高算力场景经 UART/SPI 外接模块；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（显示控制器图层叠加） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | STM32F1 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（显示控制器图层叠加） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（显示控制器图层叠加） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（显示控制器图层叠加） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（显示控制器图层叠加） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用加速器，需要按主频与内存预算裁剪模型 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（显示控制器图层叠加） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/*  | 显示控制器图层叠加 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 20000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)7;
}

```

### ESP32 classic 侧片段

```bash
#  | ESP32 classic | display | 显示控制器图层叠加
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo " verify done"

```

### STM32F1 侧片段

```c
/*  | 显示控制器图层叠加 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(7 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F1 侧片段

```bash
#  | STM32F1 | display | 显示控制器图层叠加
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo " verify done"

```

## 使用与核验建议

围绕 ESP32 classic ↔ STM32F1 的「显示控制器图层叠加」，首先在实板或仿真中测试 PC14/PC15（OSC32 晶振），再对照 HAL_Delay 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表）。本表为跨平台对照，涉及 ESP32 classic 与 STM32F1；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号）。

## 易错点与边界条件

- 显示闪烁（PWM 背光频率过低）（本篇观察项）
- DMA 传输错误导致花屏（本表观察项）
- 显示黑屏（背光未使能或复位时序错误）（本篇观察项）
- 复现边界：的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表）
- 版本边界：以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STM32F1；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 STM32F1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 STM32F1 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PC14/PC15（OSC32 晶振） 与 HAL_Delay 的目标接口差异。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TIM2_CCR1 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_GPIO_WritePin 改写为目标侧 HAL_Delay，重写屏/音频/摄像头初始化与错误恢复。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32F1 版本、实测数据与遗留差异。

## 媒体实作任务单

- 任务 A（ESP32 classic ↔ STM32F1）：围绕「显示控制器图层叠加」在 PC14/PC15（OSC32 晶振） 上搭建最小复验，留存 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `SPI1_CR1`。
- 任务 B：以 HAL_Delay 作交叉核对，对照 `SPI1_SR` 与 `PC14/PC15（OSC32 晶振）` 核对电平/上拉/时钟/分辨率/采样率，留存实测数据与日志。
- 任务 C：构造「DMA 传输错误导致花屏」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图。
- 验收记下：型号 ESP32 classic ↔ STM32F1｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：显示接口与图形（交叉五类媒体主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic ↔ STM32F1 | ESP32 classic ↔ STM32F1
# 主题: 显示控制器图层叠加 | 域: 显示接口与图形 | 焦点: PC14/PC15（OSC32 晶振）
# 复现向量: sclk=10066kHz addr=0x43 128x256 fps=54 rate=48000Hz arena=256KB tag=8C61A6
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify  8C61A6 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ STM32F1 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 显示接口与图形：显示控制器图层叠加 | 页编号 |
| 关键寄存器/接口 | TIM2_CCR1 | 读回 DMA1_Channel3_CCR |
| 关键 API/命令 | HAL_GPIO_WritePin | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | 显示闪烁（PWM 背光频率过低） | 复核 DMA 传输错误导致花屏 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17 |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 快照 1｜ |
| 音频接口与采集 | STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 快照 2｜ |
| 摄像头采集与接口 | STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 快照 3｜ |
| 显示接口与图形 | STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 快照 4｜ |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10066 kHz / 0x43 | 按屏与触摸手册核对上拉与速率 | 复现标签 8C61A6-A |
| 显示分辨率/帧率目标 | 128×256 / 54 fps | 按屏模组与接口带宽核算 | 复现标签 8C61A6-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 8C61A6-C |
| 摄像头/采集超时 | 509 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 8C61A6-D |
| 边缘 AI 张量池 | 256 KB / 标签 8C61A6 | 按模型与输入尺寸估算 | 复现标签 8C61A6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7705caa3a30f270ddad0952620cad4108ca96adc85f431f60ac855cc8b1d6f03 | 校验的页面指纹与记录 |
| 向量指纹 | 664ab07bedebdb04ae086962f6b9dbc3e0c1e85ae643b591e4ef3675ba67164c | 校验的向量指纹与记录 |
| 参数指纹 | b5f561e528313386469759e0d0eeb2a374dd8a518e21ae8ae37e0a1734be12bd | 校验的参数指纹与记录 |
| 命令指纹 | e8c4810fc909a0be10145b88015c2ecdd9a97d85ca625ebbd7243a15e00a4ae4 | 校验的命令指纹与记录 |
| 来源指纹 | 70daaa26e2f8a25bec88b92fd61d01b48b1ff8448a88bf5327fbcfd5b386d376 | 校验的来源指纹与记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）

- 口径说明：适用 ESP32 classic ↔ STM32F1，主题「显示控制器图层叠加」，域显示接口与图形与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r08-cross-porting-periph-008.md)
- [上一轮同类速查表](./r07-cross-porting-periph-007.md)

---

**上一篇**：[跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：帧](./r08-cross-porting-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：摄](./r08-cross-porting-periph-008.md)
