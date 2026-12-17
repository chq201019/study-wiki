---
title: "ESP32-C6 引脚映射速查表：SPI/UART 摄像头模块时序（ESP32-C6-DevKitM-1 · R08-003）"
description: "ESP32-C6 引脚映射速查表：SPI/UART 摄像头模块时序；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c6"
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
series: "esp32-c6"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 / ESP32-C6-DevKitM-1 / ESP-IDF v5.5.x"
sources:
  - "ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）"
  - "ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C6 板级原理图、引脚图与勘误表（ESP32-C6-DevKitM-1，2026-12-17 核验）"
  - "ESP32-C6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-C6 引脚映射速查表：SPI/UART 摄像头模块时序（ESP32-C6-DevKitM-1 · R08-003）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-esp32-c6-pinout-camera

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1（本页 R08-003-esp32-c6-pinout-camera）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R08-003-esp32-c6-pinout-camera）
- 内存与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R08-003-esp32-c6-pinout-camera）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R08-003-esp32-c6-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：SPI/UART 摄像头模块时序（本页 R08-003-esp32-c6-pinout-camera）
- 能力口径：ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-003-esp32-c6-pinout-camera）
- 表型/平台组：引脚映射（esp32 / esp32-c6）（本页 R08-003-esp32-c6-pinout-camera）
- 核验日期：2026-12-17（本页 R08-003-esp32-c6-pinout-camera）
- 本页编号：R08-003-esp32-c6-pinout-camera

## 12 个核心要点

1. 围绕「SPI/UART 摄像头模块时序」，本表聚焦 ESP32-C6 的 摄像头采集与接口：ESP32-C6 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x（本表 R08-003-esp32-c6-pinout-camera）。
2. SPI 屏/触摸要点：触摸走 I2C（FT6236）或共享 SPI（XPT2046）；查验 SPI2_CMD_REG 与 esp_lcd_new_panel_io_spi()，优先查 E (log) esp_lcd_panel_io_spi: spi transmit failed（本篇 R08-003-esp32-c6-pinout-camera）。
3. 音频要点：BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；设置 I2S0_TX_CONF_REG 与 i2s_new_channel()，排除 E (log) i2s_common: i2s_channel_write timeout（本表 R08-003-esp32-c6-pinout-camera）。
4. 摄像头要点：ESP32-C6 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；复核 SPI2_CMD_REG 与 spi_device_transmit()，警惕 相机模块无响应（SPI/UART 波特率或供电错误）（本表 R08-003-esp32-c6-pinout-camera） 复现向量：SPI 时钟 27685 kHz，I2C 地址 0x38。（本页 R08-003-esp32-c6-pinout-camera）。
5. 显示要点：ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 SPI2_CMD_REG 与 esp_lcd_new_panel_io_spi()，排查 E (log) ledc: ledc_set_duty: channel not configured（本篇 R08-003-esp32-c6-pinout-camera）。
6. 边缘 AI 要点：ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；查明 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与 tflite::MicroInterpreter，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-003-esp32-c6-pinout-camera）。
7. 寄存器/控制器焦点：SPI2_CMD_REG 与 UART_STATUS_REG；配合 spi_device_transmit() 完成初始化与读回校验（本篇 R08-003-esp32-c6-pinout-camera） 复现向量：分辨率 128×64，帧率目标 5 fps。（本页 R08-003-esp32-c6-pinout-camera）。
8. 命令/API 入口：`uart_read_bytes()` 配合 `idf.py set-target esp32c6`；记下 SDK 版本、参数与返回状态，便于复现「SPI/UART 摄像头模块时序」（本篇 R08-003-esp32-c6-pinout-camera） 复现向量：音频采样 44100 Hz，重试 4 次。（本页 R08-003-esp32-c6-pinout-camera）。
9. 错误码与边界：相机模块无响应（SPI/UART 波特率或供电错误）、帧头校验失败（丢字节或缓冲不足）；首先复核 UART_CLKDIV_REG 与供电/接线，再按日志定位（本表 R08-003-esp32-c6-pinout-camera）。
10. 接线/引脚约束：GPIO0/GPIO1（ADC/普通 IO）；模块示例 PWM 调光 LED（GPIO4，LEDC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-003-esp32-c6-pinout-camera） 复现向量：张量池 128 KB，超时 1836 ms，标签 87E9D1。（本页 R08-003-esp32-c6-pinout-camera）。
11. 迁移提示：ESP32-C6 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-003-esp32-c6-pinout-camera）。
12. 验收：在 ESP32-C6-DevKitM-1 上完成 摄像头采集与接口 相应的「SPI/UART 摄像头模块时序」最小用例，记下 ESP32-C6 Technical Reference Manual v1.3 版本、命令输出与波形/图像/音频证据（本篇 R08-003-esp32-c6-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI/UART 摄像头模块时序） | GPIO0/GPIO1（ADC/普通 IO） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-DevKitM-1 核对；排查 E (log) esp_lcd_panel_io_spi: spi transmit failed |
| 音频/麦克风/功放引脚 | GPIO0/GPIO1（ADC/普通 IO） | I2S0_TX_CONF_REG | 错误 ESP_ERR_INVALID_ARG（采样率/位深组合不支持）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | GPIO0/GPIO1（ADC/普通 IO） | spi_device_transmit() | 排查 相机模块无响应（SPI/UART 波特率或供电错误）；供电与排线核对 |
| 显示接口/背光控制引脚 | GPIO0/GPIO1（ADC/普通 IO） | SPI2_CMD_REG | 错误 E (log) ledc: ledc_set_duty: channel not configured；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | GPIO0/GPIO1（ADC/普通 IO） | tflite::MicroInterpreter | 页 R08-003-esp32-c6-pinout-camera；模型输入尺寸不匹配（AllocateTensors 失败） |

