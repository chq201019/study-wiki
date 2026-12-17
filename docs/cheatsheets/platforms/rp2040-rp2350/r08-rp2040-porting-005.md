---
title: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——音频 THD 测量（nRF52 → RP2040 · R08-005）"
description: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——音频 THD 测量；适用 XIAO RP2040 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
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
series: "rp2040"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 → RP2040 / XIAO RP2040 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
  - "RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）"
---

# RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——音频 THD 测量（nRF52 → RP2040 · R08-005）

> **适用型号/版本**：RP2040（代表：XIAO RP2040）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-rp2040-porting-i2s-audio

## 适用范围与版本

- 适用型号：XIAO RP2040（本页 R08-005-rp2040-porting-i2s-audio）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R08-005-rp2040-porting-i2s-audio）
- 内存与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R08-005-rp2040-porting-i2s-audio）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R08-005-rp2040-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 THD 测量（本页 R08-005-rp2040-porting-i2s-audio）
- 源平台口径：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒（本页 R08-005-rp2040-porting-i2s-audio）
- 目标平台口径：RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用（本页 R08-005-rp2040-porting-i2s-audio）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）（本页 R08-005-rp2040-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-rp2040-porting-i2s-audio）
- 本页编号：R08-005-rp2040-porting-i2s-audio

## 12 个核心要点

1. 迁移「音频 THD 测量」从 nRF52 到 RP2040：本篇聚焦 音频接口与采集，首先读源侧 Codec 设定走 TWIM I2C，再对照目标侧 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用，列出差异清单（本篇 R08-005-rp2040-porting-i2s-audio）。
2. 型号与版本基线：RP2040（XIAO RP2040）配合 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 nRF52840 Product Specification v1.11；源平台 nRF52 的接口、时钟与驱动需逐项映射到 RP2040（本表 R08-005-rp2040-porting-i2s-audio）。
3. SPI 屏/触摸迁移：源侧 低功耗场景可关断 SPIM 时钟；目标侧 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；首先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-005-rp2040-porting-i2s-audio）。
4. 音频迁移：源侧 Codec 设定走 TWIM I2C；目标侧 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；重新计算采样率/位深/时钟与缓冲（本篇 R08-005-rp2040-porting-i2s-audio） 复现向量：SPI 时钟 8737 kHz，I2C 地址 0x6A。（本页 R08-005-rp2040-porting-i2s-audio）。
5. 摄像头迁移：源侧 nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；目标侧 帧率与分辨率受 SRAM 带宽限制；改写接口时序、I2C 设定与帧缓冲（本表 R08-005-rp2040-porting-i2s-audio）。
6. 显示迁移：源侧 休眠时需保存屏幕状态并按需局部刷新；目标侧 无专用显示控制器；复核显示控制器/SPI 屏时序、背光与分辨率（本表 R08-005-rp2040-porting-i2s-audio）。
7. 边缘 AI 迁移：源侧 nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；目标侧 RP2040 边缘 AI 使用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常须量化裁剪或外接推理模块；重做模型转换、量化与张量池估算（本表 R08-005-rp2040-porting-i2s-audio） 复现向量：分辨率 256×64，帧率目标 22 fps。（本页 R08-005-rp2040-porting-i2s-audio）。
8. 寄存器与 API 改写：把源侧 SPIM0_RXD_PTR / nrfx_spim_xfer() 改写为 SPI0_SR / i2c_write_blocking()（本篇 R08-005-rp2040-porting-i2s-audio） 复现向量：音频采样 44100 Hz，重试 3 次。（本页 R08-005-rp2040-porting-i2s-audio）。
9. 命令改写：源侧 `west --version` 改为目标侧 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH`，保存输出与版本号，查验显示/音频/视觉结果（本表 R08-005-rp2040-porting-i2s-audio）。
10. 错误码迁移：源侧 休眠后屏无显示（外设时钟被关） 映射到目标侧 LVGL 刷新慢（未用 DMA 或区域过大）；在 RP2040 上复现并记下修复前后日志（本表 R08-005-rp2040-porting-i2s-audio） 复现向量：张量池 256 KB，超时 987 ms，标签 BD0DC4。（本页 R08-005-rp2040-porting-i2s-audio）。
11. 引脚/接线迁移：源侧比对 P0.05–P0.08（GPIOTE/普通 IO），目标侧比对 GPIO6–GPIO9（SPI0 常用）；查明上拉、电平转换与供电去耦（本篇 R08-005-rp2040-porting-i2s-audio）。
12. 验收：在 RP2040 上按「音频 THD 测量」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 nRF52 的帧率/采样/时延并留存证据（本篇 R08-005-rp2040-porting-i2s-audio）。

## 对照表

| 迁移维度 | nRF52 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF52：P0.05–P0.08（GPIOTE/普通 IO） | RP2040：GPIO6–GPIO9（SPI0 常用） | 按「音频 THD 测量」逐项改写并回归；先对照 nRF52 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头控制器与寄存器 | nRF52：I2S_CONFIG_RATIO | RP2040：PIO0_SM0_CLKDIV | 按「音频 THD 测量」逐项改写并回归；先对照 nRF52 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| SPI 屏/I2S/摄像头 API 与命令行 | nRF52：nrfx_i2s_init() | RP2040：pio_sm_config_set_in_pins() | 按「音频 THD 测量」逐项改写并回归；先对照 nRF52 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 错误码/日志定位 | nRF52：PDM 采样率偏差（LFCLK 未校准） | RP2040：底噪大（模拟地与 PWM 地回路） | 按「音频 THD 测量」逐项改写并回归；先对照 nRF52 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头/边缘 AI 回归 | nRF52：west --version | RP2040：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH | 按「音频 THD 测量」逐项改写并回归；先对照 nRF52 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R08-005-nrf52-porting-i2s-audio | 音频 THD 测量 */
#include "nrfx_i2s.h"
void r08_audio_start(void) {
  nrfx_i2s_config_t cfg = NRFX_I2S_DEFAULT_CONFIG;
  nrfx_i2s_init(&cfg, NULL);
  nrfx_i2s_start(NULL, 0, 0);
  (void)5;
}

```

