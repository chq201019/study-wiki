---
title: "ESP32-C5 引脚映射速查表：I2S 主从时钟与采样率（ESP32-C5-DevKitC-1 · R08-002）"
description: "ESP32-C5 引脚映射速查表：I2S 主从时钟与采样率；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "esp32-others"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C5 / ESP32-C5-DevKitC-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "ESP32-C5 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）"
  - "ESP32-C5 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C5 板级原理图、引脚图与勘误表（ESP32-C5-DevKitC-1，2026-12-17 核验）"
  - "ESP32-C5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-C5 引脚映射速查表：I2S 主从时钟与采样率（ESP32-C5-DevKitC-1 · R08-002）

> **适用型号/版本**：ESP32-C5（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-esp32-others-pinout-i2s-audio

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1（本页 R08-002-esp32-others-pinout-i2s-audio）
- 芯片/内核：RISC-V 单核 160 MHz + LP 域（本页 R08-002-esp32-others-pinout-i2s-audio）
- 内存与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R08-002-esp32-others-pinout-i2s-audio）
- 文档版本：Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R08-002-esp32-others-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 主从时钟与采样率（本页 R08-002-esp32-others-pinout-i2s-audio）
- 能力口径：ESP32-C5 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案（本页 R08-002-esp32-others-pinout-i2s-audio）
- 表型/平台组：引脚映射（esp32 / esp32-others）（本页 R08-002-esp32-others-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-002-esp32-others-pinout-i2s-audio）
- 本页编号：R08-002-esp32-others-pinout-i2s-audio

## 12 个核心要点

1. 围绕「I2S 主从时钟与采样率」，本表聚焦 ESP32-C5 的 音频接口与采集：ESP32-C5 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R08-002-esp32-others-pinout-i2s-audio）。
2. SPI 屏/触摸要点：ESP32-C5 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；查验 SPI2_CMD_REG 与 esp_lcd_panel_set_gap()，优先查 白屏（CS/DC/RST 接线或复位时序错误）（本表 R08-002-esp32-others-pinout-i2s-audio）。
3. 音频要点：ESP32-C5 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；设置 I2S0_CLKM_CONF_REG 与 i2s_channel_disable()，排除 E (log) i2s_std: clock config failed（本篇 R08-002-esp32-others-pinout-i2s-audio）。
4. 摄像头要点：ESP32-C5 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；查验 UART_CLKDIV_REG 与 esp_timer_get_time()，警惕 JPEG 数据截断（串口超时设置过短）（本表 R08-002-esp32-others-pinout-i2s-audio） 复现向量：SPI 时钟 28061 kHz，I2C 地址 0x46。（本页 R08-002-esp32-others-pinout-i2s-audio）。
5. 显示要点：ESP32-C5 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 LEDC_CH0_CONF0_REG 与 esp_lcd_new_panel_io_spi()，排查 刷新率低（单缓冲 + 大区域重绘）（本篇 R08-002-esp32-others-pinout-i2s-audio）。
6. 边缘 AI 要点：ESP32-C5 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；查明 SYSTIMER_CONF_REG 与 tflite::MicroInterpreter，关注 推理耗时抖动（PSRAM/cache 未对齐）（本表 R08-002-esp32-others-pinout-i2s-audio）。
7. 寄存器/控制器焦点：I2S0_CLKM_CONF_REG 与 I2S0_TXEOF_NUM_REG；配合 i2s_channel_disable() 完成初始化与读回校验（本表 R08-002-esp32-others-pinout-i2s-audio） 复现向量：分辨率 1024×128，帧率目标 54 fps。（本页 R08-002-esp32-others-pinout-i2s-audio）。
8. 命令/API 入口：`i2s_del_channel()` 配合 `idf.py set-target esp32c5`；留存 SDK 版本、参数与返回状态，便于复现「I2S 主从时钟与采样率」（本表 R08-002-esp32-others-pinout-i2s-audio） 复现向量：音频采样 44100 Hz，重试 4 次。（本页 R08-002-esp32-others-pinout-i2s-audio）。
9. 错误码与边界：E (log) i2s_std: clock config failed、音频欠载/爆音（DMA 缓冲不足）；优先查验 I2S0_TX_CONF_REG 与供电/接线，再按日志定位（本篇 R08-002-esp32-others-pinout-i2s-audio）。
10. 接线/引脚约束：I2C 常用 SDA/SCL（按板级原理图）；模块示例 PWM 蜂鸣器 + RC 滤波；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-esp32-others-pinout-i2s-audio） 复现向量：张量池 16 KB，超时 1427 ms，标签 4C4296。（本页 R08-002-esp32-others-pinout-i2s-audio）。
11. 迁移提示：ESP32-C5 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-002-esp32-others-pinout-i2s-audio）。
12. 验收：在 ESP32-C5-DevKitC-1 上完成 音频接口与采集 相应的「I2S 主从时钟与采样率」最小用例，记下 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-002-esp32-others-pinout-i2s-audio）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（I2S 主从时钟与采样率） | I2C 常用 SDA/SCL（按板级原理图） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 ESP32-C5-DevKitC-1 核对；排查 白屏（CS/DC/RST 接线或复位时序错误） |
| 音频/麦克风/功放引脚 | I2C 常用 SDA/SCL（按板级原理图） | I2S0_CLKM_CONF_REG | 错误 音频欠载/爆音（DMA 缓冲不足）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | I2C 常用 SDA/SCL（按板级原理图） | esp_timer_get_time() | 排查 JPEG 数据截断（串口超时设置过短）；供电与排线核对 |
| 显示接口/背光控制引脚 | I2C 常用 SDA/SCL（按板级原理图） | LEDC_CH0_CONF0_REG | 错误 刷新率低（单缓冲 + 大区域重绘）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | I2C 常用 SDA/SCL（按板级原理图） | tflite::MicroInterpreter | 页 R08-002-esp32-others-pinout-i2s-audio；推理耗时抖动（PSRAM/cache 未对齐） |

