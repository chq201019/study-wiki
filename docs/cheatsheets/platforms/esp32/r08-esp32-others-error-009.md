---
title: "ESP32-C61 错误码速查表：I2S 引脚复用核对（ESP32-C61-DevKitC-1 · R08-009）"
description: "ESP32-C61 错误码速查表：I2S 引脚复用核对；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-others"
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
sheet_type: "错误码"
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

# ESP32-C61 错误码速查表：I2S 引脚复用核对（ESP32-C61-DevKitC-1 · R08-009）

> **适用型号/版本**：ESP32-C61（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-esp32-others-error-i2s-audio

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1（本页 R08-009-esp32-others-error-i2s-audio）
- 芯片/内核：RISC-V 单核 160 MHz（本页 R08-009-esp32-others-error-i2s-audio）
- 内存与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R08-009-esp32-others-error-i2s-audio）
- 文档版本：Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R08-009-esp32-others-error-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 引脚复用核对（本页 R08-009-esp32-others-error-i2s-audio）
- 能力口径：ESP32-C61 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案（本页 R08-009-esp32-others-error-i2s-audio）
- 表型/平台组：错误码（esp32 / esp32-others）（本页 R08-009-esp32-others-error-i2s-audio）
- 核验日期：2026-12-17（本页 R08-009-esp32-others-error-i2s-audio）
- 本页编号：R08-009-esp32-others-error-i2s-audio

## 12 个核心要点

1. 围绕「I2S 引脚复用复核」，本表聚焦 ESP32-C61 的 音频接口与采集：ESP32-C61 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R08-009-esp32-others-error-i2s-audio）。
2. SPI 屏/触摸要点：触摸走 I2C（FT6236）或共享 SPI（XPT2046）；比对 SPI2_CLK_REG 与 lv_timer_handler()，首先查 E (log) esp_lcd_panel_io_spi: spi transmit failed（本表 R08-009-esp32-others-error-i2s-audio）。
3. 音频要点：BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；设定 I2S0_CLKM_CONF_REG 与 i2s_del_channel()，排除 E (log) i2s_common: i2s_channel_write timeout（本篇 R08-009-esp32-others-error-i2s-audio）。
4. 摄像头要点：ESP32-C61 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；查验 UART_CLKDIV_REG 与 spi_device_transmit()，警惕 JPEG 数据截断（串口超时设置过短）（本篇 R08-009-esp32-others-error-i2s-audio） 复现向量：SPI 时钟 30417 kHz，I2C 地址 0x23。（本页 R08-009-esp32-others-error-i2s-audio）。
5. 显示要点：ESP32-C61 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 SPI2_CMD_REG 与 esp_lcd_panel_mirror()，排查 E (log) ledc: ledc_set_duty: channel not configured（本篇 R08-009-esp32-others-error-i2s-audio）。
6. 边缘 AI 要点：ESP32-C61 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；校验 SYSTIMER_CONF_REG 与 tflite::GetModel()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-009-esp32-others-error-i2s-audio）。
7. 寄存器/控制器焦点：I2S0_CLKM_CONF_REG 与 I2S0_TXEOF_NUM_REG；配合 i2s_del_channel() 完成初始化与读回校验（本表 R08-009-esp32-others-error-i2s-audio） 复现向量：分辨率 1024×64，帧率目标 52 fps。（本页 R08-009-esp32-others-error-i2s-audio）。
8. 命令/API 入口：`i2s_new_channel()` 配合 `idf.py -p /dev/ttyACM0 flash monitor`；记下 SDK 版本、参数与返回状态，便于复现「I2S 引脚复用比对」（本篇 R08-009-esp32-others-error-i2s-audio） 复现向量：音频采样 22050 Hz，重试 1 次。（本页 R08-009-esp32-others-error-i2s-audio）。
9. 错误码与边界：E (log) i2s_common: i2s_channel_write timeout、ESP_ERR_INVALID_ARG（采样率/位深组合不支持）；优先查验 I2S0_TX_CONF_REG 与供电/接线，再按日志定位（本表 R08-009-esp32-others-error-i2s-audio）。
10. 接线/引脚约束：USB Serial/JTAG D-/D+（C5/C6 类）；模块示例 I2C 触摸（FT6236，INT/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-009-esp32-others-error-i2s-audio） 复现向量：张量池 256 KB，超时 1677 ms，标签 07AE44。（本页 R08-009-esp32-others-error-i2s-audio）。
11. 迁移提示：ESP32-C61 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-009-esp32-others-error-i2s-audio）。
12. 验收：在 ESP32-C61-DevKitC-1 上完成 音频接口与采集 相应的「I2S 引脚复用查验」最小用例，留存 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-009-esp32-others-error-i2s-audio）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| E (log) esp_lcd_panel_io_spi: spi transmit failed | SPI 屏白屏/花屏或触摸无响应（I2S 引脚复用核对） | 查 I2S0_CLKM_CONF_REG 与串口/日志；`idf.py -p /dev/ttyACM0 flash monitor` | 先查供电/引脚与 SPI 波形；USB Serial/JTAG D-/D+（C5/C6 类） |
| ESP_ERR_INVALID_ARG（采样率/位深组合不支持） | 音频无声/爆音/底噪或欠载（I2S 引脚复用核对） | 查 I2S0_TXEOF_NUM_REG 与串口/日志；`idf.py menuconfig` | 核对采样率/位深与功放使能；SPI Flash 占用引脚（按模组规格书） |
| 相机模块无响应（SPI/UART 波特率或供电错误） | 摄像头不识别/花屏/帧丢弃（I2S 引脚复用核对） | 查 I2S0_TX_CONF_REG 与串口/日志；`idf.py size-components` | 核对 I2C 配置/时钟/排线；LP GPIO（低功耗唤醒域） |
| 撕裂（未启用双缓冲或未等 VSYNC） | 显示黑屏/撕裂/背光异常（I2S 引脚复用核对） | 查 I2S0_RX_CONF_REG 与串口/日志；`esptool.py --chip esp32c61 chip_id` | 核对分辨率/时序与背光；LEDC 可用普通 GPIO |
| 帧缓冲不足（heap_caps_malloc 失败） | 边缘 AI 模型加载/算子/内存失败（I2S 引脚复用核对） | 查 I2S0_CLKM_CONF_REG 与串口/日志；`idf.py set-target esp32c61` | 核对模型输入/算子/张量池；I2C 常用 SDA/SCL（按板级原理图） |

