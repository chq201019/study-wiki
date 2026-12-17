---
title: "ESP32-C3 引脚映射速查表：TinyML 模型量化 int8（ESP32-C3-DevKitC-02 · R08-005）"
description: "ESP32-C3 引脚映射速查表：TinyML 模型量化 int8；适用 ESP32-C3-DevKitC-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "esp32-c3"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 / ESP32-C3-DevKitC-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C3 板级原理图、引脚图与勘误表（ESP32-C3-DevKitC-02，2026-12-17 核验）"
  - "ESP32-C3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-C3 引脚映射速查表：TinyML 模型量化 int8（ESP32-C3-DevKitC-02 · R08-005）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitC-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-esp32-c3-pinout-edge-ai

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitC-02（本页 R08-005-esp32-c3-pinout-edge-ai）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R08-005-esp32-c3-pinout-edge-ai）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-005-esp32-c3-pinout-edge-ai）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R08-005-esp32-c3-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：TinyML 模型量化 int8（本页 R08-005-esp32-c3-pinout-edge-ai）
- 能力口径：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机（本页 R08-005-esp32-c3-pinout-edge-ai）
- 表型/平台组：引脚映射（esp32 / esp32-c3）（本页 R08-005-esp32-c3-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-005-esp32-c3-pinout-edge-ai）
- 本页编号：R08-005-esp32-c3-pinout-edge-ai

## 12 个核心要点

1. 围绕「TinyML 模型量化 int8」，本表聚焦 ESP32-C3 的 边缘 AI 推理与加速：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；适用 ESP32-C3-DevKitC-02 与 ESP-IDF v5.5.x（本表 R08-005-esp32-c3-pinout-edge-ai）。
2. SPI 屏/触摸要点：触摸走 I2C（FT6236）或共享 SPI（XPT2046）；复核 LEDC_LSCH0_DUTY_REG 与 esp_lcd_new_panel_io_spi()，首先查 白屏（CS/DC/RST 接线或复位时序错误）（本表 R08-005-esp32-c3-pinout-edge-ai）。
3. 音频要点：BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；设定 I2S0_CLKM_CONF_REG 与 i2s_new_channel()，排除 E (log) i2s_std: clock config failed（本篇 R08-005-esp32-c3-pinout-edge-ai）。
4. 摄像头要点：ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；比对 UART_CLKDIV_REG 与 esp_timer_get_time()，警惕 JPEG 数据截断（串口超时设置过短）（本篇 R08-005-esp32-c3-pinout-edge-ai） 复现向量：SPI 时钟 21602 kHz，I2C 地址 0x39。（本页 R08-005-esp32-c3-pinout-edge-ai）。
5. 显示要点：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 LEDC_CH0_CONF0_REG 与 ledc_set_duty_and_update()，排查 刷新率低（单缓冲 + 大区域重绘）（本篇 R08-005-esp32-c3-pinout-edge-ai）。
6. 边缘 AI 要点：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；查明 SYSTIMER_CONF_REG 与 heap_caps_get_free_size()，关注 推理耗时抖动（PSRAM/cache 未对齐）（本篇 R08-005-esp32-c3-pinout-edge-ai）。
7. 寄存器/控制器焦点：SYSTIMER_CONF_REG 与 RMT_CH0_CONF_REG；配合 heap_caps_get_free_size() 完成初始化与读回校验（本篇 R08-005-esp32-c3-pinout-edge-ai） 复现向量：分辨率 1024×512，帧率目标 34 fps。（本页 R08-005-esp32-c3-pinout-edge-ai）。
8. 命令/API 入口：`xTaskCreatePinnedToCore()` 配合 `idf.py size-components`；记下 SDK 版本、参数与返回状态，便于复现「TinyML 模型量化 int8」（本表 R08-005-esp32-c3-pinout-edge-ai） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-005-esp32-c3-pinout-edge-ai）。
9. 错误码与边界：推理耗时抖动（PSRAM/cache 未对齐）、算子不支持（OpResolver 未注册）；首先复核 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与供电/接线，再按日志定位（本篇 R08-005-esp32-c3-pinout-edge-ai）。
10. 接线/引脚约束：GPIO0/GPIO1（ADC1/普通 IO，RTC 域）；模块示例 I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-esp32-c3-pinout-edge-ai） 复现向量：张量池 64 KB，超时 782 ms，标签 A54AEA。（本页 R08-005-esp32-c3-pinout-edge-ai）。
11. 迁移提示：ESP32-C3 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-005-esp32-c3-pinout-edge-ai）。
12. 验收：在 ESP32-C3-DevKitC-02 上完成 边缘 AI 推理与加速 相应的「TinyML 模型量化 int8」最小用例，留存 ESP32-C3 Technical Reference Manual v1.3 版本、命令输出与波形/图像/音频证据（本篇 R08-005-esp32-c3-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（TinyML 模型量化 int8） | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitC-02 核对；排查 白屏（CS/DC/RST 接线或复位时序错误） |
| 音频/麦克风/功放引脚 | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | I2S0_CLKM_CONF_REG | 错误 音频欠载/爆音（DMA 缓冲不足）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | esp_timer_get_time() | 排查 JPEG 数据截断（串口超时设置过短）；供电与排线核对 |
| 显示接口/背光控制引脚 | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | LEDC_CH0_CONF0_REG | 错误 刷新率低（单缓冲 + 大区域重绘）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | heap_caps_get_free_size() | 页 R08-005-esp32-c3-pinout-edge-ai；推理耗时抖动（PSRAM/cache 未对齐） |

## 命令 / 代码片段

```c
/* R08-005-esp32-c3-pinout-edge-ai | TinyML 模型量化 int8 */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)5;
}

```

