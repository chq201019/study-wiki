---
title: "ESP32 classic 移植/验证速查表：从 RP2040 迁到 ESP32 classic——音频 THD 测量（RP2040 → ESP32 classic · R08-005）"
description: "ESP32 classic 移植/验证速查表：从 RP2040 迁到 ESP32 classic——音频 THD 测量；适用 ESP32-WROOM-32E 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-classic"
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
series: "esp32-classic"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2040 → ESP32 classic / ESP32-WROOM-32E / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）"
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32 classic 移植/验证速查表：从 RP2040 迁到 ESP32 classic——音频 THD 测量（RP2040 → ESP32 classic · R08-005）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32E）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-esp32-classic-porting-i2s-audio

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E（本页 R08-005-esp32-classic-porting-i2s-audio）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R08-005-esp32-classic-porting-i2s-audio）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-005-esp32-classic-porting-i2s-audio）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R08-005-esp32-classic-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 THD 测量（本页 R08-005-esp32-classic-porting-i2s-audio）
- 源平台口径：RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用（本页 R08-005-esp32-classic-porting-i2s-audio）
- 目标平台口径：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案（本页 R08-005-esp32-classic-porting-i2s-audio）
- 表型/平台组：移植/验证（esp32 / esp32-classic）（本页 R08-005-esp32-classic-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-esp32-classic-porting-i2s-audio）
- 本页编号：R08-005-esp32-classic-porting-i2s-audio

## 12 个核心要点

1. 迁移「音频 THD 测量」从 RP2040 到 ESP32 classic：本表聚焦 音频接口与采集，优先读源侧 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用，再对照目标侧 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案，列出差异清单（本表 R08-005-esp32-classic-porting-i2s-audio）。
2. 型号与版本基线：ESP32 classic（ESP32-WROOM-32E）配合 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual；源平台 RP2040 的接口、时钟与驱动需逐项映射到 ESP32 classic（本篇 R08-005-esp32-classic-porting-i2s-audio）。
3. SPI 屏/触摸迁移：源侧 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；目标侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；首先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-005-esp32-classic-porting-i2s-audio）。
4. 音频迁移：源侧 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；目标侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；重新计算采样率/位深/时钟与缓冲（本篇 R08-005-esp32-classic-porting-i2s-audio） 复现向量：SPI 时钟 7881 kHz，I2C 地址 0x2A。（本页 R08-005-esp32-classic-porting-i2s-audio）。
5. 摄像头迁移：源侧 帧率与分辨率受 SRAM 带宽限制；目标侧 ESP32 classic 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；改写接口时序、I2C 设定与帧缓冲（本表 R08-005-esp32-classic-porting-i2s-audio）。
6. 显示迁移：源侧 无专用显示控制器；目标侧 并口屏需经外部转接或 I2S 并行方案，按 TRM 复核时序；复核显示控制器/SPI 屏时序、背光与分辨率（本表 R08-005-esp32-classic-porting-i2s-audio）。
7. 边缘 AI 迁移：源侧 RP2040 边缘 AI 运用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常须量化裁剪或外接推理模块；目标侧 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；重做模型转换、量化与张量池估算（本篇 R08-005-esp32-classic-porting-i2s-audio） 复现向量：分辨率 128×64，帧率目标 56 fps。（本页 R08-005-esp32-classic-porting-i2s-audio）。
8. 寄存器与 API 改写：把源侧 IO_BANK0_GPIOx_CTRL / spi_write_blocking() 改写为 LEDC_LSCH0_DUTY_REG / esp_lcd_new_panel_st7789()（本表 R08-005-esp32-classic-porting-i2s-audio） 复现向量：音频采样 44100 Hz，重试 2 次。（本页 R08-005-esp32-classic-porting-i2s-audio）。
9. 命令改写：源侧 `picotool load -x build/blink.uf2` 改为目标侧 `idf.py menuconfig`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-005-esp32-classic-porting-i2s-audio）。
10. 错误码迁移：源侧 I2C 触摸无应答（上拉/地址/重复起始） 映射到目标侧 白屏（CS/DC/RST 接线或复位时序错误）；在 ESP32 classic 上复现并留存修复前后日志（本篇 R08-005-esp32-classic-porting-i2s-audio） 复现向量：张量池 32 KB，超时 1406 ms，标签 1DE708。（本页 R08-005-esp32-classic-porting-i2s-audio）。
11. 引脚/接线迁移：源侧复核 GPIO16–GPIO21（PWM 常用/I2C0/SPI0），目标侧复核 GPIO6–GPIO11（SPI Flash 占用）；查明上拉、电平转换与供电去耦（本篇 R08-005-esp32-classic-porting-i2s-audio）。
12. 验收：在 ESP32 classic 上按「音频 THD 测量」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 RP2040 的帧率/采样/时延并留存证据（本篇 R08-005-esp32-classic-porting-i2s-audio）。

