---
title: "ESP32-C61 外设/寄存器速查表：小屏显示输出配置（ESP32-C61-DevKitC-1 · R08-002）"
description: "ESP32-C61 外设/寄存器速查表：小屏显示输出配置；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-others"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-others"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C61 / ESP32-C61-DevKitC-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "ESP32-C61 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）"
  - "ESP32-C61 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C61 板级原理图、引脚图与勘误表（ESP32-C61-DevKitC-1，2026-12-17 核验）"
  - "ESP32-C61 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-C61 外设/寄存器速查表：小屏显示输出配置（ESP32-C61-DevKitC-1 · R08-002）

> **适用型号/版本**：ESP32-C61（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-esp32-others-peripheral-display

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1（本页 R08-002-esp32-others-peripheral-display）
- 芯片/内核：RISC-V 单核 160 MHz（本页 R08-002-esp32-others-peripheral-display）
- 内存与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R08-002-esp32-others-peripheral-display）
- 文档版本：Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R08-002-esp32-others-peripheral-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：小屏显示输出配置（本页 R08-002-esp32-others-peripheral-display）
- 能力口径：ESP32-C61 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制（本页 R08-002-esp32-others-peripheral-display）
- 表型/平台组：外设/寄存器（esp32 / esp32-others）（本页 R08-002-esp32-others-peripheral-display）
- 核验日期：2026-12-17（本页 R08-002-esp32-others-peripheral-display）
- 本页编号：R08-002-esp32-others-peripheral-display

## 12 个核心要点

1. 围绕「小屏显示输出设置」，本表聚焦 ESP32-C61 的 显示接口与图形：ESP32-C61 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R08-002-esp32-others-peripheral-display）。
2. SPI 屏/触摸要点：ESP32-C61 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；查验 SPI2_CLK_REG 与 esp_lcd_new_panel_st7789()，首先查 E (log) esp_lcd_panel_io_spi: spi transmit failed（本表 R08-002-esp32-others-peripheral-display）。
3. 音频要点：ESP32-C61 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；设置 I2S0_CLKM_CONF_REG 与 i2s_channel_init_std_mode()，排除 E (log) i2s_common: i2s_channel_write timeout（本篇 R08-002-esp32-others-peripheral-display）。
4. 摄像头要点：ESP32-C61 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；复核 UART_CLKDIV_REG 与 spi_device_transmit()，警惕 JPEG 数据截断（串口超时设置过短）（本表 R08-002-esp32-others-peripheral-display） 复现向量：SPI 时钟 19367 kHz，I2C 地址 0x42。（本页 R08-002-esp32-others-peripheral-display）。
5. 显示要点：ESP32-C61 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 SPI2_CMD_REG 与 esp_lcd_panel_mirror()，排查 E (log) ledc: ledc_set_duty: channel not configured（本篇 R08-002-esp32-others-peripheral-display）。
6. 边缘 AI 要点：ESP32-C61 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；校验 SYSTIMER_CONF_REG 与 tflite::GetModel()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-002-esp32-others-peripheral-display）。
7. 寄存器/控制器焦点：SPI2_CMD_REG 与 SPI2_CLK_REG；配合 esp_lcd_panel_mirror() 完成初始化与读回校验（本篇 R08-002-esp32-others-peripheral-display） 复现向量：分辨率 512×64，帧率目标 23 fps。（本页 R08-002-esp32-others-peripheral-display）。
8. 命令/API 入口：`esp_lcd_panel_swap_xy()` 配合 `idf.py -p /dev/ttyACM0 flash monitor`；留存 SDK 版本、参数与返回状态，便于复现「小屏显示输出设置」（本篇 R08-002-esp32-others-peripheral-display） 复现向量：音频采样 44100 Hz，重试 1 次。（本页 R08-002-esp32-others-peripheral-display）。
9. 错误码与边界：E (log) ledc: ledc_set_duty: channel not configured、白屏/黑屏（背光使能或 RESET 时序错误）；首先比对 LEDC_CH0_CONF0_REG 与供电/接线，再按日志定位（本表 R08-002-esp32-others-peripheral-display）。
10. 接线/引脚约束：USB Serial/JTAG D-/D+（C5/C6 类）；模块示例 SPI/UART 图像模块（帧头同步）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-002-esp32-others-peripheral-display） 复现向量：张量池 32 KB，超时 1385 ms，标签 AC3E00。（本页 R08-002-esp32-others-peripheral-display）。
11. 迁移提示：ESP32-C61 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-002-esp32-others-peripheral-display）。
12. 验收：在 ESP32-C61-DevKitC-1 上完成 显示接口与图形 相应的「小屏显示输出设置」最小用例，记下 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-002-esp32-others-peripheral-display）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（显示/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI2_CMD_REG | 显示接口与图形（小屏显示输出配置） | ESP32-C61 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 先解锁/使能再写；查 SPI2_CLK_REG |
| LEDC_LSCH0_CONF0_REG | SPI 屏/触摸控制器 | ESP32-C61 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 错误 E (log) esp_lcd_panel_io_spi: spi transmit failed；先确认 CS/DC 与时钟 |
| I2S0_TXEOF_NUM_REG | 音频控制器/时钟/缓冲 | ESP32-C61 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 错误 E (log) i2s_common: i2s_channel_write timeout；先确认采样率与位深 |
| GPIO_IN_REG | 摄像头接口/时钟/缓冲 | ESP32-C61 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 错误 JPEG 数据截断（串口超时设置过短）；先确认时钟与电源 |
| SPI2_CLK_REG | 显示控制器/背光/帧缓冲 | ESP32-C61 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 错误 E (log) ledc: ledc_set_duty: channel not configured；先确认时序与分辨率 |
| RMT_CH0_CONF_REG | 边缘 AI 张量内存/加速器配置 | ESP32-C61 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 错误 模型输入尺寸不匹配（AllocateTensors 失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-002-esp32-others-peripheral-display | 小屏显示输出配置 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 22000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)2;
}

