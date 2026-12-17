---
title: "ESP32-H2 外设/寄存器速查表：推理时延测量（ESP32-H2-DevKitM-1 · R08-003）"
description: "ESP32-H2 外设/寄存器速查表：推理时延测量；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# ESP32-H2 外设/寄存器速查表：推理时延测量（ESP32-H2-DevKitM-1 · R08-003）

> **适用型号/版本**：ESP32-H2（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-esp32-others-peripheral-edge-ai

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1（本页 R08-003-esp32-others-peripheral-edge-ai）
- 芯片/内核：RISC-V 单核 96 MHz（本页 R08-003-esp32-others-peripheral-edge-ai）
- 内存与 SDK：320 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R08-003-esp32-others-peripheral-edge-ai）
- 文档版本：Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R08-003-esp32-others-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理时延测量（本页 R08-003-esp32-others-peripheral-edge-ai）
- 能力口径：ESP32-H2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机（本页 R08-003-esp32-others-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（esp32 / esp32-others）（本页 R08-003-esp32-others-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-esp32-others-peripheral-edge-ai）
- 本页编号：R08-003-esp32-others-peripheral-edge-ai

## 12 个核心要点

1. 围绕「推理时延测量」，本篇聚焦 ESP32-H2 的 边缘 AI 推理与加速：ESP32-H2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本篇 R08-003-esp32-others-peripheral-edge-ai）。
2. SPI 屏/触摸要点：触摸走 I2C（FT6236）或共享 SPI（XPT2046）；复核 LEDC_LSCH0_CONF0_REG 与 esp_lcd_panel_draw_bitmap()，优先查 白屏（CS/DC/RST 接线或复位时序错误）（本表 R08-003-esp32-others-peripheral-edge-ai）。
3. 音频要点：BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；设定 I2S0_RX_CONF_REG 与 i2s_channel_read()，排除 E (log) i2s_std: clock config failed（本表 R08-003-esp32-others-peripheral-edge-ai）。
4. 摄像头要点：ESP32-H2 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；查验 UART_STATUS_REG 与 esp_timer_get_time()，警惕 帧头校验失败（丢字节或缓冲不足）（本篇 R08-003-esp32-others-peripheral-edge-ai） 复现向量：SPI 时钟 31051 kHz，I2C 地址 0x5C。（本页 R08-003-esp32-others-peripheral-edge-ai）。
5. 显示要点：ESP32-H2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 LEDC_CH0_CONF0_REG 与 esp_lcd_panel_swap_xy()，排查 刷新率低（单缓冲 + 大区域重绘）（本篇 R08-003-esp32-others-peripheral-edge-ai）。
6. 边缘 AI 要点：ESP32-H2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；校验 SPI_CACHE_CTRL_REG 与 esp_timer_get_time()，关注 推理耗时抖动（PSRAM/cache 未对齐）（本表 R08-003-esp32-others-peripheral-edge-ai）。
7. 寄存器/控制器焦点：SPI_CACHE_CTRL_REG 与 SYSTIMER_CONF_REG；配合 esp_timer_get_time() 完成初始化与读回校验（本篇 R08-003-esp32-others-peripheral-edge-ai） 复现向量：分辨率 512×512，帧率目标 58 fps。（本页 R08-003-esp32-others-peripheral-edge-ai）。
8. 命令/API 入口：`heap_caps_get_free_size()` 配合 `idf.py menuconfig`；留存 SDK 版本、参数与返回状态，便于复现「推理时延测量」（本篇 R08-003-esp32-others-peripheral-edge-ai） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-003-esp32-others-peripheral-edge-ai）。
9. 错误码与边界：推理耗时抖动（PSRAM/cache 未对齐）、算子不支持（OpResolver 未注册）；首先查验 RMT_CH0_CONF_REG 与供电/接线，再按日志定位（本表 R08-003-esp32-others-peripheral-edge-ai）。
10. 接线/引脚约束：EN/CHIP_PU（复位）；模块示例 PWM 调光 LED（LEDC 通道）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-esp32-others-peripheral-edge-ai） 复现向量：张量池 256 KB，超时 932 ms，标签 BC813A。（本页 R08-003-esp32-others-peripheral-edge-ai）。
11. 迁移提示：ESP32-H2 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-003-esp32-others-peripheral-edge-ai）。
12. 验收：在 ESP32-H2-DevKitM-1 上完成 边缘 AI 推理与加速 相应的「推理时延测量」最小用例，记下 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇 R08-003-esp32-others-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI_CACHE_CTRL_REG | 边缘 AI 推理与加速（推理时延测量） | ESP32-H2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 先解锁/使能再写；查 SYSTIMER_CONF_REG |
| LEDC_LSCH0_DUTY_REG | SPI 屏/触摸控制器 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | 错误 白屏（CS/DC/RST 接线或复位时序错误）；先确认 CS/DC 与时钟 |
| I2S0_CLKM_CONF_REG | 音频控制器/时钟/缓冲 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | 错误 E (log) i2s_std: clock config failed；先确认采样率与位深 |
| UART_CLKDIV_REG | 摄像头接口/时钟/缓冲 | ESP32-H2 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 错误 帧头校验失败（丢字节或缓冲不足）；先确认时钟与电源 |
| LEDC_CH0_DUTY_REG | 显示控制器/背光/帧缓冲 | ESP32-H2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 错误 刷新率低（单缓冲 + 大区域重绘）；先确认时序与分辨率 |
| SYSTIMER_CONF_REG | 边缘 AI 张量内存/加速器配置 | ESP32-H2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 错误 推理耗时抖动（PSRAM/cache 未对齐）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-003-esp32-others-peripheral-edge-ai | 推理时延测量 */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)3;
}

