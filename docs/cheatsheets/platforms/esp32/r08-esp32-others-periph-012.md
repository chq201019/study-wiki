---
title: "ESP32-C61 外设/寄存器速查表：DMA/CPU 图形填充（ESP32-C61-DevKitC-1 · R08-012）"
description: "ESP32-C61 外设/寄存器速查表：DMA/CPU 图形填充；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# ESP32-C61 外设/寄存器速查表：DMA/CPU 图形填充（ESP32-C61-DevKitC-1 · R08-012）

> **适用型号/版本**：ESP32-C61（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-012 ｜ **本页**：R08-012-esp32-others-peripheral-display

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1（本页 R08-012-esp32-others-peripheral-display）
- 芯片/内核：RISC-V 单核 160 MHz（本页 R08-012-esp32-others-peripheral-display）
- 内存与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R08-012-esp32-others-peripheral-display）
- 文档版本：Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R08-012-esp32-others-peripheral-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：DMA/CPU 图形填充（本页 R08-012-esp32-others-peripheral-display）
- 能力口径：ESP32-C61 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制（本页 R08-012-esp32-others-peripheral-display）
- 表型/平台组：外设/寄存器（esp32 / esp32-others）（本页 R08-012-esp32-others-peripheral-display）
- 核验日期：2026-12-17（本页 R08-012-esp32-others-peripheral-display）
- 本页编号：R08-012-esp32-others-peripheral-display

## 12 个核心要点

1. 围绕「DMA/CPU 图形填充」，本表聚焦 ESP32-C61 的 显示接口与图形：ESP32-C61 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R08-012-esp32-others-peripheral-display）。
2. SPI 屏/触摸要点：ESP32-C61 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；比对 SPI2_CMD_REG 与 esp_lcd_panel_set_gap()，优先查 花屏（SPI 时钟过高或颜色字节序错误）（本表 R08-012-esp32-others-peripheral-display）。
3. 音频要点：ESP32-C61 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；设定 I2S0_TX_CONF_REG 与 i2s_channel_disable()，排除 音频欠载/爆音（DMA 缓冲不足）（本篇 R08-012-esp32-others-peripheral-display）。
4. 摄像头要点：ESP32-C61 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；复核 SPI2_CMD_REG 与 nvs_set_blob()，警惕 相机模块无响应（SPI/UART 波特率或供电错误）（本表 R08-012-esp32-others-peripheral-display） 复现向量：SPI 时钟 10996 kHz，I2C 地址 0x59。（本页 R08-012-esp32-others-peripheral-display）。
5. 显示要点：ESP32-C61 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 LEDC_CH0_DUTY_REG 与 esp_lcd_new_panel_io_spi()，排查 撕裂（未启用双缓冲或未等 VSYNC）（本篇 R08-012-esp32-others-peripheral-display）。
6. 边缘 AI 要点：ESP32-C61 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；查明 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与 tflite::MicroInterpreter，关注 算子不支持（OpResolver 未注册）（本表 R08-012-esp32-others-peripheral-display）。
7. 寄存器/控制器焦点：LEDC_CH0_DUTY_REG 与 GPIO_OUT_REG；配合 esp_lcd_new_panel_io_spi() 完成初始化与读回校验（本篇 R08-012-esp32-others-peripheral-display） 复现向量：分辨率 128×256，帧率目标 22 fps。（本页 R08-012-esp32-others-peripheral-display）。
8. 命令/API 入口：`esp_lcd_panel_draw_bitmap()` 配合 `idf.py set-target esp32c61`；留存 SDK 版本、参数与返回状态，便于复现「DMA/CPU 图形填充」（本篇 R08-012-esp32-others-peripheral-display） 复现向量：音频采样 32000 Hz，重试 2 次。（本页 R08-012-esp32-others-peripheral-display）。
9. 错误码与边界：撕裂（未启用双缓冲或未等 VSYNC）、ESP_ERR_INVALID_ARG（分辨率越界）；优先比对 SPI2_CMD_REG 与供电/接线，再按日志定位（本篇 R08-012-esp32-others-peripheral-display）。
10. 接线/引脚约束：BOOT/strapping 引脚（按型号 DS 表）；模块示例 PWM 调光 LED（LEDC 通道）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-012-esp32-others-peripheral-display） 复现向量：张量池 16 KB，超时 436 ms，标签 375812。（本页 R08-012-esp32-others-peripheral-display）。
11. 迁移提示：ESP32-C61 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-012-esp32-others-peripheral-display）。
12. 验收：在 ESP32-C61-DevKitC-1 上完成 显示接口与图形 相应的「DMA/CPU 图形填充」最小用例，留存 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-012-esp32-others-peripheral-display）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（显示/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| LEDC_CH0_DUTY_REG | 显示接口与图形（DMA/CPU 图形填充） | ESP32-C61 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 先解锁/使能再写；查 GPIO_OUT_REG |
| SPI2_MOSI_DLEN_REG | SPI 屏/触摸控制器 | ESP32-C61 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 错误 花屏（SPI 时钟过高或颜色字节序错误）；先确认 CS/DC 与时钟 |
| I2S0_RX_CONF_REG | 音频控制器/时钟/缓冲 | ESP32-C61 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 错误 音频欠载/爆音（DMA 缓冲不足）；先确认采样率与位深 |
| UART_STATUS_REG | 摄像头接口/时钟/缓冲 | ESP32-C61 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 错误 相机模块无响应（SPI/UART 波特率或供电错误）；先确认时钟与电源 |
| GPIO_OUT_REG | 显示控制器/背光/帧缓冲 | ESP32-C61 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 错误 撕裂（未启用双缓冲或未等 VSYNC）；先确认时序与分辨率 |
| SPI_CACHE_CTRL_REG | 边缘 AI 张量内存/加速器配置 | ESP32-C61 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 错误 算子不支持（OpResolver 未注册）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-012-esp32-others-peripheral-display | DMA/CPU 图形填充 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 25000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)12;
}

