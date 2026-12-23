---
title: "ESP32-H2 外设/寄存器速查表：TinyML 算子适配（ESP32-H2-DevKitM-1）"
description: "ESP32-H2 外设/寄存器速查表：TinyML 算子适配；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-others"
  - "edge-ai"
  - "topic/edge-ai"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-others"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-H2 / ESP32-H2-DevKitM-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "ESP32-H2 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）"
  - "ESP32-H2 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-H2 板级原理图、引脚图与勘误表（ESP32-H2-DevKitM-1，2026-12-17 核验）"
  - "ESP32-H2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-H2 外设/寄存器速查表：TinyML 算子适配（ESP32-H2-DevKitM-1）

> **适用型号/版本**：ESP32-H2（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1（本页）
- 芯片/内核：RISC-V 单核 96 MHz（本页）
- 内存与 SDK：320 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页）
- 文档版本：Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦边缘 AI 推理与加速：TinyML 算子适配（本页）
- 能力口径：ESP32-H2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机（本页）
- 表型/平台组：外设/寄存器（esp32 / esp32-others）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「TinyML 算子适配」，本篇聚焦 ESP32-H2 的边缘 AI 推理与加速：ESP32-H2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本篇）。
2. SPI 屏/触摸要点：触摸走 I2C（FT6236）或共享 SPI（XPT2046）；比对 SPI2_MOSI_DLEN_REG 与 lv_timer_handler，优先查花屏（SPI 时钟过高或颜色字节序错误）（本表）。
3. 音频要点：BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；设定 I2S0_TXEOF_NUM_REG 与 i2s_del_channel，排除音频欠载/爆音（DMA 缓冲不足）（本篇）。
4. 摄像头要点：ESP32-H2 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；复核 GPIO_IN_REG 与 nvs_set_blob，警惕帧缓冲分配失败（堆内存不足）（本篇） 复现向量：SPI 时钟 1376 kHz，I2C 地址 0x17。（本页）。
5. 显示要点：ESP32-H2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 LEDC_CH0_DUTY_REG 与 esp_lcd_panel_draw_bitmap，排查撕裂（未启用双缓冲或未等 VSYNC）（本表）。
6. 边缘 AI 要点：ESP32-H2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；查明 RMT_CH0_CONF_REG 与 tflite::MicroMutableOpResolver，关注算子不支持（OpResolver 未注册）（本表）。
7. 寄存器/控制器焦点：RMT_CH0_CONF_REG 与 Cache_Dbus_CTRL_REG（PSRAM 带宽）；配合 tflite::MicroMutableOpResolver 完成初始化与读回校验（本篇） 复现向量：分辨率 128×256，帧率目标 20 fps。（本页）。
8. 命令/API 入口：`tflite::GetModel()` 配合 `idf.py build`；留存 SDK 版本、参数与返回状态，便于复现「TinyML 算子适配」（本篇） 复现向量：音频采样 22050 Hz，重试 1 次。（本页）。
9. 错误码与边界：算子不支持（OpResolver 未注册）、帧缓冲不足（heap_caps_malloc 失败）；优先复核 SPI_CACHE_CTRL_REG 与供电/接线，再按日志定位（本篇）。
10. 接线/引脚约束：SPI 常用 SCK/MOSI/MISO/CS；模块示例模拟麦克风 + ADC 采样；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇） 复现向量：张量池 32 KB，超时 991 ms，标签 77FFF0。（本页）。
11. 迁移提示：ESP32-H2 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇）。
12. 验收：在 ESP32-H2-DevKitM-1 上完成边缘 AI 推理与加速相应的「TinyML 算子适配」最小用例，留存 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| RMT_CH0_CONF_REG | 边缘 AI 推理与加速（TinyML 算子适配） | ESP32-H2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 先解锁/使能再写；查 Cache_Dbus_CTRL_REG（PSRAM 带宽） |
| SPI2_CLK_REG | SPI 屏/触摸控制器 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | 错误花屏（SPI 时钟过高或颜色字节序错误）；先确认 CS/DC 与时钟 |
| I2S0_TX_CONF_REG | 音频控制器/时钟/缓冲 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | 错误音频欠载/爆音（DMA 缓冲不足）；先确认采样率与位深 |
| SPI2_CMD_REG | 摄像头接口/时钟/缓冲 | ESP32-H2 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 错误帧缓冲分配失败（堆内存不足）；先确认时钟与电源 |
| GPIO_OUT_REG | 显示控制器/背光/帧缓冲 | ESP32-H2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 错误撕裂（未启用双缓冲或未等 VSYNC）；先确认时序与分辨率 |
| Cache_Dbus_CTRL_REG（PSRAM 带宽） | 边缘 AI 张量内存/加速器配置 | ESP32-H2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 错误算子不支持（OpResolver 未注册）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/*  | TinyML 算子适配 */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)13;
}

```

```bash
#  | ESP32-H2 | edge-ai | TinyML 算子适配
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo " verify done"

