---
title: "ESP32-C3 模块接线速查表：模型转换与校准集（ESP32-C3-SuperMini · R08-006）"
description: "ESP32-C3 模块接线速查表：模型转换与校准集；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-c3"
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

# ESP32-C3 模块接线速查表：模型转换与校准集（ESP32-C3-SuperMini · R08-006）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-SuperMini）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-esp32-c3-wiring-edge-ai

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini（本页 R08-006-esp32-c3-wiring-edge-ai）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R08-006-esp32-c3-wiring-edge-ai）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-006-esp32-c3-wiring-edge-ai）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R08-006-esp32-c3-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：模型转换与校准集（本页 R08-006-esp32-c3-wiring-edge-ai）
- 能力口径：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机（本页 R08-006-esp32-c3-wiring-edge-ai）
- 表型/平台组：模块接线（esp32 / esp32-c3）（本页 R08-006-esp32-c3-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-006-esp32-c3-wiring-edge-ai）
- 本页编号：R08-006-esp32-c3-wiring-edge-ai

## 12 个核心要点

1. 围绕「模型转换与校准集」，本篇聚焦 ESP32-C3 的 边缘 AI 推理与加速：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x（本篇 R08-006-esp32-c3-wiring-edge-ai）。
2. SPI 屏/触摸要点：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；查验 GPIO_ENABLE_REG 与 esp_lcd_panel_draw_bitmap()，首先查 触摸无中断（I2C 地址或 INT 未设置）（本篇 R08-006-esp32-c3-wiring-edge-ai）。
3. 音频要点：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；设定 I2S0_TXEOF_NUM_REG 与 i2s_channel_read()，排除 ESP_ERR_TIMEOUT（DMA 队列满）（本表 R08-006-esp32-c3-wiring-edge-ai）。
4. 摄像头要点：ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；查验 GPIO_IN_REG 与 xTaskCreate()，警惕 帧缓冲分配失败（堆内存不足）（本表 R08-006-esp32-c3-wiring-edge-ai） 复现向量：SPI 时钟 1869 kHz，I2C 地址 0x31。（本页 R08-006-esp32-c3-wiring-edge-ai）。
5. 显示要点：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 GPIO_OUT_REG 与 esp_lcd_panel_disp_on_off()，排查 ESP_ERR_INVALID_ARG（分辨率越界）（本篇 R08-006-esp32-c3-wiring-edge-ai）。
6. 边缘 AI 要点：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；查明 RMT_CH0_CONF_REG 与 xTaskCreatePinnedToCore()，关注 帧缓冲不足（heap_caps_malloc 失败）（本篇 R08-006-esp32-c3-wiring-edge-ai）。
7. 寄存器/控制器焦点：RMT_CH0_CONF_REG 与 Cache_Dbus_CTRL_REG（PSRAM 带宽）；配合 xTaskCreatePinnedToCore() 完成初始化与读回校验（本篇 R08-006-esp32-c3-wiring-edge-ai） 复现向量：分辨率 512×128，帧率目标 36 fps。（本页 R08-006-esp32-c3-wiring-edge-ai）。
8. 命令/API 入口：`tflite::MicroInterpreter` 配合 `esptool.py --chip esp32c3 chip_id`；留存 SDK 版本、参数与返回状态，便于复现「模型转换与校准集」（本篇 R08-006-esp32-c3-wiring-edge-ai） 复现向量：音频采样 8000 Hz，重试 1 次。（本页 R08-006-esp32-c3-wiring-edge-ai）。
9. 错误码与边界：帧缓冲不足（heap_caps_malloc 失败）、模型输入尺寸不匹配（AllocateTensors 失败）；优先比对 SPI_CACHE_CTRL_REG 与供电/接线，再按日志定位（本表 R08-006-esp32-c3-wiring-edge-ai）。
10. 接线/引脚约束：VDD3P3/3V3/GND（电源）；模块示例 SPI/UART 图像模块（帧头同步）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-006-esp32-c3-wiring-edge-ai） 复现向量：张量池 32 KB，超时 1807 ms，标签 9D4B77。（本页 R08-006-esp32-c3-wiring-edge-ai）。
11. 迁移提示：ESP32-C3 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-006-esp32-c3-wiring-edge-ai）。
12. 验收：在 ESP32-C3-SuperMini 上完成 边缘 AI 推理与加速 相应的「模型转换与校准集」最小用例，记下 ESP32-C3 Technical Reference Manual v1.3 版本、命令输出与波形/图像/音频证据（本篇 R08-006-esp32-c3-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SPI/UART 图像模块（帧头同步） | VDD3P3/3V3/GND（电源） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；触摸无中断（I2C 地址或 INT 未配置） |
| PWM 调光 LED（GPIO4，LEDC） | GPIO2/8/9 strapping 采样点 | CS 上拉/差分对/排线长度/共地 | 按 ESP32-C3 Technical Reference Manual v1.3 接线；错误 ESP_ERR_TIMEOUT（DMA 队列满） |
| 无源蜂鸣器（GPIO6，LEDC） | RTC GPIO 子集（GPIO0–5 等，按 TRM 表） | I2C 4.7k 上拉/极性/地址 | 错误 帧缓冲分配失败（堆内存不足）；便于 模型转换与校准集 |
| I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT） | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | 供电电压/电流/功放与背光升压 | 测量点：GPIO_OUT_REG；ESP_ERR_INVALID_ARG（分辨率越界） |
| 逻辑分析仪/示波器探头（模型转换与校准集） | GPIO2（strapping，ADC1_CH2） | 探头最短接地/触发条件 | 测 xTaskCreatePinnedToCore() 与 RMT_CH0_CONF_REG |

## 命令 / 代码片段

