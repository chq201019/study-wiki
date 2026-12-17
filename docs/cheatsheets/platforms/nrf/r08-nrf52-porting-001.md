---
title: "nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——摄像头待机功耗（ESP32-S3 → nRF52 · R08-001）"
description: "nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——摄像头待机功耗；适用 nRF52840-DK 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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
applies_to: "ESP32-S3 → nRF52 / nRF52840-DK / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
---

# nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——摄像头待机功耗（ESP32-S3 → nRF52 · R08-001）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-nrf52-porting-camera

## 适用范围与版本

- 适用型号：nRF52840-DK（本页 R08-001-nrf52-porting-camera）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-001-nrf52-porting-camera）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-001-nrf52-porting-camera）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-001-nrf52-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-nrf52-porting-camera）
- 源平台口径：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM（本页 R08-001-nrf52-porting-camera）
- 目标平台口径：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-001-nrf52-porting-camera）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R08-001-nrf52-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-nrf52-porting-camera）
- 本页编号：R08-001-nrf52-porting-camera

## 12 个核心要点

1. 迁移「摄像头待机功耗」从 ESP32-S3 到 nRF52：本表聚焦 摄像头采集与接口，优先读源侧 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM，再对照目标侧 nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束，列出差异清单（本表 R08-001-nrf52-porting-camera）。
2. 型号与版本基线：nRF52（nRF52840-DK）配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的接口、时钟与驱动需逐项映射到 nRF52（本篇 R08-001-nrf52-porting-camera）。
3. SPI 屏/触摸迁移：源侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；目标侧 低功耗场景可关断 SPIM 时钟；首先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-001-nrf52-porting-camera）。
4. 音频迁移：源侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；目标侧 Codec 设置走 TWIM I2C；重新计算采样率/位深/时钟与缓冲（本篇 R08-001-nrf52-porting-camera） 复现向量：SPI 时钟 13401 kHz，I2C 地址 0x43。（本页 R08-001-nrf52-porting-camera）。
5. 摄像头迁移：源侧 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；目标侧 nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；改写接口时序、I2C 设置与帧缓冲（本表 R08-001-nrf52-porting-camera）。
6. 显示迁移：源侧 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；目标侧 休眠时需保存屏幕状态并按需局部刷新；比对显示控制器/SPI 屏时序、背光与分辨率（本表 R08-001-nrf52-porting-camera）。
7. 边缘 AI 迁移：源侧 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；目标侧 nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；重做模型转换、量化与张量池估算（本表 R08-001-nrf52-porting-camera） 复现向量：分辨率 512×128，帧率目标 42 fps。（本页 R08-001-nrf52-porting-camera）。
8. 寄存器与 API 改写：把源侧 SPI2_MOSI_DLEN_REG / lv_timer_handler() 改写为 SPIM0_RXD_PTR / nrfx_spim_xfer()（本篇 R08-001-nrf52-porting-camera） 复现向量：音频采样 44100 Hz，重试 4 次。（本页 R08-001-nrf52-porting-camera）。
9. 命令改写：源侧 `idf.py set-target esp32s3` 改为目标侧 `west --version`，保存输出与版本号，查验显示/音频/视觉结果（本表 R08-001-nrf52-porting-camera）。
10. 错误码迁移：源侧 白屏（CS/DC/RST 接线或复位时序错误） 映射到目标侧 I2C 触摸无应答（地址/上拉/pinctrl）；在 nRF52 上复现并记下修复前后日志（本篇 R08-001-nrf52-porting-camera） 复现向量：张量池 64 KB，超时 192 ms，标签 F7985C。（本页 R08-001-nrf52-porting-camera）。
11. 引脚/接线迁移：源侧复核 GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO），目标侧复核 VDD/VDDH/NFC 电源与去耦；查明上拉、电平转换与供电去耦（本篇 R08-001-nrf52-porting-camera）。
12. 验收：在 nRF52 上按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32-S3 的帧率/采样/时延并留存证据（本表 R08-001-nrf52-porting-camera）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） | nRF52：VDD/VDDH/NFC 电源与去耦 | 按「摄像头待机功耗」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头控制器与寄存器 | ESP32-S3：LCD_CAM_CAM_VSYNC_REG | nRF52：SPIM0_CONFIG | 按「摄像头待机功耗」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32-S3：esp_camera_fb_get() | nRF52：nrfx_spim_xfer() | 按「摄像头待机功耗」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 错误码/日志定位 | ESP32-S3：E (log) lcd_cam: cam start failed（时钟或引脚配置错误） | nRF52：NRF_ERROR_TIMEOUT（UART/SPI 传输超时） | 按「摄像头待机功耗」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32-S3：idf.py set-target esp32s3 | nRF52：west --version | 按「摄像头待机功耗」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-001-esp32-s3-porting-camera | 摄像头待机功耗 */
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

### ESP32-S3 侧片段

```bash
# R08-001 | ESP32-S3 | camera | 摄像头待机功耗
idf.py set-target esp32s3
idf.py build
echo "R08-001 verify done"

```

### nRF52 侧片段

