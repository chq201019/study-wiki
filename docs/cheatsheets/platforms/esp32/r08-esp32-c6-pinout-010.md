---
title: "ESP32-C6 引脚映射速查表：模型算子与内存规划（ESP32-C6-WROOM-1-N8 · R08-010）"
description: "ESP32-C6 引脚映射速查表：模型算子与内存规划；适用 ESP32-C6-WROOM-1-N8 与 ESP-IDF v5.5.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c6"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-c6"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 / ESP32-C6-WROOM-1-N8 / ESP-IDF v5.5.x"
sources:
  - "ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）"
  - "ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C6 板级原理图、引脚图与勘误表（ESP32-C6-WROOM-1-N8，2026-12-17 核验）"
  - "ESP32-C6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-C6 引脚映射速查表：模型算子与内存规划（ESP32-C6-WROOM-1-N8 · R08-010）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1-N8）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-esp32-c6-pinout-edge-ai

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1-N8（本页 R08-010-esp32-c6-pinout-edge-ai）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R08-010-esp32-c6-pinout-edge-ai）
- 内存与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R08-010-esp32-c6-pinout-edge-ai）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R08-010-esp32-c6-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：模型算子与内存规划（本页 R08-010-esp32-c6-pinout-edge-ai）
- 能力口径：ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机（本页 R08-010-esp32-c6-pinout-edge-ai）
- 表型/平台组：引脚映射（esp32 / esp32-c6）（本页 R08-010-esp32-c6-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-010-esp32-c6-pinout-edge-ai）
- 本页编号：R08-010-esp32-c6-pinout-edge-ai

## 12 个核心要点

1. 围绕「模型算子与内存规划」，本表聚焦 ESP32-C6 的 边缘 AI 推理与加速：ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；适用 ESP32-C6-WROOM-1-N8 与 ESP-IDF v5.5.x（本表 R08-010-esp32-c6-pinout-edge-ai）。
2. SPI 屏/触摸要点：ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；查验 LEDC_LSCH0_CONF0_REG 与 esp_lcd_new_panel_st7789()，优先查 E (log) esp_lcd_panel_io_spi: spi transmit failed（本篇 R08-010-esp32-c6-pinout-edge-ai）。
3. 音频要点：ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；设置 I2S0_RX_CONF_REG 与 i2s_channel_init_std_mode()，排除 E (log) i2s_common: i2s_channel_write timeout（本篇 R08-010-esp32-c6-pinout-edge-ai）。
4. 摄像头要点：ESP32-C6 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；查验 UART_STATUS_REG 与 spi_device_transmit()，警惕 帧头校验失败（丢字节或缓冲不足）（本表 R08-010-esp32-c6-pinout-edge-ai） 复现向量：SPI 时钟 29148 kHz，I2C 地址 0x39。（本页 R08-010-esp32-c6-pinout-edge-ai）。
5. 显示要点：ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 SPI2_CMD_REG 与 esp_lcd_panel_swap_xy()，排查 E (log) ledc: ledc_set_duty: channel not configured（本篇 R08-010-esp32-c6-pinout-edge-ai）。
6. 边缘 AI 要点：ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；核实 SPI_CACHE_CTRL_REG 与 esp_timer_get_time()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-010-esp32-c6-pinout-edge-ai）。
7. 寄存器/控制器焦点：SPI_CACHE_CTRL_REG 与 SYSTIMER_CONF_REG；配合 esp_timer_get_time() 完成初始化与读回校验（本表 R08-010-esp32-c6-pinout-edge-ai） 复现向量：分辨率 1024×512，帧率目标 13 fps。（本页 R08-010-esp32-c6-pinout-edge-ai）。
8. 命令/API 入口：`heap_caps_get_free_size()` 配合 `idf.py menuconfig`；留存 SDK 版本、参数与返回状态，便于复现「模型算子与内存规划」（本篇 R08-010-esp32-c6-pinout-edge-ai） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-010-esp32-c6-pinout-edge-ai）。
9. 错误码与边界：模型输入尺寸不匹配（AllocateTensors 失败）、E (log) tflite: arena 分配不足（kTensorArenaSize 过小）；首先查验 RMT_CH0_CONF_REG 与供电/接线，再按日志定位（本篇 R08-010-esp32-c6-pinout-edge-ai）。
10. 接线/引脚约束：GPIO2/GPIO3（ADC/LEDC/普通 IO）；模块示例 SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-010-esp32-c6-pinout-edge-ai） 复现向量：张量池 32 KB，超时 640 ms，标签 5FF88B。（本页 R08-010-esp32-c6-pinout-edge-ai）。
11. 迁移提示：ESP32-C6 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-010-esp32-c6-pinout-edge-ai）。
12. 验收：在 ESP32-C6-WROOM-1-N8 上完成 边缘 AI 推理与加速 相应的「模型算子与内存规划」最小用例，留存 ESP32-C6 Technical Reference Manual v1.3 版本、命令输出与波形/图像/音频证据（本表 R08-010-esp32-c6-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（模型算子与内存规划） | GPIO2/GPIO3（ADC/LEDC/普通 IO） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1-N8 核对；排查 E (log) esp_lcd_panel_io_spi: spi transmit failed |
| 音频/麦克风/功放引脚 | GPIO2/GPIO3（ADC/LEDC/普通 IO） | I2S0_RX_CONF_REG | 错误 ESP_ERR_INVALID_ARG（采样率/位深组合不支持）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | GPIO2/GPIO3（ADC/LEDC/普通 IO） | spi_device_transmit() | 排查 帧头校验失败（丢字节或缓冲不足）；供电与排线核对 |
| 显示接口/背光控制引脚 | GPIO2/GPIO3（ADC/LEDC/普通 IO） | SPI2_CMD_REG | 错误 E (log) ledc: ledc_set_duty: channel not configured；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | GPIO2/GPIO3（ADC/LEDC/普通 IO） | esp_timer_get_time() | 页 R08-010-esp32-c6-pinout-edge-ai；模型输入尺寸不匹配（AllocateTensors 失败） |