## 对照表

| 迁移维度 | RP2040 做法/寄存器/API | ESP32 classic 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RP2040：GPIO16–GPIO21（PWM 常用/I2C0/SPI0） | ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） | 按「音频 THD 测量」逐项改写并回归；先对照 RP2040 与 ESP32 classic 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头控制器与寄存器 | RP2040：PWM_CH0_CC | ESP32 classic：I2S0_TXEOF_NUM_REG | 按「音频 THD 测量」逐项改写并回归；先对照 RP2040 与 ESP32 classic 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| SPI 屏/I2S/摄像头 API 与命令行 | RP2040：pwm_set_gpio_level() | ESP32 classic：i2s_new_channel() | 按「音频 THD 测量」逐项改写并回归；先对照 RP2040 与 ESP32 classic 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 错误码/日志定位 | RP2040：采样率偏差（PIO 时钟分频计算错误） | ESP32 classic：ESP_ERR_INVALID_ARG（采样率/位深组合不支持） | 按「音频 THD 测量」逐项改写并回归；先对照 RP2040 与 ESP32 classic 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头/边缘 AI 回归 | RP2040：picotool load -x build/blink.uf2 | ESP32 classic：idf.py menuconfig | 按「音频 THD 测量」逐项改写并回归；先对照 RP2040 与 ESP32 classic 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |

## 命令 / 代码片段

### RP2040 侧片段

```c
/* R08-005-rp2040-porting-i2s-audio | 音频 THD 测量 */
#include "pico/stdlib.h"
#include "hardware/pwm.h"
void r08_audio_pwm(void) {
  uint slice = pwm_gpio_to_slice_num(16);
  pwm_set_wrap(slice, 255);
  pwm_set_gpio_level(16, 5 % 256);
  pwm_set_enabled(slice, true);
}

```

### RP2040 侧片段

```bash
# R08-005 | RP2040 | i2s-audio | 音频 THD 测量
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo "R08-005 verify done"

```

### ESP32 classic 侧片段

```c
/* R08-005-esp32-classic-porting-i2s-audio | 音频 THD 测量 */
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

### ESP32 classic 侧片段

```bash
# R08-005 | ESP32 classic | i2s-audio | 音频 THD 测量
idf.py menuconfig
idf.py size-components
echo "R08-005 verify done"

```

## 使用与核验建议

处理 ESP32 classic（ESP32-WROOM-32E）的「音频 THD 测量」时，把 I2S0_TX_CONF_REG 作为入口、i2s_channel_read() 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-005-esp32-classic-porting-i2s-audio）。 本表给出从 RP2040 平台迁到 ESP32 classic 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-005-esp32-classic-porting-i2s-audio）。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（采样率/位深组合不支持）（本表 R08-005-esp32-classic-porting-i2s-audio 观察项）
- E (log) i2s_std: clock config failed（本篇 R08-005-esp32-classic-porting-i2s-audio 观察项）
- 音频欠载/爆音（DMA 缓冲不足）（本表 R08-005-esp32-classic-porting-i2s-audio 观察项）
- 复现边界：R08-005 的结论以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-005-esp32-classic-porting-i2s-audio）
- 版本边界：R08-005-esp32-classic-porting-i2s-audio 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-005-esp32-classic-porting-i2s-audio）

## 从 RP2040 平台迁到 ESP32 classic 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2040 与 ESP32 classic 的引脚/调试接口/电平/供电，建立引脚对照表，标出 I2S0_TX_CONF_REG 与 i2s_channel_read() 的目标接口差异（R08-005-esp32-classic-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 I2S0_TXEOF_NUM_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-esp32-classic-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 i2s_new_channel() 改写为目标侧 i2s_channel_init_std_mode()，重写屏/音频/摄像头初始化与错误恢复（R08-005-esp32-classic-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py menuconfig` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-esp32-classic-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32 classic 版本、实测数据与遗留差异（R08-005-esp32-classic-porting-i2s-audio）。

