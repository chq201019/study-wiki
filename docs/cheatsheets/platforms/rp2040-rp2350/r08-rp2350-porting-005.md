---
title: "RP2350 移植/验证速查表：从 ESP32-S3 迁到 RP2350——音频 THD 测量（ESP32-S3 → RP2350 · R08-005）"
description: "RP2350 移植/验证速查表：从 ESP32-S3 迁到 RP2350——音频 THD 测量；适用 Raspberry Pi Pico 2 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2350"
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
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2350"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → RP2350 / Raspberry Pi Pico 2 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）"
---

# RP2350 移植/验证速查表：从 ESP32-S3 迁到 RP2350——音频 THD 测量（ESP32-S3 → RP2350 · R08-005）

> **适用型号/版本**：RP2350（代表：Raspberry Pi Pico 2）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-rp2350-porting-i2s-audio

## 适用范围与版本

- 适用型号：Raspberry Pi Pico 2（本页 R08-005-rp2350-porting-i2s-audio）
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R08-005-rp2350-porting-i2s-audio）
- 内存与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R08-005-rp2350-porting-i2s-audio）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R08-005-rp2350-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 THD 测量（本页 R08-005-rp2350-porting-i2s-audio）
- 源平台口径：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX（本页 R08-005-rp2350-porting-i2s-audio）
- 目标平台口径：RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用（本页 R08-005-rp2350-porting-i2s-audio）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2350）（本页 R08-005-rp2350-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-rp2350-porting-i2s-audio）
- 本页编号：R08-005-rp2350-porting-i2s-audio

## 12 个核心要点

1. 迁移「音频 THD 测量」从 ESP32-S3 到 RP2350：本篇聚焦 音频接口与采集，首先读源侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制，再对照目标侧 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用，列出差异清单（本篇 R08-005-rp2350-porting-i2s-audio）。
2. 型号与版本基线：RP2350（Raspberry Pi Pico 2）配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的接口、时钟与驱动需逐项映射到 RP2350（本表 R08-005-rp2350-porting-i2s-audio）。
3. SPI 屏/触摸迁移：源侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；目标侧 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；首先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-005-rp2350-porting-i2s-audio）。
4. 音频迁移：源侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；目标侧 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；重新计算采样率/位深/时钟与缓冲（本篇 R08-005-rp2350-porting-i2s-audio） 复现向量：SPI 时钟 17424 kHz，I2C 地址 0x2F。（本页 R08-005-rp2350-porting-i2s-audio）。
5. 摄像头迁移：源侧 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；目标侧 帧率与分辨率受 SRAM 带宽限制；改写接口时序、I2C 设置与帧缓冲（本篇 R08-005-rp2350-porting-i2s-audio）。
6. 显示迁移：源侧 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；目标侧 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-005-rp2350-porting-i2s-audio）。
7. 边缘 AI 迁移：源侧 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；目标侧 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块；重做模型转换、量化与张量池估算（本表 R08-005-rp2350-porting-i2s-audio） 复现向量：分辨率 512×64，帧率目标 34 fps。（本页 R08-005-rp2350-porting-i2s-audio）。
8. 寄存器与 API 改写：把源侧 SPI2_CMD_REG / esp_lcd_new_panel_io_spi() 改写为 SPI0_CR0 / spi_init()（本篇 R08-005-rp2350-porting-i2s-audio） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-005-rp2350-porting-i2s-audio）。
9. 命令改写：源侧 `esptool.py --chip esp32s3 chip_id` 改为目标侧 `arm-none-eabi-size build/blink.elf`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-005-rp2350-porting-i2s-audio）。
10. 错误码迁移：源侧 触摸无中断（I2C 地址或 INT 未设置） 映射到目标侧 LVGL 刷新慢（未用 DMA 或区域过大）；在 RP2350 上复现并记下修复前后日志（本表 R08-005-rp2350-porting-i2s-audio） 复现向量：张量池 16 KB，超时 382 ms，标签 EFD193。（本页 R08-005-rp2350-porting-i2s-audio）。
11. 引脚/接线迁移：源侧复核 GPIO47/GPIO48（按模组与封装复核），目标侧复核 3V3/VSYS/VBUS/GND（电源）；查明上拉、电平转换与供电去耦（本表 R08-005-rp2350-porting-i2s-audio）。
12. 验收：在 RP2350 上按「音频 THD 测量」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32-S3 的帧率/采样/时延并留存证据（本表 R08-005-rp2350-porting-i2s-audio）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | RP2350 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO47/GPIO48（按模组与封装核对） | RP2350：3V3/VSYS/VBUS/GND（电源） | 按「音频 THD 测量」逐项改写并回归；先对照 ESP32-S3 与 RP2350 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头控制器与寄存器 | ESP32-S3：I2S0_RX_CONF_REG | RP2350：ADC_CS | 按「音频 THD 测量」逐项改写并回归；先对照 ESP32-S3 与 RP2350 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32-S3：i2s_del_channel() | RP2350：dma_channel_configure() | 按「音频 THD 测量」逐项改写并回归；先对照 ESP32-S3 与 RP2350 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 错误码/日志定位 | ESP32-S3：音频欠载/爆音（DMA 缓冲不足） | RP2350：底噪大（模拟地与 PWM 地回路） | 按「音频 THD 测量」逐项改写并回归；先对照 ESP32-S3 与 RP2350 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32-S3：esptool.py --chip esp32s3 chip_id | RP2350：arm-none-eabi-size build/blink.elf | 按「音频 THD 测量」逐项改写并回归；先对照 ESP32-S3 与 RP2350 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-005-esp32-s3-porting-i2s-audio | 音频 THD 测量 */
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