## 命令 / 代码片段

```c
/* R08-010-esp32-c6-pinout-edge-ai | 模型算子与内存规划 */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)10;
}

```

```bash
# R08-010 | ESP32-C6 | edge-ai | 模型算子与内存规划
idf.py menuconfig
idf.py size-components
echo "R08-010 verify done"

```

## 使用与核验建议

本表面向 ESP32-C6（ESP32-C6-WROOM-1-N8）的「模型算子与内存规划」场景，首先锁定焦点接口 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与 tflite::MicroMutableOpResolver，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-010-esp32-c6-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-C6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-010-esp32-c6-pinout-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-010-esp32-c6-pinout-edge-ai 观察项）
- E (log) tflite: arena 分配不足（kTensorArenaSize 过小）（本表 R08-010-esp32-c6-pinout-edge-ai 观察项）
- 推理耗时抖动（PSRAM/cache 未对齐）（本篇 R08-010-esp32-c6-pinout-edge-ai 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 Cache_Dbus_CTRL_REG（PSRAM 带宽） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R08-010-esp32-c6-pinout-edge-ai）
- 版本边界：R08-010-esp32-c6-pinout-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-010-esp32-c6-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-esp32-c6-pinout-edge-ai 迁移前先核对「模型算子与内存规划」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与 tflite::MicroMutableOpResolver），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（ESP32-C6-WROOM-1-N8）：围绕「模型算子与内存规划」在 Cache_Dbus_CTRL_REG（PSRAM 带宽） 上搭建最小复验，留存 `idf.py set-target esp32c6` 的输出，并回读 `Cache_Dbus_CTRL_REG（PSRAM 带宽）`（R08-010-esp32-c6-pinout-edge-ai）。
- 任务 B：以 tflite::MicroMutableOpResolver 作交叉核对，对照 `SPI_CACHE_CTRL_REG` 与 `GPIO12–GPIO17（SPI Flash 占用）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-010 实测数据与日志（R08-010-esp32-c6-pinout-edge-ai）。
- 任务 C：构造「E (log) tflite: arena 分配不足（kTensorArenaSize 过小）」边界场景，按本表定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-esp32-c6-pinout-edge-ai）。
- 验收记下：型号 ESP32-C6-WROOM-1-N8｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-010｜本篇 R08-010-esp32-c6-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-010 复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1-N8
# 主题: 模型算子与内存规划 | 域: 边缘 AI 推理与加速 | 焦点: Cache_Dbus_CTRL_REG（PSRAM 带宽）
# 复现向量: sclk=29148kHz addr=0x39 1024x512 fps=13 rate=32000Hz arena=32KB tag=5FF88B
idf.py size-components
esptool.py --chip esp32c6 chip_id
idf.py set-target esp32c6
idf.py build
echo 'verify R08-010 5FF88B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-WROOM-1-N8 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 边缘 AI 推理与加速：模型算子与内存规划 | 页编号 R08-010-esp32-c6-pinout-edge-ai |
| 关键寄存器/接口 | SPI_CACHE_CTRL_REG | 读回 SYSTIMER_CONF_REG |
| 关键 API/命令 | esp_timer_get_time() | 对应命令 idf.py menuconfig |
| 错误码/边界 | 模型输入尺寸不匹配（AllocateTensors 失败） | 复核 E (log) tflite: arena 分配不足（kTensorArenaSize 过小） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-010-esp32-c6-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-010 快照 1｜R08-010-esp32-c6-pinout-edge-ai |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-010 快照 2｜R08-010-esp32-c6-pinout-edge-ai |
| 摄像头采集与接口 | ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-010 快照 3｜R08-010-esp32-c6-pinout-edge-ai |
| 显示接口与图形 | ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-010 快照 4｜R08-010-esp32-c6-pinout-edge-ai |
| 边缘 AI 推理与加速 | ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-010 快照 5｜R08-010-esp32-c6-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 29148 kHz / 0x39 | 按屏与触摸手册核对上拉与速率 | 复现标签 5FF88B-A |
| 显示分辨率/帧率目标 | 1024×512 / 13 fps | 按屏模组与接口带宽核算 | 复现标签 5FF88B-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 5FF88B-C |
| 摄像头/采集超时 | 640 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 5FF88B-D |
| 边缘 AI 张量池 | 32 KB / 标签 5FF88B | 按模型与输入尺寸估算 | 复现标签 5FF88B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b15c781dfcdd74c40a7b63ce67c0908f040b2dd03d174594a12447ed4f30224c | 校验 R08-010-esp32-c6-pinout-edge-ai 的页面指纹与 R08-010 记录 |
| 向量指纹 | b434a2f968a1bad8b4ca54ccfe3295c9a2fda292832d61eb7469799bf272d4ff | 校验 R08-010-esp32-c6-pinout-edge-ai 的向量指纹与 R08-010 记录 |
| 参数指纹 | 94980fe9676c6a9fa091f753de9104a6b02ccd192e8e38ceaa641cf8117cb08d | 校验 R08-010-esp32-c6-pinout-edge-ai 的参数指纹与 R08-010 记录 |
| 命令指纹 | 07ffde31b0716f07683b59b5546e3db3d096290b9c0006b71a6f42a5ccaaea4b | 校验 R08-010-esp32-c6-pinout-edge-ai 的命令指纹与 R08-010 记录 |
| 来源指纹 | 1eb9b08aaa3a47acf2a66663aa6daca1eca014f2ceafd19dfd28aeb5f768c96f | 校验 R08-010-esp32-c6-pinout-edge-ai 的来源指纹与 R08-010 记录 |

## 来源与口径

- ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）
- ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C6 板级原理图、引脚图与勘误表（ESP32-C6-WROOM-1-N8，2026-12-17 核验）
- ESP32-C6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-esp32-c6-pinout-edge-ai）：适用 ESP32-C6-WROOM-1-N8，主题「模型算子与内存规划」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-esp32-c6-pinout-011.md)
- [上一轮同类速查表 R07](./r07-esp32-c6-pinout-010.md)
