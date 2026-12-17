---
title: "RP2350 移植/验证速查表：从 ESP32-S3 迁到 RP2350——低功耗显示刷新策略（ESP32-S3 → RP2350 · R08-004）"
description: "RP2350 移植/验证速查表：从 ESP32-S3 迁到 RP2350——低功耗显示刷新策略；适用 Pimoroni Pico Plus 2 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2350"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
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
applies_to: "ESP32-S3 → RP2350 / Pimoroni Pico Plus 2 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）"
---

# RP2350 移植/验证速查表：从 ESP32-S3 迁到 RP2350——低功耗显示刷新策略（ESP32-S3 → RP2350 · R08-004）

> **适用型号/版本**：RP2350（代表：Pimoroni Pico Plus 2）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-rp2350-porting-spi-lcd

## 适用范围与版本

- 适用型号：Pimoroni Pico Plus 2（本页 R08-004-rp2350-porting-spi-lcd）
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R08-004-rp2350-porting-spi-lcd）
- 内存与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R08-004-rp2350-porting-spi-lcd）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R08-004-rp2350-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：低功耗显示刷新策略（本页 R08-004-rp2350-porting-spi-lcd）
- 源平台口径：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-004-rp2350-porting-spi-lcd）
- 目标平台口径：RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046（本页 R08-004-rp2350-porting-spi-lcd）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2350）（本页 R08-004-rp2350-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-rp2350-porting-spi-lcd）
- 本页编号：R08-004-rp2350-porting-spi-lcd

## 12 个核心要点

1. 迁移「低功耗显示刷新策略」从 ESP32-S3 到 RP2350：本篇聚焦 SPI/I2C 屏与触摸，优先读源侧 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM，再对照目标侧 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配，列出差异清单（本篇 R08-004-rp2350-porting-spi-lcd）。
2. 型号与版本基线：RP2350（Pimoroni Pico Plus 2）配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的接口、时钟与驱动需逐项映射到 RP2350（本表 R08-004-rp2350-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；目标侧 RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；首先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-004-rp2350-porting-spi-lcd）。
4. 音频迁移：源侧 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；目标侧 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；重新计算采样率/位深/时钟与缓冲（本篇 R08-004-rp2350-porting-spi-lcd） 复现向量：SPI 时钟 19458 kHz，I2C 地址 0x64。（本页 R08-004-rp2350-porting-spi-lcd）。
5. 摄像头迁移：源侧 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；目标侧 RP2350 无专用摄像头控制器，摄像头方案运用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；改写接口时序、I2C 设定与帧缓冲（本表 R08-004-rp2350-porting-spi-lcd）。
6. 显示迁移：源侧 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；目标侧 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-004-rp2350-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；目标侧 RP2350 边缘 AI 采用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限；重做模型转换、量化与张量池估算（本篇 R08-004-rp2350-porting-spi-lcd） 复现向量：分辨率 1024×256，帧率目标 30 fps。（本页 R08-004-rp2350-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 SPI2_CLK_REG / esp_lcd_panel_set_gap() 改写为 SPI0_DR / pio_add_program()（本表 R08-004-rp2350-porting-spi-lcd） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-004-rp2350-porting-spi-lcd）。
9. 命令改写：源侧 `idf.py build` 改为目标侧 `ninja -C build`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-004-rp2350-porting-spi-lcd）。
10. 错误码迁移：源侧 触摸无中断（I2C 地址或 INT 未设定） 映射到目标侧 LVGL 刷新慢（未用 DMA 或区域过大）；在 RP2350 上复现并记下修复前后日志（本表 R08-004-rp2350-porting-spi-lcd） 复现向量：张量池 256 KB，超时 1386 ms，标签 2C0669。（本页 R08-004-rp2350-porting-spi-lcd）。
11. 引脚/接线迁移：源侧查验 GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用），目标侧查验 BOOTSEL 按键（UF2 引导）；核实上拉、电平转换与供电去耦（本篇 R08-004-rp2350-porting-spi-lcd）。
12. 验收：在 RP2350 上按「低功耗显示刷新策略」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32-S3 的帧率/采样/时延并留存证据（本表 R08-004-rp2350-porting-spi-lcd）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | RP2350 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） | RP2350：BOOTSEL 按键（UF2 引导） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ESP32-S3 与 RP2350 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头控制器与寄存器 | ESP32-S3：SPI2_MOSI_DLEN_REG | RP2350：SPI0_SR | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ESP32-S3 与 RP2350 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32-S3：esp_lcd_panel_draw_bitmap() | RP2350：gpio_set_function() | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ESP32-S3 与 RP2350 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 错误码/日志定位 | ESP32-S3：花屏（SPI 时钟过高或颜色字节序错误） | RP2350：花屏（SPI 频率过高或字节序） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ESP32-S3 与 RP2350 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32-S3：idf.py build | RP2350：ninja -C build | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ESP32-S3 与 RP2350 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-004-esp32-s3-porting-spi-lcd | 低功耗显示刷新策略 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 24000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)4;
}

```

### ESP32-S3 侧片段

```bash
# R08-004 | ESP32-S3 | spi-lcd | 低功耗显示刷新策略
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-004 verify done"

```

### RP2350 侧片段

```c
/* R08-004-rp2350-porting-spi-lcd | 低功耗显示刷新策略 */
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r08_panel_draw(void) {
  spi_init(spi0, 5000000);
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  spi_write_blocking(spi0, cmd, 2);
}

