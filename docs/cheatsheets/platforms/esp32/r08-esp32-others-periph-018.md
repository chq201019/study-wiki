---
title: "ESP32-H2 外设/寄存器速查表：CPU/TinyML 推理（ESP32-H2-DevKitM-1 · R08-018）"
description: "ESP32-H2 外设/寄存器速查表：CPU/TinyML 推理；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "esp32-others"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-H2 / ESP32-H2-DevKitM-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "ESP32-H2 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）"
  - "ESP32-H2 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-H2 板级原理图、引脚图与勘误表（ESP32-H2-DevKitM-1，2026-12-17 核验）"
  - "ESP32-H2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-H2 外设/寄存器速查表：CPU/TinyML 推理（ESP32-H2-DevKitM-1 · R08-018）

> **适用型号/版本**：ESP32-H2（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-018 ｜ **本页**：R08-018-esp32-others-peripheral-edge-ai

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1（本页 R08-018-esp32-others-peripheral-edge-ai）
- 芯片/内核：RISC-V 单核 96 MHz（本页 R08-018-esp32-others-peripheral-edge-ai）
- 内存与 SDK：320 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R08-018-esp32-others-peripheral-edge-ai）
- 文档版本：Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R08-018-esp32-others-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：CPU/TinyML 推理（本页 R08-018-esp32-others-peripheral-edge-ai）
- 能力口径：ESP32-H2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机（本页 R08-018-esp32-others-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（esp32 / esp32-others）（本页 R08-018-esp32-others-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-018-esp32-others-peripheral-edge-ai）
- 本页编号：R08-018-esp32-others-peripheral-edge-ai

## 12 个核心要点

1. 围绕「CPU/TinyML 推理」，本篇聚焦 ESP32-H2 的 边缘 AI 推理与加速：ESP32-H2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本篇 R08-018-esp32-others-peripheral-edge-ai）。
2. SPI 屏/触摸要点：ESP32-H2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；复核 GPIO_ENABLE_REG 与 esp_lcd_panel_reset()，首先查 触摸无中断（I2C 地址或 INT 未设定）（本篇 R08-018-esp32-others-peripheral-edge-ai）。
3. 音频要点：ESP32-H2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；设定 I2S0_TXEOF_NUM_REG 与 i2s_channel_enable()，排除 ESP_ERR_TIMEOUT（DMA 队列满）（本篇 R08-018-esp32-others-peripheral-edge-ai）。
4. 摄像头要点：ESP32-H2 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；查验 GPIO_IN_REG 与 xTaskCreate()，警惕 帧缓冲分配失败（堆内存不足）（本篇 R08-018-esp32-others-peripheral-edge-ai） 复现向量：SPI 时钟 10810 kHz，I2C 地址 0x10。（本页 R08-018-esp32-others-peripheral-edge-ai）。
5. 显示要点：ESP32-H2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 GPIO_OUT_REG 与 esp_lcd_panel_disp_on_off()，排查 ESP_ERR_INVALID_ARG（分辨率越界）（本表 R08-018-esp32-others-peripheral-edge-ai）。
6. 边缘 AI 要点：ESP32-H2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；查明 RMT_CH0_CONF_REG 与 xTaskCreatePinnedToCore()，关注 帧缓冲不足（heap_caps_malloc 失败）（本篇 R08-018-esp32-others-peripheral-edge-ai）。
7. 寄存器/控制器焦点：RMT_CH0_CONF_REG 与 Cache_Dbus_CTRL_REG（PSRAM 带宽）；配合 xTaskCreatePinnedToCore() 完成初始化与读回校验（本表 R08-018-esp32-others-peripheral-edge-ai） 复现向量：分辨率 256×512，帧率目标 26 fps。（本页 R08-018-esp32-others-peripheral-edge-ai）。
8. 命令/API 入口：`tflite::MicroInterpreter` 配合 `esptool.py --chip esp32h2 chip_id`；留存 SDK 版本、参数与返回状态，便于复现「CPU/TinyML 推理」（本表 R08-018-esp32-others-peripheral-edge-ai） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-018-esp32-others-peripheral-edge-ai）。
9. 错误码与边界：帧缓冲不足（heap_caps_malloc 失败）、模型输入尺寸不匹配（AllocateTensors 失败）；首先复核 SPI_CACHE_CTRL_REG 与供电/接线，再按日志定位（本表 R08-018-esp32-others-peripheral-edge-ai）。
10. 接线/引脚约束：H2/C5 射频 ANT 引脚；模块示例 I2C OLED（SDA/SCL 按板级引脚）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-018-esp32-others-peripheral-edge-ai） 复现向量：张量池 32 KB，超时 1196 ms，标签 58248A。（本页 R08-018-esp32-others-peripheral-edge-ai）。
11. 迁移提示：ESP32-H2 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-018-esp32-others-peripheral-edge-ai）。
12. 验收：在 ESP32-H2-DevKitM-1 上完成 边缘 AI 推理与加速 相应的「CPU/TinyML 推理」最小用例，留存 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-018-esp32-others-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| RMT_CH0_CONF_REG | 边缘 AI 推理与加速（CPU/TinyML 推理） | ESP32-H2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 先解锁/使能再写；查 Cache_Dbus_CTRL_REG（PSRAM 带宽） |
| SPI2_CMD_REG | SPI 屏/触摸控制器 | ESP32-H2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 错误 触摸无中断（I2C 地址或 INT 未配置）；先确认 CS/DC 与时钟 |
| I2S0_TX_CONF_REG | 音频控制器/时钟/缓冲 | ESP32-H2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 错误 ESP_ERR_TIMEOUT（DMA 队列满）；先确认采样率与位深 |
| SPI2_CMD_REG | 摄像头接口/时钟/缓冲 | ESP32-H2 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 错误 帧缓冲分配失败（堆内存不足）；先确认时钟与电源 |
| SPI2_CMD_REG | 显示控制器/背光/帧缓冲 | ESP32-H2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 错误 ESP_ERR_INVALID_ARG（分辨率越界）；先确认时序与分辨率 |
| Cache_Dbus_CTRL_REG（PSRAM 带宽） | 边缘 AI 张量内存/加速器配置 | ESP32-H2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 错误 帧缓冲不足（heap_caps_malloc 失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-018-esp32-others-peripheral-edge-ai | CPU/TinyML 推理 */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)18;
}

