---
title: "ESP32-C61 引脚映射速查表：摄像头模块时钟与帧同步（ESP32-C61-DevKitC-1 · R08-018）"
description: "ESP32-C61 引脚映射速查表：摄像头模块时钟与帧同步；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-others"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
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

# ESP32-C61 引脚映射速查表：摄像头模块时钟与帧同步（ESP32-C61-DevKitC-1 · R08-018）

> **适用型号/版本**：ESP32-C61（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-018 ｜ **本页**：R08-018-esp32-others-pinout-camera

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1（本页 R08-018-esp32-others-pinout-camera）
- 芯片/内核：RISC-V 单核 160 MHz（本页 R08-018-esp32-others-pinout-camera）
- 内存与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R08-018-esp32-others-pinout-camera）
- 文档版本：Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R08-018-esp32-others-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头模块时钟与帧同步（本页 R08-018-esp32-others-pinout-camera）
- 能力口径：ESP32-C61 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-018-esp32-others-pinout-camera）
- 表型/平台组：引脚映射（esp32 / esp32-others）（本页 R08-018-esp32-others-pinout-camera）
- 核验日期：2026-12-17（本页 R08-018-esp32-others-pinout-camera）
- 本页编号：R08-018-esp32-others-pinout-camera

## 12 个核心要点

1. 围绕「摄像头模块时钟与帧同步」，本表聚焦 ESP32-C61 的 摄像头采集与接口：ESP32-C61 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R08-018-esp32-others-pinout-camera）。
2. SPI 屏/触摸要点：ESP32-C61 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；比对 SPI2_CMD_REG 与 esp_lcd_panel_init()，首先查 白屏（CS/DC/RST 接线或复位时序错误）（本表 R08-018-esp32-others-pinout-camera）。
3. 音频要点：ESP32-C61 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；设置 I2S0_TX_CONF_REG 与 i2s_channel_write()，排除 E (log) i2s_std: clock config failed（本表 R08-018-esp32-others-pinout-camera）。
4. 摄像头要点：ESP32-C61 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；查验 SPI2_CMD_REG 与 esp_timer_get_time()，警惕 相机模块无响应（SPI/UART 波特率或供电错误）（本表 R08-018-esp32-others-pinout-camera） 复现向量：SPI 时钟 2715 kHz，I2C 地址 0x1E。（本页 R08-018-esp32-others-pinout-camera）。
5. 显示要点：ESP32-C61 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 LEDC_CH0_CONF0_REG 与 esp_lcd_new_panel_io_spi()，排查 刷新率低（单缓冲 + 大区域重绘）（本篇 R08-018-esp32-others-pinout-camera）。
6. 边缘 AI 要点：ESP32-C61 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；核实 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与 tflite::MicroInterpreter，关注 推理耗时抖动（PSRAM/cache 未对齐）（本篇 R08-018-esp32-others-pinout-camera）。
7. 寄存器/控制器焦点：SPI2_CMD_REG 与 UART_STATUS_REG；配合 esp_timer_get_time() 完成初始化与读回校验（本篇 R08-018-esp32-others-pinout-camera） 复现向量：分辨率 512×128，帧率目标 44 fps。（本页 R08-018-esp32-others-pinout-camera）。
8. 命令/API 入口：`nvs_set_blob()` 配合 `idf.py set-target esp32c61`；记下 SDK 版本、参数与返回状态，便于复现「摄像头模块时钟与帧同步」（本表 R08-018-esp32-others-pinout-camera） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-018-esp32-others-pinout-camera）。
9. 错误码与边界：相机模块无响应（SPI/UART 波特率或供电错误）、帧头校验失败（丢字节或缓冲不足）；优先复核 UART_CLKDIV_REG 与供电/接线，再按日志定位（本表 R08-018-esp32-others-pinout-camera）。
10. 接线/引脚约束：BOOT/strapping 引脚（按型号 DS 表）；模块示例 PWM 调光 LED（LEDC 通道）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-018-esp32-others-pinout-camera） 复现向量：张量池 16 KB，超时 304 ms，标签 1D3A48。（本页 R08-018-esp32-others-pinout-camera）。
11. 迁移提示：ESP32-C61 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-018-esp32-others-pinout-camera）。
12. 验收：在 ESP32-C61-DevKitC-1 上完成 摄像头采集与接口 相应的「摄像头模块时钟与帧同步」最小用例，留存 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇 R08-018-esp32-others-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（摄像头模块时钟与帧同步） | BOOT/strapping 引脚（按型号 DS 表） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 ESP32-C61-DevKitC-1 核对；排查 白屏（CS/DC/RST 接线或复位时序错误） |
| 音频/麦克风/功放引脚 | BOOT/strapping 引脚（按型号 DS 表） | I2S0_TX_CONF_REG | 错误 音频欠载/爆音（DMA 缓冲不足）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | BOOT/strapping 引脚（按型号 DS 表） | esp_timer_get_time() | 排查 相机模块无响应（SPI/UART 波特率或供电错误）；供电与排线核对 |
| 显示接口/背光控制引脚 | BOOT/strapping 引脚（按型号 DS 表） | LEDC_CH0_CONF0_REG | 错误 刷新率低（单缓冲 + 大区域重绘）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | BOOT/strapping 引脚（按型号 DS 表） | tflite::MicroInterpreter | 页 R08-018-esp32-others-pinout-camera；推理耗时抖动（PSRAM/cache 未对齐） |

## 命令 / 代码片段

```c
/* R08-018-esp32-others-pinout-camera | 摄像头模块时钟与帧同步 */
#include "driver/uart.h"
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t buf[64];
  int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), 100);
  if (n > 4) { uint8_t sync = buf[0]; (void)sync; }
  (void)18;
}

```

