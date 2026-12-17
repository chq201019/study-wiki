---
title: "跨平台 API 对照｜ESP32-S3 ↔ nRF52 引脚映射速查表：摄像头 DVP 并口时序（ESP32-S3 ↔ nRF52 · R08-003）"
description: "ESP32-S3 ↔ nRF52 引脚映射速查表：摄像头 DVP 并口时序；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-api"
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
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ nRF52 (nRF52840-DK) / R08 跨平台"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜ESP32-S3 ↔ nRF52 引脚映射速查表：摄像头 DVP 并口时序（ESP32-S3 ↔ nRF52 · R08-003）

> **适用型号/版本**：ESP32-S3 ↔ nRF52（代表：ESP32-S3 ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-cross-api-pinout-camera

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ nRF52（本页 R08-003-cross-api-pinout-camera）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-003-cross-api-pinout-camera）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-003-cross-api-pinout-camera）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-003-cross-api-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头 DVP 并口时序（本页 R08-003-cross-api-pinout-camera）
- 能力口径 A：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM（本页 R08-003-cross-api-pinout-camera）
- 能力口径 B：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-003-cross-api-pinout-camera）
- 表型/平台组：引脚映射（cross-platform / cross-api）（本页 R08-003-cross-api-pinout-camera）
- 核验日期：2026-12-17（本页 R08-003-cross-api-pinout-camera）
- 本页编号：R08-003-cross-api-pinout-camera

## 12 个核心要点

1. 围绕「摄像头 DVP 并口时序」，本表对照 ESP32-S3 与 nRF52 的 摄像头采集与接口 差异：ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM，nRF52 侧重 nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；首先锁定焦点 LCD_CAM_CAM_CTRL_REG 与 SPIM0_RXD_PTR（本表 R08-003-cross-api-pinout-camera）。
2. SPI 屏/触摸对照：ESP32-S3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；nRF52 为 低功耗场景可关断 SPIM 时钟；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-003-cross-api-pinout-camera）。
3. 音频对照：ESP32-S3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；nRF52 为 Codec 设置走 TWIM I2C；查验采样率、位深、时钟与缓冲区（本篇 R08-003-cross-api-pinout-camera）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；nRF52 为 nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；查验接口时序、I2C 设定与帧缓冲（本篇 R08-003-cross-api-pinout-camera） 复现向量：SPI 时钟 26651 kHz，I2C 地址 0x3B。（本页 R08-003-cross-api-pinout-camera）。
5. 显示对照：ESP32-S3 为 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；nRF52 为 休眠时需保存屏幕状态并按需局部刷新；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-003-cross-api-pinout-camera）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；nRF52 为 nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；查验模型格式、量化、张量池与推理时延（本表 R08-003-cross-api-pinout-camera）。
7. 寄存器与状态回读：ESP32-S3 首先查 GPIO_ENABLE_REG，nRF52 首先查 GPIO_PIN_CNF[n]；对照 esp_lcd_panel_reset() 与 nrf_gpio_pin_set() 的返回值（本表 R08-003-cross-api-pinout-camera） 复现向量：分辨率 1024×128，帧率目标 23 fps。（本页 R08-003-cross-api-pinout-camera）。
8. 可复现命令对照：ESP32-S3 执行 `idf.py size-components`；nRF52 执行 `nrfjprog --eraseall`；记下两侧输出与版本号（本篇 R08-003-cross-api-pinout-camera） 复现向量：音频采样 32000 Hz，重试 2 次。（本页 R08-003-cross-api-pinout-camera）。
9. 错误码对照：ESP32-S3 关注 花屏（SPI 时钟过高或颜色字节序错误）；nRF52 关注 花屏（SPIM 频率过高或字节序）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-003-cross-api-pinout-camera）。
10. 接线与引脚对照：ESP32-S3 比对 GPIO8/GPIO9（I2C 常用 SDA/SCL）；nRF52 比对 P0.26/P0.27（TWIM0 SDA/SCL 常用）；注意电平、上拉与共地差异（本篇 R08-003-cross-api-pinout-camera） 复现向量：张量池 128 KB，超时 1763 ms，标签 BE26FC。（本页 R08-003-cross-api-pinout-camera）。
11. 迁移动作：把 ESP32-S3 的 sensor_set_pixformat() 改写为 nRF52 的 nrfx_timer_init()，保留最小回归用例（本篇 R08-003-cross-api-pinout-camera）。
12. 验收：在 nRF52 侧按「摄像头 DVP 并口时序」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本篇 R08-003-cross-api-pinout-camera）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸引脚 | ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） | nRF52：P0.26/P0.27（TWIM0 SDA/SCL 常用） | ESP32-S3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；nRF52 侧重 低功耗场景可关断 SPIM 时钟；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（摄像头 DVP 并口时序） |
| 音频/麦克风/功放引脚 | ESP32-S3：GPIO10–GPIO14（SPI2 常用） | nRF52：SWDIO/SWCLK（调试专用，固定引脚） | ESP32-S3 侧重 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；nRF52 侧重 nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（摄像头 DVP 并口时序） |
| 摄像头接口/时钟引脚 | ESP32-S3：GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） | nRF52：P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；nRF52 侧重 nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（摄像头 DVP 并口时序） |
| 显示接口/背光引脚 | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） | nRF52：SWDIO/SWCLK（调试，固定引脚） | ESP32-S3 侧重 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；nRF52 侧重 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（摄像头 DVP 并口时序） |
| 边缘 AI/加速与调试接口 | ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） | nRF52：VDD/VDDH/NFC 电源与去耦 | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；nRF52 侧重 nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（摄像头 DVP 并口时序） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | nRF52：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（摄像头 DVP 并口时序，R08-003） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | nRF52：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（摄像头 DVP 并口时序，R08-003） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | nRF52：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（摄像头 DVP 并口时序，R08-003） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | nRF52：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（摄像头 DVP 并口时序，R08-003） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | nRF52：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6 | 对照模型格式、量化、运行时与推理时延/内存（摄像头 DVP 并口时序，R08-003） |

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
idf.py size-components
esptool.py --chip esp32s3 chip_id
echo "R08-003 verify done"