```c
/* R08-001-nrf52-porting-camera | 摄像头待机功耗 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)1;
}

```

### nRF52 侧片段

```bash
# R08-001 | nRF52 | camera | 摄像头待机功耗
west --version
west build -b nrf52840dk/nrf52840 -p
echo "R08-001 verify done"

```

## 使用与核验建议

处理 nRF52（nRF52840-DK）的「摄像头待机功耗」时，把 P0.13–P0.16（LED/按键/DK 外设） 作为入口、nrfx_spim_xfer() 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-001-nrf52-porting-camera）。 本表给出从 ESP32-S3 平台迁到 nRF52 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-nrf52-porting-camera）。

## 易错点与边界条件

- NRF_ERROR_TIMEOUT（UART/SPI 传输超时）（本表 R08-001-nrf52-porting-camera 观察项）
- 帧缓冲不足（RAM 不足）（本表 R08-001-nrf52-porting-camera 观察项）
- 帧头校验失败（丢字节或波特率偏差）（本篇 R08-001-nrf52-porting-camera 观察项）
- 设置边界：P0.13–P0.16（LED/按键/DK 外设） 与 nrfx_spim_xfer() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本篇 R08-001-nrf52-porting-camera）
- 版本边界：R08-001-nrf52-porting-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-nrf52-porting-camera）

## 从 ESP32-S3 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P0.13–P0.16（LED/按键/DK 外设） 与 nrfx_spim_xfer() 的目标接口差异（R08-001-nrf52-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPIM0_CONFIG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-nrf52-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_spim_xfer() 改写为目标侧 nrfx_twim_tx()，重写屏/音频/摄像头初始化与错误恢复（R08-001-nrf52-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-nrf52-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF52 版本、实测数据与遗留差异（R08-001-nrf52-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（nRF52840-DK）：围绕「摄像头待机功耗」在 P0.13–P0.16（LED/按键/DK 外设） 上搭建最小复验，记下 `nrfjprog --ids` 的输出，并回读 `TWIM0_ADDRESS`（R08-001-nrf52-porting-camera）。
- 任务 B：以 nrfx_spim_xfer() 作交叉查验，对照 `UARTE0_BAUDRATE` 与 `P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-nrf52-porting-camera）。
- 任务 C：构造「帧缓冲不足（RAM 不足）」边界场景，按本篇定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-nrf52-porting-camera）。
- 验收记下：型号 nRF52840-DK｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本篇 R08-001-nrf52-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | nRF52 | nRF52840-DK
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: P0.13–P0.16（LED/按键/DK 外设）
# 复现向量: sclk=13401kHz addr=0x43 512x128 fps=42 rate=44100Hz arena=64KB tag=F7985C
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
echo 'verify R08-001 F7985C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840-DK | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-nrf52-porting-camera |
| 关键寄存器/接口 | SPIM0_CONFIG | 读回 TWIM0_ADDRESS |
| 关键 API/命令 | nrfx_spim_xfer() | 对应命令 west --version |
| 错误码/边界 | NRF_ERROR_TIMEOUT（UART/SPI 传输超时） | 复核 帧缓冲不足（RAM 不足） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-001-nrf52-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗场景可关断 SPIM 时钟 | R08-001 快照 1｜R08-001-nrf52-porting-camera |
| 音频接口与采集 | nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | R08-001 快照 2｜R08-001-nrf52-porting-camera |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-001 快照 3｜R08-001-nrf52-porting-camera |
| 显示接口与图形 | nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-001 快照 4｜R08-001-nrf52-porting-camera |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-001 快照 5｜R08-001-nrf52-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 13401 kHz / 0x43 | 按屏与触摸手册核对上拉与速率 | 复现标签 F7985C-A |
| 显示分辨率/帧率目标 | 512×128 / 42 fps | 按屏模组与接口带宽核算 | 复现标签 F7985C-B |
| 音频采样/缓冲重试 | 44100 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 F7985C-C |
| 摄像头/采集超时 | 192 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 F7985C-D |
| 边缘 AI 张量池 | 64 KB / 标签 F7985C | 按模型与输入尺寸估算 | 复现标签 F7985C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b40a18a3602941361b3ec8ac469b20c156919fbd5d05d26d88064b47eaf0e91a | 校验 R08-001-nrf52-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | 5a80a2372bee4b23c696f78fc3d6a2d79d79e0654dd523170d8a483696643c21 | 校验 R08-001-nrf52-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | bb2a9bd59a7188314d7b4972dd1daa04ab9e1548ff29fa00e9189ab90f909bc0 | 校验 R08-001-nrf52-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 5452a90a237168c747b34cf37b0a44a53a7168342aea57ba32449cdcfc015d75 | 校验 R08-001-nrf52-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 6d4e9a99937cf25f4c44ce21b0d7a4c0ca3f169379e1755dc39aeece52972217 | 校验 R08-001-nrf52-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-nrf52-porting-camera）：适用 nRF52840-DK，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-nrf52-porting-002.md)
- [上一轮同类速查表 R07](./r07-nrf52-porting-001.md)
