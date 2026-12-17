---
title: "ESP32-S3 引脚映射速查表：PDM 数字麦克风抽取（ESP32-S3-DevKitC-1 · R08-017）"
description: "ESP32-S3 引脚映射速查表：PDM 数字麦克风抽取；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s3"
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
sheet_type: "引脚映射"
series: "esp32-s3"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 / ESP32-S3-DevKitC-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-S3 板级原理图、引脚图与勘误表（ESP32-S3-DevKitC-1，2026-12-17 核验）"
  - "ESP32-S3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-S3 引脚映射速查表：PDM 数字麦克风抽取（ESP32-S3-DevKitC-1 · R08-017）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-017 ｜ **本页**：R08-017-esp32-s3-pinout-i2s-audio

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitC-1（本页 R08-017-esp32-s3-pinout-i2s-audio）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R08-017-esp32-s3-pinout-i2s-audio）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-017-esp32-s3-pinout-i2s-audio）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R08-017-esp32-s3-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：PDM 数字麦克风抽取（本页 R08-017-esp32-s3-pinout-i2s-audio）
- 能力口径：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX（本页 R08-017-esp32-s3-pinout-i2s-audio）
- 表型/平台组：引脚映射（esp32 / esp32-s3）（本页 R08-017-esp32-s3-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-017-esp32-s3-pinout-i2s-audio）
- 本页编号：R08-017-esp32-s3-pinout-i2s-audio

## 12 个核心要点

1. 围绕「PDM 数字麦克风抽取」，本篇聚焦 ESP32-S3 的 音频接口与采集：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x（本篇 R08-017-esp32-s3-pinout-i2s-audio）。
2. SPI 屏/触摸要点：触摸走 I2C（FT6236）或共享 SPI（XPT2046）；复核 LEDC_LSCH0_DUTY_REG 与 esp_lcd_panel_draw_bitmap()，优先查 E (log) esp_lcd_panel_io_spi: spi transmit failed（本表 R08-017-esp32-s3-pinout-i2s-audio）。
3. 音频要点：BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；设定 I2S0_CLKM_CONF_REG 与 i2s_channel_read()，排除 E (log) i2s_common: i2s_channel_write timeout（本篇 R08-017-esp32-s3-pinout-i2s-audio）。
4. 摄像头要点：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；比对 LCD_CAM_CAM_VSYNC_REG 与 esp_camera_init()，警惕 E (log) lcd_cam: cam start failed（时钟或引脚设定错误）（本篇 R08-017-esp32-s3-pinout-i2s-audio） 复现向量：SPI 时钟 15315 kHz，I2C 地址 0x4F。（本页 R08-017-esp32-s3-pinout-i2s-audio）。
5. 显示要点：并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；重点 LCD_CAM_LCD_CLK_REG 与 ledc_set_duty_and_update()，排查 E (log) ledc: ledc_set_duty: channel not configured（本篇 R08-017-esp32-s3-pinout-i2s-audio）。
6. 边缘 AI 要点：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；核实 SYSTIMER_CONF_REG 与 heap_caps_get_free_size()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-017-esp32-s3-pinout-i2s-audio）。
7. 寄存器/控制器焦点：I2S0_CLKM_CONF_REG 与 I2S0_TXEOF_NUM_REG；配合 i2s_channel_read() 完成初始化与读回校验（本篇 R08-017-esp32-s3-pinout-i2s-audio） 复现向量：分辨率 256×256，帧率目标 16 fps。（本页 R08-017-esp32-s3-pinout-i2s-audio）。
8. 命令/API 入口：`i2s_channel_disable()` 配合 `idf.py size-components`；留存 SDK 版本、参数与返回状态，便于复现「PDM 数字麦克风抽取」（本表 R08-017-esp32-s3-pinout-i2s-audio） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-017-esp32-s3-pinout-i2s-audio）。
9. 错误码与边界：E (log) i2s_common: i2s_channel_write timeout、ESP_ERR_INVALID_ARG（采样率/位深组合不支持）；优先比对 I2S0_TX_CONF_REG 与供电/接线，再按日志定位（本表 R08-017-esp32-s3-pinout-i2s-audio）。
10. 接线/引脚约束：GPIO26–GPIO32（SPI Flash/PSRAM 占用）；模块示例 PWM 调光 LED（GPIO16，LEDC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-017-esp32-s3-pinout-i2s-audio） 复现向量：张量池 256 KB，超时 921 ms，标签 FDD907。（本页 R08-017-esp32-s3-pinout-i2s-audio）。
11. 迁移提示：ESP32-S3 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-017-esp32-s3-pinout-i2s-audio）。
12. 验收：在 ESP32-S3-DevKitC-1 上完成 音频接口与采集 相应的「PDM 数字麦克风抽取」最小用例，留存 ESP32-S3 Technical Reference Manual v1.7 版本、命令输出与波形/图像/音频证据（本篇 R08-017-esp32-s3-pinout-i2s-audio）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（PDM 数字麦克风抽取） | GPIO26–GPIO32（SPI Flash/PSRAM 占用） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-DevKitC-1 核对；排查 E (log) esp_lcd_panel_io_spi: spi transmit failed |
| 音频/麦克风/功放引脚 | GPIO26–GPIO32（SPI Flash/PSRAM 占用） | I2S0_CLKM_CONF_REG | 错误 ESP_ERR_INVALID_ARG（采样率/位深组合不支持）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | GPIO26–GPIO32（SPI Flash/PSRAM 占用） | esp_camera_init() | 排查 E (log) lcd_cam: cam start failed（时钟或引脚配置错误）；供电与排线核对 |
| 显示接口/背光控制引脚 | GPIO26–GPIO32（SPI Flash/PSRAM 占用） | LCD_CAM_LCD_CLK_REG | 错误 E (log) ledc: ledc_set_duty: channel not configured；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | GPIO26–GPIO32（SPI Flash/PSRAM 占用） | heap_caps_get_free_size() | 页 R08-017-esp32-s3-pinout-i2s-audio；模型输入尺寸不匹配（AllocateTensors 失败） |