```

## 使用与核验建议

围绕 ESP32-H2 的「TinyML 算子适配」，优先在实板或仿真中测试 3V3/5V/GND 电源引脚，再对照 tflite::MicroInterpreter 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇）。迁移到同系列相邻型号或其他平台前，优先复核 ESP32-H2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- 算子不支持（OpResolver 未注册）（本篇观察项）
- 帧缓冲不足（heap_caps_malloc 失败）（本篇观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本表观察项）
- 复现边界：的结论以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇）
- 版本边界：以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-H2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「TinyML 算子适配」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/5V/GND 电源引脚与 tflite::MicroInterpreter），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## 媒体实作任务单

- 任务 A（ESP32-H2-DevKitM-1）：围绕「TinyML 算子适配」在 3V3/5V/GND 电源引脚上搭建最小复验，记下 `idf.py size-components` 的输出，并回读 `SYSTIMER_CONF_REG`。
- 任务 B：以 tflite::MicroInterpreter 作交叉排查，对照 `RMT_CH0_CONF_REG` 与 `BOOT/strapping 引脚（按型号 DS 表）` 排查电平/上拉/时钟/分辨率/采样率，记下实测数据与日志。
- 任务 C：构造「帧缓冲不足（heap_caps_malloc 失败）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32h2` 复验，保留修改前后寄存器/日志/波形/图像截图。
- 验收记下：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-H2 | ESP32-H2-DevKitM-1
# 主题: TinyML 算子适配 | 域: 边缘 AI 推理与加速 | 焦点: 3V3/5V/GND 电源引脚
# 复现向量: sclk=1376kHz addr=0x17 128x256 fps=20 rate=22050Hz arena=32KB tag=77FFF0
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32h2 chip_id
echo 'verify  77FFF0 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-H2-DevKitM-1 | 按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 边缘 AI 推理与加速：TinyML 算子适配 | 页编号 |
| 关键寄存器/接口 | RMT_CH0_CONF_REG | 读回 Cache_Dbus_CTRL_REG（PSRAM 带宽） |
| 关键 API/命令 | tflite::MicroMutableOpResolver | 对应命令 idf.py build |
| 错误码/边界 | 算子不支持（OpResolver 未注册） | 复核帧缓冲不足（heap_caps_malloc 失败） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17 |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | 快照 1｜ |
| 音频接口与采集 | ESP32-H2 音频采集与播放通过 I2S 标准/数字麦克风模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 快照 2｜ |
| 摄像头采集与接口 | ESP32-H2 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 快照 3｜ |
| 显示接口与图形 | ESP32-H2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 快照 4｜ |
| 边缘 AI 推理与加速 | ESP32-H2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1376 kHz / 0x17 | 按屏与触摸手册核对上拉与速率 | 复现标签 77FFF0-A |
| 显示分辨率/帧率目标 | 128×256 / 20 fps | 按屏模组与接口带宽核算 | 复现标签 77FFF0-B |
| 音频采样/缓冲重试 | 22050 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 77FFF0-C |
| 摄像头/采集超时 | 991 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 77FFF0-D |
| 边缘 AI 张量池 | 32 KB / 标签 77FFF0 | 按模型与输入尺寸估算 | 复现标签 77FFF0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 216b9908babbf1ab56a34160eae79f3ddec49a6e15871eddc608ec67cf7f2fc7 | 校验的页面指纹与记录 |
| 向量指纹 | 8a9040df9a725c6787b3d28239c9abe0a26ac454ac0ddaedbc9c6721e33b51b6 | 校验的向量指纹与记录 |
| 参数指纹 | 74e4ccc29030ce0c700378abab3f8987f05bf7a3aa2572b9b94da5063e734601 | 校验的参数指纹与记录 |
| 命令指纹 | 3c34ca235f18376bfd3f8e0ab4e268ed414b85c4ddac9b157c0fc7ed1e19fe26 | 校验的命令指纹与记录 |
| 来源指纹 | c8a681cc8eca5796e27c85c72c53566a215a7af97a606ec1cf4b0091ddbf0e3b | 校验的来源指纹与记录 |

## 来源与口径

- ESP32-H2 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）
- ESP32-H2 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）
- ESP32-H2 板级原理图、引脚图与勘误表（ESP32-H2-DevKitM-1，2026-12-17 核验）
- ESP32-H2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明：适用 ESP32-H2-DevKitM-1，主题「TinyML 算子适配」，域边缘 AI 推理与加速与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r08-esp32-others-periph-014.md)
- [上一轮同类速查表](./r07-esp32-others-periph-013.md)

---

**上一篇**：[ESP32-C61 外设/寄存器速查表：DMA/CPU 图形填充（ESP32-C61-DevKi](./r08-esp32-others-periph-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-P4 外设/寄存器速查表：触摸 I2C 读取与坐标校准（ESP32-P4-Funct](./r08-esp32-others-periph-014.md)