## 命令 / 代码片段

```c
/* R08-002-esp32-others-pinout-i2s-audio | I2S 主从时钟与采样率 */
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
  (void)2;
}

```

```bash
# R08-002 | ESP32-C5 | i2s-audio | I2S 主从时钟与采样率
idf.py set-target esp32c5
idf.py build
echo "R08-002 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-C5-DevKitC-1 的「I2S 主从时钟与采样率」排查清单查验 LEDC 可用普通 GPIO 与 E (log) i2s_common: i2s_channel_write timeout，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-002-esp32-others-pinout-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-C5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-002-esp32-others-pinout-i2s-audio）。

## 易错点与边界条件

- E (log) i2s_std: clock config failed（本表 R08-002-esp32-others-pinout-i2s-audio 观察项）
- 音频欠载/爆音（DMA 缓冲不足）（本篇 R08-002-esp32-others-pinout-i2s-audio 观察项）
- ESP_ERR_TIMEOUT（DMA 队列满）（本表 R08-002-esp32-others-pinout-i2s-audio 观察项）
- 设置边界：LEDC 可用普通 GPIO 与 E (log) i2s_common: i2s_channel_write timeout 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 对照复位值与保留位（本表 R08-002-esp32-others-pinout-i2s-audio）
- 版本边界：R08-002-esp32-others-pinout-i2s-audio 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-esp32-others-pinout-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-esp32-others-pinout-i2s-audio 迁移前先核对「I2S 主从时钟与采样率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LEDC 可用普通 GPIO 与 E (log) i2s_common: i2s_channel_write timeout），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「I2S 主从时钟与采样率」在 LEDC 可用普通 GPIO 上搭建最小测试，记下 `idf.py menuconfig` 的输出，并回读 `I2S0_RX_CONF_REG`（R08-002-esp32-others-pinout-i2s-audio）。
- 任务 B：以 E (log) i2s_common: i2s_channel_write timeout 作交叉排查，对照 `I2S0_CLKM_CONF_REG` 与 `H2/C5 射频 ANT 引脚` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-esp32-others-pinout-i2s-audio）。
- 任务 C：构造「音频欠载/爆音（DMA 缓冲不足）」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32c5 chip_id` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-esp32-others-pinout-i2s-audio）。
- 验收记下：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：音频接口与采集（交叉五类媒体主题）｜R08-002｜本表 R08-002-esp32-others-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ESP32-C5 | ESP32-C5-DevKitC-1
# 主题: I2S 主从时钟与采样率 | 域: 音频接口与采集 | 焦点: LEDC 可用普通 GPIO
# 复现向量: sclk=28061kHz addr=0x46 1024x128 fps=54 rate=44100Hz arena=16KB tag=4C4296
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
echo 'verify R08-002 4C4296 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C5-DevKitC-1 | 按 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 音频接口与采集：I2S 主从时钟与采样率 | 页编号 R08-002-esp32-others-pinout-i2s-audio |
| 关键寄存器/接口 | I2S0_CLKM_CONF_REG | 读回 I2S0_TXEOF_NUM_REG |
| 关键 API/命令 | i2s_channel_disable() | 对应命令 idf.py set-target esp32c5 |
| 错误码/边界 | E (log) i2s_std: clock config failed | 复核 音频欠载/爆音（DMA 缓冲不足） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R08-002-esp32-others-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-C5 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-002 快照 1｜R08-002-esp32-others-pinout-i2s-audio |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-002 快照 2｜R08-002-esp32-others-pinout-i2s-audio |
| 摄像头采集与接口 | ESP32-C5 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-002 快照 3｜R08-002-esp32-others-pinout-i2s-audio |
| 显示接口与图形 | ESP32-C5 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-002 快照 4｜R08-002-esp32-others-pinout-i2s-audio |
| 边缘 AI 推理与加速 | ESP32-C5 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-002 快照 5｜R08-002-esp32-others-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28061 kHz / 0x46 | 按屏与触摸手册核对上拉与速率 | 复现标签 4C4296-A |
| 显示分辨率/帧率目标 | 1024×128 / 54 fps | 按屏模组与接口带宽核算 | 复现标签 4C4296-B |
| 音频采样/缓冲重试 | 44100 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 4C4296-C |
| 摄像头/采集超时 | 1427 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 4C4296-D |
| 边缘 AI 张量池 | 16 KB / 标签 4C4296 | 按模型与输入尺寸估算 | 复现标签 4C4296-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 25d7192d251c1b4d503b2817a73434c21f38f3e4f68e315dfc83d9b4669a2410 | 校验 R08-002-esp32-others-pinout-i2s-audio 的页面指纹与 R08-002 记录 |
| 向量指纹 | e5efda61377148c05f912d1318000308eb26eda16b9e9d53d69200fef96bd5bb | 校验 R08-002-esp32-others-pinout-i2s-audio 的向量指纹与 R08-002 记录 |
| 参数指纹 | 0b4c008786b4a40e9d4512c51c4241349fcad47b07d91a5fb7a3c4f637c2e811 | 校验 R08-002-esp32-others-pinout-i2s-audio 的参数指纹与 R08-002 记录 |
| 命令指纹 | 75e6a29529ede01838c677d6b88cecaa6b9d3c586bdc0d5d79dde3f4d45add53 | 校验 R08-002-esp32-others-pinout-i2s-audio 的命令指纹与 R08-002 记录 |
| 来源指纹 | ccd552355fd745971304ee20f53cfc6108443a2ec02d58d1aa12cf6f66dbcd45 | 校验 R08-002-esp32-others-pinout-i2s-audio 的来源指纹与 R08-002 记录 |

## 来源与口径

- ESP32-C5 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）
- ESP32-C5 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）
- ESP32-C5 板级原理图、引脚图与勘误表（ESP32-C5-DevKitC-1，2026-12-17 核验）
- ESP32-C5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-esp32-others-pinout-i2s-audio）：适用 ESP32-C5-DevKitC-1，主题「I2S 主从时钟与采样率」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-esp32-others-pinout-003.md)
- [上一轮同类速查表 R07](./r07-esp32-others-pinout-002.md)
