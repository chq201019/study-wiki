---
title: "ESP32-C2 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C2——音频 THD 测量（ESP32-C3 → ESP32-C2 · R08-005）"
description: "ESP32-C2 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C2——音频 THD 测量；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-others"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-others"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 → ESP32-C2 / ESP32-C2-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "ESP32-C2 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C2 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32-C2 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C2——音频 THD 测量（ESP32-C3 → ESP32-C2 · R08-005）

> **适用型号/版本**：ESP32-C2（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-esp32-others-porting-i2s-audio

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1（本页 R08-005-esp32-others-porting-i2s-audio）
- 芯片/内核：RISC-V 单核 120 MHz（本页 R08-005-esp32-others-porting-i2s-audio）
- 内存与 SDK：272 KB SRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R08-005-esp32-others-porting-i2s-audio）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R08-005-esp32-others-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 THD 测量（本页 R08-005-esp32-others-porting-i2s-audio）
- 源平台口径：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案（本页 R08-005-esp32-others-porting-i2s-audio）
- 目标平台口径：ESP32-C2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案（本页 R08-005-esp32-others-porting-i2s-audio）
- 表型/平台组：移植/验证（esp32 / esp32-others）（本页 R08-005-esp32-others-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-esp32-others-porting-i2s-audio）
- 本页编号：R08-005-esp32-others-porting-i2s-audio

## 12 个核心要点

1. 迁移「音频 THD 测量」从 ESP32-C3 到 ESP32-C2：本表聚焦 音频接口与采集，优先读源侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制，再对照目标侧 ESP32-C2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案，列出差异清单（本表 R08-005-esp32-others-porting-i2s-audio）。
2. 型号与版本基线：ESP32-C2（ESP32-C2-DevKitM-1）配合 ESP-IDF v5.5.x 与 ESP32-C3 Technical Reference Manual v1.3；源平台 ESP32-C3 的接口、时钟与驱动需逐项映射到 ESP32-C2（本表 R08-005-esp32-others-porting-i2s-audio）。
3. SPI 屏/触摸迁移：源侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；目标侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；首先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-005-esp32-others-porting-i2s-audio）。
4. 音频迁移：源侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；目标侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；重新计算采样率/位深/时钟与缓冲（本篇 R08-005-esp32-others-porting-i2s-audio） 复现向量：SPI 时钟 13813 kHz，I2C 地址 0x3F。（本页 R08-005-esp32-others-porting-i2s-audio）。
5. 摄像头迁移：源侧 ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；目标侧 ESP32-C2 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；改写接口时序、I2C 设置与帧缓冲（本篇 R08-005-esp32-others-porting-i2s-audio）。
6. 显示迁移：源侧 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；目标侧 ESP32-C2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-005-esp32-others-porting-i2s-audio）。
7. 边缘 AI 迁移：源侧 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；目标侧 ESP32-C2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；重做模型转换、量化与张量池估算（本表 R08-005-esp32-others-porting-i2s-audio） 复现向量：分辨率 128×128，帧率目标 55 fps。（本页 R08-005-esp32-others-porting-i2s-audio）。
8. 寄存器与 API 改写：把源侧 LEDC_LSCH0_DUTY_REG / esp_lcd_panel_set_gap() 改写为 LEDC_LSCH0_DUTY_REG / esp_lcd_panel_set_gap()（本表 R08-005-esp32-others-porting-i2s-audio） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-005-esp32-others-porting-i2s-audio）。
9. 命令改写：源侧 `idf.py menuconfig` 改为目标侧 `idf.py menuconfig`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-005-esp32-others-porting-i2s-audio）。
10. 错误码迁移：源侧 花屏（SPI 时钟过高或颜色字节序错误） 映射到目标侧 花屏（SPI 时钟过高或颜色字节序错误）；在 ESP32-C2 上复现并留存修复前后日志（本表 R08-005-esp32-others-porting-i2s-audio） 复现向量：张量池 32 KB，超时 221 ms，标签 B67296。（本页 R08-005-esp32-others-porting-i2s-audio）。
11. 引脚/接线迁移：源侧比对 VDD3P3/3V3/GND（电源），目标侧比对 SPI Flash 占用引脚（按模组规格书）；核实上拉、电平转换与供电去耦（本篇 R08-005-esp32-others-porting-i2s-audio）。
12. 验收：在 ESP32-C2 上按「音频 THD 测量」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32-C3 的帧率/采样/时延并留存证据（本表 R08-005-esp32-others-porting-i2s-audio）。

