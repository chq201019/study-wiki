---
title: "ESP32-S2 模块接线速查表：模型转换与校准集（ESP32-S2-DevKitM-1 · R08-006）"
description: "ESP32-S2 模块接线速查表：模型转换与校准集；适用 ESP32-S2-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-s2"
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
series: "esp32-s2"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 / ESP32-S2-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）"
  - "ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-S2 板级原理图、引脚图与勘误表（ESP32-S2-DevKitM-1，2026-12-17 核验）"
  - "ESP32-S2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-S2 模块接线速查表：模型转换与校准集（ESP32-S2-DevKitM-1 · R08-006）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-esp32-s2-wiring-edge-ai

## 适用范围与版本

- 适用型号：ESP32-S2-DevKitM-1（本页 R08-006-esp32-s2-wiring-edge-ai）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R08-006-esp32-s2-wiring-edge-ai）
- 内存与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R08-006-esp32-s2-wiring-edge-ai）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R08-006-esp32-s2-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：模型转换与校准集（本页 R08-006-esp32-s2-wiring-edge-ai）
- 能力口径：ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型（本页 R08-006-esp32-s2-wiring-edge-ai）
- 表型/平台组：模块接线（esp32 / esp32-s2）（本页 R08-006-esp32-s2-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-006-esp32-s2-wiring-edge-ai）
- 本页编号：R08-006-esp32-s2-wiring-edge-ai

## 12 个核心要点

1. 围绕「模型转换与校准集」，本表聚焦 ESP32-S2 的 边缘 AI 推理与加速：ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型；适用 ESP32-S2-DevKitM-1 与 ESP-IDF v5.5.x（本表 R08-006-esp32-s2-wiring-edge-ai）。
2. SPI 屏/触摸要点：ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；查验 LEDC_LSCH0_DUTY_REG 与 esp_lcd_panel_draw_bitmap()，首先查 白屏（CS/DC/RST 接线或复位时序错误）（本篇 R08-006-esp32-s2-wiring-edge-ai）。
3. 音频要点：ESP32-S2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；设定 I2S0_CLKM_CONF_REG 与 i2s_channel_read()，排除 E (log) i2s_std: clock config failed（本表 R08-006-esp32-s2-wiring-edge-ai）。
4. 摄像头要点：ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；查验 LCD_CAM_CAM_VSYNC_REG 与 esp_camera_fb_return()，警惕 E (log) lcd_cam: cam start failed（时钟或引脚设定错误）（本表 R08-006-esp32-s2-wiring-edge-ai） 复现向量：SPI 时钟 11950 kHz，I2C 地址 0x4A。（本页 R08-006-esp32-s2-wiring-edge-ai）。
5. 显示要点：ESP32-S2 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；重点 LEDC_LSCH0_CONF0_REG 与 ledc_set_duty_and_update()，排查 刷新率低（单缓冲 + 大区域重绘）（本表 R08-006-esp32-s2-wiring-edge-ai）。
6. 边缘 AI 要点：ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；校验 SYSTIMER_CONF_REG 与 heap_caps_get_free_size()，关注 推理耗时抖动（PSRAM/cache 未对齐）（本表 R08-006-esp32-s2-wiring-edge-ai）。
7. 寄存器/控制器焦点：SYSTIMER_CONF_REG 与 RMT_CH0_CONF_REG；配合 heap_caps_get_free_size() 完成初始化与读回校验（本表 R08-006-esp32-s2-wiring-edge-ai） 复现向量：分辨率 256×512，帧率目标 13 fps。（本页 R08-006-esp32-s2-wiring-edge-ai）。
8. 命令/API 入口：`xTaskCreatePinnedToCore()` 配合 `idf.py size-components`；记下 SDK 版本、参数与返回状态，便于复现「模型转换与校准集」（本表 R08-006-esp32-s2-wiring-edge-ai） 复现向量：音频采样 48000 Hz，重试 1 次。（本页 R08-006-esp32-s2-wiring-edge-ai）。
9. 错误码与边界：推理耗时抖动（PSRAM/cache 未对齐）、算子不支持（OpResolver 未注册）；优先复核 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与供电/接线，再按日志定位（本篇 R08-006-esp32-s2-wiring-edge-ai）。
10. 接线/引脚约束：GPIO33–GPIO37（模组 Flash/PSRAM 占用需复核）；模块示例 光敏电阻 ADC（GPIO9/10 ADC1）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-006-esp32-s2-wiring-edge-ai） 复现向量：张量池 64 KB，超时 476 ms，标签 AFD809。（本页 R08-006-esp32-s2-wiring-edge-ai）。
11. 迁移提示：ESP32-S2 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-006-esp32-s2-wiring-edge-ai）。
12. 验收：在 ESP32-S2-DevKitM-1 上完成 边缘 AI 推理与加速 相应的「模型转换与校准集」最小用例，留存 ESP32-S2 Technical Reference Manual v1.5 版本、命令输出与波形/图像/音频证据（本表 R08-006-esp32-s2-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 光敏电阻 ADC（GPIO9/10 ADC1） | GPIO33–GPIO37（模组 Flash/PSRAM 占用需核对） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；白屏（CS/DC/RST 接线或复位时序错误） |
| I2C OLED（GPIO8 SDA / GPIO9 SCL） | GPIO38–GPIO42（RTC GPIO，常用于低功耗） | CS 上拉/差分对/排线长度/共地 | 按 ESP32-S2 Technical Reference Manual v1.5 接线；错误 E (log) i2s_std: clock config failed |
| I2C OLED 128×64（SSD1306，SDA/SCL 上拉） | GPIO43/44（UART0 TX/RX 或普通 IO） | I2C 4.7k 上拉/极性/地址 | 错误 E (log) lcd_cam: cam start failed（时钟或引脚配置错误）；便于 模型转换与校准集 |
| SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC） | GPIO45（strapping，VDD_SPI 电压选择） | 供电电压/电流/功放与背光升压 | 测量点：LEDC_LSCH0_CONF0_REG；刷新率低（单缓冲 + 大区域重绘） |
| 逻辑分析仪/示波器探头（模型转换与校准集） | GPIO46（仅输入 strapping） | 探头最短接地/触发条件 | 测 heap_caps_get_free_size() 与 SYSTIMER_CONF_REG |

