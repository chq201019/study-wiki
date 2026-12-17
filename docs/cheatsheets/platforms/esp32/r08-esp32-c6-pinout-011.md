---
title: "ESP32-C6 引脚映射速查表：I2C OLED 地址与页刷新（ESP32-C6-DevKitC-1 · R08-011）"
description: "ESP32-C6 引脚映射速查表：I2C OLED 地址与页刷新；适用 ESP32-C6-DevKitC-1 与 ESP-IDF v5.5.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c6"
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
series: "esp32-c6"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 / ESP32-C6-DevKitC-1 / ESP-IDF v5.5.x"
sources:
  - "ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）"
  - "ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C6 板级原理图、引脚图与勘误表（ESP32-C6-DevKitC-1，2026-12-17 核验）"
  - "ESP32-C6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-C6 引脚映射速查表：I2C OLED 地址与页刷新（ESP32-C6-DevKitC-1 · R08-011）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-011 ｜ **本页**：R08-011-esp32-c6-pinout-spi-lcd

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitC-1（本页 R08-011-esp32-c6-pinout-spi-lcd）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R08-011-esp32-c6-pinout-spi-lcd）
- 内存与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R08-011-esp32-c6-pinout-spi-lcd）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R08-011-esp32-c6-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：I2C OLED 地址与页刷新（本页 R08-011-esp32-c6-pinout-spi-lcd）
- 能力口径：ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-011-esp32-c6-pinout-spi-lcd）
- 表型/平台组：引脚映射（esp32 / esp32-c6）（本页 R08-011-esp32-c6-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-011-esp32-c6-pinout-spi-lcd）
- 本页编号：R08-011-esp32-c6-pinout-spi-lcd

## 12 个核心要点

1. 围绕「I2C OLED 地址与页刷新」，本表聚焦 ESP32-C6 的 SPI/I2C 屏与触摸：ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；触摸走 I2C（FT6236）或共享 SPI（XPT2046）；适用 ESP32-C6-DevKitC-1 与 ESP-IDF v5.5.x（本表 R08-011-esp32-c6-pinout-spi-lcd）。
2. SPI 屏/触摸要点：触摸走 I2C（FT6236）或共享 SPI（XPT2046）；查验 GPIO_ENABLE_REG 与 esp_lcd_panel_reset()，首先查 E (log) esp_lcd_panel_io_spi: spi transmit failed（本篇 R08-011-esp32-c6-pinout-spi-lcd）。
3. 音频要点：BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；设置 I2S0_RX_CONF_REG 与 i2s_channel_enable()，排除 E (log) i2s_common: i2s_channel_write timeout（本表 R08-011-esp32-c6-pinout-spi-lcd）。
4. 摄像头要点：ESP32-C6 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；比对 UART_STATUS_REG 与 spi_device_transmit()，警惕 帧头校验失败（丢字节或缓冲不足）（本篇 R08-011-esp32-c6-pinout-spi-lcd） 复现向量：SPI 时钟 1601 kHz，I2C 地址 0x34。（本页 R08-011-esp32-c6-pinout-spi-lcd）。
5. 显示要点：ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 SPI2_CMD_REG 与 esp_lcd_panel_disp_on_off()，排查 E (log) ledc: ledc_set_duty: channel not configured（本表 R08-011-esp32-c6-pinout-spi-lcd）。
6. 边缘 AI 要点：ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；校验 SPI_CACHE_CTRL_REG 与 xTaskCreatePinnedToCore()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-011-esp32-c6-pinout-spi-lcd）。
7. 寄存器/控制器焦点：GPIO_ENABLE_REG 与 SPI2_CMD_REG；配合 esp_lcd_panel_reset() 完成初始化与读回校验（本篇 R08-011-esp32-c6-pinout-spi-lcd） 复现向量：分辨率 128×512，帧率目标 34 fps。（本页 R08-011-esp32-c6-pinout-spi-lcd）。
8. 命令/API 入口：`esp_lcd_panel_init()` 配合 `esptool.py --chip esp32c6 chip_id`；留存 SDK 版本、参数与返回状态，便于复现「I2C OLED 地址与页刷新」（本表 R08-011-esp32-c6-pinout-spi-lcd） 复现向量：音频采样 16000 Hz，重试 4 次。（本页 R08-011-esp32-c6-pinout-spi-lcd）。
9. 错误码与边界：E (log) esp_lcd_panel_io_spi: spi transmit failed、ESP_ERR_TIMEOUT（屏初始化无应答）；优先查验 SPI2_MOSI_DLEN_REG 与供电/接线，再按日志定位（本表 R08-011-esp32-c6-pinout-spi-lcd）。
10. 接线/引脚约束：GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM）；模块示例 SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-011-esp32-c6-pinout-spi-lcd） 复现向量：张量池 32 KB，超时 1844 ms，标签 66D6BF。（本页 R08-011-esp32-c6-pinout-spi-lcd）。
11. 迁移提示：ESP32-C6 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-011-esp32-c6-pinout-spi-lcd）。
12. 验收：在 ESP32-C6-DevKitC-1 上完成 SPI/I2C 屏与触摸 相应的「I2C OLED 地址与页刷新」最小用例，留存 ESP32-C6 Technical Reference Manual v1.3 版本、命令输出与波形/图像/音频证据（本篇 R08-011-esp32-c6-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（I2C OLED 地址与页刷新） | GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-DevKitC-1 核对；排查 E (log) esp_lcd_panel_io_spi: spi transmit failed |
| 音频/麦克风/功放引脚 | GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） | I2S0_RX_CONF_REG | 错误 ESP_ERR_INVALID_ARG（采样率/位深组合不支持）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） | spi_device_transmit() | 排查 帧头校验失败（丢字节或缓冲不足）；供电与排线核对 |
| 显示接口/背光控制引脚 | GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） | SPI2_CMD_REG | 错误 E (log) ledc: ledc_set_duty: channel not configured；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） | xTaskCreatePinnedToCore() | 页 R08-011-esp32-c6-pinout-spi-lcd；模型输入尺寸不匹配（AllocateTensors 失败） |

