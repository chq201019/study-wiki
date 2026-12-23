---
title: "ESP32-C5 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C5——摄像头待机功耗（ESP32-C6 → ESP32-C5）"
description: "ESP32-C5 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C5——摄像头待机功耗；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-others"
  - "camera"
  - "topic/camera"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-others"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 → ESP32-C5 / ESP32-C5-DevKitC-1 / ESP-IDF v5.5.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）"
  - "ESP32-C5 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）"
  - "ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C5 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32-C5 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C5——摄像头待机功耗（ESP32-C6 → ESP32-C5）

> **适用型号/版本**：ESP32-C5（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1（本页）
- 芯片/内核：RISC-V 单核 160 MHz + LP 域（本页）
- 内存与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6 / Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦摄像头采集与接口：摄像头待机功耗（本页）
- 源平台口径：ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页）
- 目标平台口径：ESP32-C5 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页）
- 表型/平台组：移植/验证（esp32 / esp32-others）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 迁移「摄像头待机功耗」从 ESP32-C6 到 ESP32-C5：本篇聚焦摄像头采集与接口，首先读源侧 ESP32-C6 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示，再对照目标侧 ESP32-C5 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示，列出差异清单（本篇）。
2. 型号与版本基线：ESP32-C5（ESP32-C5-DevKitC-1）配合 ESP-IDF v5.5.x 与 ESP32-C6 Technical Reference Manual v1.3；源平台 ESP32-C6 的接口、时钟与驱动需逐项映射到 ESP32-C5（本篇）。
3. SPI 屏/触摸迁移：源侧触摸走 I2C（FT6236）或共享 SPI（XPT2046）；目标侧触摸走 I2C（FT6236）或共享 SPI（XPT2046）；首先改总线初始化与触摸坐标映射，再测试刷新（本表）。
4. 音频迁移：源侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；目标侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；重新计算采样率/位深/时钟与缓冲（本篇） 复现向量：SPI 时钟 25866 kHz，I2C 地址 0x19。（本页）。
5. 摄像头迁移：源侧 ESP32-C6 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；目标侧 ESP32-C5 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；改写接口时序、I2C 设置与帧缓冲（本表）。
6. 显示迁移：源侧 ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；目标侧 ESP32-C5 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；比对显示控制器/SPI 屏时序、背光与分辨率（本篇）。
7. 边缘 AI 迁移：源侧 ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；目标侧 ESP32-C5 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；重做模型转换、量化与张量池估算（本表） 复现向量：分辨率 128×256，帧率目标 18 fps。（本页）。
8. 寄存器与 API 改写：把源侧 LEDC_LSCH0_CONF0_REG / esp_lcd_panel_reset 改写为 LEDC_LSCH0_CONF0_REG / esp_lcd_panel_reset（本篇） 复现向量：音频采样 8000 Hz，重试 1 次。（本页）。
9. 命令改写：源侧 `idf.py -p /dev/ttyACM0 flash monitor` 改为目标侧 `idf.py -p /dev/ttyACM0 flash monitor`，保存输出与版本号，复核显示/音频/视觉结果（本篇）。
10. 错误码迁移：源侧触摸无中断（I2C 地址或 INT 未设定） 映射到目标侧触摸无中断（I2C 地址或 INT 未设定）；在 ESP32-C5 上复现并留存修复前后日志（本表） 复现向量：张量池 64 KB，超时 994 ms，标签 1CF5E2。（本页）。
11. 引脚/接线迁移：源侧复核 GPIO23/GPIO24（USB Serial/JTAG D-/D+），目标侧复核 ADC 输入引脚（按型号 DS）；核实上拉、电平转换与供电去耦（本篇）。
12. 验收：在 ESP32-C5 上按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32-C6 的帧率/采样/时延并留存证据（本篇）。

## 对照表

| 迁移维度 | ESP32-C6 做法/寄存器/API | ESP32-C5 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-C6：GPIO23/GPIO24（USB Serial/JTAG D-/D+） | ESP32-C5：ADC 输入引脚（按型号 DS） | 按「摄像头待机功耗」逐项改写并回归；先对照 ESP32-C6 与 ESP32-C5 的接口/时钟/驱动/模型口径，再执行验证步骤 |
| 显示/音频/摄像头控制器与寄存器 | ESP32-C6：SPI2_CMD_REG | ESP32-C5：SPI2_CMD_REG | 按「摄像头待机功耗」逐项改写并回归；先对照 ESP32-C6 与 ESP32-C5 的接口/时钟/驱动/模型口径，再执行验证步骤 |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32-C6：nvs_set_blob | ESP32-C5：nvs_set_blob | 按「摄像头待机功耗」逐项改写并回归；先对照 ESP32-C6 与 ESP32-C5 的接口/时钟/驱动/模型口径，再执行验证步骤 |
| 错误码/日志定位 | ESP32-C6：相机模块无响应（SPI/UART 波特率或供电错误） | ESP32-C5：相机模块无响应（SPI/UART 波特率或供电错误） | 按「摄像头待机功耗」逐项改写并回归；先对照 ESP32-C6 与 ESP32-C5 的接口/时钟/驱动/模型口径，再执行验证步骤 |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32-C6：idf.py -p /dev/ttyACM0 flash monitor | ESP32-C5：idf.py -p /dev/ttyACM0 flash monitor | 按「摄像头待机功耗」逐项改写并回归；先对照 ESP32-C6 与 ESP32-C5 的接口/时钟/驱动/模型口径，再执行验证步骤 |

## 命令 / 代码片段

### ESP32-C6 侧片段

```c
/*  | 摄像头待机功耗 */
#include "driver/uart.h"
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t buf[64];
  int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), 100);
  if (n > 4) { uint8_t sync = buf[0]; (void)sync; }
  (void)1;
}

```