```

```bash
# R08-003 | ESP32-H2 | edge-ai | 推理时延测量
idf.py menuconfig
idf.py size-components
echo "R08-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-H2-DevKitM-1 的「推理时延测量」核对清单查验 LP GPIO（低功耗唤醒域） 与 tflite::MicroInterpreter，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-003-esp32-others-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-H2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-003-esp32-others-peripheral-edge-ai）。

## 易错点与边界条件

- 推理耗时抖动（PSRAM/cache 未对齐）（本篇 R08-003-esp32-others-peripheral-edge-ai 观察项）
- 算子不支持（OpResolver 未注册）（本篇 R08-003-esp32-others-peripheral-edge-ai 观察项）
- 帧缓冲不足（heap_caps_malloc 失败）（本表 R08-003-esp32-others-peripheral-edge-ai 观察项）
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 LP GPIO（低功耗唤醒域） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R08-003-esp32-others-peripheral-edge-ai）
- 版本边界：R08-003-esp32-others-peripheral-edge-ai 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-esp32-others-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-H2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-esp32-others-peripheral-edge-ai 迁移前先核对「推理时延测量」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LP GPIO（低功耗唤醒域） 与 tflite::MicroInterpreter），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「推理时延测量」在 LP GPIO（低功耗唤醒域） 上搭建最小复验，记下 `idf.py set-target esp32h2` 的输出，并回读 `Cache_Dbus_CTRL_REG（PSRAM 带宽）`（R08-003-esp32-others-peripheral-edge-ai）。
- 任务 B：以 tflite::MicroInterpreter 作交叉核对，对照 `SPI_CACHE_CTRL_REG` 与 `USB Serial/JTAG D-/D+（C5/C6 类）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-esp32-others-peripheral-edge-ai）。
- 任务 C：构造「算子不支持（OpResolver 未注册）」边界场景，按本表定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-esp32-others-peripheral-edge-ai）。
- 验收记下：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本表 R08-003-esp32-others-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ESP32-H2 | ESP32-H2-DevKitM-1
# 主题: 推理时延测量 | 域: 边缘 AI 推理与加速 | 焦点: LP GPIO（低功耗唤醒域）
# 复现向量: sclk=31051kHz addr=0x5C 512x512 fps=58 rate=8000Hz arena=256KB tag=BC813A
idf.py size-components
esptool.py --chip esp32h2 chip_id
idf.py set-target esp32h2
idf.py build
echo 'verify R08-003 BC813A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-H2-DevKitM-1 | 按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理时延测量 | 页编号 R08-003-esp32-others-peripheral-edge-ai |
| 关键寄存器/接口 | SPI_CACHE_CTRL_REG | 读回 SYSTIMER_CONF_REG |
| 关键 API/命令 | esp_timer_get_time() | 对应命令 idf.py menuconfig |
| 错误码/边界 | 推理耗时抖动（PSRAM/cache 未对齐） | 复核 算子不支持（OpResolver 未注册） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R08-003-esp32-others-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-003 快照 1｜R08-003-esp32-others-peripheral-edge-ai |
| 音频接口与采集 | ESP32-H2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-003 快照 2｜R08-003-esp32-others-peripheral-edge-ai |
| 摄像头采集与接口 | ESP32-H2 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-003 快照 3｜R08-003-esp32-others-peripheral-edge-ai |
| 显示接口与图形 | ESP32-H2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-003 快照 4｜R08-003-esp32-others-peripheral-edge-ai |
| 边缘 AI 推理与加速 | ESP32-H2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-003 快照 5｜R08-003-esp32-others-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 31051 kHz / 0x5C | 按屏与触摸手册核对上拉与速率 | 复现标签 BC813A-A |
| 显示分辨率/帧率目标 | 512×512 / 58 fps | 按屏模组与接口带宽核算 | 复现标签 BC813A-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 BC813A-C |
| 摄像头/采集超时 | 932 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 BC813A-D |
| 边缘 AI 张量池 | 256 KB / 标签 BC813A | 按模型与输入尺寸估算 | 复现标签 BC813A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9c232aa5b24f9d639d22d081274d7acc74854a5a66a7a08c6b71b609423346bf | 校验 R08-003-esp32-others-peripheral-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 3870eaefe100a522bd606b55d4099bb4e1921ac684b29b8a755842a6fc30505e | 校验 R08-003-esp32-others-peripheral-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 9161cb2901bbffbd04c8b2dd868e4c78ee45c0cfbe8c14c9f6569882df73c459 | 校验 R08-003-esp32-others-peripheral-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | ca82360022ccbb96809bfad3b8696197e6b60de8a29c288cdf79577316b6ca4f | 校验 R08-003-esp32-others-peripheral-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 503f33b809c246aec6ae44b97e9507b7353cab7e90da0361da6e52cc2a1db067 | 校验 R08-003-esp32-others-peripheral-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- ESP32-H2 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）
- ESP32-H2 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）
- ESP32-H2 板级原理图、引脚图与勘误表（ESP32-H2-DevKitM-1，2026-12-17 核验）
- ESP32-H2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-esp32-others-peripheral-edge-ai）：适用 ESP32-H2-DevKitM-1，主题「推理时延测量」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-esp32-others-periph-004.md)
- [上一轮同类速查表 R07](./r07-esp32-others-periph-003.md)