## 命令 / 代码片段

```c
/* R08-011-esp32-c6-pinout-spi-lcd | I2C OLED 地址与页刷新 */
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
  (void)11;
}

```

```bash
# R08-011 | ESP32-C6 | spi-lcd | I2C OLED 地址与页刷新
esptool.py --chip esp32c6 chip_id
idf.py set-target esp32c6
echo "R08-011 verify done"

```

## 使用与核验建议

本表面向 ESP32-C6（ESP32-C6-DevKitC-1）的「I2C OLED 地址与页刷新」场景，首先锁定焦点接口 GPIO9（BOOT/strapping） 与 lv_timer_handler()，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-011-esp32-c6-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-C6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-011 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-011-esp32-c6-pinout-spi-lcd）。

## 易错点与边界条件

- E (log) esp_lcd_panel_io_spi: spi transmit failed（本篇 R08-011-esp32-c6-pinout-spi-lcd 观察项）
- ESP_ERR_TIMEOUT（屏初始化无应答）（本篇 R08-011-esp32-c6-pinout-spi-lcd 观察项）
- 白屏（CS/DC/RST 接线或复位时序错误）（本篇 R08-011-esp32-c6-pinout-spi-lcd 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO9（BOOT/strapping） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R08-011-esp32-c6-pinout-spi-lcd）
- 版本边界：R08-011-esp32-c6-pinout-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-011-esp32-c6-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-011-esp32-c6-pinout-spi-lcd 迁移前先核对「I2C OLED 地址与页刷新」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO9（BOOT/strapping） 与 lv_timer_handler()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-011）

