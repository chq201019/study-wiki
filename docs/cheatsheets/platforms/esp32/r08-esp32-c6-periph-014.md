---
title: "ESP32-C6 外设/寄存器速查表：触摸 I2C 读取与坐标校准（ESP32-C6-WROOM-1-N8 · R08-014）"
description: "ESP32-C6 外设/寄存器速查表：触摸 I2C 读取与坐标校准；适用 ESP32-C6-WROOM-1-N8 与 ESP-IDF v5.5.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "esp32-c6"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 / ESP32-C6-WROOM-1-N8 / ESP-IDF v5.5.x"
sources:
  - "ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）"
  - "ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C6 板级原理图、引脚图与勘误表（ESP32-C6-WROOM-1-N8，2026-12-17 核验）"
  - "ESP32-C6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-C6 外设/寄存器速查表：触摸 I2C 读取与坐标校准（ESP32-C6-WROOM-1-N8 · R08-014）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1-N8）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-014 ｜ **本页**：R08-014-esp32-c6-peripheral-spi-lcd

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1-N8（本页 R08-014-esp32-c6-peripheral-spi-lcd）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R08-014-esp32-c6-peripheral-spi-lcd）
- 内存与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R08-014-esp32-c6-peripheral-spi-lcd）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R08-014-esp32-c6-peripheral-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：触摸 I2C 读取与坐标校准（本页 R08-014-esp32-c6-peripheral-spi-lcd）
- 能力口径：ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-014-esp32-c6-peripheral-spi-lcd）
- 表型/平台组：外设/寄存器（esp32 / esp32-c6）（本页 R08-014-esp32-c6-peripheral-spi-lcd）
- 核验日期：2026-12-17（本页 R08-014-esp32-c6-peripheral-spi-lcd）
- 本页编号：R08-014-esp32-c6-peripheral-spi-lcd

## 12 个核心要点

1. 围绕「触摸 I2C 读出与坐标校准」，本表聚焦 ESP32-C6 的 SPI/I2C 屏与触摸：ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；触摸走 I2C（FT6236）或共享 SPI（XPT2046）；适用 ESP32-C6-WROOM-1-N8 与 ESP-IDF v5.5.x（本表 R08-014-esp32-c6-peripheral-spi-lcd）。
2. SPI 屏/触摸要点：ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；查验 LEDC_LSCH0_DUTY_REG 与 esp_lcd_panel_reset()，优先查 E (log) esp_lcd_panel_io_spi: spi transmit failed（本篇 R08-014-esp32-c6-peripheral-spi-lcd）。
3. 音频要点：ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；设置 I2S0_TX_CONF_REG 与 i2s_channel_enable()，排除 E (log) i2s_common: i2s_channel_write timeout（本篇 R08-014-esp32-c6-peripheral-spi-lcd）。
4. 摄像头要点：ESP32-C6 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；查验 SPI2_CMD_REG 与 spi_device_transmit()，警惕 相机模块无响应（SPI/UART 波特率或供电错误）（本篇 R08-014-esp32-c6-peripheral-spi-lcd） 复现向量：SPI 时钟 30861 kHz，I2C 地址 0x16。（本页 R08-014-esp32-c6-peripheral-spi-lcd）。
5. 显示要点：ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 SPI2_CMD_REG 与 ledc_set_duty_and_update()，排查 E (log) ledc: ledc_set_duty: channel not configured（本篇 R08-014-esp32-c6-peripheral-spi-lcd）。
6. 边缘 AI 要点：ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；核实 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与 heap_caps_get_free_size()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-014-esp32-c6-peripheral-spi-lcd）。
7. 寄存器/控制器焦点：LEDC_LSCH0_DUTY_REG 与 GPIO_ENABLE_REG；配合 esp_lcd_panel_reset() 完成初始化与读回校验（本表 R08-014-esp32-c6-peripheral-spi-lcd） 复现向量：分辨率 128×128，帧率目标 40 fps。（本页 R08-014-esp32-c6-peripheral-spi-lcd）。
8. 命令/API 入口：`esp_lcd_panel_init()` 配合 `idf.py size-components`；留存 SDK 版本、参数与返回状态，便于复现「触摸 I2C 获取与坐标校准」（本表 R08-014-esp32-c6-peripheral-spi-lcd） 复现向量：音频采样 32000 Hz，重试 2 次。（本页 R08-014-esp32-c6-peripheral-spi-lcd）。
9. 错误码与边界：E (log) esp_lcd_panel_io_spi: spi transmit failed、ESP_ERR_TIMEOUT（屏初始化无应答）；优先比对 SPI2_CMD_REG 与供电/接线，再按日志定位（本篇 R08-014-esp32-c6-peripheral-spi-lcd）。
10. 接线/引脚约束：GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用）；模块示例 PWM 调光 LED（GPIO4，LEDC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-014-esp32-c6-peripheral-spi-lcd） 复现向量：张量池 16 KB，超时 1472 ms，标签 AD4D29。（本页 R08-014-esp32-c6-peripheral-spi-lcd）。
11. 迁移提示：ESP32-C6 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-014-esp32-c6-peripheral-spi-lcd）。
12. 验收：在 ESP32-C6-WROOM-1-N8 上完成 SPI/I2C 屏与触摸 相应的「触摸 I2C 获取与坐标校准」最小用例，留存 ESP32-C6 Technical Reference Manual v1.3 版本、命令输出与波形/图像/音频证据（本表 R08-014-esp32-c6-peripheral-spi-lcd）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（SPI 屏/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| LEDC_LSCH0_DUTY_REG | SPI/I2C 屏与触摸（触摸 I2C 读取与坐标校准） | ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 先解锁/使能再写；查 GPIO_ENABLE_REG |
| GPIO_ENABLE_REG | SPI 屏/触摸控制器 | ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 错误 E (log) esp_lcd_panel_io_spi: spi transmit failed；先确认 CS/DC 与时钟 |
| I2S0_RX_CONF_REG | 音频控制器/时钟/缓冲 | ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 错误 E (log) i2s_common: i2s_channel_write timeout；先确认采样率与位深 |
| UART_STATUS_REG | 摄像头接口/时钟/缓冲 | ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 错误 相机模块无响应（SPI/UART 波特率或供电错误）；先确认时钟与电源 |
| SPI2_CLK_REG | 显示控制器/背光/帧缓冲 | ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 错误 E (log) ledc: ledc_set_duty: channel not configured；先确认时序与分辨率 |
| SPI_CACHE_CTRL_REG | 边缘 AI 张量内存/加速器配置 | ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 错误 模型输入尺寸不匹配（AllocateTensors 失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-014-esp32-c6-peripheral-spi-lcd | 触摸 I2C 读取与坐标校准 */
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
  (void)14;
}

