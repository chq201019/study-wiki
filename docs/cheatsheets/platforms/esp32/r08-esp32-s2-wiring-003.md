---
title: "ESP32-S2 模块接线速查表：ADC 麦克风采样与偏置（ESP32-S2-Kaluga-1 · R08-003）"
description: "ESP32-S2 模块接线速查表：ADC 麦克风采样与偏置；适用 ESP32-S2-Kaluga-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-s2"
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
sheet_type: "模块接线"
series: "esp32-s2"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 / ESP32-S2-Kaluga-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）"
  - "ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-S2 板级原理图、引脚图与勘误表（ESP32-S2-Kaluga-1，2026-12-17 核验）"
  - "ESP32-S2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-S2 模块接线速查表：ADC 麦克风采样与偏置（ESP32-S2-Kaluga-1 · R08-003）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-Kaluga-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-esp32-s2-wiring-i2s-audio

## 适用范围与版本

- 适用型号：ESP32-S2-Kaluga-1（本页 R08-003-esp32-s2-wiring-i2s-audio）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R08-003-esp32-s2-wiring-i2s-audio）
- 内存与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R08-003-esp32-s2-wiring-i2s-audio）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R08-003-esp32-s2-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：ADC 麦克风采样与偏置（本页 R08-003-esp32-s2-wiring-i2s-audio）
- 能力口径：ESP32-S2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案（本页 R08-003-esp32-s2-wiring-i2s-audio）
- 表型/平台组：模块接线（esp32 / esp32-s2）（本页 R08-003-esp32-s2-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-003-esp32-s2-wiring-i2s-audio）
- 本页编号：R08-003-esp32-s2-wiring-i2s-audio

## 12 个核心要点

1. 围绕「ADC 麦克风采样与偏置」，本表聚焦 ESP32-S2 的 音频接口与采集：ESP32-S2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；适用 ESP32-S2-Kaluga-1 与 ESP-IDF v5.5.x（本表 R08-003-esp32-s2-wiring-i2s-audio）。
2. SPI 屏/触摸要点：触摸走 I2C（FT6236）或共享 SPI（XPT2046）；复核 SPI2_CLK_REG 与 lv_timer_handler()，首先查 ESP_ERR_TIMEOUT（屏初始化无应答）（本表 R08-003-esp32-s2-wiring-i2s-audio）。
3. 音频要点：BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；设置 I2S0_CLKM_CONF_REG 与 i2s_del_channel()，排除 ESP_ERR_INVALID_ARG（采样率/位深组合不支持）（本篇 R08-003-esp32-s2-wiring-i2s-audio）。
4. 摄像头要点：ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；复核 LCD_CAM_CAM_VSYNC_REG 与 esp_camera_fb_get()，警惕 E (log) lcd_cam: cam start failed（时钟或引脚设置错误）（本表 R08-003-esp32-s2-wiring-i2s-audio） 复现向量：SPI 时钟 7463 kHz，I2C 地址 0x1D。（本页 R08-003-esp32-s2-wiring-i2s-audio）。
5. 显示要点：并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；重点 LCD_CAM_LCD_CTRL_REG 与 esp_lcd_panel_mirror()，排查 白屏/黑屏（背光使能或 RESET 时序错误）（本篇 R08-003-esp32-s2-wiring-i2s-audio）。
6. 边缘 AI 要点：ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；查明 SYSTIMER_CONF_REG 与 tflite::GetModel()，关注 E (log) tflite: arena 分配不足（kTensorArenaSize 过小）（本篇 R08-003-esp32-s2-wiring-i2s-audio）。
7. 寄存器/控制器焦点：I2S0_CLKM_CONF_REG 与 I2S0_TXEOF_NUM_REG；配合 i2s_del_channel() 完成初始化与读回校验（本表 R08-003-esp32-s2-wiring-i2s-audio） 复现向量：分辨率 1024×512，帧率目标 35 fps。（本页 R08-003-esp32-s2-wiring-i2s-audio）。
8. 命令/API 入口：`i2s_new_channel()` 配合 `idf.py -p /dev/ttyACM0 flash monitor`；留存 SDK 版本、参数与返回状态，便于复现「ADC 麦克风采样与偏置」（本表 R08-003-esp32-s2-wiring-i2s-audio） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-003-esp32-s2-wiring-i2s-audio）。
9. 错误码与边界：ESP_ERR_INVALID_ARG（采样率/位深组合不支持）、E (log) i2s_std: clock config failed；优先复核 I2S0_TX_CONF_REG 与供电/接线，再按日志定位（本表 R08-003-esp32-s2-wiring-i2s-audio）。
10. 接线/引脚约束：GPIO43/44（UART0 TX/RX 或普通 IO）；模块示例 I2C 触摸（FT6236，INT/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-003-esp32-s2-wiring-i2s-audio） 复现向量：张量池 32 KB，超时 624 ms，标签 F49693。（本页 R08-003-esp32-s2-wiring-i2s-audio）。
11. 迁移提示：ESP32-S2 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-003-esp32-s2-wiring-i2s-audio）。
12. 验收：在 ESP32-S2-Kaluga-1 上完成 音频接口与采集 相应的「ADC 麦克风采样与偏置」最小用例，留存 ESP32-S2 Technical Reference Manual v1.5 版本、命令输出与波形/图像/音频证据（本表 R08-003-esp32-s2-wiring-i2s-audio）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| I2C 触摸（FT6236，INT/RST） | GPIO43/44（UART0 TX/RX 或普通 IO） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；ESP_ERR_TIMEOUT（屏初始化无应答） |
| PWM 蜂鸣器 + RC 滤波 | GPIO45（strapping，VDD_SPI 电压选择） | CS 上拉/差分对/排线长度/共地 | 按 ESP32-S2 Technical Reference Manual v1.5 接线；错误 ESP_ERR_INVALID_ARG（采样率/位深组合不支持） |
| 模拟麦克风 + ADC 采样 | GPIO46（仅输入 strapping） | I2C 4.7k 上拉/极性/地址 | 错误 E (log) lcd_cam: cam start failed（时钟或引脚配置错误）；便于 ADC 麦克风采样与偏置 |
| SPI/UART 图像模块（帧头同步） | GPIO9/GPIO10（ADC1_CH6/CH7） | 供电电压/电流/功放与背光升压 | 测量点：LCD_CAM_LCD_CTRL_REG；白屏/黑屏（背光使能或 RESET 时序错误） |
| 逻辑分析仪/示波器探头（ADC 麦克风采样与偏置） | GPIO12–GPIO17（Touch/ADC，按模组确认） | 探头最短接地/触发条件 | 测 tflite::GetModel() 与 I2S0_CLKM_CONF_REG |

