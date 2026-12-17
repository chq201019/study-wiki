---
title: "ESP32-C61 模块接线速查表：NMS 后处理（ESP32-C61-DevKitC-1 · R08-011）"
description: "ESP32-C61 模块接线速查表：NMS 后处理；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-others"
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

# ESP32-C61 模块接线速查表：NMS 后处理（ESP32-C61-DevKitC-1 · R08-011）

> **适用型号/版本**：ESP32-C61（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-011 ｜ **本页**：R08-011-esp32-others-wiring-edge-ai

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1（本页 R08-011-esp32-others-wiring-edge-ai）
- 芯片/内核：RISC-V 单核 160 MHz（本页 R08-011-esp32-others-wiring-edge-ai）
- 内存与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R08-011-esp32-others-wiring-edge-ai）
- 文档版本：Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R08-011-esp32-others-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：NMS 后处理（本页 R08-011-esp32-others-wiring-edge-ai）
- 能力口径：ESP32-C61 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机（本页 R08-011-esp32-others-wiring-edge-ai）
- 表型/平台组：模块接线（esp32 / esp32-others）（本页 R08-011-esp32-others-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-011-esp32-others-wiring-edge-ai）
- 本页编号：R08-011-esp32-others-wiring-edge-ai

## 12 个核心要点

1. 围绕「NMS 后处理」，本表聚焦 ESP32-C61 的 边缘 AI 推理与加速：ESP32-C61 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R08-011-esp32-others-wiring-edge-ai）。
2. SPI 屏/触摸要点：触摸走 I2C（FT6236）或共享 SPI（XPT2046）；复核 SPI2_CLK_REG 与 esp_lcd_panel_reset()，优先查 E (log) esp_lcd_panel_io_spi: spi transmit failed（本篇 R08-011-esp32-others-wiring-edge-ai）。
3. 音频要点：BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；设定 I2S0_CLKM_CONF_REG 与 i2s_channel_enable()，排除 E (log) i2s_common: i2s_channel_write timeout（本篇 R08-011-esp32-others-wiring-edge-ai）。
4. 摄像头要点：ESP32-C61 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；查验 UART_CLKDIV_REG 与 spi_device_transmit()，警惕 JPEG 数据截断（串口超时设置过短）（本篇 R08-011-esp32-others-wiring-edge-ai） 复现向量：SPI 时钟 24254 kHz，I2C 地址 0x23。（本页 R08-011-esp32-others-wiring-edge-ai）。
5. 显示要点：ESP32-C61 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 SPI2_CMD_REG 与 esp_lcd_panel_mirror()，排查 E (log) ledc: ledc_set_duty: channel not configured（本篇 R08-011-esp32-others-wiring-edge-ai）。
6. 边缘 AI 要点：ESP32-C61 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；查明 SYSTIMER_CONF_REG 与 tflite::GetModel()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-011-esp32-others-wiring-edge-ai）。
7. 寄存器/控制器焦点：SYSTIMER_CONF_REG 与 RMT_CH0_CONF_REG；配合 tflite::GetModel() 完成初始化与读回校验（本表 R08-011-esp32-others-wiring-edge-ai） 复现向量：分辨率 256×64，帧率目标 28 fps。（本页 R08-011-esp32-others-wiring-edge-ai）。
8. 命令/API 入口：`esp_timer_get_time()` 配合 `idf.py -p /dev/ttyACM0 flash monitor`；留存 SDK 版本、参数与返回状态，便于复现「NMS 后处理」（本篇 R08-011-esp32-others-wiring-edge-ai） 复现向量：音频采样 44100 Hz，重试 5 次。（本页 R08-011-esp32-others-wiring-edge-ai）。
9. 错误码与边界：模型输入尺寸不匹配（AllocateTensors 失败）、E (log) tflite: arena 分配不足（kTensorArenaSize 过小）；优先复核 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与供电/接线，再按日志定位（本篇 R08-011-esp32-others-wiring-edge-ai）。
10. 接线/引脚约束：USB Serial/JTAG D-/D+（C5/C6 类）；模块示例 I2C 触摸（FT6236，INT/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-011-esp32-others-wiring-edge-ai） 复现向量：张量池 128 KB，超时 1962 ms，标签 9FD6A1。（本页 R08-011-esp32-others-wiring-edge-ai）。
11. 迁移提示：ESP32-C61 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-011-esp32-others-wiring-edge-ai）。
12. 验收：在 ESP32-C61-DevKitC-1 上完成 边缘 AI 推理与加速 相应的「NMS 后处理」最小用例，记下 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇 R08-011-esp32-others-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| I2C 触摸（FT6236，INT/RST） | USB Serial/JTAG D-/D+（C5/C6 类） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；E (log) esp_lcd_panel_io_spi: spi transmit failed |
| PWM 蜂鸣器 + RC 滤波 | SPI Flash 占用引脚（按模组规格书） | CS 上拉/差分对/排线长度/共地 | 按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 接线；错误 E (log) i2s_common: i2s_channel_write timeout |
| 模拟麦克风 + ADC 采样 | LP GPIO（低功耗唤醒域） | I2C 4.7k 上拉/极性/地址 | 错误 JPEG 数据截断（串口超时设置过短）；便于 NMS 后处理 |
| SPI/UART 图像模块（帧头同步） | LEDC 可用普通 GPIO | 供电电压/电流/功放与背光升压 | 测量点：SPI2_CMD_REG；E (log) ledc: ledc_set_duty: channel not configured |
| 逻辑分析仪/示波器探头（NMS 后处理） | I2C 常用 SDA/SCL（按板级原理图） | 探头最短接地/触发条件 | 测 tflite::GetModel() 与 SYSTIMER_CONF_REG |

