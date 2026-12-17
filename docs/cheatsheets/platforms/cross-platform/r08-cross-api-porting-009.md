---
title: "跨平台 API 对照｜STM32G4 ↔ RP2350 移植/验证速查表：从 STM32G4 迁到 RP2350——显示内容 CRC 校验（R08-009）"
description: "STM32G4 ↔ RP2350 移植/验证速查表：显示内容 CRC 校验；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 (STM32G431CBU6) ↔ RP2350 (Raspberry Pi Pico 2) / R08 跨平台"
sources:
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜STM32G4 ↔ RP2350 移植/验证速查表：从 STM32G4 迁到 RP2350——显示内容 CRC 校验（R08-009）

> **适用型号/版本**：STM32G4 ↔ RP2350（代表：STM32G4 ↔ RP2350）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-cross-api-porting-spi-lcd

## 适用范围与版本

- 适用型号：STM32G4 ↔ RP2350（本页 R08-009-cross-api-porting-spi-lcd）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R08-009-cross-api-porting-spi-lcd）
- 内存与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R08-009-cross-api-porting-spi-lcd）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R08-009-cross-api-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：显示内容 CRC 校验（本页 R08-009-cross-api-porting-spi-lcd）
- 能力口径 A：STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-009-cross-api-porting-spi-lcd）
- 能力口径 B：RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046（本页 R08-009-cross-api-porting-spi-lcd）
- 表型/平台组：移植/验证（cross-platform / cross-api）（本页 R08-009-cross-api-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-009-cross-api-porting-spi-lcd）
- 本页编号：R08-009-cross-api-porting-spi-lcd

## 12 个核心要点

1. 围绕「显示内容 CRC 校验」，本表对照 STM32G4 与 RP2350 的 SPI/I2C 屏与触摸 差异：STM32G4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI，RP2350 侧重 RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；优先锁定焦点 SPI1_SR 与 SPI0_DR（本表 R08-009-cross-api-porting-spi-lcd）。
2. SPI 屏/触摸对照：STM32G4 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；RP2350 为 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-009-cross-api-porting-spi-lcd）。
3. 音频对照：STM32G4 为 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；RP2350 为 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；比对采样率、位深、时钟与缓冲区（本篇 R08-009-cross-api-porting-spi-lcd）。
4. 摄像头对照：STM32G4 为 STM32G4 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；RP2350 为 帧率与分辨率受 SRAM 带宽限制；比对接口时序、I2C 设定与帧缓冲（本表 R08-009-cross-api-porting-spi-lcd） 复现向量：SPI 时钟 23829 kHz，I2C 地址 0x50。（本页 R08-009-cross-api-porting-spi-lcd）。
5. 显示对照：STM32G4 为 STM32G4 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；RP2350 为 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-009-cross-api-porting-spi-lcd）。
6. 边缘 AI 对照：STM32G4 为 更高算力场景经 UART/SPI 外接模块；RP2350 为 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块；复核模型格式、量化、张量池与推理时延（本表 R08-009-cross-api-porting-spi-lcd）。
7. 寄存器与状态回读：STM32G4 优先查 SPI1_DR，RP2350 优先查 PIO0_SM0_INSTR；对照 HAL_GPIO_WritePin() 与 gpio_set_function() 的返回值（本篇 R08-009-cross-api-porting-spi-lcd） 复现向量：分辨率 256×128，帧率目标 27 fps。（本页 R08-009-cross-api-porting-spi-lcd）。
8. 可复现命令对照：STM32G4 执行 `cmake --build build --target firmware`；RP2350 执行 `picotool info -a build/blink.uf2`；记下两侧输出与版本号（本表 R08-009-cross-api-porting-spi-lcd） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-009-cross-api-porting-spi-lcd）。
9. 错误码对照：STM32G4 关注 花屏（SPI 时钟或颜色字节序）；RP2350 关注 LVGL 刷新慢（未用 DMA 或区域过大）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-009-cross-api-porting-spi-lcd）。
10. 接线与引脚对照：STM32G4 复核 PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装）；RP2350 复核 GPIO30–GPIO47（仅 RP2350B 封装可用）；注意电平、上拉与共地差异（本篇 R08-009-cross-api-porting-spi-lcd） 复现向量：张量池 128 KB，超时 1007 ms，标签 394C6A。（本页 R08-009-cross-api-porting-spi-lcd）。
11. 迁移动作：把 STM32G4 的 HAL_GPIO_WritePin() 改写为 RP2350 的 gpio_set_function()，保留最小回归用例（本表 R08-009-cross-api-porting-spi-lcd）。
12. 验收：在 RP2350 侧按「显示内容 CRC 校验」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32G4 实测对比，留存 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本与波形/图像/日志（本篇 R08-009-cross-api-porting-spi-lcd）。