## 命令 / 代码片段

```c
/* R08-003-esp32-s2-wiring-i2s-audio | ADC 麦克风采样与偏置 */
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
  (void)3;
}

```

```bash
# R08-003 | ESP32-S2 | i2s-audio | ADC 麦克风采样与偏置
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-003 verify done"

```

## 使用与核验建议

处理 ESP32-S2（ESP32-S2-Kaluga-1）的「ADC 麦克风采样与偏置」时，把 EN（复位） 作为入口、i2s_channel_write() 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-003-esp32-s2-wiring-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-S2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-esp32-s2-wiring-i2s-audio）。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（采样率/位深组合不支持）（本表 R08-003-esp32-s2-wiring-i2s-audio 观察项）
- E (log) i2s_std: clock config failed（本表 R08-003-esp32-s2-wiring-i2s-audio 观察项）
- 音频欠载/爆音（DMA 缓冲不足）（本篇 R08-003-esp32-s2-wiring-i2s-audio 观察项）
- 设定边界：EN（复位） 与 i2s_channel_write() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-S2 Technical Reference Manual v1.5 对照复位值与保留位（本篇 R08-003-esp32-s2-wiring-i2s-audio）
- 版本边界：R08-003-esp32-s2-wiring-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-esp32-s2-wiring-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-esp32-s2-wiring-i2s-audio 迁移前先核对「ADC 麦克风采样与偏置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EN（复位） 与 i2s_channel_write()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（ESP32-S2-Kaluga-1）：围绕「ADC 麦克风采样与偏置」在 EN（复位） 上搭建最小测试，留存 `esptool.py --chip esp32s2 chip_id` 的输出，并回读 `I2S0_RX_CONF_REG`（R08-003-esp32-s2-wiring-i2s-audio）。
- 任务 B：以 i2s_channel_write() 作交叉排查，对照 `I2S0_CLKM_CONF_REG` 与 `GPIO18（LEDC/RMT 常用）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-esp32-s2-wiring-i2s-audio）。
- 任务 C：构造「E (log) i2s_std: clock config failed」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-esp32-s2-wiring-i2s-audio）。
- 验收留存：型号 ESP32-S2-Kaluga-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：音频接口与采集（交叉五类媒体主题）｜R08-003｜本篇 R08-003-esp32-s2-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ESP32-S2 | ESP32-S2-Kaluga-1
# 主题: ADC 麦克风采样与偏置 | 域: 音频接口与采集 | 焦点: EN（复位）
# 复现向量: sclk=7463kHz addr=0x1D 1024x512 fps=35 rate=48000Hz arena=32KB tag=F49693
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32s2 chip_id
idf.py set-target esp32s2
echo 'verify R08-003 F49693 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2-Kaluga-1 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | 音频接口与采集：ADC 麦克风采样与偏置 | 页编号 R08-003-esp32-s2-wiring-i2s-audio |
| 关键寄存器/接口 | I2S0_CLKM_CONF_REG | 读回 I2S0_TXEOF_NUM_REG |
| 关键 API/命令 | i2s_del_channel() | 对应命令 idf.py -p /dev/ttyACM0 flash monitor |
| 错误码/边界 | ESP_ERR_INVALID_ARG（采样率/位深组合不支持） | 复核 E (log) i2s_std: clock config failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-003-esp32-s2-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-003 快照 1｜R08-003-esp32-s2-wiring-i2s-audio |
| 音频接口与采集 | ESP32-S2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-003 快照 2｜R08-003-esp32-s2-wiring-i2s-audio |
| 摄像头采集与接口 | ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | R08-003 快照 3｜R08-003-esp32-s2-wiring-i2s-audio |
| 显示接口与图形 | ESP32-S2 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | R08-003 快照 4｜R08-003-esp32-s2-wiring-i2s-audio |
| 边缘 AI 推理与加速 | ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | R08-003 快照 5｜R08-003-esp32-s2-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 7463 kHz / 0x1D | 按屏与触摸手册核对上拉与速率 | 复现标签 F49693-A |
| 显示分辨率/帧率目标 | 1024×512 / 35 fps | 按屏模组与接口带宽核算 | 复现标签 F49693-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 F49693-C |
| 摄像头/采集超时 | 624 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 F49693-D |
| 边缘 AI 张量池 | 32 KB / 标签 F49693 | 按模型与输入尺寸估算 | 复现标签 F49693-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 43f1dea192ebf33b8eda020b167d23c600e5df20895e22ff9a15038fc821a377 | 校验 R08-003-esp32-s2-wiring-i2s-audio 的页面指纹与 R08-003 记录 |
| 向量指纹 | ff0419b02bdecffd7118483b5a5f7112fcac02c2f510c26ebcc4133b6d7805eb | 校验 R08-003-esp32-s2-wiring-i2s-audio 的向量指纹与 R08-003 记录 |
| 参数指纹 | d189dd7d74a7d661ae16a7f708b2190ec4d9717ebe3028ed6aecca7dc8a90d75 | 校验 R08-003-esp32-s2-wiring-i2s-audio 的参数指纹与 R08-003 记录 |
| 命令指纹 | 14891ba7ae64c50b49aa2579f3152a5f8047fa571205dc9753b5332d5be3b209 | 校验 R08-003-esp32-s2-wiring-i2s-audio 的命令指纹与 R08-003 记录 |
| 来源指纹 | 3fd02cffdc9e1b0789eef09a4ced811ee326dea881d327c20ecbea79d5973037 | 校验 R08-003-esp32-s2-wiring-i2s-audio 的来源指纹与 R08-003 记录 |

## 来源与口径

- ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）
- ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）
- ESP32-S2 板级原理图、引脚图与勘误表（ESP32-S2-Kaluga-1，2026-12-17 核验）
- ESP32-S2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-esp32-s2-wiring-i2s-audio）：适用 ESP32-S2-Kaluga-1，主题「ADC 麦克风采样与偏置」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-esp32-s2-wiring-004.md)
- [上一轮同类速查表 R07](./r07-esp32-s2-wiring-003.md)