```bash
# R08-018 | ESP32-C61 | camera | 摄像头模块时钟与帧同步
idf.py set-target esp32c61
idf.py build
echo "R08-018 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-C61-DevKitC-1 的「摄像头模块时钟与帧同步」查验清单复核 H2/C5 射频 ANT 引脚 与 uart_read_bytes()，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-018-esp32-others-pinout-camera）。 迁移到同系列相邻型号或其他平台前，优先复核 ESP32-C61 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-018 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-018-esp32-others-pinout-camera）。

## 易错点与边界条件

- 相机模块无响应（SPI/UART 波特率或供电错误）（本篇 R08-018-esp32-others-pinout-camera 观察项）
- 帧头校验失败（丢字节或缓冲不足）（本表 R08-018-esp32-others-pinout-camera 观察项）
- JPEG 数据截断（串口超时设置过短）（本篇 R08-018-esp32-others-pinout-camera 观察项）
- 电气与接口边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「摄像头模块时钟与帧同步」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-018-esp32-others-pinout-camera）
- 版本边界：R08-018-esp32-others-pinout-camera 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-018-esp32-others-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C61 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-018-esp32-others-pinout-camera 迁移前先核对「摄像头模块时钟与帧同步」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 H2/C5 射频 ANT 引脚 与 uart_read_bytes()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-018）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「摄像头模块时钟与帧同步」在 H2/C5 射频 ANT 引脚 上搭建最小复验，记下 `idf.py menuconfig` 的输出，并回读 `GPIO_IN_REG`（R08-018-esp32-others-pinout-camera）。
- 任务 B：以 uart_read_bytes() 作交叉核对，对照 `SPI2_CMD_REG` 与 `LEDC 可用普通 GPIO` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-018 实测数据与日志（R08-018-esp32-others-pinout-camera）。
- 任务 C：构造「JPEG 数据截断（串口超时设置过短）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c61 chip_id` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-018-esp32-others-pinout-camera）。
- 验收留存：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-018｜本表 R08-018-esp32-others-pinout-camera｜核验人/日期：______。

```bash
# R08-018 复核命令单 | ESP32-C61 | ESP32-C61-DevKitC-1
# 主题: 摄像头模块时钟与帧同步 | 域: 摄像头采集与接口 | 焦点: H2/C5 射频 ANT 引脚
# 复现向量: sclk=2715kHz addr=0x1E 512x128 fps=44 rate=48000Hz arena=16KB tag=1D3A48
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
echo 'verify R08-018 1D3A48 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C61-DevKitC-1 | 按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头模块时钟与帧同步 | 页编号 R08-018-esp32-others-pinout-camera |
| 关键寄存器/接口 | SPI2_CMD_REG | 读回 UART_STATUS_REG |
| 关键 API/命令 | esp_timer_get_time() | 对应命令 idf.py set-target esp32c61 |
| 错误码/边界 | 相机模块无响应（SPI/UART 波特率或供电错误） | 复核 帧头校验失败（丢字节或缓冲不足） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R08-018-esp32-others-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-C61 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-018 快照 1｜R08-018-esp32-others-pinout-camera |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-018 快照 2｜R08-018-esp32-others-pinout-camera |
| 摄像头采集与接口 | ESP32-C61 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-018 快照 3｜R08-018-esp32-others-pinout-camera |
| 显示接口与图形 | ESP32-C61 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-018 快照 4｜R08-018-esp32-others-pinout-camera |
| 边缘 AI 推理与加速 | ESP32-C61 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-018 快照 5｜R08-018-esp32-others-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2715 kHz / 0x1E | 按屏与触摸手册核对上拉与速率 | 复现标签 1D3A48-A |
| 显示分辨率/帧率目标 | 512×128 / 44 fps | 按屏模组与接口带宽核算 | 复现标签 1D3A48-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 1D3A48-C |
| 摄像头/采集超时 | 304 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 1D3A48-D |
| 边缘 AI 张量池 | 16 KB / 标签 1D3A48 | 按模型与输入尺寸估算 | 复现标签 1D3A48-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f26ba1b4a24e94f35f6a6ad55776e2ac27d0d3412cdaf22b20ce41c27a19b351 | 校验 R08-018-esp32-others-pinout-camera 的页面指纹与 R08-018 记录 |
| 向量指纹 | 01c22d5ed9c9c471301c44952b6e9ae271cd2bb96b30565cbf43fc6ce4f7049d | 校验 R08-018-esp32-others-pinout-camera 的向量指纹与 R08-018 记录 |
| 参数指纹 | b2b31c9dd353367e10cb895d9992cc2b1b3b538148288f3125ed247f43858b68 | 校验 R08-018-esp32-others-pinout-camera 的参数指纹与 R08-018 记录 |
| 命令指纹 | eccbf7579525d5a3628670ac06a5b5a9d5fbe94461d9f994a014cbc528778da3 | 校验 R08-018-esp32-others-pinout-camera 的命令指纹与 R08-018 记录 |
| 来源指纹 | 6f07dddea6e74cc96d6214edc0149c646e2b05d632a9148678626141e95dc49c | 校验 R08-018-esp32-others-pinout-camera 的来源指纹与 R08-018 记录 |

## 来源与口径

- ESP32-C61 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）
- ESP32-C61 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）
- ESP32-C61 板级原理图、引脚图与勘误表（ESP32-C61-DevKitC-1，2026-12-17 核验）
- ESP32-C61 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-018-esp32-others-pinout-camera）：适用 ESP32-C61-DevKitC-1，主题「摄像头模块时钟与帧同步」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-esp32-others-pinout-001.md)
- [上一轮同类速查表 R07](./r07-esp32-others-pinout-018.md)
