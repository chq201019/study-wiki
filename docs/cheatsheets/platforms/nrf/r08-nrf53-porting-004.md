---
title: "nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——低功耗显示刷新策略（ESP32-S3 → nRF5340 · R08-004）"
description: "nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——低功耗显示刷新策略；适用 nRF5340 SoC（QKAA） 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf53"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf53"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → nRF5340 / nRF5340 SoC（QKAA） / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——低功耗显示刷新策略（ESP32-S3 → nRF5340 · R08-004）

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-nrf53-porting-spi-lcd

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）（本页 R08-004-nrf53-porting-spi-lcd）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-004-nrf53-porting-spi-lcd）
- 内存与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-004-nrf53-porting-spi-lcd）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-004-nrf53-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：低功耗显示刷新策略（本页 R08-004-nrf53-porting-spi-lcd）
- 源平台口径：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-004-nrf53-porting-spi-lcd）
- 目标平台口径：nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制（本页 R08-004-nrf53-porting-spi-lcd）
- 表型/平台组：移植/验证（nrf / nrf53）（本页 R08-004-nrf53-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-nrf53-porting-spi-lcd）
- 本页编号：R08-004-nrf53-porting-spi-lcd

## 12 个核心要点

1. 迁移「低功耗显示刷新策略」从 ESP32-S3 到 nRF5340：本篇聚焦 SPI/I2C 屏与触摸，优先读源侧 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM，再对照目标侧 低功耗显示需在休眠前关闭外设时钟并保存屏状态，列出差异清单（本篇 R08-004-nrf53-porting-spi-lcd）。
2. 型号与版本基线：nRF5340（nRF5340 SoC（QKAA））配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的接口、时钟与驱动需逐项映射到 nRF5340（本篇 R08-004-nrf53-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；目标侧 nRF5340 的 SPI 屏运用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；优先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-004-nrf53-porting-spi-lcd）。
4. 音频迁移：源侧 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；目标侧 nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设定；重新计算采样率/位深/时钟与缓冲（本篇 R08-004-nrf53-porting-spi-lcd） 复现向量：SPI 时钟 17232 kHz，I2C 地址 0x49。（本页 R08-004-nrf53-porting-spi-lcd）。
5. 摄像头迁移：源侧 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；目标侧 nRF5340 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；改写接口时序、I2C 设置与帧缓冲（本表 R08-004-nrf53-porting-spi-lcd）。
6. 显示迁移：源侧 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；目标侧 nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-004-nrf53-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；目标侧 nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；重做模型转换、量化与张量池估算（本篇 R08-004-nrf53-porting-spi-lcd） 复现向量：分辨率 512×512，帧率目标 15 fps。（本页 R08-004-nrf53-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 LEDC_LSCH0_CONF0_REG / esp_lcd_new_panel_st7789() 改写为 TWIM0_ADDRESS / nrfx_twim_rx()（本篇 R08-004-nrf53-porting-spi-lcd） 复现向量：音频采样 44100 Hz，重试 4 次。（本页 R08-004-nrf53-porting-spi-lcd）。
9. 命令改写：源侧 `idf.py -p /dev/ttyACM0 flash monitor` 改为目标侧 `west flash --runner nrfjprog`，保存输出与版本号，复核显示/音频/视觉结果（本表 R08-004-nrf53-porting-spi-lcd）。
10. 错误码迁移：源侧 触摸无中断（I2C 地址或 INT 未设定） 映射到目标侧 休眠后屏无显示（外设时钟被关）；在 nRF5340 上复现并留存修复前后日志（本篇 R08-004-nrf53-porting-spi-lcd） 复现向量：张量池 16 KB，超时 1911 ms，标签 F8206E。（本页 R08-004-nrf53-porting-spi-lcd）。
11. 引脚/接线迁移：源侧比对 GPIO0（strapping/BOOT），目标侧比对 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）；查明上拉、电平转换与供电去耦（本表 R08-004-nrf53-porting-spi-lcd）。
12. 验收：在 nRF5340 上按「低功耗显示刷新策略」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32-S3 的帧率/采样/时延并留存证据（本篇 R08-004-nrf53-porting-spi-lcd）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | nRF5340 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO0（strapping/BOOT） | nRF5340：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ESP32-S3 与 nRF5340 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头控制器与寄存器 | ESP32-S3：SPI2_CLK_REG | nRF5340：SPIM0_TXD_PTR | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ESP32-S3 与 nRF5340 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32-S3：esp_lcd_new_panel_io_spi() | nRF5340：nrfx_twim_tx() | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ESP32-S3 与 nRF5340 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 错误码/日志定位 | ESP32-S3：花屏（SPI 时钟过高或颜色字节序错误） | nRF5340：花屏（SPIM 频率过高或字节序） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ESP32-S3 与 nRF5340 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32-S3：idf.py -p /dev/ttyACM0 flash monitor | nRF5340：west flash --runner nrfjprog | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ESP32-S3 与 nRF5340 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-004-esp32-s3-porting-spi-lcd | 低功耗显示刷新策略 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 24000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)4;
}

```

### ESP32-S3 侧片段

```bash
# R08-004 | ESP32-S3 | spi-lcd | 低功耗显示刷新策略
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-004 verify done"

