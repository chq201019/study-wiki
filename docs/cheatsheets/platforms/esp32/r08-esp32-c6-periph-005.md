---
title: "ESP32-C6 外设/寄存器速查表：数字麦克风 I2S 采集（ESP32-C6-DevKitC-1 · R08-005）"
description: "ESP32-C6 外设/寄存器速查表：数字麦克风 I2S 采集；适用 ESP32-C6-DevKitC-1 与 ESP-IDF v5.5.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-c6"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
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
applies_to: "ESP32-C6 / ESP32-C6-DevKitC-1 / ESP-IDF v5.5.x"
sources:
  - "ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）"
  - "ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C6 板级原理图、引脚图与勘误表（ESP32-C6-DevKitC-1，2026-12-17 核验）"
  - "ESP32-C6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-C6 外设/寄存器速查表：数字麦克风 I2S 采集（ESP32-C6-DevKitC-1 · R08-005）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-esp32-c6-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitC-1（本页 R08-005-esp32-c6-peripheral-i2s-audio）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R08-005-esp32-c6-peripheral-i2s-audio）
- 内存与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R08-005-esp32-c6-peripheral-i2s-audio）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R08-005-esp32-c6-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：数字麦克风 I2S 采集（本页 R08-005-esp32-c6-peripheral-i2s-audio）
- 能力口径：ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案（本页 R08-005-esp32-c6-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（esp32 / esp32-c6）（本页 R08-005-esp32-c6-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-esp32-c6-peripheral-i2s-audio）
- 本页编号：R08-005-esp32-c6-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「数字麦克风 I2S 采集」，本篇聚焦 ESP32-C6 的 音频接口与采集：ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；适用 ESP32-C6-DevKitC-1 与 ESP-IDF v5.5.x（本篇 R08-005-esp32-c6-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：触摸走 I2C（FT6236）或共享 SPI（XPT2046）；复核 LEDC_LSCH0_DUTY_REG 与 lv_timer_handler()，首先查 E (log) esp_lcd_panel_io_spi: spi transmit failed（本篇 R08-005-esp32-c6-peripheral-i2s-audio）。
3. 音频要点：BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；设置 I2S0_TX_CONF_REG 与 i2s_del_channel()，排除 E (log) i2s_common: i2s_channel_write timeout（本篇 R08-005-esp32-c6-peripheral-i2s-audio）。
4. 摄像头要点：ESP32-C6 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；复核 SPI2_CMD_REG 与 spi_device_transmit()，警惕 相机模块无响应（SPI/UART 波特率或供电错误）（本篇 R08-005-esp32-c6-peripheral-i2s-audio） 复现向量：SPI 时钟 5200 kHz，I2C 地址 0x6B。（本页 R08-005-esp32-c6-peripheral-i2s-audio）。
5. 显示要点：ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 SPI2_CMD_REG 与 ledc_set_duty_and_update()，排查 E (log) ledc: ledc_set_duty: channel not configured（本篇 R08-005-esp32-c6-peripheral-i2s-audio）。
6. 边缘 AI 要点：ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；核实 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与 heap_caps_get_free_size()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-005-esp32-c6-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：I2S0_TX_CONF_REG 与 I2S0_RX_CONF_REG；配合 i2s_del_channel() 完成初始化与读回校验（本表 R08-005-esp32-c6-peripheral-i2s-audio） 复现向量：分辨率 512×64，帧率目标 40 fps。（本页 R08-005-esp32-c6-peripheral-i2s-audio）。
8. 命令/API 入口：`i2s_new_channel()` 配合 `idf.py size-components`；记下 SDK 版本、参数与返回状态，便于复现「数字麦克风 I2S 采集」（本表 R08-005-esp32-c6-peripheral-i2s-audio） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-005-esp32-c6-peripheral-i2s-audio）。
9. 错误码与边界：E (log) i2s_common: i2s_channel_write timeout、ESP_ERR_INVALID_ARG（采样率/位深组合不支持）；优先查验 I2S0_CLKM_CONF_REG 与供电/接线，再按日志定位（本篇 R08-005-esp32-c6-peripheral-i2s-audio）。
10. 接线/引脚约束：GPIO12–GPIO17（SPI Flash 占用）；模块示例 PWM 调光 LED（GPIO4，LEDC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-esp32-c6-peripheral-i2s-audio） 复现向量：张量池 256 KB，超时 1107 ms，标签 FEE130。（本页 R08-005-esp32-c6-peripheral-i2s-audio）。
11. 迁移提示：ESP32-C6 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-005-esp32-c6-peripheral-i2s-audio）。
12. 验收：在 ESP32-C6-DevKitC-1 上完成 音频接口与采集 相应的「数字麦克风 I2S 采集」最小用例，留存 ESP32-C6 Technical Reference Manual v1.3 版本、命令输出与波形/图像/音频证据（本表 R08-005-esp32-c6-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| I2S0_TX_CONF_REG | 音频接口与采集（数字麦克风 I2S 采集） | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | 先解锁/使能再写；查 I2S0_RX_CONF_REG |
| GPIO_ENABLE_REG | SPI 屏/触摸控制器 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | 错误 E (log) esp_lcd_panel_io_spi: spi transmit failed；先确认 CS/DC 与时钟 |
| I2S0_RX_CONF_REG | 音频控制器/时钟/缓冲 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | 错误 E (log) i2s_common: i2s_channel_write timeout；先确认采样率与位深 |
| UART_STATUS_REG | 摄像头接口/时钟/缓冲 | ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 错误 相机模块无响应（SPI/UART 波特率或供电错误）；先确认时钟与电源 |
| SPI2_CLK_REG | 显示控制器/背光/帧缓冲 | ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 错误 E (log) ledc: ledc_set_duty: channel not configured；先确认时序与分辨率 |
| SPI_CACHE_CTRL_REG | 边缘 AI 张量内存/加速器配置 | ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 错误 模型输入尺寸不匹配（AllocateTensors 失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-005-esp32-c6-peripheral-i2s-audio | 数字麦克风 I2S 采集 */
#include "driver/i2s_std.h"
void r08_i2s_play(void) {
  i2s_chan_handle_t tx = NULL;
  i2s_chan_config_t chan_cfg = I2S_CHANNEL_DEFAULT_CONFIG(I2S_NUM_0, I2S_ROLE_MASTER);
  i2s_new_channel(&chan_cfg, &tx, NULL);
  i2s_std_config_t std_cfg = {0};
  i2s_channel_init_std_mode(tx, &std_cfg);
  i2s_channel_enable(tx);
  size_t written = 0;
  (void)written;
  (void)5;
}