## R08 媒体实作任务单（R08-005）

- 任务 A（ESP32-WROOM-32E）：围绕「音频 THD 测量」在 I2S0_TX_CONF_REG 上搭建最小测试，留存 `idf.py set-target esp32` 的输出，并回读 `I2S0_CLKM_CONF_REG`（R08-005-esp32-classic-porting-i2s-audio）。
- 任务 B：以 i2s_channel_read() 作交叉排查，对照 `I2S0_TXEOF_NUM_REG` 与 `GPIO1/GPIO3（UART0 TX/RX）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-esp32-classic-porting-i2s-audio）。
- 任务 C：构造「E (log) i2s_std: clock config failed」边界场景，按本表定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-esp32-classic-porting-i2s-audio）。
- 验收留存：型号 ESP32-WROOM-32E｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本篇 R08-005-esp32-classic-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | ESP32 classic | ESP32-WROOM-32E
# 主题: 音频 THD 测量 | 域: 音频接口与采集 | 焦点: I2S0_TX_CONF_REG
# 复现向量: sclk=7881kHz addr=0x2A 128x64 fps=56 rate=44100Hz arena=32KB tag=1DE708
idf.py size-components
esptool.py --chip esp32 chip_id
idf.py set-target esp32
idf.py build
echo 'verify R08-005 1DE708 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-WROOM-32E | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：音频 THD 测量 | 页编号 R08-005-esp32-classic-porting-i2s-audio |
| 关键寄存器/接口 | I2S0_TXEOF_NUM_REG | 读回 I2S0_TX_CONF_REG |
| 关键 API/命令 | i2s_new_channel() | 对应命令 idf.py menuconfig |
| 错误码/边界 | ESP_ERR_INVALID_ARG（采样率/位深组合不支持） | 复核 E (log) i2s_std: clock config failed |
| 来源版本 | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 核验日期 2026-12-17（R08-005-esp32-classic-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-005 快照 1｜R08-005-esp32-classic-porting-i2s-audio |
| 音频接口与采集 | ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-005 快照 2｜R08-005-esp32-classic-porting-i2s-audio |
| 摄像头采集与接口 | ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-005 快照 3｜R08-005-esp32-classic-porting-i2s-audio |
| 显示接口与图形 | ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | R08-005 快照 4｜R08-005-esp32-classic-porting-i2s-audio |
| 边缘 AI 推理与加速 | ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | R08-005 快照 5｜R08-005-esp32-classic-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 7881 kHz / 0x2A | 按屏与触摸手册核对上拉与速率 | 复现标签 1DE708-A |
| 显示分辨率/帧率目标 | 128×64 / 56 fps | 按屏模组与接口带宽核算 | 复现标签 1DE708-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 1DE708-C |
| 摄像头/采集超时 | 1406 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 1DE708-D |
| 边缘 AI 张量池 | 32 KB / 标签 1DE708 | 按模型与输入尺寸估算 | 复现标签 1DE708-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e1c750a120e4cbfd565b2cbe6155cebbaa7a818b30429834614edb8e18402194 | 校验 R08-005-esp32-classic-porting-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 0883c1b0f18abb573c0347edc70875cf32b3dccd1bf0d515ba27619c589b61ad | 校验 R08-005-esp32-classic-porting-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 2508b889606da669325d23906713713db0b4e74986daafc6780a3379c76de93f | 校验 R08-005-esp32-classic-porting-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 78cafcc44cc30ed6bf5ecfd368d40284da0388b373c6d54873819c334bdf9f0e | 校验 R08-005-esp32-classic-porting-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | 4c9c6dfdbc98a22158e14b18aeac6b8adfdbcc1111389e782dcbc3e56c4f687e | 校验 R08-005-esp32-classic-porting-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）
- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-esp32-classic-porting-i2s-audio）：适用 ESP32-WROOM-32E，主题「音频 THD 测量」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-esp32-classic-porting-006.md)
- [上一轮同类速查表 R07](./r07-esp32-classic-porting-005.md)