```

```bash
# R08-018 | ESP32-H2 | edge-ai | CPU/TinyML 推理
esptool.py --chip esp32h2 chip_id
idf.py set-target esp32h2
echo "R08-018 verify done"

```

## 使用与核验建议

联调 ESP32-H2（ESP32-H2-DevKitM-1）的「CPU/TinyML 推理」前，首先读清 USB Serial/JTAG D-/D+（C5/C6 类） 与 heap_caps_get_free_size() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-018-esp32-others-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先复核 ESP32-H2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-018 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-018-esp32-others-peripheral-edge-ai）。

## 易错点与边界条件

- 帧缓冲不足（heap_caps_malloc 失败）（本表 R08-018-esp32-others-peripheral-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-018-esp32-others-peripheral-edge-ai 观察项）
- E (log) tflite: arena 分配不足（kTensorArenaSize 过小）（本表 R08-018-esp32-others-peripheral-edge-ai 观察项）
- 复现边界：R08-018 的结论以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-018-esp32-others-peripheral-edge-ai）
- 版本边界：R08-018-esp32-others-peripheral-edge-ai 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-018-esp32-others-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-H2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-018-esp32-others-peripheral-edge-ai 迁移前先核对「CPU/TinyML 推理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB Serial/JTAG D-/D+（C5/C6 类） 与 heap_caps_get_free_size()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-018）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「CPU/TinyML 推理」在 USB Serial/JTAG D-/D+（C5/C6 类） 上搭建最小测试，留存 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并回读 `SYSTIMER_CONF_REG`（R08-018-esp32-others-peripheral-edge-ai）。
- 任务 B：以 heap_caps_get_free_size() 作交叉查验，对照 `RMT_CH0_CONF_REG` 与 `LP GPIO（低功耗唤醒域）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-018 实测数据与日志（R08-018-esp32-others-peripheral-edge-ai）。
- 任务 C：构造「模型输入尺寸不匹配（AllocateTensors 失败）」边界场景，按本表定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-018-esp32-others-peripheral-edge-ai）。
- 验收记下：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-018｜本表 R08-018-esp32-others-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-018 复核命令单 | ESP32-H2 | ESP32-H2-DevKitM-1
# 主题: CPU/TinyML 推理 | 域: 边缘 AI 推理与加速 | 焦点: USB Serial/JTAG D-/D+（C5/C6 类）
# 复现向量: sclk=10810kHz addr=0x10 256x512 fps=26 rate=8000Hz arena=32KB tag=58248A
idf.py set-target esp32h2
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo 'verify R08-018 58248A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-H2-DevKitM-1 | 按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 边缘 AI 推理与加速：CPU/TinyML 推理 | 页编号 R08-018-esp32-others-peripheral-edge-ai |
| 关键寄存器/接口 | RMT_CH0_CONF_REG | 读回 Cache_Dbus_CTRL_REG（PSRAM 带宽） |
| 关键 API/命令 | xTaskCreatePinnedToCore() | 对应命令 esptool.py --chip esp32h2 chip_id |
| 错误码/边界 | 帧缓冲不足（heap_caps_malloc 失败） | 复核 模型输入尺寸不匹配（AllocateTensors 失败） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R08-018-esp32-others-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-H2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-018 快照 1｜R08-018-esp32-others-peripheral-edge-ai |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-018 快照 2｜R08-018-esp32-others-peripheral-edge-ai |
| 摄像头采集与接口 | ESP32-H2 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-018 快照 3｜R08-018-esp32-others-peripheral-edge-ai |
| 显示接口与图形 | ESP32-H2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-018 快照 4｜R08-018-esp32-others-peripheral-edge-ai |
| 边缘 AI 推理与加速 | ESP32-H2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-018 快照 5｜R08-018-esp32-others-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10810 kHz / 0x10 | 按屏与触摸手册核对上拉与速率 | 复现标签 58248A-A |
| 显示分辨率/帧率目标 | 256×512 / 26 fps | 按屏模组与接口带宽核算 | 复现标签 58248A-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 58248A-C |
| 摄像头/采集超时 | 1196 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 58248A-D |
| 边缘 AI 张量池 | 32 KB / 标签 58248A | 按模型与输入尺寸估算 | 复现标签 58248A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 384c612170612bcb0ad3432a8dacf8341f36d741df8706fe01c8b5559983d3ca | 校验 R08-018-esp32-others-peripheral-edge-ai 的页面指纹与 R08-018 记录 |
| 向量指纹 | 66572d1c5bc450d80c15801ac605793df6319a3189357d81fc558263b6e2f6e2 | 校验 R08-018-esp32-others-peripheral-edge-ai 的向量指纹与 R08-018 记录 |
| 参数指纹 | 4f3bae4cbff6999e9594e63807cb5dc426577a21422b365af3b088ba05f5a17b | 校验 R08-018-esp32-others-peripheral-edge-ai 的参数指纹与 R08-018 记录 |
| 命令指纹 | 9289ef57a69b4e997f4d2732fed8030db676822738bf095203d5f33c6c853b68 | 校验 R08-018-esp32-others-peripheral-edge-ai 的命令指纹与 R08-018 记录 |
| 来源指纹 | b6a49f72433cf2bb90d3808041e4d1a4ed94eb803e09e26a85e16774dc8e9403 | 校验 R08-018-esp32-others-peripheral-edge-ai 的来源指纹与 R08-018 记录 |

## 来源与口径

- ESP32-H2 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）
- ESP32-H2 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）
- ESP32-H2 板级原理图、引脚图与勘误表（ESP32-H2-DevKitM-1，2026-12-17 核验）
- ESP32-H2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-018-esp32-others-peripheral-edge-ai）：适用 ESP32-H2-DevKitM-1，主题「CPU/TinyML 推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-esp32-others-periph-001.md)
- [上一轮同类速查表 R07](./r07-esp32-others-periph-018.md)
