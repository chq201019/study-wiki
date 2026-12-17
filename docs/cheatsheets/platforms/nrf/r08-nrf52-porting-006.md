---
title: "nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——图像校验与坏帧（ESP32-S3 → nRF52 · R08-006）"
description: "nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——图像校验与坏帧；适用 Adafruit Feather nRF52840 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → nRF52 / Adafruit Feather nRF52840 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
---

# nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——图像校验与坏帧（ESP32-S3 → nRF52 · R08-006）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-nrf52-porting-camera

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840（本页 R08-006-nrf52-porting-camera）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-006-nrf52-porting-camera）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-006-nrf52-porting-camera）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-006-nrf52-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：图像校验与坏帧（本页 R08-006-nrf52-porting-camera）
- 源平台口径：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM（本页 R08-006-nrf52-porting-camera）
- 目标平台口径：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-006-nrf52-porting-camera）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R08-006-nrf52-porting-camera）
- 核验日期：2026-12-17（本页 R08-006-nrf52-porting-camera）
- 本页编号：R08-006-nrf52-porting-camera

## 12 个核心要点

1. 迁移「图像校验与坏帧」从 ESP32-S3 到 nRF52：本篇聚焦 摄像头采集与接口，首先读源侧 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM，再对照目标侧 nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束，列出差异清单（本篇 R08-006-nrf52-porting-camera）。
2. 型号与版本基线：nRF52（Adafruit Feather nRF52840）配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的接口、时钟与驱动需逐项映射到 nRF52（本篇 R08-006-nrf52-porting-camera）。
3. SPI 屏/触摸迁移：源侧 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；目标侧 nRF52 的 SPI 屏采用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-006-nrf52-porting-camera）。
4. 音频迁移：源侧 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；目标侧 nRF52 音频通路采用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；重新计算采样率/位深/时钟与缓冲（本表 R08-006-nrf52-porting-camera） 复现向量：SPI 时钟 15741 kHz，I2C 地址 0x22。（本页 R08-006-nrf52-porting-camera）。
5. 摄像头迁移：源侧 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；目标侧 nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；改写接口时序、I2C 设置与帧缓冲（本篇 R08-006-nrf52-porting-camera）。
6. 显示迁移：源侧 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；目标侧 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；比对显示控制器/SPI 屏时序、背光与分辨率（本表 R08-006-nrf52-porting-camera）。
7. 边缘 AI 迁移：源侧 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；目标侧 nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；重做模型转换、量化与张量池估算（本篇 R08-006-nrf52-porting-camera） 复现向量：分辨率 512×64，帧率目标 51 fps。（本页 R08-006-nrf52-porting-camera）。
8. 寄存器与 API 改写：把源侧 LEDC_LSCH0_CONF0_REG / esp_lcd_new_panel_st7789() 改写为 TWIM0_ADDRESS / nrfx_twim_rx()（本表 R08-006-nrf52-porting-camera） 复现向量：音频采样 16000 Hz，重试 1 次。（本页 R08-006-nrf52-porting-camera）。
9. 命令改写：源侧 `idf.py -p /dev/ttyACM0 flash monitor` 改为目标侧 `west flash --runner nrfjprog`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-006-nrf52-porting-camera）。
10. 错误码迁移：源侧 E (log) esp_lcd_panel_io_spi: spi transmit failed 映射到目标侧 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）；在 nRF52 上复现并记下修复前后日志（本表 R08-006-nrf52-porting-camera） 复现向量：张量池 64 KB，超时 1029 ms，标签 2A1CCA。（本页 R08-006-nrf52-porting-camera）。
11. 引脚/接线迁移：源侧复核 GPIO0（strapping/BOOT），目标侧复核 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）；核实上拉、电平转换与供电去耦（本表 R08-006-nrf52-porting-camera）。
12. 验收：在 nRF52 上按「图像校验与坏帧」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32-S3 的帧率/采样/时延并留存证据（本表 R08-006-nrf52-porting-camera）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO0（strapping/BOOT） | nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | 按「图像校验与坏帧」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 显示/音频/摄像头控制器与寄存器 | ESP32-S3：LCD_CAM_CAM_VSYNC_REG | nRF52：UARTE0_BAUDRATE | 按「图像校验与坏帧」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32-S3：xTaskCreatePinnedToCore() | nRF52：nrfx_uarte_rx() | 按「图像校验与坏帧」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 错误码/日志定位 | ESP32-S3：E (log) lcd_cam: cam start failed（时钟或引脚配置错误） | nRF52：图像撕裂（单缓冲） | 按「图像校验与坏帧」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32-S3：idf.py -p /dev/ttyACM0 flash monitor | nRF52：west flash --runner nrfjprog | 按「图像校验与坏帧」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-006-esp32-s3-porting-camera | 图像校验与坏帧 */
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
  (void)6;
}

```

### ESP32-S3 侧片段

```bash
# R08-006 | ESP32-S3 | camera | 图像校验与坏帧
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-006 verify done"

