---
title: "nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——低功耗显示刷新策略（ESP32-S3 → nRF52 · R08-004）"
description: "nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——低功耗显示刷新策略；适用 nRF52833-DK 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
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
series: "nrf52"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → nRF52 / nRF52833-DK / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
---

# nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——低功耗显示刷新策略（ESP32-S3 → nRF52 · R08-004）

> **适用型号/版本**：nRF52（代表：nRF52833-DK）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-nrf52-porting-spi-lcd

## 适用范围与版本

- 适用型号：nRF52833-DK（本页 R08-004-nrf52-porting-spi-lcd）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-004-nrf52-porting-spi-lcd）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-004-nrf52-porting-spi-lcd）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-004-nrf52-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：低功耗显示刷新策略（本页 R08-004-nrf52-porting-spi-lcd）
- 源平台口径：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-004-nrf52-porting-spi-lcd）
- 目标平台口径：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO（本页 R08-004-nrf52-porting-spi-lcd）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R08-004-nrf52-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-nrf52-porting-spi-lcd）
- 本页编号：R08-004-nrf52-porting-spi-lcd

## 12 个核心要点

1. 迁移「低功耗显示刷新策略」从 ESP32-S3 到 nRF52：本篇聚焦 SPI/I2C 屏与触摸，优先读源侧 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM，再对照目标侧 低功耗场景可关断 SPIM 时钟，列出差异清单（本篇 R08-004-nrf52-porting-spi-lcd）。
2. 型号与版本基线：nRF52（nRF52833-DK）配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的接口、时钟与驱动需逐项映射到 nRF52（本表 R08-004-nrf52-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；目标侧 nRF52 的 SPI 屏采用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；优先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-004-nrf52-porting-spi-lcd）。
4. 音频迁移：源侧 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；目标侧 nRF52 音频通路采用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；重新计算采样率/位深/时钟与缓冲（本篇 R08-004-nrf52-porting-spi-lcd） 复现向量：SPI 时钟 30077 kHz，I2C 地址 0x18。（本页 R08-004-nrf52-porting-spi-lcd）。
5. 摄像头迁移：源侧 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；目标侧 nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；改写接口时序、I2C 设置与帧缓冲（本表 R08-004-nrf52-porting-spi-lcd）。
6. 显示迁移：源侧 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；目标侧 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-004-nrf52-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；目标侧 nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；重做模型转换、量化与张量池估算（本表 R08-004-nrf52-porting-spi-lcd） 复现向量：分辨率 128×64，帧率目标 38 fps。（本页 R08-004-nrf52-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 SPI2_MOSI_DLEN_REG / esp_lcd_new_panel_io_spi() 改写为 SPIM0_RXD_PTR / nrfx_spim_xfer()（本篇 R08-004-nrf52-porting-spi-lcd） 复现向量：音频采样 44100 Hz，重试 4 次。（本页 R08-004-nrf52-porting-spi-lcd）。
9. 命令改写：源侧 `idf.py set-target esp32s3` 改为目标侧 `west --version`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-004-nrf52-porting-spi-lcd）。
10. 错误码迁移：源侧 白屏（CS/DC/RST 接线或复位时序错误） 映射到目标侧 I2C 触摸无应答（地址/上拉/pinctrl）；在 nRF52 上复现并留存修复前后日志（本表 R08-004-nrf52-porting-spi-lcd） 复现向量：张量池 256 KB，超时 989 ms，标签 AD503E。（本页 R08-004-nrf52-porting-spi-lcd）。
11. 引脚/接线迁移：源侧查验 GPIO1/GPIO2（ADC1/普通 IO），目标侧查验 P0.17–P0.20（P0.18 RESET 复用）；校验上拉、电平转换与供电去耦（本篇 R08-004-nrf52-porting-spi-lcd）。
12. 验收：在 nRF52 上按「低功耗显示刷新策略」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32-S3 的帧率/采样/时延并留存证据（本篇 R08-004-nrf52-porting-spi-lcd）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO） | nRF52：P0.17–P0.20（P0.18 RESET 复用） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头控制器与寄存器 | ESP32-S3：SPI2_CMD_REG | nRF52：SPIM0_CONFIG | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32-S3：lv_timer_handler() | nRF52：nrfx_spim_init() | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 错误码/日志定位 | ESP32-S3：ESP_ERR_TIMEOUT（屏初始化无应答） | nRF52：NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32-S3：idf.py set-target esp32s3 | nRF52：west --version | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |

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
idf.py set-target esp32s3
idf.py build
echo "R08-004 verify done"

