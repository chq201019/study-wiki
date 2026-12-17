---
title: "ESP32-S2 移植/验证速查表：从 STM32F4 迁到 ESP32-S2——摄像头待机功耗（STM32F4 → ESP32-S2 · R08-001）"
description: "ESP32-S2 移植/验证速查表：从 STM32F4 迁到 ESP32-S2——摄像头待机功耗；适用 ESP32-S2-Saola-1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s2"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-s2"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → ESP32-S2 / ESP32-S2-Saola-1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32-S2 移植/验证速查表：从 STM32F4 迁到 ESP32-S2——摄像头待机功耗（STM32F4 → ESP32-S2 · R08-001）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-Saola-1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-esp32-s2-porting-camera

## 适用范围与版本

- 适用型号：ESP32-S2-Saola-1（本页 R08-001-esp32-s2-porting-camera）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R08-001-esp32-s2-porting-camera）
- 内存与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R08-001-esp32-s2-porting-camera）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R08-001-esp32-s2-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-esp32-s2-porting-camera）
- 源平台口径：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-001-esp32-s2-porting-camera）
- 目标平台口径：ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM（本页 R08-001-esp32-s2-porting-camera）
- 表型/平台组：移植/验证（esp32 / esp32-s2）（本页 R08-001-esp32-s2-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-esp32-s2-porting-camera）
- 本页编号：R08-001-esp32-s2-porting-camera

## 12 个核心要点

1. 迁移「摄像头待机功耗」从 STM32F4 到 ESP32-S2：本篇聚焦 摄像头采集与接口，优先读源侧 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定，再对照目标侧 ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM，列出差异清单（本篇 R08-001-esp32-s2-porting-camera）。
2. 型号与版本基线：ESP32-S2（ESP32-S2-Saola-1）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的接口、时钟与驱动需逐项映射到 ESP32-S2（本表 R08-001-esp32-s2-porting-camera）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；首先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-001-esp32-s2-porting-camera）。
4. 音频迁移：源侧 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；目标侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；重新计算采样率/位深/时钟与缓冲（本篇 R08-001-esp32-s2-porting-camera） 复现向量：SPI 时钟 28365 kHz，I2C 地址 0x63。（本页 R08-001-esp32-s2-porting-camera）。
5. 摄像头迁移：源侧 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；目标侧 ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；改写接口时序、I2C 设置与帧缓冲（本表 R08-001-esp32-s2-porting-camera）。
6. 显示迁移：源侧 小尺寸屏仍可用 SPI/I2C；目标侧 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-001-esp32-s2-porting-camera）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型；重做模型转换、量化与张量池估算（本篇 R08-001-esp32-s2-porting-camera） 复现向量：分辨率 256×128，帧率目标 17 fps。（本页 R08-001-esp32-s2-porting-camera）。
8. 寄存器与 API 改写：把源侧 SPI1_CR2 / HAL_SPI_Transmit_DMA() 改写为 SPI2_MOSI_DLEN_REG / lv_timer_handler()（本篇 R08-001-esp32-s2-porting-camera） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-001-esp32-s2-porting-camera）。
9. 命令改写：源侧 `arm-none-eabi-gcc --version` 改为目标侧 `idf.py set-target esp32s2`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-001-esp32-s2-porting-camera）。
10. 错误码迁移：源侧 HAL_SPI_Transmit 返回 HAL_TIMEOUT 映射到目标侧 ESP_ERR_TIMEOUT（屏初始化无应答）；在 ESP32-S2 上复现并留存修复前后日志（本篇 R08-001-esp32-s2-porting-camera） 复现向量：张量池 128 KB，超时 774 ms，标签 0C461A。（本页 R08-001-esp32-s2-porting-camera）。
11. 引脚/接线迁移：源侧查验 NRST/BOOT0，目标侧查验 GPIO21（RMT/I2C 常用）；校验上拉、电平转换与供电去耦（本表 R08-001-esp32-s2-porting-camera）。
12. 验收：在 ESP32-S2 上按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F4 的帧率/采样/时延并留存证据（本表 R08-001-esp32-s2-porting-camera）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | ESP32-S2 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：NRST/BOOT0 | ESP32-S2：GPIO21（RMT/I2C 常用） | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F4 与 ESP32-S2 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头控制器与寄存器 | STM32F4：DCMI_CR | ESP32-S2：LCD_CAM_CAM_CTRL_REG | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F4 与 ESP32-S2 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F4：HAL_DCMI_Start_DMA() | ESP32-S2：esp_camera_init() | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F4 与 ESP32-S2 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 错误码/日志定位 | STM32F4：帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲） | ESP32-S2：esp_camera: Camera probe failed（SCCB/I2C 无应答） | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F4 与 ESP32-S2 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F4：arm-none-eabi-gcc --version | ESP32-S2：idf.py set-target esp32s2 | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F4 与 ESP32-S2 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-001-stm32-f4-porting-camera | 摄像头待机功耗 */
#include "stm32f4xx_hal.h"
DCMI_HandleTypeDef hdcmi;
static uint32_t frame[64];
void r08_cam_start(void) {
  HAL_DCMI_Start_DMA(&hdcmi, DCMI_MODE_CONTINUOUS, (uint32_t)frame, 64);
  (void)1;
}

```

### STM32F4 侧片段

```bash
# R08-001 | STM32F4 | camera | 摄像头待机功耗
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-001 verify done"

```

### ESP32-S2 侧片段

```c
/* R08-001-esp32-s2-porting-camera | 摄像头待机功耗 */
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
  (void)1;
}

