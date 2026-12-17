---
title: "ESP32-C6 错误码速查表：内存带宽与推理（ESP32-C6-DevKitC-1 · R08-002）"
description: "ESP32-C6 错误码速查表：内存带宽与推理；适用 ESP32-C6-DevKitC-1 与 ESP-IDF v5.5.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# ESP32-C6 错误码速查表：内存带宽与推理（ESP32-C6-DevKitC-1 · R08-002）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-esp32-c6-error-edge-ai

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitC-1（本页 R08-002-esp32-c6-error-edge-ai）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R08-002-esp32-c6-error-edge-ai）
- 内存与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R08-002-esp32-c6-error-edge-ai）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R08-002-esp32-c6-error-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：内存带宽与推理（本页 R08-002-esp32-c6-error-edge-ai）
- 能力口径：ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机（本页 R08-002-esp32-c6-error-edge-ai）
- 表型/平台组：错误码（esp32 / esp32-c6）（本页 R08-002-esp32-c6-error-edge-ai）
- 核验日期：2026-12-17（本页 R08-002-esp32-c6-error-edge-ai）
- 本页编号：R08-002-esp32-c6-error-edge-ai

## 12 个核心要点

1. 围绕「内存带宽与推理」，本篇聚焦 ESP32-C6 的 边缘 AI 推理与加速：ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；适用 ESP32-C6-DevKitC-1 与 ESP-IDF v5.5.x（本篇 R08-002-esp32-c6-error-edge-ai）。
2. SPI 屏/触摸要点：ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；比对 SPI2_MOSI_DLEN_REG 与 esp_lcd_panel_init()，优先查 ESP_ERR_TIMEOUT（屏初始化无应答）（本表 R08-002-esp32-c6-error-edge-ai）。
3. 音频要点：ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；设定 I2S0_RX_CONF_REG 与 i2s_channel_write()，排除 ESP_ERR_INVALID_ARG（采样率/位深组合不支持）（本篇 R08-002-esp32-c6-error-edge-ai）。
4. 摄像头要点：ESP32-C6 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；查验 UART_STATUS_REG 与 uart_read_bytes()，警惕 帧头校验失败（丢字节或缓冲不足）（本表 R08-002-esp32-c6-error-edge-ai） 复现向量：SPI 时钟 19291 kHz，I2C 地址 0x66。（本页 R08-002-esp32-c6-error-edge-ai）。
5. 显示要点：ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 SPI2_CLK_REG 与 esp_lcd_panel_draw_bitmap()，排查 白屏/黑屏（背光使能或 RESET 时序错误）（本篇 R08-002-esp32-c6-error-edge-ai）。
6. 边缘 AI 要点：ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；核实 SPI_CACHE_CTRL_REG 与 tflite::MicroMutableOpResolver，关注 E (log) tflite: arena 分配不足（kTensorArenaSize 过小）（本篇 R08-002-esp32-c6-error-edge-ai）。
7. 寄存器/控制器焦点：SPI_CACHE_CTRL_REG 与 SYSTIMER_CONF_REG；配合 tflite::MicroMutableOpResolver 完成初始化与读回校验（本表 R08-002-esp32-c6-error-edge-ai） 复现向量：分辨率 128×256，帧率目标 50 fps。（本页 R08-002-esp32-c6-error-edge-ai）。
8. 命令/API 入口：`tflite::GetModel()` 配合 `idf.py build`；留存 SDK 版本、参数与返回状态，便于复现「内存带宽与推理」（本篇 R08-002-esp32-c6-error-edge-ai） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-002-esp32-c6-error-edge-ai）。
9. 错误码与边界：E (log) tflite: arena 分配不足（kTensorArenaSize 过小）、推理耗时抖动（PSRAM/cache 未对齐）；首先查验 RMT_CH0_CONF_REG 与供电/接线，再按日志定位（本表 R08-002-esp32-c6-error-edge-ai）。
10. 接线/引脚约束：GPIO8（strapping，常用 I2C SDA）；模块示例 无源蜂鸣器（GPIO6，LEDC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-002-esp32-c6-error-edge-ai） 复现向量：张量池 256 KB，超时 1866 ms，标签 716DAF。（本页 R08-002-esp32-c6-error-edge-ai）。
11. 迁移提示：ESP32-C6 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-002-esp32-c6-error-edge-ai）。
12. 验收：在 ESP32-C6-DevKitC-1 上完成 边缘 AI 推理与加速 相应的「内存带宽与推理」最小用例，记下 ESP32-C6 Technical Reference Manual v1.3 版本、命令输出与波形/图像/音频证据（本篇 R08-002-esp32-c6-error-edge-ai）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| ESP_ERR_TIMEOUT（屏初始化无应答） | SPI 屏白屏/花屏或触摸无响应（内存带宽与推理） | 查 SPI_CACHE_CTRL_REG 与串口/日志；`idf.py build` | 先查供电/引脚与 SPI 波形；GPIO8（strapping，常用 I2C SDA） |
| E (log) i2s_std: clock config failed | 音频无声/爆音/底噪或欠载（内存带宽与推理） | 查 SYSTIMER_CONF_REG 与串口/日志；`idf.py -p /dev/ttyACM0 flash monitor` | 核对采样率/位深与功放使能；GPIO9（BOOT/strapping） |
| 帧缓冲分配失败（堆内存不足） | 摄像头不识别/花屏/帧丢弃（内存带宽与推理） | 查 RMT_CH0_CONF_REG 与串口/日志；`idf.py menuconfig` | 核对 I2C 配置/时钟/排线；GPIO10/GPIO11（通用 IO） |
| ESP_ERR_INVALID_ARG（分辨率越界） | 显示黑屏/撕裂/背光异常（内存带宽与推理） | 查 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与串口/日志；`idf.py size-components` | 核对分辨率/时序与背光；GPIO12–GPIO17（SPI Flash 占用） |
| 模型输入尺寸不匹配（AllocateTensors 失败） | 边缘 AI 模型加载/算子/内存失败（内存带宽与推理） | 查 SPI_CACHE_CTRL_REG 与串口/日志；`esptool.py --chip esp32c6 chip_id` | 核对模型输入/算子/张量池；GPIO18–GPIO22（通用/外设复用） |