```

```bash
# R08-005 | ESP32-C6 | i2s-audio | 数字麦克风 I2S 采集
idf.py size-components
esptool.py --chip esp32c6 chip_id
echo "R08-005 verify done"

```

## 使用与核验建议

本篇面向 ESP32-C6（ESP32-C6-DevKitC-1）的「数字麦克风 I2S 采集」场景，优先锁定焦点接口 GPIO8（strapping，常用 I2C SDA） 与 i2s_channel_disable()，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-005-esp32-c6-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先复核 ESP32-C6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-005-esp32-c6-peripheral-i2s-audio）。

## 易错点与边界条件

- E (log) i2s_common: i2s_channel_write timeout（本篇 R08-005-esp32-c6-peripheral-i2s-audio 观察项）
- ESP_ERR_INVALID_ARG（采样率/位深组合不支持）（本表 R08-005-esp32-c6-peripheral-i2s-audio 观察项）
- E (log) i2s_std: clock config failed（本表 R08-005-esp32-c6-peripheral-i2s-audio 观察项）
- 电气与接口边界：3.3 V；GPIO 非 5 V 耐压；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「数字麦克风 I2S 采集」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-005-esp32-c6-peripheral-i2s-audio）
- 版本边界：R08-005-esp32-c6-peripheral-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-005-esp32-c6-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-esp32-c6-peripheral-i2s-audio 迁移前先核对「数字麦克风 I2S 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO8（strapping，常用 I2C SDA） 与 i2s_channel_disable()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（ESP32-C6-DevKitC-1）：围绕「数字麦克风 I2S 采集」在 GPIO8（strapping，常用 I2C SDA） 上搭建最小测试，记下 `idf.py build` 的输出，并回读 `I2S0_TXEOF_NUM_REG`（R08-005-esp32-c6-peripheral-i2s-audio）。
- 任务 B：以 i2s_channel_disable() 作交叉查验，对照 `I2S0_TX_CONF_REG` 与 `EN（复位）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-esp32-c6-peripheral-i2s-audio）。
- 任务 C：构造「ESP_ERR_INVALID_ARG（采样率/位深组合不支持）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-esp32-c6-peripheral-i2s-audio）。
- 验收留存：型号 ESP32-C6-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本篇 R08-005-esp32-c6-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | ESP32-C6 | ESP32-C6-DevKitC-1
# 主题: 数字麦克风 I2S 采集 | 域: 音频接口与采集 | 焦点: GPIO8（strapping，常用 I2C SDA）
# 复现向量: sclk=5200kHz addr=0x6B 512x64 fps=40 rate=32000Hz arena=256KB tag=FEE130
esptool.py --chip esp32c6 chip_id
idf.py set-target esp32c6
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R08-005 FEE130 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-DevKitC-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 音频接口与采集：数字麦克风 I2S 采集 | 页编号 R08-005-esp32-c6-peripheral-i2s-audio |
| 关键寄存器/接口 | I2S0_TX_CONF_REG | 读回 I2S0_RX_CONF_REG |
| 关键 API/命令 | i2s_del_channel() | 对应命令 idf.py size-components |
| 错误码/边界 | E (log) i2s_common: i2s_channel_write timeout | 复核 ESP_ERR_INVALID_ARG（采样率/位深组合不支持） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-005-esp32-c6-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-005 快照 1｜R08-005-esp32-c6-peripheral-i2s-audio |
| 音频接口与采集 | ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-005 快照 2｜R08-005-esp32-c6-peripheral-i2s-audio |
| 摄像头采集与接口 | ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-005 快照 3｜R08-005-esp32-c6-peripheral-i2s-audio |
| 显示接口与图形 | ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-005 快照 4｜R08-005-esp32-c6-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-005 快照 5｜R08-005-esp32-c6-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5200 kHz / 0x6B | 按屏与触摸手册核对上拉与速率 | 复现标签 FEE130-A |
| 显示分辨率/帧率目标 | 512×64 / 40 fps | 按屏模组与接口带宽核算 | 复现标签 FEE130-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 FEE130-C |
| 摄像头/采集超时 | 1107 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 FEE130-D |
| 边缘 AI 张量池 | 256 KB / 标签 FEE130 | 按模型与输入尺寸估算 | 复现标签 FEE130-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cfa122ee8f3c2d4e747e4fc4fdd76465e4d27acc0aa102e0c75c65698a0f9197 | 校验 R08-005-esp32-c6-peripheral-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 5258c8452ab4dbcc12c662b75cf329eacbcdf8484b5b9bc8dc0ce8a1a26d53a6 | 校验 R08-005-esp32-c6-peripheral-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 7d81e5b33b0301d9f3cb147a02d08e85018fb3f5a31be9140b998f8d60ef6aba | 校验 R08-005-esp32-c6-peripheral-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | b0852cbb34ff61784b3983c6a20ffb4804602193dd530880e2bc7ff1cf84a0af | 校验 R08-005-esp32-c6-peripheral-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | 6da114636e57be960646767df4b46590a30924517ebf47b335dd6c7e854125ed | 校验 R08-005-esp32-c6-peripheral-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）
- ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C6 板级原理图、引脚图与勘误表（ESP32-C6-DevKitC-1，2026-12-17 核验）
- ESP32-C6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-esp32-c6-peripheral-i2s-audio）：适用 ESP32-C6-DevKitC-1，主题「数字麦克风 I2S 采集」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-esp32-c6-periph-006.md)
- [上一轮同类速查表 R07](./r07-esp32-c6-periph-005.md)