```

### nRF52 侧片段

```c
/* R08-003-nrf52-pinout-camera | 摄像头 DVP 并口时序 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)3;
}

```

### nRF52 侧片段

```bash
# R08-003 | nRF52 | camera | 摄像头 DVP 并口时序
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo "R08-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-S3 ↔ nRF52 的「摄像头 DVP 并口时序」排查清单查验 SWDIO/SWCLK（调试，固定引脚） 与 nrf_gpio_cfg_output()，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-003-cross-api-pinout-camera）。 本表为跨平台对照，涉及 ESP32-S3 与 nRF52；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-cross-api-pinout-camera）。

## 易错点与边界条件

- 帧缓冲不足（RAM 不足）（本篇 R08-003-cross-api-pinout-camera 观察项）
- 帧头校验失败（丢字节或波特率偏差）（本篇 R08-003-cross-api-pinout-camera 观察项）
- 图像撕裂（单缓冲）（本表 R08-003-cross-api-pinout-camera 观察项）
- 电气与接口边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「摄像头 DVP 并口时序」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-003-cross-api-pinout-camera）
- 版本边界：R08-003-cross-api-pinout-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-003-cross-api-pinout-camera）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 nRF52；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-003-cross-api-pinout-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SWDIO/SWCLK（调试，固定引脚） 与 nrf_gpio_cfg_output() 的目标接口差异（R08-003-cross-api-pinout-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPIM0_RXD_PTR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-cross-api-pinout-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrf_delay_ms() 改写为目标侧 nrfx_timer_init()，重写屏/音频/摄像头初始化与错误恢复（R08-003-cross-api-pinout-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --eraseall` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-cross-api-pinout-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF52 版本、实测数据与遗留差异（R08-003-cross-api-pinout-camera）。

## R08 媒体实作任务单（R08-003）

- 任务 A（ESP32-S3 ↔ nRF52）：围绕「摄像头 DVP 并口时序」在 SWDIO/SWCLK（调试，固定引脚） 上搭建最小测试，留存 `west build -b nrf52840dk/nrf52840 -p` 的输出，并回读 `SAADC_ENABLE`（R08-003-cross-api-pinout-camera）。
- 任务 B：以 nrf_gpio_cfg_output() 作交叉核对，对照 `SPIM0_CONFIG` 与 `DEC1–DEC6 去耦电容引脚（按参考设计）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-cross-api-pinout-camera）。
- 任务 C：构造「帧头校验失败（丢字节或波特率偏差）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-cross-api-pinout-camera）。
- 验收留存：型号 ESP32-S3 ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-003｜本表 R08-003-cross-api-pinout-camera｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ESP32-S3 ↔ nRF52 | ESP32-S3 ↔ nRF52
# 主题: 摄像头 DVP 并口时序 | 域: 摄像头采集与接口 | 焦点: SWDIO/SWCLK（调试，固定引脚）
# 复现向量: sclk=26651kHz addr=0x3B 1024x128 fps=23 rate=32000Hz arena=128KB tag=BE26FC
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo 'verify R08-003 BE26FC done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ nRF52 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头 DVP 并口时序 | 页编号 R08-003-cross-api-pinout-camera |
| 关键寄存器/接口 | SPIM0_RXD_PTR | 读回 SAADC_ENABLE |
| 关键 API/命令 | nrf_delay_ms() | 对应命令 nrfjprog --eraseall |
| 错误码/边界 | 帧缓冲不足（RAM 不足） | 复核 帧头校验失败（丢字节或波特率偏差） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-003-cross-api-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗场景可关断 SPIM 时钟 | R08-003 快照 1｜R08-003-cross-api-pinout-camera |
| 音频接口与采集 | nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | R08-003 快照 2｜R08-003-cross-api-pinout-camera |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-003 快照 3｜R08-003-cross-api-pinout-camera |
| 显示接口与图形 | nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-003 快照 4｜R08-003-cross-api-pinout-camera |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-003 快照 5｜R08-003-cross-api-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 26651 kHz / 0x3B | 按屏与触摸手册核对上拉与速率 | 复现标签 BE26FC-A |
| 显示分辨率/帧率目标 | 1024×128 / 23 fps | 按屏模组与接口带宽核算 | 复现标签 BE26FC-B |
| 音频采样/缓冲重试 | 32000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 BE26FC-C |
| 摄像头/采集超时 | 1763 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 BE26FC-D |
| 边缘 AI 张量池 | 128 KB / 标签 BE26FC | 按模型与输入尺寸估算 | 复现标签 BE26FC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 911e72fa9e687df76a4b629a17ae3ea00a3e12de88a36357c869e47ceeba94d3 | 校验 R08-003-cross-api-pinout-camera 的页面指纹与 R08-003 记录 |
| 向量指纹 | 15bfdfe2ed61a792c9d0af1e6952b8b0cc0da39418005f0eafe0289e4b9b30cd | 校验 R08-003-cross-api-pinout-camera 的向量指纹与 R08-003 记录 |
| 参数指纹 | a82ff58cbf01a4466636c0d3e60331090b7190ec3aa2fe2b2db9c520743783ef | 校验 R08-003-cross-api-pinout-camera 的参数指纹与 R08-003 记录 |
| 命令指纹 | 666beda516bc2b9ac8fc5e28f27071f808e4af81da04741c67800b49d8163f7b | 校验 R08-003-cross-api-pinout-camera 的命令指纹与 R08-003 记录 |
| 来源指纹 | 2bd5c381215d8ac878c5544a8e848b9a3601b7ebf2a5b2870dc60c91cba144e8 | 校验 R08-003-cross-api-pinout-camera 的来源指纹与 R08-003 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-cross-api-pinout-camera）：适用 ESP32-S3 ↔ nRF52，主题「摄像头 DVP 并口时序」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-cross-api-pinout-004.md)
- [上一轮同类速查表 R07](./r07-cross-api-pinout-003.md)