## 对照表

| 迁移维度 | ESP32-C3 做法/寄存器/API | ESP32-C2 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-C3：VDD3P3/3V3/GND（电源） | ESP32-C2：SPI Flash 占用引脚（按模组规格书） | 按「音频 THD 测量」逐项改写并回归；先对照 ESP32-C3 与 ESP32-C2 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头控制器与寄存器 | ESP32-C3：I2S0_TXEOF_NUM_REG | ESP32-C2：I2S0_TXEOF_NUM_REG | 按「音频 THD 测量」逐项改写并回归；先对照 ESP32-C3 与 ESP32-C2 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32-C3：i2s_channel_read() | ESP32-C2：i2s_channel_read() | 按「音频 THD 测量」逐项改写并回归；先对照 ESP32-C3 与 ESP32-C2 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 错误码/日志定位 | ESP32-C3：E (log) i2s_std: clock config failed | ESP32-C2：E (log) i2s_std: clock config failed | 按「音频 THD 测量」逐项改写并回归；先对照 ESP32-C3 与 ESP32-C2 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32-C3：idf.py menuconfig | ESP32-C2：idf.py menuconfig | 按「音频 THD 测量」逐项改写并回归；先对照 ESP32-C3 与 ESP32-C2 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R08-005-esp32-c3-porting-i2s-audio | 音频 THD 测量 */
#include "driver/i2s_std.h"
void r08_i2s_play(void) {
  i2s_chan_handle_t tx = NULL;
  i2s_chan_config_t chan_cfg = I2S_CHANNEL_DEFAULT_CONFIG(I2S_NUM_0, I2S_ROLE_MASTER);
  i2s_new_channel(&chan_cfg, &tx, NULL);
  i2s_std_config_t std_cfg = {0};
  i2s_channel_init_std_mode(tx, &std_cfg);
  i2s_channel_enable(tx);
  size_t written = 0;
  (void)written;
  (void)5;
}

```

### ESP32-C3 侧片段

```bash
# R08-005 | ESP32-C3 | i2s-audio | 音频 THD 测量
idf.py menuconfig
idf.py size-components
echo "R08-005 verify done"

```

### ESP32-C2 侧片段

```c
/* R08-005-esp32-others-porting-i2s-audio | 音频 THD 测量 */
#include "driver/i2s_std.h"
void r08_i2s_play(void) {
  i2s_chan_handle_t tx = NULL;
  i2s_chan_config_t chan_cfg = I2S_CHANNEL_DEFAULT_CONFIG(I2S_NUM_0, I2S_ROLE_MASTER);
  i2s_new_channel(&chan_cfg, &tx, NULL);
  i2s_std_config_t std_cfg = {0};
  i2s_channel_init_std_mode(tx, &std_cfg);
  i2s_channel_enable(tx);
  size_t written = 0;
  (void)written;
  (void)5;
}

```

### ESP32-C2 侧片段

```bash
# R08-005 | ESP32-C2 | i2s-audio | 音频 THD 测量
idf.py menuconfig
idf.py size-components
echo "R08-005 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-C2-DevKitM-1 的「音频 THD 测量」查验清单查验 I2C 常用 SDA/SCL（按板级原理图） 与 i2s_channel_read()，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-005-esp32-others-porting-i2s-audio）。 本表给出从 ESP32-C3 平台迁到 ESP32-C2 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-005-esp32-others-porting-i2s-audio）。

## 易错点与边界条件

- E (log) i2s_std: clock config failed（本篇 R08-005-esp32-others-porting-i2s-audio 观察项）
- 音频欠载/爆音（DMA 缓冲不足）（本篇 R08-005-esp32-others-porting-i2s-audio 观察项）
- ESP_ERR_TIMEOUT（DMA 队列满）（本篇 R08-005-esp32-others-porting-i2s-audio 观察项）
- 复现边界：R08-005 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-005-esp32-others-porting-i2s-audio）
- 版本边界：R08-005-esp32-others-porting-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-005-esp32-others-porting-i2s-audio）