### nRF52 侧片段

```bash
# R08-005 | nRF52 | i2s-audio | 音频 THD 测量
west --version
west build -b nrf52840dk/nrf52840 -p
echo "R08-005 verify done"

```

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
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo "R08-005 verify done"

```

## 使用与核验建议

围绕 RP2040 的「音频 THD 测量」，首先在实板或仿真中复验 GPIO23（PWM5B），再对照 adc_read() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-005-rp2040-porting-i2s-audio）。 本表给出从 nRF52 平台迁到 RP2040 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-rp2040-porting-i2s-audio）。

## 易错点与边界条件

- 底噪大（模拟地与 PWM 地回路）（本表 R08-005-rp2040-porting-i2s-audio 观察项）
- ADC 采样抖动（未滤波或采样率过高）（本篇 R08-005-rp2040-porting-i2s-audio 观察项）
- 音频爆音（PIO FIFO 欠载或 PWM 载波过低）（本表 R08-005-rp2040-porting-i2s-audio 观察项）
- 设置边界：GPIO23（PWM5B） 与 adc_read() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本表 R08-005-rp2040-porting-i2s-audio）
- 版本边界：R08-005-rp2040-porting-i2s-audio 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-005-rp2040-porting-i2s-audio）

## 从 nRF52 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO23（PWM5B） 与 adc_read() 的目标接口差异（R08-005-rp2040-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PIO0_SM0_CLKDIV 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-rp2040-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 pio_sm_config_set_in_pins() 改写为目标侧 pio_sm_put_blocking()，重写屏/音频/摄像头初始化与错误恢复（R08-005-rp2040-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-rp2040-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2040 版本、实测数据与遗留差异（R08-005-rp2040-porting-i2s-audio）。

## R08 媒体实作任务单（R08-005）

- 任务 A（XIAO RP2040）：围绕「音频 THD 测量」在 GPIO23（PWM5B） 上搭建最小测试，记下 `picotool load -x build/blink.uf2` 的输出，并回读 `PIO0_SM0_SHIFTCTRL`（R08-005-rp2040-porting-i2s-audio）。
- 任务 B：以 adc_read() 作交叉排查，对照 `PWM_CH0_TOP` 与 `GPIO23（PWM5B）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-rp2040-porting-i2s-audio）。
- 任务 C：构造「ADC 采样抖动（未滤波或采样率过高）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/blink.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-rp2040-porting-i2s-audio）。
- 验收留存：型号 XIAO RP2040｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本篇 R08-005-rp2040-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | RP2040 | XIAO RP2040
# 主题: 音频 THD 测量 | 域: 音频接口与采集 | 焦点: GPIO23（PWM5B）
# 复现向量: sclk=8737kHz addr=0x6A 256x64 fps=22 rate=44100Hz arena=256KB tag=BD0DC4
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo 'verify R08-005 BD0DC4 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | XIAO RP2040 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 音频接口与采集：音频 THD 测量 | 页编号 R08-005-rp2040-porting-i2s-audio |
| 关键寄存器/接口 | PIO0_SM0_CLKDIV | 读回 PIO0_SM0_SHIFTCTRL |
| 关键 API/命令 | pio_sm_config_set_in_pins() | 对应命令 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH |
| 错误码/边界 | 底噪大（模拟地与 PWM 地回路） | 复核 ADC 采样抖动（未滤波或采样率过高） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-005-rp2040-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配 | R08-005 快照 1｜R08-005-rp2040-porting-i2s-audio |
| 音频接口与采集 | RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-005 快照 2｜R08-005-rp2040-porting-i2s-audio |
| 摄像头采集与接口 | 帧率与分辨率受 SRAM 带宽限制 | R08-005 快照 3｜R08-005-rp2040-porting-i2s-audio |
| 显示接口与图形 | RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光 | R08-005 快照 4｜R08-005-rp2040-porting-i2s-audio |
| 边缘 AI 推理与加速 | RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | R08-005 快照 5｜R08-005-rp2040-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8737 kHz / 0x6A | 按屏与触摸手册核对上拉与速率 | 复现标签 BD0DC4-A |
| 显示分辨率/帧率目标 | 256×64 / 22 fps | 按屏模组与接口带宽核算 | 复现标签 BD0DC4-B |
| 音频采样/缓冲重试 | 44100 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 BD0DC4-C |
| 摄像头/采集超时 | 987 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 BD0DC4-D |
| 边缘 AI 张量池 | 256 KB / 标签 BD0DC4 | 按模型与输入尺寸估算 | 复现标签 BD0DC4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 44e75f5b2956c92f15db57ae449499e111ab5491b9343f948f1bfca4c616ee88 | 校验 R08-005-rp2040-porting-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 2cff1a3caf5bdf44fd7473c394598a9e244fb4932944245241119e01a814d1d2 | 校验 R08-005-rp2040-porting-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 221d0b76b0a6d138791e75a80cde9ba54194f66afe3399b227704dbd140e62b3 | 校验 R08-005-rp2040-porting-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 54b13dfabf076971403ee295d4f9cd19b4d2e04c29656e74d1f5b1597c77ca6d | 校验 R08-005-rp2040-porting-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | 5ad3a8eedc2b91ec56332f2ea427920805340d68007761937ade35425b2b9f06 | 校验 R08-005-rp2040-porting-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-rp2040-porting-i2s-audio）：适用 XIAO RP2040，主题「音频 THD 测量」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-rp2040-porting-006.md)
- [上一轮同类速查表 R07](./r07-rp2040-porting-005.md)