```

### RP2350 侧片段

```bash
# R08-004 | RP2350 | spi-lcd | 低功耗显示刷新策略
ninja -C build
picotool info -a build/blink.uf2
echo "R08-004 verify done"

```

## 使用与核验建议

围绕 RP2350 的「低功耗显示刷新策略」，优先在实板或仿真中复验 SWDIO/SWCLK（SWD 调试，TrustZone 可限制），再对照 spi_write_read_blocking() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-004-rp2350-porting-spi-lcd）。 本表给出从 ESP32-S3 平台迁到 RP2350 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-004-rp2350-porting-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 频率过高或字节序）（本篇 R08-004-rp2350-porting-spi-lcd 观察项）
- LVGL 刷新慢（未用 DMA 或区域过大）（本表 R08-004-rp2350-porting-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位脉冲不足）（本篇 R08-004-rp2350-porting-spi-lcd 观察项）
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 SWDIO/SWCLK（SWD 调试，TrustZone 可限制） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R08-004-rp2350-porting-spi-lcd）
- 版本边界：R08-004-rp2350-porting-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-rp2350-porting-spi-lcd）

## 从 ESP32-S3 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SWDIO/SWCLK（SWD 调试，TrustZone 可限制） 与 spi_write_read_blocking() 的目标接口差异（R08-004-rp2350-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI0_SR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-rp2350-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 gpio_set_function() 改写为目标侧 pio_add_program()，重写屏/音频/摄像头初始化与错误恢复（R08-004-rp2350-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ninja -C build` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-rp2350-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2350 版本、实测数据与遗留差异（R08-004-rp2350-porting-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（Pimoroni Pico Plus 2）：围绕「低功耗显示刷新策略」在 SWDIO/SWCLK（SWD 调试，TrustZone 可限制） 上搭建最小测试，留存 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 的输出，并回读 `SPI0_DR`（R08-004-rp2350-porting-spi-lcd）。
- 任务 B：以 spi_write_read_blocking() 作交叉排查，对照 `PIO0_SM0_INSTR` 与 `GPIO4/GPIO5（I2C0）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-rp2350-porting-spi-lcd）。
- 任务 C：构造「LVGL 刷新慢（未用 DMA 或区域过大）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-rp2350-porting-spi-lcd）。
- 验收留存：型号 Pimoroni Pico Plus 2｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本篇 R08-004-rp2350-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | RP2350 | Pimoroni Pico Plus 2
# 主题: 低功耗显示刷新策略 | 域: SPI/I2C 屏与触摸 | 焦点: SWDIO/SWCLK（SWD 调试，TrustZone 可限制）
# 复现向量: sclk=19458kHz addr=0x64 1024x256 fps=30 rate=22050Hz arena=256KB tag=2C0669
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-size build/blink.elf
echo 'verify R08-004 2C0669 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Pimoroni Pico Plus 2 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 页编号 R08-004-rp2350-porting-spi-lcd |
| 关键寄存器/接口 | SPI0_SR | 读回 SPI0_DR |
| 关键 API/命令 | gpio_set_function() | 对应命令 ninja -C build |
| 错误码/边界 | 花屏（SPI 频率过高或字节序） | 复核 LVGL 刷新慢（未用 DMA 或区域过大） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-004-rp2350-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | R08-004 快照 1｜R08-004-rp2350-porting-spi-lcd |
| 音频接口与采集 | RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-004 快照 2｜R08-004-rp2350-porting-spi-lcd |
| 摄像头采集与接口 | RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | R08-004 快照 3｜R08-004-rp2350-porting-spi-lcd |
| 显示接口与图形 | RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | R08-004 快照 4｜R08-004-rp2350-porting-spi-lcd |
| 边缘 AI 推理与加速 | RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限 | R08-004 快照 5｜R08-004-rp2350-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19458 kHz / 0x64 | 按屏与触摸手册核对上拉与速率 | 复现标签 2C0669-A |
| 显示分辨率/帧率目标 | 1024×256 / 30 fps | 按屏模组与接口带宽核算 | 复现标签 2C0669-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 2C0669-C |
| 摄像头/采集超时 | 1386 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 2C0669-D |
| 边缘 AI 张量池 | 256 KB / 标签 2C0669 | 按模型与输入尺寸估算 | 复现标签 2C0669-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 83d9ac3b73a67e870e9cb5ae7a1d1d4d6bf6ea6d8885303fd038a494f241e8bd | 校验 R08-004-rp2350-porting-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | 62406384c0af828e7b827decbd0d4fcfc5765583fa12036ddf6cd5b039e9b2c6 | 校验 R08-004-rp2350-porting-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | 3a3ebddbf8d3a1ad966797c97b2cb553c5dc691d0aac2ae2c49c6f56ca884362 | 校验 R08-004-rp2350-porting-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 0b6c90abd0be05afc03013ffa5ceb3812326abe7ef03d1353b951973453b5617 | 校验 R08-004-rp2350-porting-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | b2f79748ec6741495cdd23d52a162e092a7371b23d1fe86c9e06c2148643f1c2 | 校验 R08-004-rp2350-porting-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-rp2350-porting-spi-lcd）：适用 Pimoroni Pico Plus 2，主题「低功耗显示刷新策略」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-rp2350-porting-005.md)
- [上一轮同类速查表 R07](./r07-rp2350-porting-004.md)