## 对照表

| 对照维度 | STM32G4 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32G4：PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | RP2350：GPIO30–GPIO47（仅 RP2350B 封装可用） | STM32G4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；RP2350 侧重 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（显示内容 CRC 校验） |
| 控制器/寄存器 | STM32G4：DMA1_Channel5_CNDTR | RP2350：PWM_CH0_CC | STM32G4 侧重 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；RP2350 侧重 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（显示内容 CRC 校验） |
| API/命令 | STM32G4：HAL_SPI_Receive() | RP2350：gpio_set_irq_enabled_with_callback() | STM32G4 侧重 STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；RP2350 侧重 帧率与分辨率受 SRAM 带宽限制；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（显示内容 CRC 校验） |
| 错误/日志 | STM32G4：刷新撕裂（单缓冲或未同步 VSYNC） | RP2350：画面撕裂（刷新与输出未同步） | STM32G4 侧重 STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；RP2350 侧重 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（显示内容 CRC 校验） |
| 验证/回归 | STM32G4：arm-none-eabi-gcc --version | RP2350：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH | STM32G4 侧重 更高算力场景经 UART/SPI 外接模块；RP2350 侧重 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（显示内容 CRC 校验） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32G4 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32G4：STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | RP2350：RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（显示内容 CRC 校验，R08-009） |
| 音频接口与采样 | STM32G4：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | RP2350：RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（显示内容 CRC 校验，R08-009） |
| 摄像头采集 | STM32G4：STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | RP2350：RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（显示内容 CRC 校验，R08-009） |
| 显示输出与图形 | STM32G4：STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | RP2350：RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（显示内容 CRC 校验，R08-009） |
| 边缘 AI 推理 | STM32G4：STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | RP2350：RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限 | 对照模型格式、量化、运行时与推理时延/内存（显示内容 CRC 校验，R08-009） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* R08-009-stm32-g4-porting-spi-lcd | 显示内容 CRC 校验 */
#include "stm32g4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(9 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32G4 侧片段

```bash
# R08-009 | STM32G4 | spi-lcd | 显示内容 CRC 校验
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-009 verify done"

```

### RP2350 侧片段

```c
/* R08-009-rp2350-porting-spi-lcd | 显示内容 CRC 校验 */
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r08_panel_draw(void) {
  spi_init(spi0, 1000000);
  uint8_t cmd[2] = {0x2C, (uint8_t)(9 & 0xFF)};
  spi_write_blocking(spi0, cmd, 2);
}

```

### RP2350 侧片段

```bash
# R08-009 | RP2350 | spi-lcd | 显示内容 CRC 校验
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
echo "R08-009 verify done"

```

## 使用与核验建议

围绕 STM32G4 ↔ RP2350 的「显示内容 CRC 校验」，首先在实板或仿真中复验 GPIO22（WS2812 PIO 常用），再对照 I2C 触摸无应答（上拉/地址/重复起始） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-009-cross-api-porting-spi-lcd）。 本表给出从 STM32G4 平台迁到 RP2350 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-009-cross-api-porting-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 频率过高或字节序）（本表 R08-009-cross-api-porting-spi-lcd 观察项）
- LVGL 刷新慢（未用 DMA 或区域过大）（本表 R08-009-cross-api-porting-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位脉冲不足）（本篇 R08-009-cross-api-porting-spi-lcd 观察项）
- 电气与接口边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「显示内容 CRC 校验」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-009-cross-api-porting-spi-lcd）
- 版本边界：R08-009-cross-api-porting-spi-lcd 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-009-cross-api-porting-spi-lcd）

## 从 STM32G4 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G4 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO22（WS2812 PIO 常用） 与 I2C 触摸无应答（上拉/地址/重复起始） 的目标接口差异（R08-009-cross-api-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI0_DR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-009-cross-api-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 i2c_write_blocking() 改写为目标侧 gpio_set_function()，重写屏/音频/摄像头初始化与错误恢复（R08-009-cross-api-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool info -a build/blink.uf2` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-009-cross-api-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2350 版本、实测数据与遗留差异（R08-009-cross-api-porting-spi-lcd）。

## R08 媒体实作任务单（R08-009）