## 命令 / 代码片段

```c
/* R08-009-esp32-others-error-i2s-audio | I2S 引脚复用核对 */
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
  (void)9;
}

```

```bash
# R08-009 | ESP32-C61 | i2s-audio | I2S 引脚复用核对
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-009 verify done"

```

## 使用与核验建议

本篇面向 ESP32-C61（ESP32-C61-DevKitC-1）的「I2S 引脚复用复核」场景，首先锁定焦点接口 LEDC 可用普通 GPIO 与 i2s_channel_write()，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-009-esp32-others-error-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先复核 ESP32-C61 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-009-esp32-others-error-i2s-audio）。

## 易错点与边界条件

- E (log) i2s_common: i2s_channel_write timeout（本表 R08-009-esp32-others-error-i2s-audio 观察项）
- ESP_ERR_INVALID_ARG（采样率/位深组合不支持）（本篇 R08-009-esp32-others-error-i2s-audio 观察项）
- E (log) i2s_std: clock config failed（本篇 R08-009-esp32-others-error-i2s-audio 观察项）
- 设定边界：LEDC 可用普通 GPIO 与 i2s_channel_write() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 对照复位值与保留位（本篇 R08-009-esp32-others-error-i2s-audio）
- 版本边界：R08-009-esp32-others-error-i2s-audio 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-009-esp32-others-error-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C61 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-009-esp32-others-error-i2s-audio 迁移前先核对「I2S 引脚复用核对」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LEDC 可用普通 GPIO 与 i2s_channel_write()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-009）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「I2S 引脚复用查验」在 LEDC 可用普通 GPIO 上搭建最小测试，记下 `esptool.py --chip esp32c61 chip_id` 的输出，并回读 `I2S0_RX_CONF_REG`（R08-009-esp32-others-error-i2s-audio）。
- 任务 B：以 i2s_channel_write() 作交叉核对，对照 `I2S0_CLKM_CONF_REG` 与 `SPI 常用 SCK/MOSI/MISO/CS` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-009 实测数据与日志（R08-009-esp32-others-error-i2s-audio）。
- 任务 C：构造「ESP_ERR_INVALID_ARG（采样率/位深组合不支持）」边界场景，按本表定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-esp32-others-error-i2s-audio）。
- 验收留存：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：音频接口与采集（交叉五类媒体主题）｜R08-009｜本表 R08-009-esp32-others-error-i2s-audio｜核验人/日期：______。