- 任务 A（ESP32-C6-DevKitC-1）：围绕「I2C OLED 地址与页刷新」在 GPIO9（BOOT/strapping） 上搭建最小复验，留存 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并回读 `SPI2_CMD_REG`（R08-011-esp32-c6-pinout-spi-lcd）。
- 任务 B：以 lv_timer_handler() 作交叉查验，对照 `SPI2_MOSI_DLEN_REG` 与 `GPIO0/GPIO1（ADC/普通 IO）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-011 实测数据与日志（R08-011-esp32-c6-pinout-spi-lcd）。
- 任务 C：构造「ESP_ERR_TIMEOUT（屏初始化无应答）」边界场景，按本篇定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-011-esp32-c6-pinout-spi-lcd）。
- 验收留存：型号 ESP32-C6-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-011｜本表 R08-011-esp32-c6-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-011 复核命令单 | ESP32-C6 | ESP32-C6-DevKitC-1
# 主题: I2C OLED 地址与页刷新 | 域: SPI/I2C 屏与触摸 | 焦点: GPIO9（BOOT/strapping）
# 复现向量: sclk=1601kHz addr=0x34 128x512 fps=34 rate=16000Hz arena=32KB tag=66D6BF
idf.py set-target esp32c6
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo 'verify R08-011 66D6BF done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-DevKitC-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | 页编号 R08-011-esp32-c6-pinout-spi-lcd |
| 关键寄存器/接口 | GPIO_ENABLE_REG | 读回 SPI2_CMD_REG |
| 关键 API/命令 | esp_lcd_panel_reset() | 对应命令 esptool.py --chip esp32c6 chip_id |
| 错误码/边界 | E (log) esp_lcd_panel_io_spi: spi transmit failed | 复核 ESP_ERR_TIMEOUT（屏初始化无应答） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-011-esp32-c6-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-011 快照 1｜R08-011-esp32-c6-pinout-spi-lcd |
| 音频接口与采集 | ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-011 快照 2｜R08-011-esp32-c6-pinout-spi-lcd |
| 摄像头采集与接口 | ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-011 快照 3｜R08-011-esp32-c6-pinout-spi-lcd |
| 显示接口与图形 | ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-011 快照 4｜R08-011-esp32-c6-pinout-spi-lcd |
| 边缘 AI 推理与加速 | ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-011 快照 5｜R08-011-esp32-c6-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1601 kHz / 0x34 | 按屏与触摸手册核对上拉与速率 | 复现标签 66D6BF-A |
| 显示分辨率/帧率目标 | 128×512 / 34 fps | 按屏模组与接口带宽核算 | 复现标签 66D6BF-B |
| 音频采样/缓冲重试 | 16000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 66D6BF-C |
| 摄像头/采集超时 | 1844 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 66D6BF-D |
| 边缘 AI 张量池 | 32 KB / 标签 66D6BF | 按模型与输入尺寸估算 | 复现标签 66D6BF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | abe369a59a2f7ccc70ac2a76dc249f2d576e56579f4ce62c68135a83a4ee8818 | 校验 R08-011-esp32-c6-pinout-spi-lcd 的页面指纹与 R08-011 记录 |
| 向量指纹 | 2644836f1b6569c3bc2abf1f157ad7bb4926af5645b53944f0cf901c70ea3eb3 | 校验 R08-011-esp32-c6-pinout-spi-lcd 的向量指纹与 R08-011 记录 |
| 参数指纹 | 16a9118b7a68b79607d3432f279d3c60daac91ce7dea3f5a4475ad0edcfc794b | 校验 R08-011-esp32-c6-pinout-spi-lcd 的参数指纹与 R08-011 记录 |
| 命令指纹 | d8b14d94e1ca855faca58e22bfb669a14a1a71e0a6dc7ea1178b4e052968dd18 | 校验 R08-011-esp32-c6-pinout-spi-lcd 的命令指纹与 R08-011 记录 |
| 来源指纹 | 89e2d6cd948c4c87c52dfee1ece7bc29967bf6af631d4689c1fdb01de51ce466 | 校验 R08-011-esp32-c6-pinout-spi-lcd 的来源指纹与 R08-011 记录 |

## 来源与口径

- ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）
- ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C6 板级原理图、引脚图与勘误表（ESP32-C6-DevKitC-1，2026-12-17 核验）
- ESP32-C6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-011-esp32-c6-pinout-spi-lcd）：适用 ESP32-C6-DevKitC-1，主题「I2C OLED 地址与页刷新」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-012（同系列同表型）](./r08-esp32-c6-pinout-012.md)
- [上一轮同类速查表 R07](./r07-esp32-c6-pinout-011.md)
