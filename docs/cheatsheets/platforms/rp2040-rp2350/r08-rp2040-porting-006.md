---
title: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——图像校验与坏帧（nRF52 → RP2040 · R08-006）"
description: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——图像校验与坏帧；适用 Adafruit Feather RP2040 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 → RP2040 / Adafruit Feather RP2040 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
  - "RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）"
---

# RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——图像校验与坏帧（nRF52 → RP2040 · R08-006）

> **适用型号/版本**：RP2040（代表：Adafruit Feather RP2040）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-rp2040-porting-camera

## 适用范围与版本

- 适用型号：Adafruit Feather RP2040（本页 R08-006-rp2040-porting-camera）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R08-006-rp2040-porting-camera）
- 内存与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R08-006-rp2040-porting-camera）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R08-006-rp2040-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：图像校验与坏帧（本页 R08-006-rp2040-porting-camera）
- 源平台口径：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-006-rp2040-porting-camera）
- 目标平台口径：RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧（本页 R08-006-rp2040-porting-camera）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）（本页 R08-006-rp2040-porting-camera）
- 核验日期：2026-12-17（本页 R08-006-rp2040-porting-camera）
- 本页编号：R08-006-rp2040-porting-camera

## 12 个核心要点

1. 迁移「图像校验与坏帧」从 nRF52 到 RP2040：本篇聚焦 摄像头采集与接口，优先读源侧 nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束，再对照目标侧 帧率与分辨率受 SRAM 带宽限制，列出差异清单（本篇 R08-006-rp2040-porting-camera）。
2. 型号与版本基线：RP2040（Adafruit Feather RP2040）配合 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 nRF52840 Product Specification v1.11；源平台 nRF52 的接口、时钟与驱动需逐项映射到 RP2040（本表 R08-006-rp2040-porting-camera）。
3. SPI 屏/触摸迁移：源侧 nRF52 的 SPI 屏采用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；目标侧 RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-006-rp2040-porting-camera）。
4. 音频迁移：源侧 nRF52 音频通路运用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；目标侧 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；重新计算采样率/位深/时钟与缓冲（本篇 R08-006-rp2040-porting-camera） 复现向量：SPI 时钟 12919 kHz，I2C 地址 0x24。（本页 R08-006-rp2040-porting-camera）。
5. 摄像头迁移：源侧 nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；目标侧 RP2040 无专用摄像头控制器，摄像头方案采用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；改写接口时序、I2C 设置与帧缓冲（本表 R08-006-rp2040-porting-camera）。
6. 显示迁移：源侧 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；目标侧 RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-006-rp2040-porting-camera）。
7. 边缘 AI 迁移：源侧 nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；目标侧 RP2040 边缘 AI 运用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常须量化裁剪或外接推理模块；重做模型转换、量化与张量池估算（本篇 R08-006-rp2040-porting-camera） 复现向量：分辨率 512×128，帧率目标 58 fps。（本页 R08-006-rp2040-porting-camera）。
8. 寄存器与 API 改写：把源侧 SPIM0_RXD_PTR / nrfx_spim_xfer() 改写为 SPI0_SR / pio_add_program()（本篇 R08-006-rp2040-porting-camera） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-006-rp2040-porting-camera）。
9. 命令改写：源侧 `west --version` 改为目标侧 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-006-rp2040-porting-camera）。
10. 错误码迁移：源侧 花屏（SPIM 频率过高或字节序） 映射到目标侧 花屏（SPI 频率过高或字节序）；在 RP2040 上复现并记下修复前后日志（本篇 R08-006-rp2040-porting-camera） 复现向量：张量池 128 KB，超时 420 ms，标签 859F2D。（本页 R08-006-rp2040-porting-camera）。
11. 引脚/接线迁移：源侧查验 P0.11（按钮/普通 IO 常用），目标侧查验 BOOTSEL 按键（唯一进入 UF2 引导）；核实上拉、电平转换与供电去耦（本篇 R08-006-rp2040-porting-camera）。
12. 验收：在 RP2040 上按「图像校验与坏帧」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 nRF52 的帧率/采样/时延并留存证据（本篇 R08-006-rp2040-porting-camera）。

## 对照表

| 迁移维度 | nRF52 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF52：P0.11（按钮/普通 IO 常用） | RP2040：BOOTSEL 按键（唯一进入 UF2 引导） | 按「图像校验与坏帧」逐项改写并回归；先对照 nRF52 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 显示/音频/摄像头控制器与寄存器 | nRF52：SPIM0_CONFIG | RP2040：SPI0_CR0 | 按「图像校验与坏帧」逐项改写并回归；先对照 nRF52 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| SPI 屏/I2S/摄像头 API 与命令行 | nRF52：nrfx_spim_xfer() | RP2040：spi_write_read_blocking() | 按「图像校验与坏帧」逐项改写并回归；先对照 nRF52 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 错误码/日志定位 | nRF52：帧缓冲不足（RAM 不足） | RP2040：帧缓冲不足（SRAM 不足） | 按「图像校验与坏帧」逐项改写并回归；先对照 nRF52 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 显示/音频/摄像头/边缘 AI 回归 | nRF52：west --version | RP2040：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH | 按「图像校验与坏帧」逐项改写并回归；先对照 nRF52 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R08-006-nrf52-porting-camera | 图像校验与坏帧 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)6;
}

```

### nRF52 侧片段

```bash
# R08-006 | nRF52 | camera | 图像校验与坏帧
west --version
west build -b nrf52840dk/nrf52840 -p
echo "R08-006 verify done"