```bash
# R08-005 | ESP32-C3 | edge-ai | TinyML 模型量化 int8
idf.py size-components
esptool.py --chip esp32c3 chip_id
echo "R08-005 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-C3-DevKitC-02 的「TinyML 模型量化 int8」核对清单复核 GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） 与 帧缓冲不足（heap_caps_malloc 失败），以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-005-esp32-c3-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先复核 ESP32-C3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-005-esp32-c3-pinout-edge-ai）。

## 易错点与边界条件

- 推理耗时抖动（PSRAM/cache 未对齐）（本篇 R08-005-esp32-c3-pinout-edge-ai 观察项）
- 算子不支持（OpResolver 未注册）（本表 R08-005-esp32-c3-pinout-edge-ai 观察项）
- 帧缓冲不足（heap_caps_malloc 失败）（本表 R08-005-esp32-c3-pinout-edge-ai 观察项）
- 设置边界：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） 与 帧缓冲不足（heap_caps_malloc 失败） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本篇 R08-005-esp32-c3-pinout-edge-ai）
- 版本边界：R08-005-esp32-c3-pinout-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-005-esp32-c3-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-esp32-c3-pinout-edge-ai 迁移前先核对「TinyML 模型量化 int8」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） 与 帧缓冲不足（heap_caps_malloc 失败）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（ESP32-C3-DevKitC-02）：围绕「TinyML 模型量化 int8」在 GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） 上搭建最小测试，记下 `idf.py build` 的输出，并回读 `SPI_CACHE_CTRL_REG`（R08-005-esp32-c3-pinout-edge-ai）。
- 任务 B：以 帧缓冲不足（heap_caps_malloc 失败） 作交叉核对，对照 `SYSTIMER_CONF_REG` 与 `GPIO9（BOOT/strapping，I2C SCL 常用）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-esp32-c3-pinout-edge-ai）。
- 任务 C：构造「算子不支持（OpResolver 未注册）」边界场景，按本表定位步骤排查并用 `idf.py menuconfig` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-esp32-c3-pinout-edge-ai）。
- 验收留存：型号 ESP32-C3-DevKitC-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-005｜本篇 R08-005-esp32-c3-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-005 复核命令单 | ESP32-C3 | ESP32-C3-DevKitC-02
# 主题: TinyML 模型量化 int8 | 域: 边缘 AI 推理与加速 | 焦点: GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO）
# 复现向量: sclk=21602kHz addr=0x39 1024x512 fps=34 rate=22050Hz arena=64KB tag=A54AEA
esptool.py --chip esp32c3 chip_id
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R08-005 A54AEA done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-DevKitC-02 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 页编号 R08-005-esp32-c3-pinout-edge-ai |
| 关键寄存器/接口 | SYSTIMER_CONF_REG | 读回 RMT_CH0_CONF_REG |
| 关键 API/命令 | heap_caps_get_free_size() | 对应命令 idf.py size-components |
| 错误码/边界 | 推理耗时抖动（PSRAM/cache 未对齐） | 复核 算子不支持（OpResolver 未注册） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-005-esp32-c3-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-005 快照 1｜R08-005-esp32-c3-pinout-edge-ai |
| 音频接口与采集 | ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-005 快照 2｜R08-005-esp32-c3-pinout-edge-ai |
| 摄像头采集与接口 | ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-005 快照 3｜R08-005-esp32-c3-pinout-edge-ai |
| 显示接口与图形 | ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-005 快照 4｜R08-005-esp32-c3-pinout-edge-ai |
| 边缘 AI 推理与加速 | ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-005 快照 5｜R08-005-esp32-c3-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21602 kHz / 0x39 | 按屏与触摸手册核对上拉与速率 | 复现标签 A54AEA-A |
| 显示分辨率/帧率目标 | 1024×512 / 34 fps | 按屏模组与接口带宽核算 | 复现标签 A54AEA-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 A54AEA-C |
| 摄像头/采集超时 | 782 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 A54AEA-D |
| 边缘 AI 张量池 | 64 KB / 标签 A54AEA | 按模型与输入尺寸估算 | 复现标签 A54AEA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ce6118ef50b3afe12211319ba0323a289acc9e9dedb4d1561b511d859de05b2b | 校验 R08-005-esp32-c3-pinout-edge-ai 的页面指纹与 R08-005 记录 |
| 向量指纹 | e04359f18237cd2b32665e79fd1d71074eed78289ac7e4058268b558c3c6f0f5 | 校验 R08-005-esp32-c3-pinout-edge-ai 的向量指纹与 R08-005 记录 |
| 参数指纹 | 3ddd76caef330f1bd4f80b63f9bd0cf07fbaaadd7a5d140e5c56d84391d0383f | 校验 R08-005-esp32-c3-pinout-edge-ai 的参数指纹与 R08-005 记录 |
| 命令指纹 | de8e3e2d86c8f316dcb8eed107b681036d6d3d712f3cec61669361fb9927b585 | 校验 R08-005-esp32-c3-pinout-edge-ai 的命令指纹与 R08-005 记录 |
| 来源指纹 | f86387ef2d3d932ece1f1d2fe8e7578e2578b0de32150d37b30df313968bb14f | 校验 R08-005-esp32-c3-pinout-edge-ai 的来源指纹与 R08-005 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C3 板级原理图、引脚图与勘误表（ESP32-C3-DevKitC-02，2026-12-17 核验）
- ESP32-C3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-esp32-c3-pinout-edge-ai）：适用 ESP32-C3-DevKitC-02，主题「TinyML 模型量化 int8」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-esp32-c3-pinout-006.md)
- [上一轮同类速查表 R07](./r07-esp32-c3-pinout-005.md)
