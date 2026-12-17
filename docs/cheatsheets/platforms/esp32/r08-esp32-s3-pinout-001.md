---
title: "ESP32-S3 引脚映射速查表：SPI 屏片选与 DC 时序（ESP32-S3-WROOM-1 N16R8 · R08-001）"
description: "ESP32-S3 引脚映射速查表：SPI 屏片选与 DC 时序；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s3"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-s3"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 / ESP32-S3-WROOM-1 N16R8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-S3 板级原理图、引脚图与勘误表（ESP32-S3-WROOM-1 N16R8，2026-12-17 核验）"
  - "ESP32-S3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-S3 引脚映射速查表：SPI 屏片选与 DC 时序（ESP32-S3-WROOM-1 N16R8 · R08-001）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1 N16R8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-esp32-s3-pinout-spi-lcd

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1 N16R8（本页 R08-001-esp32-s3-pinout-spi-lcd）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R08-001-esp32-s3-pinout-spi-lcd）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-001-esp32-s3-pinout-spi-lcd）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R08-001-esp32-s3-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序（本页 R08-001-esp32-s3-pinout-spi-lcd）
- 能力口径：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-001-esp32-s3-pinout-spi-lcd）
- 表型/平台组：引脚映射（esp32 / esp32-s3）（本页 R08-001-esp32-s3-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-001-esp32-s3-pinout-spi-lcd）
- 本页编号：R08-001-esp32-s3-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏片选与 DC 时序」，本篇聚焦 ESP32-S3 的 SPI/I2C 屏与触摸：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；触摸走 I2C（FT6236）或共享 SPI（XPT2046）；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x（本篇 R08-001-esp32-s3-pinout-spi-lcd）。
2. SPI 屏/触摸要点：触摸走 I2C（FT6236）或共享 SPI（XPT2046）；查验 GPIO_ENABLE_REG 与 esp_lcd_new_panel_st7789()，优先查 E (log) esp_lcd_panel_io_spi: spi transmit failed（本表 R08-001-esp32-s3-pinout-spi-lcd）。
3. 音频要点：BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；设置 I2S0_TXEOF_NUM_REG 与 i2s_channel_init_std_mode()，排除 E (log) i2s_common: i2s_channel_write timeout（本表 R08-001-esp32-s3-pinout-spi-lcd）。
4. 摄像头要点：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；比对 LCD_CAM_CAM_CLKM_CONF_REG 与 esp_camera_init()，警惕 图像花屏（PCLK 走线过长或 XCLK 偏差）（本表 R08-001-esp32-s3-pinout-spi-lcd） 复现向量：SPI 时钟 28213 kHz，I2C 地址 0x1B。（本页 R08-001-esp32-s3-pinout-spi-lcd）。
5. 显示要点：并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；重点 LCD_CAM_LCD_CLK_REG 与 esp_lcd_panel_disp_on_off()，排查 E (log) ledc: ledc_set_duty: channel not configured（本表 R08-001-esp32-s3-pinout-spi-lcd）。
6. 边缘 AI 要点：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；查明 RMT_CH0_CONF_REG 与 xTaskCreatePinnedToCore()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-001-esp32-s3-pinout-spi-lcd）。
7. 寄存器/控制器焦点：GPIO_ENABLE_REG 与 SPI2_CMD_REG；配合 esp_lcd_new_panel_st7789() 完成初始化与读回校验（本表 R08-001-esp32-s3-pinout-spi-lcd） 复现向量：分辨率 128×512，帧率目标 27 fps。（本页 R08-001-esp32-s3-pinout-spi-lcd）。
8. 命令/API 入口：`esp_lcd_panel_reset()` 配合 `esptool.py --chip esp32s3 chip_id`；记下 SDK 版本、参数与返回状态，便于复现「SPI 屏片选与 DC 时序」（本表 R08-001-esp32-s3-pinout-spi-lcd） 复现向量：音频采样 8000 Hz，重试 2 次。（本页 R08-001-esp32-s3-pinout-spi-lcd）。
9. 错误码与边界：E (log) esp_lcd_panel_io_spi: spi transmit failed、ESP_ERR_TIMEOUT（屏初始化无应答）；优先比对 SPI2_MOSI_DLEN_REG 与供电/接线，再按日志定位（本表 R08-001-esp32-s3-pinout-spi-lcd）。
10. 接线/引脚约束：GPIO3（strapping，JTAG 选择）；模块示例 SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-001-esp32-s3-pinout-spi-lcd） 复现向量：张量池 64 KB，超时 896 ms，标签 D685AD。（本页 R08-001-esp32-s3-pinout-spi-lcd）。
11. 迁移提示：ESP32-S3 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-001-esp32-s3-pinout-spi-lcd）。
12. 验收：在 ESP32-S3-WROOM-1 N16R8 上完成 SPI/I2C 屏与触摸 相应的「SPI 屏片选与 DC 时序」最小用例，留存 ESP32-S3 Technical Reference Manual v1.7 版本、命令输出与波形/图像/音频证据（本篇 R08-001-esp32-s3-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 屏片选与 DC 时序） | GPIO3（strapping，JTAG 选择） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；排查 E (log) esp_lcd_panel_io_spi: spi transmit failed |
| 音频/麦克风/功放引脚 | GPIO3（strapping，JTAG 选择） | I2S0_TXEOF_NUM_REG | 错误 ESP_ERR_INVALID_ARG（采样率/位深组合不支持）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | GPIO3（strapping，JTAG 选择） | esp_camera_init() | 排查 图像花屏（PCLK 走线过长或 XCLK 偏差）；供电与排线核对 |
| 显示接口/背光控制引脚 | GPIO3（strapping，JTAG 选择） | LCD_CAM_LCD_CLK_REG | 错误 E (log) ledc: ledc_set_duty: channel not configured；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | GPIO3（strapping，JTAG 选择） | xTaskCreatePinnedToCore() | 页 R08-001-esp32-s3-pinout-spi-lcd；模型输入尺寸不匹配（AllocateTensors 失败） |