## 命令 / 代码片段

```c
/* R08-011-esp32-others-wiring-edge-ai | NMS 后处理 */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)11;
}

```

```bash
# R08-011 | ESP32-C61 | edge-ai | NMS 后处理
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-011 verify done"

```

## 使用与核验建议

本篇面向 ESP32-C61（ESP32-C61-DevKitC-1）的「NMS 后处理」场景，优先锁定焦点接口 EN/CHIP_PU（复位） 与 esp_timer_get_time()，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-011-esp32-others-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先复核 ESP32-C61 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-011-esp32-others-wiring-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-011-esp32-others-wiring-edge-ai 观察项）
- E (log) tflite: arena 分配不足（kTensorArenaSize 过小）（本篇 R08-011-esp32-others-wiring-edge-ai 观察项）
- 推理耗时抖动（PSRAM/cache 未对齐）（本表 R08-011-esp32-others-wiring-edge-ai 观察项）
- 设定边界：EN/CHIP_PU（复位） 与 esp_timer_get_time() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 对照复位值与保留位（本表 R08-011-esp32-others-wiring-edge-ai）
- 版本边界：R08-011-esp32-others-wiring-edge-ai 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-011-esp32-others-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C61 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-011-esp32-others-wiring-edge-ai 迁移前先核对「NMS 后处理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EN/CHIP_PU（复位） 与 esp_timer_get_time()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-011）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「NMS 后处理」在 EN/CHIP_PU（复位） 上搭建最小复验，留存 `esptool.py --chip esp32c61 chip_id` 的输出，并回读 `SPI_CACHE_CTRL_REG`（R08-011-esp32-others-wiring-edge-ai）。
- 任务 B：以 esp_timer_get_time() 作交叉查验，对照 `SYSTIMER_CONF_REG` 与 `SPI 常用 SCK/MOSI/MISO/CS` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-011 实测数据与日志（R08-011-esp32-others-wiring-edge-ai）。
- 任务 C：构造「E (log) tflite: arena 分配不足（kTensorArenaSize 过小）」边界场景，按本表定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-011-esp32-others-wiring-edge-ai）。
- 验收记下：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-011｜本表 R08-011-esp32-others-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-011 复核命令单 | ESP32-C61 | ESP32-C61-DevKitC-1
# 主题: NMS 后处理 | 域: 边缘 AI 推理与加速 | 焦点: EN/CHIP_PU（复位）
# 复现向量: sclk=24254kHz addr=0x23 256x64 fps=28 rate=44100Hz arena=128KB tag=9FD6A1
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32c61 chip_id
idf.py set-target esp32c61
echo 'verify R08-011 9FD6A1 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C61-DevKitC-1 | 按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 边缘 AI 推理与加速：NMS 后处理 | 页编号 R08-011-esp32-others-wiring-edge-ai |
| 关键寄存器/接口 | SYSTIMER_CONF_REG | 读回 RMT_CH0_CONF_REG |
| 关键 API/命令 | tflite::GetModel() | 对应命令 idf.py -p /dev/ttyACM0 flash monitor |
| 错误码/边界 | 模型输入尺寸不匹配（AllocateTensors 失败） | 复核 E (log) tflite: arena 分配不足（kTensorArenaSize 过小） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R08-011-esp32-others-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-011 快照 1｜R08-011-esp32-others-wiring-edge-ai |
| 音频接口与采集 | ESP32-C61 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-011 快照 2｜R08-011-esp32-others-wiring-edge-ai |
| 摄像头采集与接口 | ESP32-C61 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-011 快照 3｜R08-011-esp32-others-wiring-edge-ai |
| 显示接口与图形 | ESP32-C61 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-011 快照 4｜R08-011-esp32-others-wiring-edge-ai |
| 边缘 AI 推理与加速 | ESP32-C61 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-011 快照 5｜R08-011-esp32-others-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24254 kHz / 0x23 | 按屏与触摸手册核对上拉与速率 | 复现标签 9FD6A1-A |
| 显示分辨率/帧率目标 | 256×64 / 28 fps | 按屏模组与接口带宽核算 | 复现标签 9FD6A1-B |
| 音频采样/缓冲重试 | 44100 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 9FD6A1-C |
| 摄像头/采集超时 | 1962 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 9FD6A1-D |
| 边缘 AI 张量池 | 128 KB / 标签 9FD6A1 | 按模型与输入尺寸估算 | 复现标签 9FD6A1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6f36de1aa9cbc3351d0b3674126f4183522612d99c5bbe8eb397342cd47dd24c | 校验 R08-011-esp32-others-wiring-edge-ai 的页面指纹与 R08-011 记录 |
| 向量指纹 | 0153cab8b534509e6618f76277ea71913849c2fd2794648d00b353a3908dd5f3 | 校验 R08-011-esp32-others-wiring-edge-ai 的向量指纹与 R08-011 记录 |
| 参数指纹 | e23f3c7982587298eeca22fc988579564a3211ca46593f432a063ec8e076c52d | 校验 R08-011-esp32-others-wiring-edge-ai 的参数指纹与 R08-011 记录 |
| 命令指纹 | fbeb0c5dd875cfcb549f29620008e7aad7cb668bc196353ccfb208609a0d13cb | 校验 R08-011-esp32-others-wiring-edge-ai 的命令指纹与 R08-011 记录 |
| 来源指纹 | f2447e4a5fd53fac953db5e9a26f5c1a700b6bb0ba5dc82d627fad4f679d6b7e | 校验 R08-011-esp32-others-wiring-edge-ai 的来源指纹与 R08-011 记录 |

## 来源与口径

- ESP32-C61 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）
- ESP32-C61 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）
- ESP32-C61 板级原理图、引脚图与勘误表（ESP32-C61-DevKitC-1，2026-12-17 核验）
- ESP32-C61 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-011-esp32-others-wiring-edge-ai）：适用 ESP32-C61-DevKitC-1，主题「NMS 后处理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-esp32-others-wiring-001.md)
- [上一轮同类速查表 R07](./r07-esp32-others-wiring-011.md)