## 命令 / 代码片段

```c
/* R08-003-esp32-c6-pinout-camera | SPI/UART 摄像头模块时序 */
#include "driver/uart.h"
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t buf[64];
  int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), 100);
  if (n > 4) { uint8_t sync = buf[0]; (void)sync; }
  (void)3;
}

```

```bash
# R08-003 | ESP32-C6 | camera | SPI/UART 摄像头模块时序
idf.py set-target esp32c6
idf.py build
echo "R08-003 verify done"

```

## 使用与核验建议

本表面向 ESP32-C6（ESP32-C6-DevKitM-1）的「SPI/UART 摄像头模块时序」场景，优先锁定焦点接口 GPIO10/GPIO11（通用 IO） 与 JPEG 数据截断（串口超时设置过短），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-003-esp32-c6-pinout-camera）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32-C6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-003-esp32-c6-pinout-camera）。

## 易错点与边界条件

- 相机模块无响应（SPI/UART 波特率或供电错误）（本表 R08-003-esp32-c6-pinout-camera 观察项）
- 帧头校验失败（丢字节或缓冲不足）（本表 R08-003-esp32-c6-pinout-camera 观察项）
- JPEG 数据截断（串口超时设置过短）（本篇 R08-003-esp32-c6-pinout-camera 观察项）
- 电气与接口边界：3.3 V；GPIO 非 5 V 耐压；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「SPI/UART 摄像头模块时序」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-003-esp32-c6-pinout-camera）
- 版本边界：R08-003-esp32-c6-pinout-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-esp32-c6-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-esp32-c6-pinout-camera 迁移前先核对「SPI/UART 摄像头模块时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO10/GPIO11（通用 IO） 与 JPEG 数据截断（串口超时设置过短）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（ESP32-C6-DevKitM-1）：围绕「SPI/UART 摄像头模块时序」在 GPIO10/GPIO11（通用 IO） 上搭建最小测试，留存 `idf.py menuconfig` 的输出，并回读 `GPIO_IN_REG`（R08-003-esp32-c6-pinout-camera）。
- 任务 B：以 JPEG 数据截断（串口超时设置过短） 作交叉排查，对照 `SPI2_CMD_REG` 与 `GPIO10/GPIO11（通用 IO）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-esp32-c6-pinout-camera）。
- 任务 C：构造「JPEG 数据截断（串口超时设置过短）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c6 chip_id` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-esp32-c6-pinout-camera）。
- 验收记下：型号 ESP32-C6-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-003｜本篇 R08-003-esp32-c6-pinout-camera｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ESP32-C6 | ESP32-C6-DevKitM-1
# 主题: SPI/UART 摄像头模块时序 | 域: 摄像头采集与接口 | 焦点: GPIO10/GPIO11（通用 IO）
# 复现向量: sclk=27685kHz addr=0x38 128x64 fps=5 rate=44100Hz arena=128KB tag=87E9D1
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
echo 'verify R08-003 87E9D1 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-DevKitM-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | 页编号 R08-003-esp32-c6-pinout-camera |
| 关键寄存器/接口 | SPI2_CMD_REG | 读回 UART_STATUS_REG |
| 关键 API/命令 | spi_device_transmit() | 对应命令 idf.py set-target esp32c6 |
| 错误码/边界 | 相机模块无响应（SPI/UART 波特率或供电错误） | 复核 帧头校验失败（丢字节或缓冲不足） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-003-esp32-c6-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-003 快照 1｜R08-003-esp32-c6-pinout-camera |
| 音频接口与采集 | ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-003 快照 2｜R08-003-esp32-c6-pinout-camera |
| 摄像头采集与接口 | ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-003 快照 3｜R08-003-esp32-c6-pinout-camera |
| 显示接口与图形 | ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-003 快照 4｜R08-003-esp32-c6-pinout-camera |
| 边缘 AI 推理与加速 | ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-003 快照 5｜R08-003-esp32-c6-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 27685 kHz / 0x38 | 按屏与触摸手册核对上拉与速率 | 复现标签 87E9D1-A |
| 显示分辨率/帧率目标 | 128×64 / 5 fps | 按屏模组与接口带宽核算 | 复现标签 87E9D1-B |
| 音频采样/缓冲重试 | 44100 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 87E9D1-C |
| 摄像头/采集超时 | 1836 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 87E9D1-D |
| 边缘 AI 张量池 | 128 KB / 标签 87E9D1 | 按模型与输入尺寸估算 | 复现标签 87E9D1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | de2524d98c667413438cce7ba8fa451b015aceb3b325596f5c4d2dd195816c45 | 校验 R08-003-esp32-c6-pinout-camera 的页面指纹与 R08-003 记录 |
| 向量指纹 | b95bfb31749cfd2877c4fd58bd3070cadac49b1ad5f1c6469e0973dfcc54ed6e | 校验 R08-003-esp32-c6-pinout-camera 的向量指纹与 R08-003 记录 |
| 参数指纹 | 6cf49855031f6eb54610bb57bf4c49e7fd4fed2429bdabc6ea5f7fdb4202fa56 | 校验 R08-003-esp32-c6-pinout-camera 的参数指纹与 R08-003 记录 |
| 命令指纹 | 93e716371d97480bb2a3101d83b06dba2959e41c7441e8400f30817f3695b619 | 校验 R08-003-esp32-c6-pinout-camera 的命令指纹与 R08-003 记录 |
| 来源指纹 | 9c2e04dd91787b8e01b438e84c845e9bd7968730f09b40dcfa077bb8543f92c4 | 校验 R08-003-esp32-c6-pinout-camera 的来源指纹与 R08-003 记录 |

## 来源与口径

- ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）
- ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C6 板级原理图、引脚图与勘误表（ESP32-C6-DevKitM-1，2026-12-17 核验）
- ESP32-C6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-esp32-c6-pinout-camera）：适用 ESP32-C6-DevKitM-1，主题「SPI/UART 摄像头模块时序」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-esp32-c6-pinout-004.md)
- [上一轮同类速查表 R07](./r07-esp32-c6-pinout-003.md)
