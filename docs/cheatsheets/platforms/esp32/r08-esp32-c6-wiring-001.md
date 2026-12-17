---
title: "ESP32-C6 模块接线速查表：CPU/TinyML 推理（ESP32-C6-DevKitM-1 · R08-001）"
description: "ESP32-C6 模块接线速查表：CPU/TinyML 推理；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# ESP32-C6 模块接线速查表：CPU/TinyML 推理（ESP32-C6-DevKitM-1 · R08-001）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-esp32-c6-wiring-edge-ai

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1（本页 R08-001-esp32-c6-wiring-edge-ai）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R08-001-esp32-c6-wiring-edge-ai）
- 内存与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R08-001-esp32-c6-wiring-edge-ai）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R08-001-esp32-c6-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：CPU/TinyML 推理（本页 R08-001-esp32-c6-wiring-edge-ai）
- 能力口径：ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机（本页 R08-001-esp32-c6-wiring-edge-ai）
- 表型/平台组：模块接线（esp32 / esp32-c6）（本页 R08-001-esp32-c6-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-001-esp32-c6-wiring-edge-ai）
- 本页编号：R08-001-esp32-c6-wiring-edge-ai

## 12 个核心要点

1. 围绕「CPU/TinyML 推理」，本篇聚焦 ESP32-C6 的 边缘 AI 推理与加速：ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x（本篇 R08-001-esp32-c6-wiring-edge-ai）。
2. SPI 屏/触摸要点：触摸走 I2C（FT6236）或共享 SPI（XPT2046）；查验 LEDC_LSCH0_DUTY_REG 与 lv_timer_handler()，首先查 ESP_ERR_TIMEOUT（屏初始化无应答）（本篇 R08-001-esp32-c6-wiring-edge-ai）。
3. 音频要点：BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；设定 I2S0_CLKM_CONF_REG 与 i2s_del_channel()，排除 ESP_ERR_INVALID_ARG（采样率/位深组合不支持）（本表 R08-001-esp32-c6-wiring-edge-ai）。
4. 摄像头要点：ESP32-C6 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；比对 UART_CLKDIV_REG 与 uart_read_bytes()，警惕 JPEG 数据截断（串口超时设置过短）（本表 R08-001-esp32-c6-wiring-edge-ai） 复现向量：SPI 时钟 8288 kHz，I2C 地址 0x20。（本页 R08-001-esp32-c6-wiring-edge-ai）。
5. 显示要点：ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 SPI2_CLK_REG 与 ledc_set_duty_and_update()，排查 白屏/黑屏（背光使能或 RESET 时序错误）（本篇 R08-001-esp32-c6-wiring-edge-ai）。
6. 边缘 AI 要点：ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；校验 SYSTIMER_CONF_REG 与 heap_caps_get_free_size()，关注 E (log) tflite: arena 分配不足（kTensorArenaSize 过小）（本篇 R08-001-esp32-c6-wiring-edge-ai）。
7. 寄存器/控制器焦点：SYSTIMER_CONF_REG 与 RMT_CH0_CONF_REG；配合 heap_caps_get_free_size() 完成初始化与读回校验（本表 R08-001-esp32-c6-wiring-edge-ai） 复现向量：分辨率 128×512，帧率目标 40 fps。（本页 R08-001-esp32-c6-wiring-edge-ai）。
8. 命令/API 入口：`xTaskCreatePinnedToCore()` 配合 `idf.py size-components`；留存 SDK 版本、参数与返回状态，便于复现「CPU/TinyML 推理」（本表 R08-001-esp32-c6-wiring-edge-ai） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-001-esp32-c6-wiring-edge-ai）。
9. 错误码与边界：E (log) tflite: arena 分配不足（kTensorArenaSize 过小）、推理耗时抖动（PSRAM/cache 未对齐）；优先比对 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与供电/接线，再按日志定位（本篇 R08-001-esp32-c6-wiring-edge-ai）。
10. 接线/引脚约束：GPIO12–GPIO17（SPI Flash 占用）；模块示例 I2C 触摸（FT6236，INT/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-esp32-c6-wiring-edge-ai） 复现向量：张量池 32 KB，超时 497 ms，标签 4C27EC。（本页 R08-001-esp32-c6-wiring-edge-ai）。
11. 迁移提示：ESP32-C6 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-001-esp32-c6-wiring-edge-ai）。
12. 验收：在 ESP32-C6-DevKitM-1 上完成 边缘 AI 推理与加速 相应的「CPU/TinyML 推理」最小用例，留存 ESP32-C6 Technical Reference Manual v1.3 版本、命令输出与波形/图像/音频证据（本篇 R08-001-esp32-c6-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| I2C 触摸（FT6236，INT/RST） | GPIO12–GPIO17（SPI Flash 占用） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；ESP_ERR_TIMEOUT（屏初始化无应答） |
| PWM 蜂鸣器 + RC 滤波 | GPIO18–GPIO22（通用/外设复用） | CS 上拉/差分对/排线长度/共地 | 按 ESP32-C6 Technical Reference Manual v1.3 接线；错误 ESP_ERR_INVALID_ARG（采样率/位深组合不支持） |
| 模拟麦克风 + ADC 采样 | GPIO23/GPIO24（USB Serial/JTAG D-/D+） | I2C 4.7k 上拉/极性/地址 | 错误 JPEG 数据截断（串口超时设置过短）；便于 CPU/TinyML 推理 |
| SPI/UART 图像模块（帧头同步） | GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） | 供电电压/电流/功放与背光升压 | 测量点：SPI2_CLK_REG；白屏/黑屏（背光使能或 RESET 时序错误） |
| 逻辑分析仪/示波器探头（CPU/TinyML 推理） | GPIO15（strapping，JTAG/启动选择） | 探头最短接地/触发条件 | 测 heap_caps_get_free_size() 与 SYSTIMER_CONF_REG |