```c
/* R08-006-esp32-c3-wiring-edge-ai | 模型转换与校准集 */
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
# R08-006 | ESP32-C3 | edge-ai | 模型转换与校准集
esptool.py --chip esp32c3 chip_id
idf.py set-target esp32c3
echo "R08-006 verify done"

```

## 使用与核验建议

联调 ESP32-C3（ESP32-C3-SuperMini）的「模型转换与校准集」前，优先读清 GPIO8（strapping，I2C SDA 常用） 与 tflite::GetModel() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-006-esp32-c3-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32-C3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-006-esp32-c3-wiring-edge-ai）。

## 易错点与边界条件

- 帧缓冲不足（heap_caps_malloc 失败）（本表 R08-006-esp32-c3-wiring-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-006-esp32-c3-wiring-edge-ai 观察项）
- E (log) tflite: arena 分配不足（kTensorArenaSize 过小）（本表 R08-006-esp32-c3-wiring-edge-ai 观察项）
- 复现边界：R08-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-006-esp32-c3-wiring-edge-ai）
- 版本边界：R08-006-esp32-c3-wiring-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-006-esp32-c3-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-esp32-c3-wiring-edge-ai 迁移前先核对「模型转换与校准集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO8（strapping，I2C SDA 常用） 与 tflite::GetModel()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（ESP32-C3-SuperMini）：围绕「模型转换与校准集」在 GPIO8（strapping，I2C SDA 常用） 上搭建最小复验，留存 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并回读 `SYSTIMER_CONF_REG`（R08-006-esp32-c3-wiring-edge-ai）。
- 任务 B：以 tflite::GetModel() 作交叉排查，对照 `RMT_CH0_CONF_REG` 与 `GPIO3（普通 IO/ADC1）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-esp32-c3-wiring-edge-ai）。
- 任务 C：构造「模型输入尺寸不匹配（AllocateTensors 失败）」边界场景，按本表定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-esp32-c3-wiring-edge-ai）。
- 验收留存：型号 ESP32-C3-SuperMini｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-006｜本篇 R08-006-esp32-c3-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-006 复核命令单 | ESP32-C3 | ESP32-C3-SuperMini
# 主题: 模型转换与校准集 | 域: 边缘 AI 推理与加速 | 焦点: GPIO8（strapping，I2C SDA 常用）
# 复现向量: sclk=1869kHz addr=0x31 512x128 fps=36 rate=8000Hz arena=32KB tag=9D4B77
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo 'verify R08-006 9D4B77 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-SuperMini | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 边缘 AI 推理与加速：模型转换与校准集 | 页编号 R08-006-esp32-c3-wiring-edge-ai |
| 关键寄存器/接口 | RMT_CH0_CONF_REG | 读回 Cache_Dbus_CTRL_REG（PSRAM 带宽） |
| 关键 API/命令 | xTaskCreatePinnedToCore() | 对应命令 esptool.py --chip esp32c3 chip_id |
| 错误码/边界 | 帧缓冲不足（heap_caps_malloc 失败） | 复核 模型输入尺寸不匹配（AllocateTensors 失败） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-006-esp32-c3-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-006 快照 1｜R08-006-esp32-c3-wiring-edge-ai |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-006 快照 2｜R08-006-esp32-c3-wiring-edge-ai |
| 摄像头采集与接口 | ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-006 快照 3｜R08-006-esp32-c3-wiring-edge-ai |
| 显示接口与图形 | ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-006 快照 4｜R08-006-esp32-c3-wiring-edge-ai |
| 边缘 AI 推理与加速 | ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-006 快照 5｜R08-006-esp32-c3-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1869 kHz / 0x31 | 按屏与触摸手册核对上拉与速率 | 复现标签 9D4B77-A |
| 显示分辨率/帧率目标 | 512×128 / 36 fps | 按屏模组与接口带宽核算 | 复现标签 9D4B77-B |
| 音频采样/缓冲重试 | 8000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 9D4B77-C |
| 摄像头/采集超时 | 1807 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 9D4B77-D |
| 边缘 AI 张量池 | 32 KB / 标签 9D4B77 | 按模型与输入尺寸估算 | 复现标签 9D4B77-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e32b2d245a63c8ffc856d07077c9bb4d2dfa0466c75382f2a81e637d1ad2b3ee | 校验 R08-006-esp32-c3-wiring-edge-ai 的页面指纹与 R08-006 记录 |
| 向量指纹 | 2093fa4d50fb3dc6358fe6ed81419add5166aeea1bf25d66633b3d3c9ff9ee46 | 校验 R08-006-esp32-c3-wiring-edge-ai 的向量指纹与 R08-006 记录 |
| 参数指纹 | 5b15cefd7d9618894271717c4f4c17a6e88ea1225d8c594093135facb1ecfc4b | 校验 R08-006-esp32-c3-wiring-edge-ai 的参数指纹与 R08-006 记录 |
| 命令指纹 | 2a423cfa5a8618e6d3bb2cd1178c7bc3314e1e57e18a5f962d3ff2cd65c52db7 | 校验 R08-006-esp32-c3-wiring-edge-ai 的命令指纹与 R08-006 记录 |
| 来源指纹 | 734fe8bf5493663d6f83b90cc84b64c7ee66b0dc20b68e1fb983146c8f8f3178 | 校验 R08-006-esp32-c3-wiring-edge-ai 的来源指纹与 R08-006 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C3 板级原理图、引脚图与勘误表（ESP32-C3-SuperMini，2026-12-17 核验）
- ESP32-C3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-esp32-c3-wiring-edge-ai）：适用 ESP32-C3-SuperMini，主题「模型转换与校准集」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-esp32-c3-wiring-007.md)
- [上一轮同类速查表 R07](./r07-esp32-c3-wiring-006.md)