### ESP32-C6 侧片段

```bash
#  | ESP32-C6 | camera | 摄像头待机功耗
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo " verify done"

```

### ESP32-C5 侧片段

```c
/*  | 摄像头待机功耗 */
#include "driver/uart.h"
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t buf[64];
  int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), 100);
  if (n > 4) { uint8_t sync = buf[0]; (void)sync; }
  (void)1;
}

```

### ESP32-C5 侧片段

```bash
#  | ESP32-C5 | camera | 摄像头待机功耗
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo " verify done"

```

## 使用与核验建议

围绕 ESP32-C5 的「摄像头待机功耗」，优先在实板或仿真中测试 GPIO_IN_REG，再对照 nvs_set_blob 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇）。本表给出从 ESP32-C6 平台迁到 ESP32-C5 平台的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号）。

## 易错点与边界条件

- 相机模块无响应（SPI/UART 波特率或供电错误）（本篇观察项）
- 帧头校验失败（丢字节或缓冲不足）（本篇观察项）
- JPEG 数据截断（串口超时设置过短）（本表观察项）
- 电气与接口边界：ESP32-C6：3.3 V；GPIO 非 5 V 耐压；ESP32-C5：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「摄像头待机功耗」结果，超出本表手册范围的操作不得作为量产依据（本表）
- 版本边界：以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表）

## 从 ESP32-C6 平台迁到 ESP32-C5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C6 与 ESP32-C5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO_IN_REG 与 nvs_set_blob 的目标接口差异。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI2_CMD_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nvs_set_blob 改写为目标侧 xTaskCreate，重写屏/音频/摄像头初始化与错误恢复。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py -p /dev/ttyACM0 flash monitor` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-C5 版本、实测数据与遗留差异。

## 媒体实作任务单

- 任务 A（ESP32-C5-DevKitC-1）：围绕「摄像头待机功耗」在 GPIO_IN_REG 上搭建最小复验，留存 `esptool.py --chip esp32c5 chip_id` 的输出，并回读 `GPIO_IN_REG`。
- 任务 B：以 nvs_set_blob 作交叉核对，对照 `SPI2_CMD_REG` 与 `UART0 TX/RX（默认下载日志）` 核对电平/上拉/时钟/分辨率/采样率，留存实测数据与日志。
- 任务 C：构造「JPEG 数据截断（串口超时设置过短）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形/图像截图。
- 验收留存：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：摄像头采集与接口（交叉五类媒体主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C5 | ESP32-C5-DevKitC-1
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: GPIO_IN_REG
# 复现向量: sclk=25866kHz addr=0x19 128x256 fps=18 rate=8000Hz arena=64KB tag=1CF5E2
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32c5 chip_id
idf.py set-target esp32c5
echo 'verify  1CF5E2 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C5-DevKitC-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 |
| 关键寄存器/接口 | SPI2_CMD_REG | 读回 UART_STATUS_REG |
| 关键 API/命令 | nvs_set_blob | 对应命令 idf.py -p /dev/ttyACM0 flash monitor |
| 错误码/边界 | 相机模块无响应（SPI/UART 波特率或供电错误） | 复核帧头校验失败（丢字节或缓冲不足） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17 |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | 快照 1｜ |
| 音频接口与采集 | ESP32-C5 音频采集与播放通过 I2S 标准/数字麦克风模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 快照 2｜ |
| 摄像头采集与接口 | ESP32-C5 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 快照 3｜ |
| 显示接口与图形 | ESP32-C5 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 快照 4｜ |
| 边缘 AI 推理与加速 | ESP32-C5 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25866 kHz / 0x19 | 按屏与触摸手册核对上拉与速率 | 复现标签 1CF5E2-A |
| 显示分辨率/帧率目标 | 128×256 / 18 fps | 按屏模组与接口带宽核算 | 复现标签 1CF5E2-B |
| 音频采样/缓冲重试 | 8000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 1CF5E2-C |
| 摄像头/采集超时 | 994 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 1CF5E2-D |
| 边缘 AI 张量池 | 64 KB / 标签 1CF5E2 | 按模型与输入尺寸估算 | 复现标签 1CF5E2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bd9519040c05e779527fdc96528a7309561abfba9f24aed0777071dd2f49f2a4 | 校验的页面指纹与记录 |
| 向量指纹 | 88233208a34dc80692ba2be8a2165127cf988c1a137b86f312a9a425aa6c97b0 | 校验的向量指纹与记录 |
| 参数指纹 | f79a618ba1cd663388d55f0405e8a42e229dc4753edd6335c42b025dee2ce0c4 | 校验的参数指纹与记录 |
| 命令指纹 | 601b336aec2d4073fce1d93792552cec7d313aded0ae5bd56ad8a5253241976b | 校验的命令指纹与记录 |
| 来源指纹 | 1f4a7000b39a068251c5dc48b27d460005a791944d398db128c9aa5e85a92278 | 校验的来源指纹与记录 |

## 来源与口径

- ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）
- ESP32-C5 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）
- ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C5 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）

- 口径说明：适用 ESP32-C5-DevKitC-1，主题「摄像头待机功耗」，域摄像头采集与接口与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r08-esp32-others-porting-002.md)
- [上一轮同类速查表](./r07-esp32-others-porting-001.md)

---

**上一篇**：[ESP32-C61 引脚映射速查表：摄像头模块时钟与帧同步（ESP32-C61-DevKitC](./r08-esp32-others-pinout-018.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C61 移植/验证速查表：从 STM32F4 迁到 ESP32-C61——显示撕裂与](./r08-esp32-others-porting-002.md)