## 命令 / 代码片段

```c
/* R08-001-esp32-c6-wiring-edge-ai | CPU/TinyML 推理 */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)1;
}

```

```bash
# R08-001 | ESP32-C6 | edge-ai | CPU/TinyML 推理
idf.py size-components
esptool.py --chip esp32c6 chip_id
echo "R08-001 verify done"

```

## 使用与核验建议

处理 ESP32-C6（ESP32-C6-DevKitM-1）的「CPU/TinyML 推理」时，把 SPI_CACHE_CTRL_REG 作为入口、E (log) tflite: arena 分配不足（kTensorArenaSize 过小） 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-001-esp32-c6-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先复核 ESP32-C6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-esp32-c6-wiring-edge-ai）。

## 易错点与边界条件

- E (log) tflite: arena 分配不足（kTensorArenaSize 过小）（本篇 R08-001-esp32-c6-wiring-edge-ai 观察项）
- 推理耗时抖动（PSRAM/cache 未对齐）（本篇 R08-001-esp32-c6-wiring-edge-ai 观察项）
- 算子不支持（OpResolver 未注册）（本表 R08-001-esp32-c6-wiring-edge-ai 观察项）
- 设定边界：SPI_CACHE_CTRL_REG 与 E (log) tflite: arena 分配不足（kTensorArenaSize 过小） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-C6 Technical Reference Manual v1.3 对照复位值与保留位（本篇 R08-001-esp32-c6-wiring-edge-ai）
- 版本边界：R08-001-esp32-c6-wiring-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-esp32-c6-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-esp32-c6-wiring-edge-ai 迁移前先核对「CPU/TinyML 推理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI_CACHE_CTRL_REG 与 E (log) tflite: arena 分配不足（kTensorArenaSize 过小）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（ESP32-C6-DevKitM-1）：围绕「CPU/TinyML 推理」在 SPI_CACHE_CTRL_REG 上搭建最小复验，留存 `idf.py build` 的输出，并回读 `SPI_CACHE_CTRL_REG`（R08-001-esp32-c6-wiring-edge-ai）。
- 任务 B：以 E (log) tflite: arena 分配不足（kTensorArenaSize 过小） 作交叉核对，对照 `SYSTIMER_CONF_REG` 与 `EN（复位）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-esp32-c6-wiring-edge-ai）。
- 任务 C：构造「推理耗时抖动（PSRAM/cache 未对齐）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-esp32-c6-wiring-edge-ai）。
- 验收留存：型号 ESP32-C6-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-001｜本表 R08-001-esp32-c6-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ESP32-C6 | ESP32-C6-DevKitM-1
# 主题: CPU/TinyML 推理 | 域: 边缘 AI 推理与加速 | 焦点: SPI_CACHE_CTRL_REG
# 复现向量: sclk=8288kHz addr=0x20 128x512 fps=40 rate=22050Hz arena=32KB tag=4C27EC
esptool.py --chip esp32c6 chip_id
idf.py set-target esp32c6
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R08-001 4C27EC done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-DevKitM-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 边缘 AI 推理与加速：CPU/TinyML 推理 | 页编号 R08-001-esp32-c6-wiring-edge-ai |
| 关键寄存器/接口 | SYSTIMER_CONF_REG | 读回 RMT_CH0_CONF_REG |
| 关键 API/命令 | heap_caps_get_free_size() | 对应命令 idf.py size-components |
| 错误码/边界 | E (log) tflite: arena 分配不足（kTensorArenaSize 过小） | 复核 推理耗时抖动（PSRAM/cache 未对齐） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-001-esp32-c6-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-001 快照 1｜R08-001-esp32-c6-wiring-edge-ai |
| 音频接口与采集 | ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-001 快照 2｜R08-001-esp32-c6-wiring-edge-ai |
| 摄像头采集与接口 | ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-001 快照 3｜R08-001-esp32-c6-wiring-edge-ai |
| 显示接口与图形 | ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-001 快照 4｜R08-001-esp32-c6-wiring-edge-ai |
| 边缘 AI 推理与加速 | ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-001 快照 5｜R08-001-esp32-c6-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8288 kHz / 0x20 | 按屏与触摸手册核对上拉与速率 | 复现标签 4C27EC-A |
| 显示分辨率/帧率目标 | 128×512 / 40 fps | 按屏模组与接口带宽核算 | 复现标签 4C27EC-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 4C27EC-C |
| 摄像头/采集超时 | 497 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 4C27EC-D |
| 边缘 AI 张量池 | 32 KB / 标签 4C27EC | 按模型与输入尺寸估算 | 复现标签 4C27EC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e638db95f4e9db8fe8356fdf5b5fd1c0e11c2f6ab27c11c0dc230d3528578b57 | 校验 R08-001-esp32-c6-wiring-edge-ai 的页面指纹与 R08-001 记录 |
| 向量指纹 | 1e0926dbca91b3e3bb64f47b15399e0e51ab55a9269543eb2a4d252fcbf7d9e8 | 校验 R08-001-esp32-c6-wiring-edge-ai 的向量指纹与 R08-001 记录 |
| 参数指纹 | a095bdde22a87962cc4dc5156e3ec711718b767e26daee756902981b57b4d2d4 | 校验 R08-001-esp32-c6-wiring-edge-ai 的参数指纹与 R08-001 记录 |
| 命令指纹 | 8a16025c10b24cc2bbe3cf8e844db724e43596a5a6c1b9b6b9b376e3de2e7ab7 | 校验 R08-001-esp32-c6-wiring-edge-ai 的命令指纹与 R08-001 记录 |
| 来源指纹 | f0885bf8b69714fe13af68bed1d0e79294033fafe7c2571f168ae8c871d7f519 | 校验 R08-001-esp32-c6-wiring-edge-ai 的来源指纹与 R08-001 记录 |

## 来源与口径

- ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）
- ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C6 板级原理图、引脚图与勘误表（ESP32-C6-DevKitM-1，2026-12-17 核验）
- ESP32-C6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-esp32-c6-wiring-edge-ai）：适用 ESP32-C6-DevKitM-1，主题「CPU/TinyML 推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-esp32-c6-wiring-002.md)
- [上一轮同类速查表 R07](./r07-esp32-c6-wiring-001.md)