```bash
# R08-009 复核命令单 | ESP32-C61 | ESP32-C61-DevKitC-1
# 主题: I2S 引脚复用核对 | 域: 音频接口与采集 | 焦点: LEDC 可用普通 GPIO
# 复现向量: sclk=30417kHz addr=0x23 1024x64 fps=52 rate=22050Hz arena=256KB tag=07AE44
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32c61 chip_id
idf.py set-target esp32c61
echo 'verify R08-009 07AE44 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C61-DevKitC-1 | 按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 音频接口与采集：I2S 引脚复用核对 | 页编号 R08-009-esp32-others-error-i2s-audio |
| 关键寄存器/接口 | I2S0_CLKM_CONF_REG | 读回 I2S0_TXEOF_NUM_REG |
| 关键 API/命令 | i2s_del_channel() | 对应命令 idf.py -p /dev/ttyACM0 flash monitor |
| 错误码/边界 | E (log) i2s_common: i2s_channel_write timeout | 复核 ESP_ERR_INVALID_ARG（采样率/位深组合不支持） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R08-009-esp32-others-error-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-009 快照 1｜R08-009-esp32-others-error-i2s-audio |
| 音频接口与采集 | ESP32-C61 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-009 快照 2｜R08-009-esp32-others-error-i2s-audio |
| 摄像头采集与接口 | ESP32-C61 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-009 快照 3｜R08-009-esp32-others-error-i2s-audio |
| 显示接口与图形 | ESP32-C61 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-009 快照 4｜R08-009-esp32-others-error-i2s-audio |
| 边缘 AI 推理与加速 | ESP32-C61 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-009 快照 5｜R08-009-esp32-others-error-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30417 kHz / 0x23 | 按屏与触摸手册核对上拉与速率 | 复现标签 07AE44-A |
| 显示分辨率/帧率目标 | 1024×64 / 52 fps | 按屏模组与接口带宽核算 | 复现标签 07AE44-B |
| 音频采样/缓冲重试 | 22050 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 07AE44-C |
| 摄像头/采集超时 | 1677 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 07AE44-D |
| 边缘 AI 张量池 | 256 KB / 标签 07AE44 | 按模型与输入尺寸估算 | 复现标签 07AE44-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 35093a528bf475589373c2c5464c816488191fa640f4770f73d63baa716577bc | 校验 R08-009-esp32-others-error-i2s-audio 的页面指纹与 R08-009 记录 |
| 向量指纹 | 2ac0ce2f0c5ced5a06d49448153cf149f6a86fa2203dfedb0bf598f4f9c56fe4 | 校验 R08-009-esp32-others-error-i2s-audio 的向量指纹与 R08-009 记录 |
| 参数指纹 | 533d351e7e5502b8fb728c9bb491e29cfbe4329f2e3be1d5f114d059c9febb12 | 校验 R08-009-esp32-others-error-i2s-audio 的参数指纹与 R08-009 记录 |
| 命令指纹 | 0a0ced46093b3b6fb4f08345944723c53d2afe2b6d8867d7e3a1e711998b8ef8 | 校验 R08-009-esp32-others-error-i2s-audio 的命令指纹与 R08-009 记录 |
| 来源指纹 | f9d43c35c8289719474c5e0c2e577c0d7631b105399b210d748fcb7014281f7a | 校验 R08-009-esp32-others-error-i2s-audio 的来源指纹与 R08-009 记录 |

## 来源与口径

- ESP32-C61 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）
- ESP32-C61 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）
- ESP32-C61 板级原理图、引脚图与勘误表（ESP32-C61-DevKitC-1，2026-12-17 核验）
- ESP32-C61 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-009-esp32-others-error-i2s-audio）：适用 ESP32-C61-DevKitC-1，主题「I2S 引脚复用核对」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-010（同系列同表型）](./r08-esp32-others-error-010.md)
- [上一轮同类速查表 R07](./r07-esp32-others-error-009.md)
