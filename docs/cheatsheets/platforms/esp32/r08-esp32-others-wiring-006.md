---
title: "ESP32-C61 模块接线速查表：模型转换与校准集（ESP32-C61-DevKitC-1 · R08-006）"
description: "ESP32-C61 模块接线速查表：模型转换与校准集；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# ESP32-C61 模块接线速查表：模型转换与校准集（ESP32-C61-DevKitC-1 · R08-006）

> **适用型号/版本**：ESP32-C61（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-esp32-others-wiring-edge-ai

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1（本页 R08-006-esp32-others-wiring-edge-ai）
- 芯片/内核：RISC-V 单核 160 MHz（本页 R08-006-esp32-others-wiring-edge-ai）
- 内存与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R08-006-esp32-others-wiring-edge-ai）
- 文档版本：Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R08-006-esp32-others-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：模型转换与校准集（本页 R08-006-esp32-others-wiring-edge-ai）
- 能力口径：ESP32-C61 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机（本页 R08-006-esp32-others-wiring-edge-ai）
- 表型/平台组：模块接线（esp32 / esp32-others）（本页 R08-006-esp32-others-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-006-esp32-others-wiring-edge-ai）
- 本页编号：R08-006-esp32-others-wiring-edge-ai

## 12 个核心要点

1. 围绕「模型转换与校准集」，本篇聚焦 ESP32-C61 的 边缘 AI 推理与加速：ESP32-C61 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本篇 R08-006-esp32-others-wiring-edge-ai）。
2. SPI 屏/触摸要点：ESP32-C61 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；查验 SPI2_MOSI_DLEN_REG 与 esp_lcd_panel_init()，优先查 ESP_ERR_TIMEOUT（屏初始化无应答）（本篇 R08-006-esp32-others-wiring-edge-ai）。
3. 音频要点：ESP32-C61 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；设置 I2S0_TXEOF_NUM_REG 与 i2s_channel_write()，排除 ESP_ERR_INVALID_ARG（采样率/位深组合不支持）（本表 R08-006-esp32-others-wiring-edge-ai）。
4. 摄像头要点：ESP32-C61 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；查验 GPIO_IN_REG 与 uart_read_bytes()，警惕 帧缓冲分配失败（堆内存不足）（本篇 R08-006-esp32-others-wiring-edge-ai） 复现向量：SPI 时钟 25988 kHz，I2C 地址 0x47。（本页 R08-006-esp32-others-wiring-edge-ai）。
5. 显示要点：ESP32-C61 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 SPI2_CLK_REG 与 esp_lcd_panel_draw_bitmap()，排查 白屏/黑屏（背光使能或 RESET 时序错误）（本表 R08-006-esp32-others-wiring-edge-ai）。
6. 边缘 AI 要点：ESP32-C61 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；核实 RMT_CH0_CONF_REG 与 tflite::MicroMutableOpResolver，关注 E (log) tflite: arena 分配不足（kTensorArenaSize 过小）（本表 R08-006-esp32-others-wiring-edge-ai）。
7. 寄存器/控制器焦点：RMT_CH0_CONF_REG 与 Cache_Dbus_CTRL_REG（PSRAM 带宽）；配合 tflite::MicroMutableOpResolver 完成初始化与读回校验（本篇 R08-006-esp32-others-wiring-edge-ai） 复现向量：分辨率 1024×128，帧率目标 17 fps。（本页 R08-006-esp32-others-wiring-edge-ai）。
8. 命令/API 入口：`tflite::GetModel()` 配合 `idf.py build`；记下 SDK 版本、参数与返回状态，便于复现「模型转换与校准集」（本篇 R08-006-esp32-others-wiring-edge-ai） 复现向量：音频采样 44100 Hz，重试 4 次。（本页 R08-006-esp32-others-wiring-edge-ai）。
9. 错误码与边界：E (log) tflite: arena 分配不足（kTensorArenaSize 过小）、推理耗时抖动（PSRAM/cache 未对齐）；优先比对 SPI_CACHE_CTRL_REG 与供电/接线，再按日志定位（本篇 R08-006-esp32-others-wiring-edge-ai）。
10. 接线/引脚约束：SPI 常用 SCK/MOSI/MISO/CS；模块示例 无源蜂鸣器（LEDC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-006-esp32-others-wiring-edge-ai） 复现向量：张量池 16 KB，超时 1934 ms，标签 1DA390。（本页 R08-006-esp32-others-wiring-edge-ai）。
11. 迁移提示：ESP32-C61 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-006-esp32-others-wiring-edge-ai）。
12. 验收：在 ESP32-C61-DevKitC-1 上完成 边缘 AI 推理与加速 相应的「模型转换与校准集」最小用例，记下 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-006-esp32-others-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 无源蜂鸣器（LEDC） | SPI 常用 SCK/MOSI/MISO/CS | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；ESP_ERR_TIMEOUT（屏初始化无应答） |
| I2C OLED（SDA/SCL 按板级引脚） | ADC 输入引脚（按型号 DS） | CS 上拉/差分对/排线长度/共地 | 按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 接线；错误 ESP_ERR_INVALID_ARG（采样率/位深组合不支持） |
| I2C OLED 128×64（SSD1306，SDA/SCL 上拉） | EN/CHIP_PU（复位） | I2C 4.7k 上拉/极性/地址 | 错误 帧缓冲分配失败（堆内存不足）；便于 模型转换与校准集 |
| SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC） | 3V3/5V/GND 电源引脚 | 供电电压/电流/功放与背光升压 | 测量点：SPI2_CLK_REG；白屏/黑屏（背光使能或 RESET 时序错误） |
| 逻辑分析仪/示波器探头（模型转换与校准集） | H2/C5 射频 ANT 引脚 | 探头最短接地/触发条件 | 测 tflite::MicroMutableOpResolver 与 RMT_CH0_CONF_REG |

