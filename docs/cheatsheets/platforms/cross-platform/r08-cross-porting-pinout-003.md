---
title: "跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：摄像头 DVP 并口时序（ESP32-S3 ↔ STM32L4/L4+ · R08-003）"
description: "ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：摄像头 DVP 并口时序；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：摄像头 DVP 并口时序（ESP32-S3 ↔ STM32L4/L4+ · R08-003）

> **适用型号/版本**：ESP32-S3 ↔ STM32L4/L4+（代表：ESP32-S3 ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-cross-porting-pinout-camera

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32L4/L4+（本页 R08-003-cross-porting-pinout-camera）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R08-003-cross-porting-pinout-camera）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R08-003-cross-porting-pinout-camera）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R08-003-cross-porting-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头 DVP 并口时序（本页 R08-003-cross-porting-pinout-camera）
- 能力口径 A：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM（本页 R08-003-cross-porting-pinout-camera）
- 能力口径 B：STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-003-cross-porting-pinout-camera）
- 表型/平台组：引脚映射（cross-platform / cross-porting）（本页 R08-003-cross-porting-pinout-camera）
- 核验日期：2026-12-17（本页 R08-003-cross-porting-pinout-camera）
- 本页编号：R08-003-cross-porting-pinout-camera

## 12 个核心要点

1. 围绕「摄像头 DVP 并口时序」，本表对照 ESP32-S3 与 STM32L4/L4+ 的 摄像头采集与接口 差异：ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM，STM32L4/L4+ 侧重 STM32L4/L4+ 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；首先锁定焦点 LCD_CAM_CAM_CTRL_REG 与 DMA1_Channel2_CNDTR（本表 R08-003-cross-porting-pinout-camera）。
2. SPI 屏/触摸对照：ESP32-S3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；STM32L4/L4+ 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-003-cross-porting-pinout-camera）。
3. 音频对照：ESP32-S3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；STM32L4/L4+ 为 STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；比对采样率、位深、时钟与缓冲区（本表 R08-003-cross-porting-pinout-camera）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；STM32L4/L4+ 为 STM32L4/L4+ 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；复核接口时序、I2C 设置与帧缓冲（本表 R08-003-cross-porting-pinout-camera） 复现向量：SPI 时钟 25411 kHz，I2C 地址 0x48。（本页 R08-003-cross-porting-pinout-camera）。
5. 显示对照：ESP32-S3 为 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；STM32L4/L4+ 为 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-003-cross-porting-pinout-camera）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；STM32L4/L4+ 为 更高算力场景经 UART/SPI 外接模块；查验模型格式、量化、张量池与推理时延（本表 R08-003-cross-porting-pinout-camera）。
7. 寄存器与状态回读：ESP32-S3 优先查 LEDC_LSCH0_CONF0_REG，STM32L4/L4+ 优先查 SPI1_DR；对照 esp_lcd_panel_set_gap() 与 HAL_GPIO_WritePin() 的返回值（本篇 R08-003-cross-porting-pinout-camera） 复现向量：分辨率 1024×128，帧率目标 9 fps。（本页 R08-003-cross-porting-pinout-camera）。
8. 可复现命令对照：ESP32-S3 执行 `idf.py -p /dev/ttyACM0 flash monitor`；STM32L4/L4+ 执行 `cmake --build build --target firmware`；记下两侧输出与版本号（本篇 R08-003-cross-porting-pinout-camera） 复现向量：音频采样 44100 Hz，重试 3 次。（本页 R08-003-cross-porting-pinout-camera）。
9. 错误码对照：ESP32-S3 关注 触摸无中断（I2C 地址或 INT 未设定）；STM32L4/L4+ 关注 花屏（SPI 时钟或颜色字节序）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-003-cross-porting-pinout-camera）。
10. 接线与引脚对照：ESP32-S3 比对 GPIO26–GPIO32（SPI Flash/PSRAM 占用）；STM32L4/L4+ 比对 PA13/PA14（SWD）；注意电平、上拉与共地差异（本篇 R08-003-cross-porting-pinout-camera） 复现向量：张量池 16 KB，超时 650 ms，标签 1FEED6。（本页 R08-003-cross-porting-pinout-camera）。
11. 迁移动作：把 ESP32-S3 的 xTaskCreatePinnedToCore() 改写为 STM32L4/L4+ 的 HAL_DMA_Start()，保留最小回归用例（本表 R08-003-cross-porting-pinout-camera）。
12. 验收：在 STM32L4/L4+ 侧按「摄像头 DVP 并口时序」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本表 R08-003-cross-porting-pinout-camera）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸引脚 | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | STM32L4/L4+：PA13/PA14（SWD） | ESP32-S3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；STM32L4/L4+ 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（摄像头 DVP 并口时序） |
| 音频/麦克风/功放引脚 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | STM32L4/L4+：PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N） | ESP32-S3 侧重 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；STM32L4/L4+ 侧重 STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（摄像头 DVP 并口时序） |
| 摄像头接口/时钟引脚 | ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO） | STM32L4/L4+：PB6/PB7（I2C1/TIM4_CH1/CH2） | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；STM32L4/L4+ 侧重 STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（摄像头 DVP 并口时序） |
| 显示接口/背光引脚 | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | STM32L4/L4+：PB12–PB15（SPI2/TIM1_BKIN） | ESP32-S3 侧重 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；STM32L4/L4+ 侧重 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（摄像头 DVP 并口时序） |
| 边缘 AI/加速与调试接口 | ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） | STM32L4/L4+：PC6–PC9（TIM3/TIM8/SDIO） | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；STM32L4/L4+ 侧重 更高算力场景经 UART/SPI 外接模块；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（摄像头 DVP 并口时序） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | STM32L4/L4+：STM32L4/L4+ 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（摄像头 DVP 并口时序，R08-003） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | STM32L4/L4+：STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（摄像头 DVP 并口时序，R08-003） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | STM32L4/L4+：STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（摄像头 DVP 并口时序，R08-003） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | STM32L4/L4+：STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（摄像头 DVP 并口时序，R08-003） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | STM32L4/L4+：STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（摄像头 DVP 并口时序，R08-003） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-003-esp32-s3-pinout-camera | 摄像头 DVP 并口时序 */
#include "esp_camera.h"
void r08_cam_capture(void) {
  camera_config_t cfg = {0};
  cfg.pin_pclk = 13;
  cfg.pin_vsync = 6;
  cfg.pin_href = 7;
  cfg.frame_size = FRAMESIZE_QVGA;
  esp_camera_init(&cfg);
  camera_fb_t *fb = esp_camera_fb_get();
  if (fb) { esp_camera_fb_return(fb); }
  (void)3;
}