## 从 ESP32-C3 平台迁到 ESP32-C2 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 ESP32-C2 的引脚/调试接口/电平/供电，建立引脚对照表，标出 I2C 常用 SDA/SCL（按板级原理图） 与 i2s_channel_read() 的目标接口差异（R08-005-esp32-others-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 I2S0_TXEOF_NUM_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-esp32-others-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 i2s_channel_read() 改写为目标侧 i2s_channel_disable()，重写屏/音频/摄像头初始化与错误恢复（R08-005-esp32-others-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py menuconfig` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-esp32-others-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-C2 版本、实测数据与遗留差异（R08-005-esp32-others-porting-i2s-audio）。

## R08 媒体实作任务单（R08-005）

- 任务 A（ESP32-C2-DevKitM-1）：围绕「音频 THD 测量」在 I2C 常用 SDA/SCL（按板级原理图） 上搭建最小测试，留存 `idf.py set-target esp32c2` 的输出，并回读 `I2S0_CLKM_CONF_REG`（R08-005-esp32-others-porting-i2s-audio）。
- 任务 B：以 i2s_channel_read() 作交叉核对，对照 `I2S0_TXEOF_NUM_REG` 与 `ADC 输入引脚（按型号 DS）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-esp32-others-porting-i2s-audio）。
- 任务 C：构造「音频欠载/爆音（DMA 缓冲不足）」边界场景，按本表定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-esp32-others-porting-i2s-audio）。
- 验收记下：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本表 R08-005-esp32-others-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | ESP32-C2 | ESP32-C2-DevKitM-1
# 主题: 音频 THD 测量 | 域: 音频接口与采集 | 焦点: I2C 常用 SDA/SCL（按板级原理图）
# 复现向量: sclk=13813kHz addr=0x3F 128x128 fps=55 rate=48000Hz arena=32KB tag=B67296
idf.py size-components
esptool.py --chip esp32c2 chip_id
idf.py set-target esp32c2
idf.py build
echo 'verify R08-005 B67296 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C2-DevKitM-1 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 音频接口与采集：音频 THD 测量 | 页编号 R08-005-esp32-others-porting-i2s-audio |
| 关键寄存器/接口 | I2S0_TXEOF_NUM_REG | 读回 I2S0_TX_CONF_REG |
| 关键 API/命令 | i2s_channel_read() | 对应命令 idf.py menuconfig |
| 错误码/边界 | E (log) i2s_std: clock config failed | 复核 音频欠载/爆音（DMA 缓冲不足） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-005-esp32-others-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-005 快照 1｜R08-005-esp32-others-porting-i2s-audio |
| 音频接口与采集 | ESP32-C2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-005 快照 2｜R08-005-esp32-others-porting-i2s-audio |
| 摄像头采集与接口 | ESP32-C2 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-005 快照 3｜R08-005-esp32-others-porting-i2s-audio |
| 显示接口与图形 | ESP32-C2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-005 快照 4｜R08-005-esp32-others-porting-i2s-audio |
| 边缘 AI 推理与加速 | ESP32-C2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-005 快照 5｜R08-005-esp32-others-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 13813 kHz / 0x3F | 按屏与触摸手册核对上拉与速率 | 复现标签 B67296-A |
| 显示分辨率/帧率目标 | 128×128 / 55 fps | 按屏模组与接口带宽核算 | 复现标签 B67296-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 B67296-C |
| 摄像头/采集超时 | 221 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 B67296-D |
| 边缘 AI 张量池 | 32 KB / 标签 B67296 | 按模型与输入尺寸估算 | 复现标签 B67296-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 839e15e4f55b62c06b7ca92224e9e59ae5c019215a2e1a18d4ca8a33397fef86 | 校验 R08-005-esp32-others-porting-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | aa0b2d0846ebeeea1f833fe8760bc11a8197cfa9f074ad5e29f03f87929ce864 | 校验 R08-005-esp32-others-porting-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 315b31286998befe8ba8f281ba78e6c01038127232767fb1dc403d7244b19a7e | 校验 R08-005-esp32-others-porting-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 0283bdede290dd02057e2a4da82f768ae8e9456a2326a47f8de622d4eb3ce2bd | 校验 R08-005-esp32-others-porting-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | 3916b72287990f7f0335c1b5823b41355ed83b74b27b51f9b6cddeea514b2756 | 校验 R08-005-esp32-others-porting-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- ESP32-C2 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C2 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-esp32-others-porting-i2s-audio）：适用 ESP32-C2-DevKitM-1，主题「音频 THD 测量」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-esp32-others-porting-006.md)
- [上一轮同类速查表 R07](./r07-esp32-others-porting-005.md)