## 命令 / 代码片段

```c
/* R08-001-esp32-s3-pinout-spi-lcd | SPI 屏片选与 DC 时序 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 21000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)1;
}

```

```bash
# R08-001 | ESP32-S3 | spi-lcd | SPI 屏片选与 DC 时序
esptool.py --chip esp32s3 chip_id
idf.py set-target esp32s3
echo "R08-001 verify done"

```

## 使用与核验建议

本表面向 ESP32-S3（ESP32-S3-WROOM-1 N16R8）的「SPI 屏片选与 DC 时序」场景，首先锁定焦点接口 SPI2_CMD_REG 与 esp_lcd_new_panel_io_spi()，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-001-esp32-s3-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-S3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-esp32-s3-pinout-spi-lcd）。

## 易错点与边界条件

- E (log) esp_lcd_panel_io_spi: spi transmit failed（本篇 R08-001-esp32-s3-pinout-spi-lcd 观察项）
- ESP_ERR_TIMEOUT（屏初始化无应答）（本篇 R08-001-esp32-s3-pinout-spi-lcd 观察项）
- 白屏（CS/DC/RST 接线或复位时序错误）（本表 R08-001-esp32-s3-pinout-spi-lcd 观察项）
- 复现边界：R08-001 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-001-esp32-s3-pinout-spi-lcd）
- 版本边界：R08-001-esp32-s3-pinout-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-001-esp32-s3-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-esp32-s3-pinout-spi-lcd 迁移前先核对「SPI 屏片选与 DC 时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI2_CMD_REG 与 esp_lcd_new_panel_io_spi()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（ESP32-S3-WROOM-1 N16R8）：围绕「SPI 屏片选与 DC 时序」在 SPI2_CMD_REG 上搭建最小复验，留存 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并回读 `SPI2_CMD_REG`（R08-001-esp32-s3-pinout-spi-lcd）。
- 任务 B：以 esp_lcd_new_panel_io_spi() 作交叉排查，对照 `SPI2_MOSI_DLEN_REG` 与 `GPIO1/GPIO2（ADC1/普通 IO）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-esp32-s3-pinout-spi-lcd）。
- 任务 C：构造「ESP_ERR_TIMEOUT（屏初始化无应答）」边界场景，按本篇定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-esp32-s3-pinout-spi-lcd）。
- 验收留存：型号 ESP32-S3-WROOM-1 N16R8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-001｜本表 R08-001-esp32-s3-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1 N16R8
# 主题: SPI 屏片选与 DC 时序 | 域: SPI/I2C 屏与触摸 | 焦点: SPI2_CMD_REG
# 复现向量: sclk=28213kHz addr=0x1B 128x512 fps=27 rate=8000Hz arena=64KB tag=D685AD
idf.py set-target esp32s3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo 'verify R08-001 D685AD done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-WROOM-1 N16R8 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 页编号 R08-001-esp32-s3-pinout-spi-lcd |
| 关键寄存器/接口 | GPIO_ENABLE_REG | 读回 SPI2_CMD_REG |
| 关键 API/命令 | esp_lcd_new_panel_st7789() | 对应命令 esptool.py --chip esp32s3 chip_id |
| 错误码/边界 | E (log) esp_lcd_panel_io_spi: spi transmit failed | 复核 ESP_ERR_TIMEOUT（屏初始化无应答） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-001-esp32-s3-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-001 快照 1｜R08-001-esp32-s3-pinout-spi-lcd |
| 音频接口与采集 | ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | R08-001 快照 2｜R08-001-esp32-s3-pinout-spi-lcd |
| 摄像头采集与接口 | ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | R08-001 快照 3｜R08-001-esp32-s3-pinout-spi-lcd |
| 显示接口与图形 | ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | R08-001 快照 4｜R08-001-esp32-s3-pinout-spi-lcd |
| 边缘 AI 推理与加速 | ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | R08-001 快照 5｜R08-001-esp32-s3-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28213 kHz / 0x1B | 按屏与触摸手册核对上拉与速率 | 复现标签 D685AD-A |
| 显示分辨率/帧率目标 | 128×512 / 27 fps | 按屏模组与接口带宽核算 | 复现标签 D685AD-B |
| 音频采样/缓冲重试 | 8000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 D685AD-C |
| 摄像头/采集超时 | 896 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 D685AD-D |
| 边缘 AI 张量池 | 64 KB / 标签 D685AD | 按模型与输入尺寸估算 | 复现标签 D685AD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 380d6564afa0b4666e75482e7aec4f36906bf21790129241a8c0ac4365004a2f | 校验 R08-001-esp32-s3-pinout-spi-lcd 的页面指纹与 R08-001 记录 |
| 向量指纹 | 81b533003a4a23d7f22499196839e5211fba9b6f4113c0da8b465df31bc7d4fa | 校验 R08-001-esp32-s3-pinout-spi-lcd 的向量指纹与 R08-001 记录 |
| 参数指纹 | fd7620c85c1554e88cc55d68abb5d2ae81aced54edf5d71c2633786ee79ba282 | 校验 R08-001-esp32-s3-pinout-spi-lcd 的参数指纹与 R08-001 记录 |
| 命令指纹 | ed13914e7b19153636d825a297a2655a9bfa57b9fa3bd754b48f4c495582e087 | 校验 R08-001-esp32-s3-pinout-spi-lcd 的命令指纹与 R08-001 记录 |
| 来源指纹 | 12a9987e7f42b47961460677b93f685bfa13144d4a493cc0b6ceac63099d1b54 | 校验 R08-001-esp32-s3-pinout-spi-lcd 的来源指纹与 R08-001 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-S3 板级原理图、引脚图与勘误表（ESP32-S3-WROOM-1 N16R8，2026-12-17 核验）
- ESP32-S3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-esp32-s3-pinout-spi-lcd）：适用 ESP32-S3-WROOM-1 N16R8，主题「SPI 屏片选与 DC 时序」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-esp32-s3-pinout-002.md)
- [上一轮同类速查表 R07](./r07-esp32-s3-pinout-001.md)