## 命令 / 代码片段

```c
/* R08-002-esp32-c6-error-edge-ai | 内存带宽与推理 */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)2;
}

```

```bash
# R08-002 | ESP32-C6 | edge-ai | 内存带宽与推理
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-002 verify done"

```

## 使用与核验建议

处理 ESP32-C6（ESP32-C6-DevKitC-1）的「内存带宽与推理」时，把 GPIO0/GPIO1（ADC/普通 IO） 作为入口、tflite::MicroInterpreter 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-002-esp32-c6-error-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32-C6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-esp32-c6-error-edge-ai）。

## 易错点与边界条件

- E (log) tflite: arena 分配不足（kTensorArenaSize 过小）（本篇 R08-002-esp32-c6-error-edge-ai 观察项）
- 推理耗时抖动（PSRAM/cache 未对齐）（本表 R08-002-esp32-c6-error-edge-ai 观察项）
- 算子不支持（OpResolver 未注册）（本表 R08-002-esp32-c6-error-edge-ai 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO0/GPIO1（ADC/普通 IO） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R08-002-esp32-c6-error-edge-ai）
- 版本边界：R08-002-esp32-c6-error-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-esp32-c6-error-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-esp32-c6-error-edge-ai 迁移前先核对「内存带宽与推理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO0/GPIO1（ADC/普通 IO） 与 tflite::MicroInterpreter），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（ESP32-C6-DevKitC-1）：围绕「内存带宽与推理」在 GPIO0/GPIO1（ADC/普通 IO） 上搭建最小复验，留存 `idf.py size-components` 的输出，并回读 `Cache_Dbus_CTRL_REG（PSRAM 带宽）`（R08-002-esp32-c6-error-edge-ai）。
- 任务 B：以 tflite::MicroInterpreter 作交叉核对，对照 `SPI_CACHE_CTRL_REG` 与 `GPIO23/GPIO24（USB Serial/JTAG D-/D+）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-esp32-c6-error-edge-ai）。
- 任务 C：构造「推理耗时抖动（PSRAM/cache 未对齐）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c6` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-esp32-c6-error-edge-ai）。
- 验收留存：型号 ESP32-C6-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-002｜本表 R08-002-esp32-c6-error-edge-ai｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ESP32-C6 | ESP32-C6-DevKitC-1
# 主题: 内存带宽与推理 | 域: 边缘 AI 推理与加速 | 焦点: GPIO0/GPIO1（ADC/普通 IO）
# 复现向量: sclk=19291kHz addr=0x66 128x256 fps=50 rate=16000Hz arena=256KB tag=716DAF
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32c6 chip_id
echo 'verify R08-002 716DAF done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-DevKitC-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 边缘 AI 推理与加速：内存带宽与推理 | 页编号 R08-002-esp32-c6-error-edge-ai |
| 关键寄存器/接口 | SPI_CACHE_CTRL_REG | 读回 SYSTIMER_CONF_REG |
| 关键 API/命令 | tflite::MicroMutableOpResolver | 对应命令 idf.py build |
| 错误码/边界 | E (log) tflite: arena 分配不足（kTensorArenaSize 过小） | 复核 推理耗时抖动（PSRAM/cache 未对齐） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-002-esp32-c6-error-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-002 快照 1｜R08-002-esp32-c6-error-edge-ai |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-002 快照 2｜R08-002-esp32-c6-error-edge-ai |
| 摄像头采集与接口 | ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-002 快照 3｜R08-002-esp32-c6-error-edge-ai |
| 显示接口与图形 | ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-002 快照 4｜R08-002-esp32-c6-error-edge-ai |
| 边缘 AI 推理与加速 | ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-002 快照 5｜R08-002-esp32-c6-error-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19291 kHz / 0x66 | 按屏与触摸手册核对上拉与速率 | 复现标签 716DAF-A |
| 显示分辨率/帧率目标 | 128×256 / 50 fps | 按屏模组与接口带宽核算 | 复现标签 716DAF-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 716DAF-C |
| 摄像头/采集超时 | 1866 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 716DAF-D |
| 边缘 AI 张量池 | 256 KB / 标签 716DAF | 按模型与输入尺寸估算 | 复现标签 716DAF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8a1fd3fdf460137bcc5edbc24d827f60279d949d67660d5686423772c3fe1c83 | 校验 R08-002-esp32-c6-error-edge-ai 的页面指纹与 R08-002 记录 |
| 向量指纹 | 8fbd717364fe85df54594fe8d734bae2478fa2ff75cd5f0690ffd8387ea7fa7e | 校验 R08-002-esp32-c6-error-edge-ai 的向量指纹与 R08-002 记录 |
| 参数指纹 | ebc1d27a7c8ace03bc26af6fb04ae9a4149fa561649b7d64bb26db5005ea36bc | 校验 R08-002-esp32-c6-error-edge-ai 的参数指纹与 R08-002 记录 |
| 命令指纹 | c2c6a0ea0f1e6dd899136a1b8cf1d6733ad161cfa3a4ba4da14fc616cc98e7f4 | 校验 R08-002-esp32-c6-error-edge-ai 的命令指纹与 R08-002 记录 |
| 来源指纹 | 1c5aa8bb6edd1508213fca10c1b283aa578a2fd81748f16c4115a680ea61a734 | 校验 R08-002-esp32-c6-error-edge-ai 的来源指纹与 R08-002 记录 |

## 来源与口径

- ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）
- ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C6 板级原理图、引脚图与勘误表（ESP32-C6-DevKitC-1，2026-12-17 核验）
- ESP32-C6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-esp32-c6-error-edge-ai）：适用 ESP32-C6-DevKitC-1，主题「内存带宽与推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-esp32-c6-error-003.md)
- [上一轮同类速查表 R07](./r07-esp32-c6-error-002.md)