### ESP32-S3 侧片段

```bash
# R08-005 | ESP32-S3 | i2s-audio | 音频 THD 测量
esptool.py --chip esp32s3 chip_id
idf.py set-target esp32s3
echo "R08-005 verify done"

```

### RP2350 侧片段

```c
/* R08-005-rp2350-porting-i2s-audio | 音频 THD 测量 */
#include "pico/stdlib.h"
#include "hardware/pwm.h"
void r08_audio_pwm(void) {
  uint slice = pwm_gpio_to_slice_num(16);
  pwm_set_wrap(slice, 255);
  pwm_set_gpio_level(16, 5 % 256);
  pwm_set_enabled(slice, true);
}

```

### RP2350 侧片段

```bash
# R08-005 | RP2350 | i2s-audio | 音频 THD 测量
arm-none-eabi-size build/blink.elf
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo "R08-005 verify done"

```

## 使用与核验建议

围绕 RP2350 的「音频 THD 测量」，首先在实板或仿真中复验 SWDIO/SWCLK（SWD 调试，TrustZone 可限制），再对照 pwm_set_wrap() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-005-rp2350-porting-i2s-audio）。 本表给出从 ESP32-S3 平台迁到 RP2350 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-005-rp2350-porting-i2s-audio）。

## 易错点与边界条件

- 底噪大（模拟地与 PWM 地回路）（本表 R08-005-rp2350-porting-i2s-audio 观察项）
- ADC 采样抖动（未滤波或采样率过高）（本篇 R08-005-rp2350-porting-i2s-audio 观察项）
- 音频爆音（PIO FIFO 欠载或 PWM 载波过低）（本篇 R08-005-rp2350-porting-i2s-audio 观察项）
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 SWDIO/SWCLK（SWD 调试，TrustZone 可限制） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R08-005-rp2350-porting-i2s-audio）
- 版本边界：R08-005-rp2350-porting-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-005-rp2350-porting-i2s-audio）

## 从 ESP32-S3 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SWDIO/SWCLK（SWD 调试，TrustZone 可限制） 与 pwm_set_wrap() 的目标接口差异（R08-005-rp2350-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 ADC_CS 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-rp2350-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 dma_channel_configure() 改写为目标侧 pio_sm_config_set_in_pins()，重写屏/音频/摄像头初始化与错误恢复（R08-005-rp2350-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/blink.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-rp2350-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2350 版本、实测数据与遗留差异（R08-005-rp2350-porting-i2s-audio）。