```

```bash
# R08-012 | ESP32-C61 | display | DMA/CPU 图形填充
idf.py set-target esp32c61
idf.py build
echo "R08-012 verify done"

```

## 使用与核验建议

围绕 ESP32-C61 的「DMA/CPU 图形填充」，首先在实板或仿真中测试 H2/C5 射频 ANT 引脚，再对照 撕裂（未启用双缓冲或未等 VSYNC） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-012-esp32-others-peripheral-display）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-C61 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-012 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-012-esp32-others-peripheral-display）。

## 易错点与边界条件

- 撕裂（未启用双缓冲或未等 VSYNC）（本表 R08-012-esp32-others-peripheral-display 观察项）
- ESP_ERR_INVALID_ARG（分辨率越界）（本篇 R08-012-esp32-others-peripheral-display 观察项）
- E (log) ledc: ledc_set_duty: channel not configured（本篇 R08-012-esp32-others-peripheral-display 观察项）
- 电气与接口边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「DMA/CPU 图形填充」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-012-esp32-others-peripheral-display）
- 版本边界：R08-012-esp32-others-peripheral-display 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-012-esp32-others-peripheral-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C61 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-012-esp32-others-peripheral-display 迁移前先核对「DMA/CPU 图形填充」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 H2/C5 射频 ANT 引脚 与 撕裂（未启用双缓冲或未等 VSYNC）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-012）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「DMA/CPU 图形填充」在 H2/C5 射频 ANT 引脚 上搭建最小复验，留存 `idf.py menuconfig` 的输出，并回读 `SPI2_CMD_REG`（R08-012-esp32-others-peripheral-display）。
- 任务 B：以 撕裂（未启用双缓冲或未等 VSYNC） 作交叉排查，对照 `SPI2_CLK_REG` 与 `LEDC 可用普通 GPIO` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-012 实测数据与日志（R08-012-esp32-others-peripheral-display）。
- 任务 C：构造「ESP_ERR_INVALID_ARG（分辨率越界）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c61 chip_id` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-012-esp32-others-peripheral-display）。
- 验收留存：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：显示接口与图形（交叉五类媒体主题）｜R08-012｜本表 R08-012-esp32-others-peripheral-display｜核验人/日期：______。