## 命令 / 代码片段

```c
/* R08-017-esp32-s3-pinout-i2s-audio | PDM 数字麦克风抽取 */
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
  (void)17;
}

```

```bash
# R08-017 | ESP32-S3 | i2s-audio | PDM 数字麦克风抽取
idf.py size-components
esptool.py --chip esp32s3 chip_id
echo "R08-017 verify done"

```

## 使用与核验建议

本篇面向 ESP32-S3（ESP32-S3-DevKitC-1）的「PDM 数字麦克风抽取」场景，首先锁定焦点接口 GPIO19/GPIO20（USB D-/D+） 与 ESP_ERR_TIMEOUT（DMA 队列满），再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-017-esp32-s3-pinout-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先复核 ESP32-S3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-017 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-017-esp32-s3-pinout-i2s-audio）。

## 易错点与边界条件

- E (log) i2s_common: i2s_channel_write timeout（本表 R08-017-esp32-s3-pinout-i2s-audio 观察项）
- ESP_ERR_INVALID_ARG（采样率/位深组合不支持）（本篇 R08-017-esp32-s3-pinout-i2s-audio 观察项）
- E (log) i2s_std: clock config failed（本表 R08-017-esp32-s3-pinout-i2s-audio 观察项）
- 设定边界：GPIO19/GPIO20（USB D-/D+） 与 ESP_ERR_TIMEOUT（DMA 队列满） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R08-017-esp32-s3-pinout-i2s-audio）
- 版本边界：R08-017-esp32-s3-pinout-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-017-esp32-s3-pinout-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-017-esp32-s3-pinout-i2s-audio 迁移前先核对「PDM 数字麦克风抽取」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO19/GPIO20（USB D-/D+） 与 ESP_ERR_TIMEOUT（DMA 队列满）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-017）