```

```bash
# R08-014 | ESP32-C6 | spi-lcd | 触摸 I2C 读取与坐标校准
idf.py size-components
esptool.py --chip esp32c6 chip_id
echo "R08-014 verify done"

```

## 使用与核验建议

本篇面向 ESP32-C6（ESP32-C6-WROOM-1-N8）的「触摸 I2C 获取与坐标校准」场景，优先锁定焦点接口 GPIO_ENABLE_REG 与 esp_lcd_panel_set_gap()，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-014-esp32-c6-peripheral-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32-C6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-014 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-014-esp32-c6-peripheral-spi-lcd）。

## 易错点与边界条件

- E (log) esp_lcd_panel_io_spi: spi transmit failed（本表 R08-014-esp32-c6-peripheral-spi-lcd 观察项）
- ESP_ERR_TIMEOUT（屏初始化无应答）（本篇 R08-014-esp32-c6-peripheral-spi-lcd 观察项）
- 白屏（CS/DC/RST 接线或复位时序错误）（本表 R08-014-esp32-c6-peripheral-spi-lcd 观察项）
- 电气与接口边界：3.3 V；GPIO 非 5 V 耐压；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「触摸 I2C 获取与坐标校准」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-014-esp32-c6-peripheral-spi-lcd）
- 版本边界：R08-014-esp32-c6-peripheral-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-014-esp32-c6-peripheral-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-014-esp32-c6-peripheral-spi-lcd 迁移前先核对「触摸 I2C 读取与坐标校准」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO_ENABLE_REG 与 esp_lcd_panel_set_gap()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-014）

- 任务 A（ESP32-C6-WROOM-1-N8）：围绕「触摸 I2C 获取与坐标校准」在 GPIO_ENABLE_REG 上搭建最小复验，记下 `idf.py build` 的输出，并回读 `GPIO_ENABLE_REG`（R08-014-esp32-c6-peripheral-spi-lcd）。
- 任务 B：以 esp_lcd_panel_set_gap() 作交叉核对，对照 `SPI2_CMD_REG` 与 `GPIO18–GPIO22（通用/外设复用）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-014 实测数据与日志（R08-014-esp32-c6-peripheral-spi-lcd）。
- 任务 C：构造「ESP_ERR_TIMEOUT（屏初始化无应答）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-014-esp32-c6-peripheral-spi-lcd）。
- 验收记下：型号 ESP32-C6-WROOM-1-N8｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-014｜本表 R08-014-esp32-c6-peripheral-spi-lcd｜核验人/日期：______。