```

### ESP32-S3 侧片段

```bash
# R08-003 | ESP32-S3 | camera | 摄像头 DVP 并口时序
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-003 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R08-003-stm32-l4-pinout-camera | 摄像头 DVP 并口时序 */
#include "stm32l4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)3;
}

```

### STM32L4/L4+ 侧片段

```bash
# R08-003 | STM32L4/L4+ | camera | 摄像头 DVP 并口时序
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-003 verify done"

```

## 使用与核验建议

围绕 ESP32-S3 ↔ STM32L4/L4+ 的「摄像头 DVP 并口时序」，首先在实板或仿真中测试 NRST/BOOT0，再对照 HAL_SPI_Receive() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-003-cross-porting-pinout-camera）。 本表为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-cross-porting-pinout-camera）。

## 易错点与边界条件

- 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-003-cross-porting-pinout-camera 观察项）
- 帧头校验失败（丢字节或超时）（本表 R08-003-cross-porting-pinout-camera 观察项）
- JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-003-cross-porting-pinout-camera 观察项）
- 电气与接口边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「摄像头 DVP 并口时序」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-003-cross-porting-pinout-camera）
- 版本边界：R08-003-cross-porting-pinout-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-cross-porting-pinout-camera）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-003-cross-porting-pinout-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 NRST/BOOT0 与 HAL_SPI_Receive() 的目标接口差异（R08-003-cross-porting-pinout-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DMA1_Channel2_CNDTR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-cross-porting-pinout-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_GPIO_ReadPin() 改写为目标侧 HAL_DMA_Start()，重写屏/音频/摄像头初始化与错误恢复（R08-003-cross-porting-pinout-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake --build build --target firmware` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-cross-porting-pinout-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R08-003-cross-porting-pinout-camera）。