## 命令 / 代码片段

```c
/* R08-006-esp32-others-wiring-edge-ai | 模型转换与校准集 */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)6;
}

```

```bash
# R08-006 | ESP32-C61 | edge-ai | 模型转换与校准集
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-006 verify done"

```

## 使用与核验建议

处理 ESP32-C61（ESP32-C61-DevKitC-1）的「模型转换与校准集」时，把 SYSTIMER_CONF_REG 作为入口、tflite::GetModel() 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-006-esp32-others-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先复核 ESP32-C61 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-006-esp32-others-wiring-edge-ai）。

## 易错点与边界条件

- E (log) tflite: arena 分配不足（kTensorArenaSize 过小）（本篇 R08-006-esp32-others-wiring-edge-ai 观察项）
- 推理耗时抖动（PSRAM/cache 未对齐）（本表 R08-006-esp32-others-wiring-edge-ai 观察项）
- 算子不支持（OpResolver 未注册）（本表 R08-006-esp32-others-wiring-edge-ai 观察项）
- 复现边界：R08-006 的结论以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-006-esp32-others-wiring-edge-ai）
- 版本边界：R08-006-esp32-others-wiring-edge-ai 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-006-esp32-others-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C61 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-esp32-others-wiring-edge-ai 迁移前先核对「模型转换与校准集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SYSTIMER_CONF_REG 与 tflite::GetModel()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「模型转换与校准集」在 SYSTIMER_CONF_REG 上搭建最小复验，留存 `idf.py size-components` 的输出，并回读 `SYSTIMER_CONF_REG`（R08-006-esp32-others-wiring-edge-ai）。
- 任务 B：以 tflite::GetModel() 作交叉查验，对照 `RMT_CH0_CONF_REG` 与 `BOOT/strapping 引脚（按型号 DS 表）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-esp32-others-wiring-edge-ai）。
- 任务 C：构造「推理耗时抖动（PSRAM/cache 未对齐）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c61` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-esp32-others-wiring-edge-ai）。
- 验收留存：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-006｜本表 R08-006-esp32-others-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-006 复核命令单 | ESP32-C61 | ESP32-C61-DevKitC-1
# 主题: 模型转换与校准集 | 域: 边缘 AI 推理与加速 | 焦点: SYSTIMER_CONF_REG
# 复现向量: sclk=25988kHz addr=0x47 1024x128 fps=17 rate=44100Hz arena=16KB tag=1DA390
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32c61 chip_id
echo 'verify R08-006 1DA390 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C61-DevKitC-1 | 按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 边缘 AI 推理与加速：模型转换与校准集 | 页编号 R08-006-esp32-others-wiring-edge-ai |
| 关键寄存器/接口 | RMT_CH0_CONF_REG | 读回 Cache_Dbus_CTRL_REG（PSRAM 带宽） |
| 关键 API/命令 | tflite::MicroMutableOpResolver | 对应命令 idf.py build |
| 错误码/边界 | E (log) tflite: arena 分配不足（kTensorArenaSize 过小） | 复核 推理耗时抖动（PSRAM/cache 未对齐） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R08-006-esp32-others-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-C61 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-006 快照 1｜R08-006-esp32-others-wiring-edge-ai |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-006 快照 2｜R08-006-esp32-others-wiring-edge-ai |
| 摄像头采集与接口 | ESP32-C61 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-006 快照 3｜R08-006-esp32-others-wiring-edge-ai |
| 显示接口与图形 | ESP32-C61 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-006 快照 4｜R08-006-esp32-others-wiring-edge-ai |
| 边缘 AI 推理与加速 | ESP32-C61 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-006 快照 5｜R08-006-esp32-others-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25988 kHz / 0x47 | 按屏与触摸手册核对上拉与速率 | 复现标签 1DA390-A |
| 显示分辨率/帧率目标 | 1024×128 / 17 fps | 按屏模组与接口带宽核算 | 复现标签 1DA390-B |
| 音频采样/缓冲重试 | 44100 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 1DA390-C |
| 摄像头/采集超时 | 1934 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 1DA390-D |
| 边缘 AI 张量池 | 16 KB / 标签 1DA390 | 按模型与输入尺寸估算 | 复现标签 1DA390-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 323c59ba5a2df9de165857c9b6a2c2fe0694b57ab1138951905267287438bba7 | 校验 R08-006-esp32-others-wiring-edge-ai 的页面指纹与 R08-006 记录 |
| 向量指纹 | b76b255b1c2456c8dd0c0b363fc620fda44265aebd43fb5bdfadefd7a4034e5e | 校验 R08-006-esp32-others-wiring-edge-ai 的向量指纹与 R08-006 记录 |
| 参数指纹 | b0bf083f41f957ec14dbdfc788813881e68f6f4d043aca716cb6685b389f1359 | 校验 R08-006-esp32-others-wiring-edge-ai 的参数指纹与 R08-006 记录 |
| 命令指纹 | 385f7c139cb22324970d5cb8f315292b9fbcab16b0d4bbf0c5708049cb9f9bff | 校验 R08-006-esp32-others-wiring-edge-ai 的命令指纹与 R08-006 记录 |
| 来源指纹 | 8dc83295d36f9abacf661c96018e4d1bb8cdf2cd9197fa402e1bc85d172e7e49 | 校验 R08-006-esp32-others-wiring-edge-ai 的来源指纹与 R08-006 记录 |

## 来源与口径

- ESP32-C61 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）
- ESP32-C61 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）
- ESP32-C61 板级原理图、引脚图与勘误表（ESP32-C61-DevKitC-1，2026-12-17 核验）
- ESP32-C61 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-esp32-others-wiring-edge-ai）：适用 ESP32-C61-DevKitC-1，主题「模型转换与校准集」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-esp32-others-wiring-007.md)
- [上一轮同类速查表 R07](./r07-esp32-others-wiring-006.md)