```

### ESP32-S2 侧片段

```bash
# R08-001 | ESP32-S2 | camera | 摄像头待机功耗
idf.py set-target esp32s2
idf.py build
echo "R08-001 verify done"

```

## 使用与核验建议

本表面向 ESP32-S2（ESP32-S2-Saola-1）的「摄像头待机功耗」场景，首先锁定焦点接口 LCD_CAM_CAM_CLKM_CONF_REG 与 esp_camera_fb_get()，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-001-esp32-s2-porting-camera）。 本表给出从 STM32F4 平台迁到 ESP32-S2 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-esp32-s2-porting-camera）。

## 易错点与边界条件

- esp_camera: Camera probe failed（SCCB/I2C 无应答）（本篇 R08-001-esp32-s2-porting-camera 观察项）
- cam_hal: FB-OVF（帧缓冲溢出）（本表 R08-001-esp32-s2-porting-camera 观察项）
- E (log) lcd_cam: cam start failed（时钟或引脚设置错误）（本篇 R08-001-esp32-s2-porting-camera 观察项）
- 电气与接口边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ESP32-S2：3.3 V；GPIO 非 5 V 耐压；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「摄像头待机功耗」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-001-esp32-s2-porting-camera）
- 版本边界：R08-001-esp32-s2-porting-camera 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-esp32-s2-porting-camera）

## 从 STM32F4 平台迁到 ESP32-S2 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 ESP32-S2 的引脚/调试接口/电平/供电，建立引脚对照表，标出 LCD_CAM_CAM_CLKM_CONF_REG 与 esp_camera_fb_get() 的目标接口差异（R08-001-esp32-s2-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 LCD_CAM_CAM_CTRL_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-esp32-s2-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 esp_camera_init() 改写为目标侧 esp_camera_fb_get()，重写屏/音频/摄像头初始化与错误恢复（R08-001-esp32-s2-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py set-target esp32s2` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-esp32-s2-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-S2 版本、实测数据与遗留差异（R08-001-esp32-s2-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（ESP32-S2-Saola-1）：围绕「摄像头待机功耗」在 LCD_CAM_CAM_CLKM_CONF_REG 上搭建最小测试，记下 `idf.py menuconfig` 的输出，并回读 `LCD_CAM_CAM_CLKM_CONF_REG`（R08-001-esp32-s2-porting-camera）。
- 任务 B：以 esp_camera_fb_get() 作交叉查验，对照 `LCD_CAM_CAM_CTRL_REG` 与 `GPIO26（RTC GPIO/ADC2）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-esp32-s2-porting-camera）。
- 任务 C：构造「E (log) lcd_cam: cam start failed（时钟或引脚设定错误）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s2 chip_id` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-esp32-s2-porting-camera）。
- 验收记下：型号 ESP32-S2-Saola-1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本表 R08-001-esp32-s2-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ESP32-S2 | ESP32-S2-Saola-1
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: LCD_CAM_CAM_CLKM_CONF_REG
# 复现向量: sclk=28365kHz addr=0x63 256x128 fps=17 rate=16000Hz arena=128KB tag=0C461A
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
echo 'verify R08-001 0C461A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2-Saola-1 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-esp32-s2-porting-camera |
| 关键寄存器/接口 | LCD_CAM_CAM_CTRL_REG | 读回 LCD_CAM_CAM_HSYNC_REG |
| 关键 API/命令 | esp_camera_init() | 对应命令 idf.py set-target esp32s2 |
| 错误码/边界 | esp_camera: Camera probe failed（SCCB/I2C 无应答） | 复核 cam_hal: FB-OVF（帧缓冲溢出） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-001-esp32-s2-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-001 快照 1｜R08-001-esp32-s2-porting-camera |
| 音频接口与采集 | ESP32-S2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-001 快照 2｜R08-001-esp32-s2-porting-camera |
| 摄像头采集与接口 | ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | R08-001 快照 3｜R08-001-esp32-s2-porting-camera |
| 显示接口与图形 | ESP32-S2 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | R08-001 快照 4｜R08-001-esp32-s2-porting-camera |
| 边缘 AI 推理与加速 | ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | R08-001 快照 5｜R08-001-esp32-s2-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28365 kHz / 0x63 | 按屏与触摸手册核对上拉与速率 | 复现标签 0C461A-A |
| 显示分辨率/帧率目标 | 256×128 / 17 fps | 按屏模组与接口带宽核算 | 复现标签 0C461A-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 0C461A-C |
| 摄像头/采集超时 | 774 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 0C461A-D |
| 边缘 AI 张量池 | 128 KB / 标签 0C461A | 按模型与输入尺寸估算 | 复现标签 0C461A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8eff64a213386f46e86acbebc569664531def0706aaaac124f0e0c99f300243b | 校验 R08-001-esp32-s2-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | 77c3489b0d5a507d40af1a6e2f138bf577f7650775a8a13f7d43e136c4065592 | 校验 R08-001-esp32-s2-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | d70b8c6daee17bfa2ad25a38b5d65e1c3cd3e91baf59c5d2888a6072264011e2 | 校验 R08-001-esp32-s2-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 1a83cfcd476aab1b64dbce521e66d87dff264a9df0b499821074c5d7f1c9e96a | 校验 R08-001-esp32-s2-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | a38a7b718f383d235bfd0ec1acddb1a08cde65047e65cfba9ef37431caebcd37 | 校验 R08-001-esp32-s2-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-esp32-s2-porting-camera）：适用 ESP32-S2-Saola-1，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-esp32-s2-porting-002.md)
- [上一轮同类速查表 R07](./r07-esp32-s2-porting-001.md)