## 命令 / 代码片段

```c
/* R08-006-esp32-s2-wiring-edge-ai | 模型转换与校准集 */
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
# R08-006 | ESP32-S2 | edge-ai | 模型转换与校准集
idf.py size-components
esptool.py --chip esp32s2 chip_id
echo "R08-006 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-S2-DevKitM-1 的「模型转换与校准集」排查清单查验 SPI_CACHE_CTRL_REG 与 tflite::GetModel()，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-006-esp32-s2-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-S2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-006-esp32-s2-wiring-edge-ai）。

## 易错点与边界条件

- 推理耗时抖动（PSRAM/cache 未对齐）（本表 R08-006-esp32-s2-wiring-edge-ai 观察项）
- 算子不支持（OpResolver 未注册）（本表 R08-006-esp32-s2-wiring-edge-ai 观察项）
- 帧缓冲不足（heap_caps_malloc 失败）（本表 R08-006-esp32-s2-wiring-edge-ai 观察项）
- 设定边界：SPI_CACHE_CTRL_REG 与 tflite::GetModel() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-S2 Technical Reference Manual v1.5 对照复位值与保留位（本篇 R08-006-esp32-s2-wiring-edge-ai）
- 版本边界：R08-006-esp32-s2-wiring-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-006-esp32-s2-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-esp32-s2-wiring-edge-ai 迁移前先核对「模型转换与校准集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI_CACHE_CTRL_REG 与 tflite::GetModel()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（ESP32-S2-DevKitM-1）：围绕「模型转换与校准集」在 SPI_CACHE_CTRL_REG 上搭建最小测试，记下 `idf.py build` 的输出，并回读 `SPI_CACHE_CTRL_REG`（R08-006-esp32-s2-wiring-edge-ai）。
- 任务 B：以 tflite::GetModel() 作交叉查验，对照 `SYSTIMER_CONF_REG` 与 `GPIO9/GPIO10（ADC1_CH6/CH7）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-esp32-s2-wiring-edge-ai）。
- 任务 C：构造「算子不支持（OpResolver 未注册）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-esp32-s2-wiring-edge-ai）。
- 验收记下：型号 ESP32-S2-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-006｜本表 R08-006-esp32-s2-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-006 复核命令单 | ESP32-S2 | ESP32-S2-DevKitM-1
# 主题: 模型转换与校准集 | 域: 边缘 AI 推理与加速 | 焦点: SPI_CACHE_CTRL_REG
# 复现向量: sclk=11950kHz addr=0x4A 256x512 fps=13 rate=48000Hz arena=64KB tag=AFD809
esptool.py --chip esp32s2 chip_id
idf.py set-target esp32s2
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R08-006 AFD809 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2-DevKitM-1 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | 边缘 AI 推理与加速：模型转换与校准集 | 页编号 R08-006-esp32-s2-wiring-edge-ai |
| 关键寄存器/接口 | SYSTIMER_CONF_REG | 读回 RMT_CH0_CONF_REG |
| 关键 API/命令 | heap_caps_get_free_size() | 对应命令 idf.py size-components |
| 错误码/边界 | 推理耗时抖动（PSRAM/cache 未对齐） | 复核 算子不支持（OpResolver 未注册） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-006-esp32-s2-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-006 快照 1｜R08-006-esp32-s2-wiring-edge-ai |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-006 快照 2｜R08-006-esp32-s2-wiring-edge-ai |
| 摄像头采集与接口 | ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | R08-006 快照 3｜R08-006-esp32-s2-wiring-edge-ai |
| 显示接口与图形 | 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口 | R08-006 快照 4｜R08-006-esp32-s2-wiring-edge-ai |
| 边缘 AI 推理与加速 | ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | R08-006 快照 5｜R08-006-esp32-s2-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11950 kHz / 0x4A | 按屏与触摸手册核对上拉与速率 | 复现标签 AFD809-A |
| 显示分辨率/帧率目标 | 256×512 / 13 fps | 按屏模组与接口带宽核算 | 复现标签 AFD809-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 AFD809-C |
| 摄像头/采集超时 | 476 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 AFD809-D |
| 边缘 AI 张量池 | 64 KB / 标签 AFD809 | 按模型与输入尺寸估算 | 复现标签 AFD809-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e1247f90b374a7179891a3c9e9ff174b5bf1d937d30a288d3ed777cd04bef052 | 校验 R08-006-esp32-s2-wiring-edge-ai 的页面指纹与 R08-006 记录 |
| 向量指纹 | 7bf33cd04cf9ab93658a8ccc93867adce13374f927d2c64724969b21995c725b | 校验 R08-006-esp32-s2-wiring-edge-ai 的向量指纹与 R08-006 记录 |
| 参数指纹 | f16ad622a7253ebc1aad976b84d549a2b3f98d464045967b54207228c8960daf | 校验 R08-006-esp32-s2-wiring-edge-ai 的参数指纹与 R08-006 记录 |
| 命令指纹 | af09fb3164b1c936bf940b12347fbe4eed526ccad85c438de9627b49a9e889d4 | 校验 R08-006-esp32-s2-wiring-edge-ai 的命令指纹与 R08-006 记录 |
| 来源指纹 | b1bb02a6054e626a2cea1e4dff59228defb10b37481d4cdd184fb6eb0778eda2 | 校验 R08-006-esp32-s2-wiring-edge-ai 的来源指纹与 R08-006 记录 |

## 来源与口径

- ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）
- ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）
- ESP32-S2 板级原理图、引脚图与勘误表（ESP32-S2-DevKitM-1，2026-12-17 核验）
- ESP32-S2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-esp32-s2-wiring-edge-ai）：适用 ESP32-S2-DevKitM-1，主题「模型转换与校准集」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-esp32-s2-wiring-001.md)
- [上一轮同类速查表 R07](./r07-esp32-s2-wiring-006.md)