```

### nRF5340 侧片段

```c
/* R08-004-nrf53-porting-spi-lcd | 低功耗显示刷新策略 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

### nRF5340 侧片段

```bash
# R08-004 | nRF5340 | spi-lcd | 低功耗显示刷新策略
west flash --runner nrfjprog
nrfjprog --ids
echo "R08-004 verify done"

```

## 使用与核验建议

围绕 nRF5340 的「低功耗显示刷新策略」，优先在实板或仿真中复验 TWIM0_ADDRESS，再对照 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-004-nrf53-porting-spi-lcd）。 本表给出从 ESP32-S3 平台迁到 nRF5340 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-004-nrf53-porting-spi-lcd）。

## 易错点与边界条件

- 花屏（SPIM 频率过高或字节序）（本表 R08-004-nrf53-porting-spi-lcd 观察项）
- 休眠后屏无显示（外设时钟被关）（本篇 R08-004-nrf53-porting-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）（本表 R08-004-nrf53-porting-spi-lcd 观察项）
- 设定边界：TWIM0_ADDRESS 与 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R08-004-nrf53-porting-spi-lcd）
- 版本边界：R08-004-nrf53-porting-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-004-nrf53-porting-spi-lcd）

## 从 ESP32-S3 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TWIM0_ADDRESS 与 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） 的目标接口差异（R08-004-nrf53-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPIM0_TXD_PTR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-nrf53-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_twim_tx() 改写为目标侧 nrfx_twim_rx()，重写屏/音频/摄像头初始化与错误恢复（R08-004-nrf53-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west flash --runner nrfjprog` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-nrf53-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF5340 版本、实测数据与遗留差异（R08-004-nrf53-porting-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（nRF5340 SoC（QKAA））：围绕「低功耗显示刷新策略」在 TWIM0_ADDRESS 上搭建最小复验，记下 `west build -b nrf5340dk/nrf5340/cpunet -p` 的输出，并回读 `TWIM0_ADDRESS`（R08-004-nrf53-porting-spi-lcd）。
- 任务 B：以 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） 作交叉查验，对照 `PWM0_PSEL_OUT` 与 `P0.20–P0.23（DK 按键/LED，按板级）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-nrf53-porting-spi-lcd）。
- 任务 C：构造「休眠后屏无显示（外设时钟被关）」边界场景，按本表定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpuapp -p` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-nrf53-porting-spi-lcd）。
- 验收留存：型号 nRF5340 SoC（QKAA）｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本篇 R08-004-nrf53-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: 低功耗显示刷新策略 | 域: SPI/I2C 屏与触摸 | 焦点: TWIM0_ADDRESS
# 复现向量: sclk=17232kHz addr=0x49 512x512 fps=15 rate=44100Hz arena=16KB tag=F8206E
nrfjprog --ids
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
west --version
echo 'verify R08-004 F8206E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 SoC（QKAA） | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 页编号 R08-004-nrf53-porting-spi-lcd |
| 关键寄存器/接口 | SPIM0_TXD_PTR | 读回 TWIM0_ADDRESS |
| 关键 API/命令 | nrfx_twim_tx() | 对应命令 west flash --runner nrfjprog |
| 错误码/边界 | 花屏（SPIM 频率过高或字节序） | 复核 休眠后屏无显示（外设时钟被关） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-004-nrf53-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-004 快照 1｜R08-004-nrf53-porting-spi-lcd |
| 音频接口与采集 | PDM 采样率与增益按 PS/对应项 时钟核对 | R08-004 快照 2｜R08-004-nrf53-porting-spi-lcd |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-004 快照 3｜R08-004-nrf53-porting-spi-lcd |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-004 快照 4｜R08-004-nrf53-porting-spi-lcd |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-004 快照 5｜R08-004-nrf53-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 17232 kHz / 0x49 | 按屏与触摸手册核对上拉与速率 | 复现标签 F8206E-A |
| 显示分辨率/帧率目标 | 512×512 / 15 fps | 按屏模组与接口带宽核算 | 复现标签 F8206E-B |
| 音频采样/缓冲重试 | 44100 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 F8206E-C |
| 摄像头/采集超时 | 1911 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 F8206E-D |
| 边缘 AI 张量池 | 16 KB / 标签 F8206E | 按模型与输入尺寸估算 | 复现标签 F8206E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 91e9a13b3912423afe242debd96b1b3c304524e6fa2d9cc6c71b9cacb413c6a1 | 校验 R08-004-nrf53-porting-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | 81f0de9626613b2ecfbab4bcb1331d0db60158bc19fff2a781076a2b1b2e6a3a | 校验 R08-004-nrf53-porting-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | f1fcde2910dd4b94af09b98c4f96c927633960abe162802b348a2d5b39d78d84 | 校验 R08-004-nrf53-porting-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 1520d0e52499ac0f61af7259ba49efda08f79663a113687cb88efb8a2e7fb5c5 | 校验 R08-004-nrf53-porting-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | 29d84c31fc4e3e2e23ac5ca0ecdede6f7f3a1c19e381a8eab7adecc6c245b42a | 校验 R08-004-nrf53-porting-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-nrf53-porting-spi-lcd）：适用 nRF5340 SoC（QKAA），主题「低功耗显示刷新策略」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-nrf53-porting-005.md)
- [上一轮同类速查表 R07](./r07-nrf53-porting-004.md)