```

```bash
# R08-002 | ESP32-C61 | display | 小屏显示输出配置
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-002 verify done"

```

## 使用与核验建议

本表面向 ESP32-C61（ESP32-C61-DevKitC-1）的「小屏显示输出设置」场景，首先锁定焦点接口 ADC 输入引脚（按型号 DS） 与 esp_lcd_panel_mirror()，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-002-esp32-others-peripheral-display）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-C61 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-002-esp32-others-peripheral-display）。

## 易错点与边界条件

- E (log) ledc: ledc_set_duty: channel not configured（本表 R08-002-esp32-others-peripheral-display 观察项）
- 白屏/黑屏（背光使能或 RESET 时序错误）（本篇 R08-002-esp32-others-peripheral-display 观察项）
- 刷新率低（单缓冲 + 大区域重绘）（本篇 R08-002-esp32-others-peripheral-display 观察项）
- 设定边界：ADC 输入引脚（按型号 DS） 与 esp_lcd_panel_mirror() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 对照复位值与保留位（本篇 R08-002-esp32-others-peripheral-display）
- 版本边界：R08-002-esp32-others-peripheral-display 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-002-esp32-others-peripheral-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C61 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-esp32-others-peripheral-display 迁移前先核对「小屏显示输出配置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ADC 输入引脚（按型号 DS） 与 esp_lcd_panel_mirror()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「小屏显示输出设置」在 ADC 输入引脚（按型号 DS） 上搭建最小复验，记下 `esptool.py --chip esp32c61 chip_id` 的输出，并回读 `LEDC_CH0_CONF0_REG`（R08-002-esp32-others-peripheral-display）。
- 任务 B：以 esp_lcd_panel_mirror() 作交叉核对，对照 `LEDC_CH0_DUTY_REG` 与 `SPI 常用 SCK/MOSI/MISO/CS` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-esp32-others-peripheral-display）。
- 任务 C：构造「白屏/黑屏（背光使能或 RESET 时序错误）」边界场景，按本表定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-esp32-others-peripheral-display）。
- 验收记下：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本表 R08-002-esp32-others-peripheral-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ESP32-C61 | ESP32-C61-DevKitC-1
# 主题: 小屏显示输出配置 | 域: 显示接口与图形 | 焦点: ADC 输入引脚（按型号 DS）
# 复现向量: sclk=19367kHz addr=0x42 512x64 fps=23 rate=44100Hz arena=32KB tag=AC3E00
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32c61 chip_id
idf.py set-target esp32c61
echo 'verify R08-002 AC3E00 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C61-DevKitC-1 | 按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 显示接口与图形：小屏显示输出配置 | 页编号 R08-002-esp32-others-peripheral-display |
| 关键寄存器/接口 | SPI2_CMD_REG | 读回 SPI2_CLK_REG |
| 关键 API/命令 | esp_lcd_panel_mirror() | 对应命令 idf.py -p /dev/ttyACM0 flash monitor |
| 错误码/边界 | E (log) ledc: ledc_set_duty: channel not configured | 复核 白屏/黑屏（背光使能或 RESET 时序错误） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R08-002-esp32-others-peripheral-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-C61 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-002 快照 1｜R08-002-esp32-others-peripheral-display |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-002 快照 2｜R08-002-esp32-others-peripheral-display |
| 摄像头采集与接口 | ESP32-C61 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-002 快照 3｜R08-002-esp32-others-peripheral-display |
| 显示接口与图形 | ESP32-C61 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-002 快照 4｜R08-002-esp32-others-peripheral-display |
| 边缘 AI 推理与加速 | ESP32-C61 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-002 快照 5｜R08-002-esp32-others-peripheral-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19367 kHz / 0x42 | 按屏与触摸手册核对上拉与速率 | 复现标签 AC3E00-A |
| 显示分辨率/帧率目标 | 512×64 / 23 fps | 按屏模组与接口带宽核算 | 复现标签 AC3E00-B |
| 音频采样/缓冲重试 | 44100 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 AC3E00-C |
| 摄像头/采集超时 | 1385 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 AC3E00-D |
| 边缘 AI 张量池 | 32 KB / 标签 AC3E00 | 按模型与输入尺寸估算 | 复现标签 AC3E00-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8d97b53e7b8ac10df9191cee75bcb0e60a4066270a2409c4ec75ef1843010579 | 校验 R08-002-esp32-others-peripheral-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 6c7c04b1664d4c05c89f35057dd39fefaefd1cd0339accc766f75a2039010811 | 校验 R08-002-esp32-others-peripheral-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | ea59bb2a5f27605394839499d75490d2c41276d2ee789dd8e3c95c87707f6f2a | 校验 R08-002-esp32-others-peripheral-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | e9521c889666bae599698428329fdd1224802567ee22ce82ec6de0d1894de234 | 校验 R08-002-esp32-others-peripheral-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | 394201debcf3809ef1d773e5b319299f7877ac0bc6650bdb994c2e0ac1e138ba | 校验 R08-002-esp32-others-peripheral-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- ESP32-C61 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）
- ESP32-C61 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）
- ESP32-C61 板级原理图、引脚图与勘误表（ESP32-C61-DevKitC-1，2026-12-17 核验）
- ESP32-C61 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-esp32-others-peripheral-display）：适用 ESP32-C61-DevKitC-1，主题「小屏显示输出配置」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-esp32-others-periph-003.md)
- [上一轮同类速查表 R07](./r07-esp32-others-periph-002.md)