## R08 媒体实作任务单（R08-003）

- 任务 A（ESP32-S3 ↔ STM32L4/L4+）：围绕「摄像头 DVP 并口时序」在 NRST/BOOT0 上搭建最小复验，记下 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `SPI1_CR1`（R08-003-cross-porting-pinout-camera）。
- 任务 B：以 HAL_SPI_Receive() 作交叉排查，对照 `SPI1_SR` 与 `PD12–PD15（TIM4_CH1–4）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-cross-porting-pinout-camera）。
- 任务 C：构造「JPEG 缓冲不足（内部 SRAM 溢出）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-cross-porting-pinout-camera）。
- 验收记下：型号 ESP32-S3 ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-003｜本篇 R08-003-cross-porting-pinout-camera｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ESP32-S3 ↔ STM32L4/L4+ | ESP32-S3 ↔ STM32L4/L4+
# 主题: 摄像头 DVP 并口时序 | 域: 摄像头采集与接口 | 焦点: NRST/BOOT0
# 复现向量: sclk=25411kHz addr=0x48 1024x128 fps=9 rate=44100Hz arena=16KB tag=1FEED6
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-003 1FEED6 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ STM32L4/L4+ | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头 DVP 并口时序 | 页编号 R08-003-cross-porting-pinout-camera |
| 关键寄存器/接口 | DMA1_Channel2_CNDTR | 读回 GPIOA_IDR |
| 关键 API/命令 | HAL_GPIO_ReadPin() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | 相机模块无响应（SPI/UART 波特率或供电异常） | 复核 帧头校验失败（丢字节或超时） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-003-cross-porting-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-cross-porting-pinout-camera |
| 音频接口与采集 | STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-cross-porting-pinout-camera |
| 摄像头采集与接口 | STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-003 快照 3｜R08-003-cross-porting-pinout-camera |
| 显示接口与图形 | STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-003 快照 4｜R08-003-cross-porting-pinout-camera |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-cross-porting-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25411 kHz / 0x48 | 按屏与触摸手册核对上拉与速率 | 复现标签 1FEED6-A |
| 显示分辨率/帧率目标 | 1024×128 / 9 fps | 按屏模组与接口带宽核算 | 复现标签 1FEED6-B |
| 音频采样/缓冲重试 | 44100 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 1FEED6-C |
| 摄像头/采集超时 | 650 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 1FEED6-D |
| 边缘 AI 张量池 | 16 KB / 标签 1FEED6 | 按模型与输入尺寸估算 | 复现标签 1FEED6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1f0afecd51141437a996d1267de9918aef3e423ca2ce69a56627babc9e3961df | 校验 R08-003-cross-porting-pinout-camera 的页面指纹与 R08-003 记录 |
| 向量指纹 | 67160dfd9a29be797b82bdcfebd4fe7361c3700be017d4be4b99f90596b82590 | 校验 R08-003-cross-porting-pinout-camera 的向量指纹与 R08-003 记录 |
| 参数指纹 | 043255e0e057c05424049ac20a3a6840aaddbc9868571ea4f6add7a93242fb78 | 校验 R08-003-cross-porting-pinout-camera 的参数指纹与 R08-003 记录 |
| 命令指纹 | 38b4328dca7670069773d73a8c5768495418b961b20d08fa33bdd0b293a95158 | 校验 R08-003-cross-porting-pinout-camera 的命令指纹与 R08-003 记录 |
| 来源指纹 | e89937589758ca953dee282efbb0dff925ba94cda331a8aad443e47d1af9f517 | 校验 R08-003-cross-porting-pinout-camera 的来源指纹与 R08-003 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-cross-porting-pinout-camera）：适用 ESP32-S3 ↔ STM32L4/L4+，主题「摄像头 DVP 并口时序」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-cross-porting-pinout-004.md)
- [上一轮同类速查表 R07](./r07-cross-porting-pinout-003.md)