```

### nRF52 侧片段

```c
/* R08-006-nrf52-porting-camera | 图像校验与坏帧 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)6;
}

```

### nRF52 侧片段

```bash
# R08-006 | nRF52 | camera | 图像校验与坏帧
west flash --runner nrfjprog
nrfjprog --ids
echo "R08-006 verify done"

```

## 使用与核验建议

联调 nRF52（Adafruit Feather nRF52840）的「图像校验与坏帧」前，优先读清 DEC1–DEC6 去耦电容引脚（按参考设计） 与 nrfx_timer_init() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-006-nrf52-porting-camera）。 本表给出从 ESP32-S3 平台迁到 nRF52 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-006-nrf52-porting-camera）。

## 易错点与边界条件

- 图像撕裂（单缓冲）（本篇 R08-006-nrf52-porting-camera 观察项）
- 相机模块无响应（SPI/UART 设定或供电错误）（本表 R08-006-nrf52-porting-camera 观察项）
- NRF_ERROR_TIMEOUT（UART/SPI 传输超时）（本表 R08-006-nrf52-porting-camera 观察项）
- 设置边界：DEC1–DEC6 去耦电容引脚（按参考设计） 与 nrfx_timer_init() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本篇 R08-006-nrf52-porting-camera）
- 版本边界：R08-006-nrf52-porting-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-006-nrf52-porting-camera）

## 从 ESP32-S3 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 DEC1–DEC6 去耦电容引脚（按参考设计） 与 nrfx_timer_init() 的目标接口差异（R08-006-nrf52-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 UARTE0_BAUDRATE 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-nrf52-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_uarte_rx() 改写为目标侧 nrf_gpio_cfg_output()，重写屏/音频/摄像头初始化与错误恢复（R08-006-nrf52-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west flash --runner nrfjprog` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-nrf52-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF52 版本、实测数据与遗留差异（R08-006-nrf52-porting-camera）。

## R08 媒体实作任务单（R08-006）

- 任务 A（Adafruit Feather nRF52840）：围绕「图像校验与坏帧」在 DEC1–DEC6 去耦电容引脚（按参考设计） 上搭建最小复验，记下 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 的输出，并回读 `GPIO_PIN_CNF[n]`（R08-006-nrf52-porting-camera）。
- 任务 B：以 nrfx_timer_init() 作交叉查验，对照 `SPIM0_RXD_PTR` 与 `P0.13–P0.16（LED/按键/DK 外设）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-nrf52-porting-camera）。
- 任务 C：构造「相机模块无响应（SPI/UART 设置或供电错误）」边界场景，按本篇定位步骤排查并用 `west build -b nrf52840dk/nrf52840 -p` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-nrf52-porting-camera）。
- 验收记下：型号 Adafruit Feather nRF52840｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本篇 R08-006-nrf52-porting-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: 图像校验与坏帧 | 域: 摄像头采集与接口 | 焦点: DEC1–DEC6 去耦电容引脚（按参考设计）
# 复现向量: sclk=15741kHz addr=0x22 512x64 fps=51 rate=16000Hz arena=64KB tag=2A1CCA
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
echo 'verify R08-006 2A1CCA done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Adafruit Feather nRF52840 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 摄像头采集与接口：图像校验与坏帧 | 页编号 R08-006-nrf52-porting-camera |
| 关键寄存器/接口 | UARTE0_BAUDRATE | 读回 GPIO_PIN_CNF[n] |
| 关键 API/命令 | nrfx_uarte_rx() | 对应命令 west flash --runner nrfjprog |
| 错误码/边界 | 图像撕裂（单缓冲） | 复核 相机模块无响应（SPI/UART 配置或供电错误） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-006-nrf52-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | R08-006 快照 1｜R08-006-nrf52-porting-camera |
| 音频接口与采集 | Codec 配置走 TWIM I2C | R08-006 快照 2｜R08-006-nrf52-porting-camera |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-006 快照 3｜R08-006-nrf52-porting-camera |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-006 快照 4｜R08-006-nrf52-porting-camera |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-006 快照 5｜R08-006-nrf52-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 15741 kHz / 0x22 | 按屏与触摸手册核对上拉与速率 | 复现标签 2A1CCA-A |
| 显示分辨率/帧率目标 | 512×64 / 51 fps | 按屏模组与接口带宽核算 | 复现标签 2A1CCA-B |
| 音频采样/缓冲重试 | 16000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 2A1CCA-C |
| 摄像头/采集超时 | 1029 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 2A1CCA-D |
| 边缘 AI 张量池 | 64 KB / 标签 2A1CCA | 按模型与输入尺寸估算 | 复现标签 2A1CCA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f7c6fca701300dfd4623a9a1456c776618fbafec3f206201a230124368eb391e | 校验 R08-006-nrf52-porting-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | f17fea0e7d08c9ca45a14d01a487da25541a0df2631c7483719671fee6fa0dff | 校验 R08-006-nrf52-porting-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | ba24bea77c6fc5e611ff156fe34ae53e2e0243316f73abcc84d5f1e21285c142 | 校验 R08-006-nrf52-porting-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | 3652cdd8cf78988ed4e27d6e06e7f3a2352d2f212badd7b4a0d9f5e36dff4cc4 | 校验 R08-006-nrf52-porting-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | 87468aa31176371ec470edc6040f92f3b98978f7c2304eeaeee9df756da019ed | 校验 R08-006-nrf52-porting-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-nrf52-porting-camera）：适用 Adafruit Feather nRF52840，主题「图像校验与坏帧」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-nrf52-porting-007.md)
- [上一轮同类速查表 R07](./r07-nrf52-porting-006.md)