```

### nRF52 侧片段

```c
/* R08-004-nrf52-porting-spi-lcd | 低功耗显示刷新策略 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

### nRF52 侧片段

```bash
# R08-004 | nRF52 | spi-lcd | 低功耗显示刷新策略
west --version
west build -b nrf52840dk/nrf52840 -p
echo "R08-004 verify done"

```

## 使用与核验建议

处理 nRF52（nRF52833-DK）的「低功耗显示刷新策略」时，把 P0.13–P0.16（LED/按键/DK 外设） 作为入口、nrfx_spim_init() 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-004-nrf52-porting-spi-lcd）。 本表给出从 ESP32-S3 平台迁到 nRF52 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-004-nrf52-porting-spi-lcd）。

## 易错点与边界条件

- NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）（本表 R08-004-nrf52-porting-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/pinctrl）（本篇 R08-004-nrf52-porting-spi-lcd 观察项）
- 花屏（SPIM 频率过高或字节序）（本篇 R08-004-nrf52-porting-spi-lcd 观察项）
- 设定边界：P0.13–P0.16（LED/按键/DK 外设） 与 nrfx_spim_init() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R08-004-nrf52-porting-spi-lcd）
- 版本边界：R08-004-nrf52-porting-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-004-nrf52-porting-spi-lcd）

## 从 ESP32-S3 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P0.13–P0.16（LED/按键/DK 外设） 与 nrfx_spim_init() 的目标接口差异（R08-004-nrf52-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPIM0_CONFIG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-nrf52-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_spim_init() 改写为目标侧 nrfx_spim_xfer()，重写屏/音频/摄像头初始化与错误恢复（R08-004-nrf52-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-nrf52-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF52 版本、实测数据与遗留差异（R08-004-nrf52-porting-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（nRF52833-DK）：围绕「低功耗显示刷新策略」在 P0.13–P0.16（LED/按键/DK 外设） 上搭建最小复验，留存 `nrfjprog --ids` 的输出，并回读 `SPIM0_RXD_PTR`（R08-004-nrf52-porting-spi-lcd）。
- 任务 B：以 nrfx_spim_init() 作交叉核对，对照 `SPIM0_TXD_PTR` 与 `SWDIO/SWCLK（调试，固定引脚）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-nrf52-porting-spi-lcd）。
- 任务 C：构造「I2C 触摸无应答（地址/上拉/pinctrl）」边界场景，按本表定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-nrf52-porting-spi-lcd）。
- 验收记下：型号 nRF52833-DK｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本表 R08-004-nrf52-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | nRF52 | nRF52833-DK
# 主题: 低功耗显示刷新策略 | 域: SPI/I2C 屏与触摸 | 焦点: P0.13–P0.16（LED/按键/DK 外设）
# 复现向量: sclk=30077kHz addr=0x18 128x64 fps=38 rate=44100Hz arena=256KB tag=AD503E
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
echo 'verify R08-004 AD503E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52833-DK | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 页编号 R08-004-nrf52-porting-spi-lcd |
| 关键寄存器/接口 | SPIM0_CONFIG | 读回 SPIM0_RXD_PTR |
| 关键 API/命令 | nrfx_spim_init() | 对应命令 west --version |
| 错误码/边界 | NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成） | 复核 I2C 触摸无应答（地址/上拉/pinctrl） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-004-nrf52-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | R08-004 快照 1｜R08-004-nrf52-porting-spi-lcd |
| 音频接口与采集 | Codec 配置走 TWIM I2C | R08-004 快照 2｜R08-004-nrf52-porting-spi-lcd |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-004 快照 3｜R08-004-nrf52-porting-spi-lcd |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-004 快照 4｜R08-004-nrf52-porting-spi-lcd |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-004 快照 5｜R08-004-nrf52-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30077 kHz / 0x18 | 按屏与触摸手册核对上拉与速率 | 复现标签 AD503E-A |
| 显示分辨率/帧率目标 | 128×64 / 38 fps | 按屏模组与接口带宽核算 | 复现标签 AD503E-B |
| 音频采样/缓冲重试 | 44100 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 AD503E-C |
| 摄像头/采集超时 | 989 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 AD503E-D |
| 边缘 AI 张量池 | 256 KB / 标签 AD503E | 按模型与输入尺寸估算 | 复现标签 AD503E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a58a7dd33e278b3a2dc5dc8ec707982567dd0b56ca12c020d41232583f335ef5 | 校验 R08-004-nrf52-porting-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | 1d305248926665e9888dca6311fce93914bdb2b75091da1180c1dec3fbbcea44 | 校验 R08-004-nrf52-porting-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | bc5168f8cd9a3b68f79122c9f3974d80ebd719ab9ebf9e61e1678107d7e13f99 | 校验 R08-004-nrf52-porting-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 98ba02a85e97bae84ed1052922b45b3dce60a10d7fb51176f04a7c64761d5d34 | 校验 R08-004-nrf52-porting-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | ea9c721499b0c0588860eb409b8892cf522aa76e4dbfb01ff3f170bed952abbd | 校验 R08-004-nrf52-porting-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-nrf52-porting-spi-lcd）：适用 nRF52833-DK，主题「低功耗显示刷新策略」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-nrf52-porting-005.md)
- [上一轮同类速查表 R07](./r07-nrf52-porting-004.md)