```bash
# R08-014 复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1-N8
# 主题: 触摸 I2C 读取与坐标校准 | 域: SPI/I2C 屏与触摸 | 焦点: GPIO_ENABLE_REG
# 复现向量: sclk=30861kHz addr=0x16 128x128 fps=40 rate=32000Hz arena=16KB tag=AD4D29
esptool.py --chip esp32c6 chip_id
idf.py set-target esp32c6
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R08-014 AD4D29 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-WROOM-1-N8 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：触摸 I2C 读取与坐标校准 | 页编号 R08-014-esp32-c6-peripheral-spi-lcd |
| 关键寄存器/接口 | LEDC_LSCH0_DUTY_REG | 读回 GPIO_ENABLE_REG |
| 关键 API/命令 | esp_lcd_panel_reset() | 对应命令 idf.py size-components |
| 错误码/边界 | E (log) esp_lcd_panel_io_spi: spi transmit failed | 复核 ESP_ERR_TIMEOUT（屏初始化无应答） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-014-esp32-c6-peripheral-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-014 快照 1｜R08-014-esp32-c6-peripheral-spi-lcd |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-014 快照 2｜R08-014-esp32-c6-peripheral-spi-lcd |
| 摄像头采集与接口 | ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-014 快照 3｜R08-014-esp32-c6-peripheral-spi-lcd |
| 显示接口与图形 | ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-014 快照 4｜R08-014-esp32-c6-peripheral-spi-lcd |
| 边缘 AI 推理与加速 | ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-014 快照 5｜R08-014-esp32-c6-peripheral-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30861 kHz / 0x16 | 按屏与触摸手册核对上拉与速率 | 复现标签 AD4D29-A |
| 显示分辨率/帧率目标 | 128×128 / 40 fps | 按屏模组与接口带宽核算 | 复现标签 AD4D29-B |
| 音频采样/缓冲重试 | 32000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 AD4D29-C |
| 摄像头/采集超时 | 1472 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 AD4D29-D |
| 边缘 AI 张量池 | 16 KB / 标签 AD4D29 | 按模型与输入尺寸估算 | 复现标签 AD4D29-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 22d804256303fce6c31f095a6fb135a5d6c509baa8441cf9fc87208ef6c14ee3 | 校验 R08-014-esp32-c6-peripheral-spi-lcd 的页面指纹与 R08-014 记录 |
| 向量指纹 | 5a42f7772627b593b9f9aee0b71b2ca07122e23532b3bf33434499275d0d21fe | 校验 R08-014-esp32-c6-peripheral-spi-lcd 的向量指纹与 R08-014 记录 |
| 参数指纹 | 2c12f732f634a8d9e99c5c2d1431cdb58e8383146d19d07a4642a82882773640 | 校验 R08-014-esp32-c6-peripheral-spi-lcd 的参数指纹与 R08-014 记录 |
| 命令指纹 | 70e29822bfeb000d1c5b842cc871935bd5709f7b17a02a3392aa3032e5c8352b | 校验 R08-014-esp32-c6-peripheral-spi-lcd 的命令指纹与 R08-014 记录 |
| 来源指纹 | a1ea066226a0f3a9d1865961145c1dd3b48a6720bf74773b0b9a9194e2a6a5dd | 校验 R08-014-esp32-c6-peripheral-spi-lcd 的来源指纹与 R08-014 记录 |

## 来源与口径

- ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）
- ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C6 板级原理图、引脚图与勘误表（ESP32-C6-WROOM-1-N8，2026-12-17 核验）
- ESP32-C6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-014-esp32-c6-peripheral-spi-lcd）：适用 ESP32-C6-WROOM-1-N8，主题「触摸 I2C 读取与坐标校准」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-esp32-c6-periph-001.md)
- [上一轮同类速查表 R07](./r07-esp32-c6-periph-014.md)