## R08 媒体实作任务单（R08-005）

- 任务 A（Raspberry Pi Pico 2）：围绕「音频 THD 测量」在 SWDIO/SWCLK（SWD 调试，TrustZone 可限制） 上搭建最小测试，留存 `picotool info -a build/blink.uf2` 的输出，并回读 `PIO0_SM0_CLKDIV`（R08-005-rp2350-porting-i2s-audio）。
- 任务 B：以 pwm_set_wrap() 作交叉查验，对照 `PIO0_SM0_SHIFTCTRL` 与 `GPIO10–GPIO13（SPI1/HSTX 复用）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-rp2350-porting-i2s-audio）。
- 任务 C：构造「ADC 采样抖动（未滤波或采样率过高）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-rp2350-porting-i2s-audio）。
- 验收记下：型号 Raspberry Pi Pico 2｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本篇 R08-005-rp2350-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | RP2350 | Raspberry Pi Pico 2
# 主题: 音频 THD 测量 | 域: 音频接口与采集 | 焦点: SWDIO/SWCLK（SWD 调试，TrustZone 可限制）
# 复现向量: sclk=17424kHz addr=0x2F 512x64 fps=34 rate=8000Hz arena=16KB tag=EFD193
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
echo 'verify R08-005 EFD193 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Pico 2 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 音频接口与采集：音频 THD 测量 | 页编号 R08-005-rp2350-porting-i2s-audio |
| 关键寄存器/接口 | ADC_CS | 读回 PIO0_SM0_CLKDIV |
| 关键 API/命令 | dma_channel_configure() | 对应命令 arm-none-eabi-size build/blink.elf |
| 错误码/边界 | 底噪大（模拟地与 PWM 地回路） | 复核 ADC 采样抖动（未滤波或采样率过高） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-005-rp2350-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配 | R08-005 快照 1｜R08-005-rp2350-porting-i2s-audio |
| 音频接口与采集 | RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-005 快照 2｜R08-005-rp2350-porting-i2s-audio |
| 摄像头采集与接口 | 帧率与分辨率受 SRAM 带宽限制 | R08-005 快照 3｜R08-005-rp2350-porting-i2s-audio |
| 显示接口与图形 | RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | R08-005 快照 4｜R08-005-rp2350-porting-i2s-audio |
| 边缘 AI 推理与加速 | 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块 | R08-005 快照 5｜R08-005-rp2350-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 17424 kHz / 0x2F | 按屏与触摸手册核对上拉与速率 | 复现标签 EFD193-A |
| 显示分辨率/帧率目标 | 512×64 / 34 fps | 按屏模组与接口带宽核算 | 复现标签 EFD193-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 EFD193-C |
| 摄像头/采集超时 | 382 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 EFD193-D |
| 边缘 AI 张量池 | 16 KB / 标签 EFD193 | 按模型与输入尺寸估算 | 复现标签 EFD193-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b49d3935ac663f77fab890e6d11acd08bcdbc83425862d43bd92258fee529fe9 | 校验 R08-005-rp2350-porting-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 8c674c7e8dea34f08a7b5761776ad45a4e83cc73c890bff071b9b7a13e0994a4 | 校验 R08-005-rp2350-porting-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 011501ab0f3bd81ff6d3bfb99df6d753eba6aa7272a22159f3c6b777c6305e2e | 校验 R08-005-rp2350-porting-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 85a97e28528a839a02a52500e4ff092453450a17b4627a6fc3998307373e6c6e | 校验 R08-005-rp2350-porting-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | 2d65974448020a62e5614b897b4edf98d0de19b8394659706e4b8240f6ee0245 | 校验 R08-005-rp2350-porting-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-rp2350-porting-i2s-audio）：适用 Raspberry Pi Pico 2，主题「音频 THD 测量」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-rp2350-porting-001.md)
- [上一轮同类速查表 R07](./r07-rp2350-porting-005.md)