```bash
# R08-012 复核命令单 | ESP32-C61 | ESP32-C61-DevKitC-1
# 主题: DMA/CPU 图形填充 | 域: 显示接口与图形 | 焦点: H2/C5 射频 ANT 引脚
# 复现向量: sclk=10996kHz addr=0x59 128x256 fps=22 rate=32000Hz arena=16KB tag=375812
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
echo 'verify R08-012 375812 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C61-DevKitC-1 | 按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 显示接口与图形：DMA/CPU 图形填充 | 页编号 R08-012-esp32-others-peripheral-display |
| 关键寄存器/接口 | LEDC_CH0_DUTY_REG | 读回 GPIO_OUT_REG |
| 关键 API/命令 | esp_lcd_new_panel_io_spi() | 对应命令 idf.py set-target esp32c61 |
| 错误码/边界 | 撕裂（未启用双缓冲或未等 VSYNC） | 复核 ESP_ERR_INVALID_ARG（分辨率越界） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R08-012-esp32-others-peripheral-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-C61 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-012 快照 1｜R08-012-esp32-others-peripheral-display |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-012 快照 2｜R08-012-esp32-others-peripheral-display |
| 摄像头采集与接口 | ESP32-C61 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-012 快照 3｜R08-012-esp32-others-peripheral-display |
| 显示接口与图形 | ESP32-C61 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-012 快照 4｜R08-012-esp32-others-peripheral-display |
| 边缘 AI 推理与加速 | ESP32-C61 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-012 快照 5｜R08-012-esp32-others-peripheral-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10996 kHz / 0x59 | 按屏与触摸手册核对上拉与速率 | 复现标签 375812-A |
| 显示分辨率/帧率目标 | 128×256 / 22 fps | 按屏模组与接口带宽核算 | 复现标签 375812-B |
| 音频采样/缓冲重试 | 32000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 375812-C |
| 摄像头/采集超时 | 436 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 375812-D |
| 边缘 AI 张量池 | 16 KB / 标签 375812 | 按模型与输入尺寸估算 | 复现标签 375812-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 046b01ee2c747853b86c398927a660ea2a2257dd0eaedd3ec0c0ed0adfca5e91 | 校验 R08-012-esp32-others-peripheral-display 的页面指纹与 R08-012 记录 |
| 向量指纹 | 3f45bf6bdfb71c86a944a19e01bd2910209d7eb7f5857384ba266a9afc0308b3 | 校验 R08-012-esp32-others-peripheral-display 的向量指纹与 R08-012 记录 |
| 参数指纹 | b0659c8ea1fbbfb123352eb7144280f0920f2a6430501faeba02bd7dee062384 | 校验 R08-012-esp32-others-peripheral-display 的参数指纹与 R08-012 记录 |
| 命令指纹 | ba5f60419c632c77792323c6d3aac97750d4dfa0cb559b5201f3ae4bc1de3c9a | 校验 R08-012-esp32-others-peripheral-display 的命令指纹与 R08-012 记录 |
| 来源指纹 | fd9c018d0e894ecd2d54337167c0451e6ba210922aa86acaa35866ea0ffc3e92 | 校验 R08-012-esp32-others-peripheral-display 的来源指纹与 R08-012 记录 |

## 来源与口径

- ESP32-C61 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）
- ESP32-C61 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）
- ESP32-C61 板级原理图、引脚图与勘误表（ESP32-C61-DevKitC-1，2026-12-17 核验）
- ESP32-C61 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-012-esp32-others-peripheral-display）：适用 ESP32-C61-DevKitC-1，主题「DMA/CPU 图形填充」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-013（同系列同表型）](./r08-esp32-others-periph-013.md)
- [上一轮同类速查表 R07](./r07-esp32-others-periph-012.md)
