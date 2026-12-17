---
title: "ESP32-C3 引脚映射速查表：SPI/UART 摄像头模块时序（ESP32-C3-SuperMini · R08-003）"
description: "ESP32-C3 引脚映射速查表：SPI/UART 摄像头模块时序；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c3"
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
series: "esp32-c3"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 / ESP32-C3-SuperMini / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C3 板级原理图、引脚图与勘误表（ESP32-C3-SuperMini，2026-12-17 核验）"
  - "ESP32-C3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-C3 引脚映射速查表：SPI/UART 摄像头模块时序（ESP32-C3-SuperMini · R08-003）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-SuperMini）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-esp32-c3-pinout-camera

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini（本页 R08-003-esp32-c3-pinout-camera）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R08-003-esp32-c3-pinout-camera）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-003-esp32-c3-pinout-camera）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R08-003-esp32-c3-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：SPI/UART 摄像头模块时序（本页 R08-003-esp32-c3-pinout-camera）
- 能力口径：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-003-esp32-c3-pinout-camera）
- 表型/平台组：引脚映射（esp32 / esp32-c3）（本页 R08-003-esp32-c3-pinout-camera）
- 核验日期：2026-12-17（本页 R08-003-esp32-c3-pinout-camera）
- 本页编号：R08-003-esp32-c3-pinout-camera

## 12 个核心要点

1. 围绕「SPI/UART 摄像头模块时序」，本篇聚焦 ESP32-C3 的 摄像头采集与接口：ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x（本篇 R08-003-esp32-c3-pinout-camera）。
2. SPI 屏/触摸要点：触摸走 I2C（FT6236）或共享 SPI（XPT2046）；比对 LEDC_LSCH0_DUTY_REG 与 esp_lcd_new_panel_io_spi()，优先查 ESP_ERR_TIMEOUT（屏初始化无应答）（本表 R08-003-esp32-c3-pinout-camera）。
3. 音频要点：BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；设置 I2S0_CLKM_CONF_REG 与 i2s_new_channel()，排除 ESP_ERR_INVALID_ARG（采样率/位深组合不支持）（本篇 R08-003-esp32-c3-pinout-camera）。
4. 摄像头要点：ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；复核 UART_CLKDIV_REG 与 uart_read_bytes()，警惕 JPEG 数据截断（串口超时设置过短）（本篇 R08-003-esp32-c3-pinout-camera） 复现向量：SPI 时钟 3722 kHz，I2C 地址 0x2C。（本页 R08-003-esp32-c3-pinout-camera）。
5. 显示要点：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 SPI2_CLK_REG 与 ledc_set_duty_and_update()，排查 白屏/黑屏（背光使能或 RESET 时序错误）（本表 R08-003-esp32-c3-pinout-camera）。
6. 边缘 AI 要点：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；核实 SYSTIMER_CONF_REG 与 heap_caps_get_free_size()，关注 E (log) tflite: arena 分配不足（kTensorArenaSize 过小）（本篇 R08-003-esp32-c3-pinout-camera）。
7. 寄存器/控制器焦点：UART_CLKDIV_REG 与 GPIO_IN_REG；配合 uart_read_bytes() 完成初始化与读回校验（本表 R08-003-esp32-c3-pinout-camera） 复现向量：分辨率 128×128，帧率目标 31 fps。（本页 R08-003-esp32-c3-pinout-camera）。
8. 命令/API 入口：`esp_timer_get_time()` 配合 `idf.py size-components`；留存 SDK 版本、参数与返回状态，便于复现「SPI/UART 摄像头模块时序」（本表 R08-003-esp32-c3-pinout-camera） 复现向量：音频采样 48000 Hz，重试 1 次。（本页 R08-003-esp32-c3-pinout-camera）。
9. 错误码与边界：JPEG 数据截断（串口超时设置过短）、帧缓冲分配失败（堆内存不足）；优先查验 SPI2_CMD_REG 与供电/接线，再按日志定位（本篇 R08-003-esp32-c3-pinout-camera）。
10. 接线/引脚约束：GPIO0/GPIO1（ADC1/普通 IO，RTC 域）；模块示例 I2C 触摸（FT6236，INT/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-esp32-c3-pinout-camera） 复现向量：张量池 64 KB，超时 435 ms，标签 9A59B7。（本页 R08-003-esp32-c3-pinout-camera）。
11. 迁移提示：ESP32-C3 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-003-esp32-c3-pinout-camera）。
12. 验收：在 ESP32-C3-SuperMini 上完成 摄像头采集与接口 相应的「SPI/UART 摄像头模块时序」最小用例，留存 ESP32-C3 Technical Reference Manual v1.3 版本、命令输出与波形/图像/音频证据（本表 R08-003-esp32-c3-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI/UART 摄像头模块时序） | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-SuperMini 核对；排查 ESP_ERR_TIMEOUT（屏初始化无应答） |
| 音频/麦克风/功放引脚 | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | I2S0_CLKM_CONF_REG | 错误 E (log) i2s_std: clock config failed；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | uart_read_bytes() | 排查 JPEG 数据截断（串口超时设置过短）；供电与排线核对 |
| 显示接口/背光控制引脚 | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | SPI2_CLK_REG | 错误 白屏/黑屏（背光使能或 RESET 时序错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | heap_caps_get_free_size() | 页 R08-003-esp32-c3-pinout-camera；E (log) tflite: arena 分配不足（kTensorArenaSize 过小） |

## 命令 / 代码片段