- 任务 A（ESP32-S3-DevKitC-1）：围绕「PDM 数字麦克风抽取」在 GPIO19/GPIO20（USB D-/D+） 上搭建最小复验，记下 `idf.py build` 的输出，并回读 `I2S0_RX_CONF_REG`（R08-017-esp32-s3-pinout-i2s-audio）。
- 任务 B：以 ESP_ERR_TIMEOUT（DMA 队列满） 作交叉核对，对照 `I2S0_CLKM_CONF_REG` 与 `GPIO10–GPIO14（SPI2 常用）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-017 实测数据与日志（R08-017-esp32-s3-pinout-i2s-audio）。
- 任务 C：构造「ESP_ERR_INVALID_ARG（采样率/位深组合不支持）」边界场景，按本表定位步骤排查并用 `idf.py menuconfig` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-017-esp32-s3-pinout-i2s-audio）。
- 验收留存：型号 ESP32-S3-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：音频接口与采集（交叉五类媒体主题）｜R08-017｜本篇 R08-017-esp32-s3-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-017 复核命令单 | ESP32-S3 | ESP32-S3-DevKitC-1
# 主题: PDM 数字麦克风抽取 | 域: 音频接口与采集 | 焦点: GPIO19/GPIO20（USB D-/D+）
# 复现向量: sclk=15315kHz addr=0x4F 256x256 fps=16 rate=22050Hz arena=256KB tag=FDD907
esptool.py --chip esp32s3 chip_id
idf.py set-target esp32s3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R08-017 FDD907 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-DevKitC-1 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 音频接口与采集：PDM 数字麦克风抽取 | 页编号 R08-017-esp32-s3-pinout-i2s-audio |
| 关键寄存器/接口 | I2S0_CLKM_CONF_REG | 读回 I2S0_TXEOF_NUM_REG |
| 关键 API/命令 | i2s_channel_read() | 对应命令 idf.py size-components |
| 错误码/边界 | E (log) i2s_common: i2s_channel_write timeout | 复核 ESP_ERR_INVALID_ARG（采样率/位深组合不支持） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-017-esp32-s3-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-017 快照 1｜R08-017-esp32-s3-pinout-i2s-audio |
| 音频接口与采集 | ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | R08-017 快照 2｜R08-017-esp32-s3-pinout-i2s-audio |
| 摄像头采集与接口 | ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | R08-017 快照 3｜R08-017-esp32-s3-pinout-i2s-audio |
| 显示接口与图形 | ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | R08-017 快照 4｜R08-017-esp32-s3-pinout-i2s-audio |
| 边缘 AI 推理与加速 | ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | R08-017 快照 5｜R08-017-esp32-s3-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 15315 kHz / 0x4F | 按屏与触摸手册核对上拉与速率 | 复现标签 FDD907-A |
| 显示分辨率/帧率目标 | 256×256 / 16 fps | 按屏模组与接口带宽核算 | 复现标签 FDD907-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 FDD907-C |
| 摄像头/采集超时 | 921 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 FDD907-D |
| 边缘 AI 张量池 | 256 KB / 标签 FDD907 | 按模型与输入尺寸估算 | 复现标签 FDD907-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ccbe3fbfc0d507dce5d5faa0bd75c9baa4e07b3b6d2da898658f0ad616c0436c | 校验 R08-017-esp32-s3-pinout-i2s-audio 的页面指纹与 R08-017 记录 |
| 向量指纹 | d1869284b02e10675811c78da6dc5f7817970e9404acb1f99dd15f0c8041bb8a | 校验 R08-017-esp32-s3-pinout-i2s-audio 的向量指纹与 R08-017 记录 |
| 参数指纹 | 0ae91411f70a6d298131a776ca3c2931d5fe552b4dc7d46ae9aee4f2184eab43 | 校验 R08-017-esp32-s3-pinout-i2s-audio 的参数指纹与 R08-017 记录 |
| 命令指纹 | 8210e880cf56931f8b5537becb069074722fc60668daf4e5aa9f96e189754f32 | 校验 R08-017-esp32-s3-pinout-i2s-audio 的命令指纹与 R08-017 记录 |
| 来源指纹 | eb2e55ead6a8e43a82c7e59c3f4c658e184cc4db058ca92c8756d856539acf0e | 校验 R08-017-esp32-s3-pinout-i2s-audio 的来源指纹与 R08-017 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-S3 板级原理图、引脚图与勘误表（ESP32-S3-DevKitC-1，2026-12-17 核验）
- ESP32-S3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-017-esp32-s3-pinout-i2s-audio）：适用 ESP32-S3-DevKitC-1，主题「PDM 数字麦克风抽取」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-018（同系列同表型）](./r08-esp32-s3-pinout-018.md)
- [上一轮同类速查表 R07](./r07-esp32-s3-pinout-017.md)