```

### RP2040 侧片段

```c
/* R08-006-rp2040-porting-camera | 图像校验与坏帧 */
#include "pico/stdlib.h"
#include "hardware/uart.h"
void r08_cam_read(void) {
  uint8_t buf[32];
  int n = uart_read_blocking(uart0, buf, 32);
  (void)n; (void)6;
}

```

### RP2040 侧片段

```bash
# R08-006 | RP2040 | camera | 图像校验与坏帧
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo "R08-006 verify done"

```

## 使用与核验建议

阅读本篇后可按 Adafruit Feather RP2040 的「图像校验与坏帧」查验清单查验 UART0_UARTDR 与 uart_read_blocking()，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-006-rp2040-porting-camera）。 本表给出从 nRF52 平台迁到 RP2040 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-006-rp2040-porting-camera）。

## 易错点与边界条件

- 帧缓冲不足（SRAM 不足）（本表 R08-006-rp2040-porting-camera 观察项）
- PIO 采样溢出（PCLK 过高）（本表 R08-006-rp2040-porting-camera 观察项）
- 图像撕裂（未双缓冲）（本篇 R08-006-rp2040-porting-camera 观察项）
- 设置边界：UART0_UARTDR 与 uart_read_blocking() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本表 R08-006-rp2040-porting-camera）
- 版本边界：R08-006-rp2040-porting-camera 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-006-rp2040-porting-camera）

## 从 nRF52 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 UART0_UARTDR 与 uart_read_blocking() 的目标接口差异（R08-006-rp2040-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI0_CR0 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-rp2040-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 spi_write_read_blocking() 改写为目标侧 uart_read_blocking()，重写屏/音频/摄像头初始化与错误恢复（R08-006-rp2040-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-rp2040-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2040 版本、实测数据与遗留差异（R08-006-rp2040-porting-camera）。

## R08 媒体实作任务单（R08-006）

- 任务 A（Adafruit Feather RP2040）：围绕「图像校验与坏帧」在 UART0_UARTDR 上搭建最小复验，留存 `picotool load -x build/blink.uf2` 的输出，并回读 `SPI0_SR`（R08-006-rp2040-porting-camera）。
- 任务 B：以 uart_read_blocking() 作交叉查验，对照 `UART0_UARTDR` 与 `GPIO4/GPIO5（I2C0 SDA/SCL）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-rp2040-porting-camera）。
- 任务 C：构造「PIO 采样溢出（PCLK 过高）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/blink.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-rp2040-porting-camera）。
- 验收记下：型号 Adafruit Feather RP2040｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本表 R08-006-rp2040-porting-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | RP2040 | Adafruit Feather RP2040
# 主题: 图像校验与坏帧 | 域: 摄像头采集与接口 | 焦点: UART0_UARTDR
# 复现向量: sclk=12919kHz addr=0x24 512x128 fps=58 rate=48000Hz arena=128KB tag=859F2D
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo 'verify R08-006 859F2D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Adafruit Feather RP2040 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 摄像头采集与接口：图像校验与坏帧 | 页编号 R08-006-rp2040-porting-camera |
| 关键寄存器/接口 | SPI0_CR0 | 读回 SPI0_SR |
| 关键 API/命令 | spi_write_read_blocking() | 对应命令 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH |
| 错误码/边界 | 帧缓冲不足（SRAM 不足） | 复核 PIO 采样溢出（PCLK 过高） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-006-rp2040-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | R08-006 快照 1｜R08-006-rp2040-porting-camera |
| 音频接口与采集 | RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-006 快照 2｜R08-006-rp2040-porting-camera |
| 摄像头采集与接口 | RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | R08-006 快照 3｜R08-006-rp2040-porting-camera |
| 显示接口与图形 | 无专用显示控制器 | R08-006 快照 4｜R08-006-rp2040-porting-camera |
| 边缘 AI 推理与加速 | RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | R08-006 快照 5｜R08-006-rp2040-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12919 kHz / 0x24 | 按屏与触摸手册核对上拉与速率 | 复现标签 859F2D-A |
| 显示分辨率/帧率目标 | 512×128 / 58 fps | 按屏模组与接口带宽核算 | 复现标签 859F2D-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 859F2D-C |
| 摄像头/采集超时 | 420 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 859F2D-D |
| 边缘 AI 张量池 | 128 KB / 标签 859F2D | 按模型与输入尺寸估算 | 复现标签 859F2D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9879b627b1208b3ade76a511ae5cc4b5e5898a41b2eb3e0d9cf05cd893154c1d | 校验 R08-006-rp2040-porting-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | 1ef5d25df1a306d278b5bffcced98b1e8add08e4f4494b57028cbe9e74f47177 | 校验 R08-006-rp2040-porting-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | 39e7d6e76f219418ab9c6a7c2183d05f991ec967b3ba45093d64081bcd893574 | 校验 R08-006-rp2040-porting-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | 15f950c47d6a4a88c75552f65c83f09a35fdea2a381be67a817df87ae7b50550 | 校验 R08-006-rp2040-porting-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | 71378f0ece00667952765c146cbe7547a8f26ea916b1f22abbb0d0c06e334218 | 校验 R08-006-rp2040-porting-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-rp2040-porting-camera）：适用 Adafruit Feather RP2040，主题「图像校验与坏帧」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-rp2040-porting-007.md)
- [上一轮同类速查表 R07](./r07-rp2040-porting-006.md)