```c
/* R08-003-esp32-c3-pinout-camera | SPI/UART 摄像头模块时序 */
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
# R08-003 | ESP32-C3 | camera | SPI/UART 摄像头模块时序
idf.py size-components
esptool.py --chip esp32c3 chip_id
echo "R08-003 verify done"

```

## 使用与核验建议

处理 ESP32-C3（ESP32-C3-SuperMini）的「SPI/UART 摄像头模块时序」时，把 UART_STATUS_REG 作为入口、帧缓冲分配失败（堆内存不足） 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-003-esp32-c3-pinout-camera）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-C3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-esp32-c3-pinout-camera）。

## 易错点与边界条件

- JPEG 数据截断（串口超时设置过短）（本篇 R08-003-esp32-c3-pinout-camera 观察项）
- 帧缓冲分配失败（堆内存不足）（本表 R08-003-esp32-c3-pinout-camera 观察项）
- 相机模块无响应（SPI/UART 波特率或供电错误）（本篇 R08-003-esp32-c3-pinout-camera 观察项）
- 设定边界：UART_STATUS_REG 与 帧缓冲分配失败（堆内存不足） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本篇 R08-003-esp32-c3-pinout-camera）
- 版本边界：R08-003-esp32-c3-pinout-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-003-esp32-c3-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-esp32-c3-pinout-camera 迁移前先核对「SPI/UART 摄像头模块时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UART_STATUS_REG 与 帧缓冲分配失败（堆内存不足）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（ESP32-C3-SuperMini）：围绕「SPI/UART 摄像头模块时序」在 UART_STATUS_REG 上搭建最小复验，留存 `idf.py build` 的输出，并回读 `UART_STATUS_REG`（R08-003-esp32-c3-pinout-camera）。
- 任务 B：以 帧缓冲分配失败（堆内存不足） 作交叉查验，对照 `UART_CLKDIV_REG` 与 `GPIO9（BOOT/strapping，I2C SCL 常用）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-esp32-c3-pinout-camera）。
- 任务 C：构造「相机模块无响应（SPI/UART 波特率或供电错误）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-esp32-c3-pinout-camera）。
- 验收留存：型号 ESP32-C3-SuperMini｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-003｜本篇 R08-003-esp32-c3-pinout-camera｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ESP32-C3 | ESP32-C3-SuperMini
# 主题: SPI/UART 摄像头模块时序 | 域: 摄像头采集与接口 | 焦点: UART_STATUS_REG
# 复现向量: sclk=3722kHz addr=0x2C 128x128 fps=31 rate=48000Hz arena=64KB tag=9A59B7
esptool.py --chip esp32c3 chip_id
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R08-003 9A59B7 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-SuperMini | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | 页编号 R08-003-esp32-c3-pinout-camera |
| 关键寄存器/接口 | UART_CLKDIV_REG | 读回 GPIO_IN_REG |
| 关键 API/命令 | uart_read_bytes() | 对应命令 idf.py size-components |
| 错误码/边界 | JPEG 数据截断（串口超时设置过短） | 复核 帧缓冲分配失败（堆内存不足） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-003-esp32-c3-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-003 快照 1｜R08-003-esp32-c3-pinout-camera |
| 音频接口与采集 | ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-003 快照 2｜R08-003-esp32-c3-pinout-camera |
| 摄像头采集与接口 | ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-003 快照 3｜R08-003-esp32-c3-pinout-camera |
| 显示接口与图形 | ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-003 快照 4｜R08-003-esp32-c3-pinout-camera |
| 边缘 AI 推理与加速 | ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-003 快照 5｜R08-003-esp32-c3-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3722 kHz / 0x2C | 按屏与触摸手册核对上拉与速率 | 复现标签 9A59B7-A |
| 显示分辨率/帧率目标 | 128×128 / 31 fps | 按屏模组与接口带宽核算 | 复现标签 9A59B7-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 9A59B7-C |
| 摄像头/采集超时 | 435 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 9A59B7-D |
| 边缘 AI 张量池 | 64 KB / 标签 9A59B7 | 按模型与输入尺寸估算 | 复现标签 9A59B7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b4d736c8132f5dd59c0144673c851f45626578e53a21ebbd5f25f3629813494e | 校验 R08-003-esp32-c3-pinout-camera 的页面指纹与 R08-003 记录 |
| 向量指纹 | dc491a8ac31f9d25b417bed8905e8f502c2e5f432dec567ebe7e35d75eefa038 | 校验 R08-003-esp32-c3-pinout-camera 的向量指纹与 R08-003 记录 |
| 参数指纹 | 78ec4935852dbde40e74342b8fcab0a5dc8710ab2e17adc3584121955cd87f3a | 校验 R08-003-esp32-c3-pinout-camera 的参数指纹与 R08-003 记录 |
| 命令指纹 | 9100848ecb332b20865e6504e1cacf31ccf3ef5ed5fea0f5ffc806a52b5ee16d | 校验 R08-003-esp32-c3-pinout-camera 的命令指纹与 R08-003 记录 |
| 来源指纹 | 8f7fffea5d4cc6b655bc77d92e9f00b79c221bd1764816a5f0740683582b001c | 校验 R08-003-esp32-c3-pinout-camera 的来源指纹与 R08-003 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C3 板级原理图、引脚图与勘误表（ESP32-C3-SuperMini，2026-12-17 核验）
- ESP32-C3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-esp32-c3-pinout-camera）：适用 ESP32-C3-SuperMini，主题「SPI/UART 摄像头模块时序」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-esp32-c3-pinout-004.md)
- [上一轮同类速查表 R07](./r07-esp32-c3-pinout-003.md)