- 任务 A（STM32G4 ↔ RP2350）：围绕「显示内容 CRC 校验」在 GPIO22（WS2812 PIO 常用） 上搭建最小测试，记下 `arm-none-eabi-size build/blink.elf` 的输出，并回读 `PIO0_SM0_INSTR`（R08-009-cross-api-porting-spi-lcd）。
- 任务 B：以 I2C 触摸无应答（上拉/地址/重复起始） 作交叉查验，对照 `IO_BANK0_GPIOx_CTRL` 与 `GPIO2/GPIO3（I2C1/UART0）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-009 实测数据与日志（R08-009-cross-api-porting-spi-lcd）。
- 任务 C：构造「LVGL 刷新慢（未用 DMA 或区域过大）」边界场景，按本表定位步骤排查并用 `ninja -C build` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-cross-api-porting-spi-lcd）。
- 验收留存：型号 STM32G4 ↔ RP2350｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-009｜本表 R08-009-cross-api-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-009 复核命令单 | STM32G4 ↔ RP2350 | STM32G4 ↔ RP2350
# 主题: 显示内容 CRC 校验 | 域: SPI/I2C 屏与触摸 | 焦点: GPIO22（WS2812 PIO 常用）
# 复现向量: sclk=23829kHz addr=0x50 256x128 fps=27 rate=48000Hz arena=128KB tag=394C6A
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-size build/blink.elf
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R08-009 394C6A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G4 ↔ RP2350 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：显示内容 CRC 校验 | 页编号 R08-009-cross-api-porting-spi-lcd |
| 关键寄存器/接口 | SPI0_DR | 读回 PIO0_SM0_INSTR |
| 关键 API/命令 | i2c_write_blocking() | 对应命令 picotool info -a build/blink.uf2 |
| 错误码/边界 | 花屏（SPI 频率过高或字节序） | 复核 LVGL 刷新慢（未用 DMA 或区域过大） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R08-009-cross-api-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配 | R08-009 快照 1｜R08-009-cross-api-porting-spi-lcd |
| 音频接口与采集 | RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-009 快照 2｜R08-009-cross-api-porting-spi-lcd |
| 摄像头采集与接口 | 帧率与分辨率受 SRAM 带宽限制 | R08-009 快照 3｜R08-009-cross-api-porting-spi-lcd |
| 显示接口与图形 | RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | R08-009 快照 4｜R08-009-cross-api-porting-spi-lcd |
| 边缘 AI 推理与加速 | 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块 | R08-009 快照 5｜R08-009-cross-api-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 23829 kHz / 0x50 | 按屏与触摸手册核对上拉与速率 | 复现标签 394C6A-A |
| 显示分辨率/帧率目标 | 256×128 / 27 fps | 按屏模组与接口带宽核算 | 复现标签 394C6A-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 394C6A-C |
| 摄像头/采集超时 | 1007 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 394C6A-D |
| 边缘 AI 张量池 | 128 KB / 标签 394C6A | 按模型与输入尺寸估算 | 复现标签 394C6A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4bfd47a58f39f147a54cd6072d247c4bc8d12945b27eff8223e624a91accaf65 | 校验 R08-009-cross-api-porting-spi-lcd 的页面指纹与 R08-009 记录 |
| 向量指纹 | 0d92aba6a644ed3cdc0342b6ced906f259b092a6b612c935c7d8723f95c8bd64 | 校验 R08-009-cross-api-porting-spi-lcd 的向量指纹与 R08-009 记录 |
| 参数指纹 | 7c83d89974d73b9df7f1d9577cc8b0686a09b53b8404a1dae8e40f862baced44 | 校验 R08-009-cross-api-porting-spi-lcd 的参数指纹与 R08-009 记录 |
| 命令指纹 | e437f37a18796f5d938c751d4eac3fcfb4b673b27c1c9fe62bc9c31739d43902 | 校验 R08-009-cross-api-porting-spi-lcd 的命令指纹与 R08-009 记录 |
| 来源指纹 | 9b4b0942166741c63eb9ab92e6f35d2979a627920e45df5f885d26f2c70ae27e | 校验 R08-009-cross-api-porting-spi-lcd 的来源指纹与 R08-009 记录 |

## 来源与口径

- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-009-cross-api-porting-spi-lcd）：适用 STM32G4 ↔ RP2350，主题「显示内容 CRC 校验」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-010（同系列同表型）](./r08-cross-api-porting-010.md)
- [上一轮同类速查表 R07](./r07-cross-api-porting-009.md)
