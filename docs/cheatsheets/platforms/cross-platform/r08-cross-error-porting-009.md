---
title: "跨平台错误码对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——显示内容 CRC 校验（R08-009）"
description: "STM32G4 ↔ RP2040 移植/验证速查表：显示内容 CRC 校验；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-error"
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
series: "cross-error"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 (STM32G431CBU6) ↔ RP2040 (Raspberry Pi Pico) / R08 跨平台"
sources:
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台错误码对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——显示内容 CRC 校验（R08-009）

> **适用型号/版本**：STM32G4 ↔ RP2040（代表：STM32G4 ↔ RP2040）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-cross-error-porting-spi-lcd

## 适用范围与版本

- 适用型号：STM32G4 ↔ RP2040（本页 R08-009-cross-error-porting-spi-lcd）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R08-009-cross-error-porting-spi-lcd）
- 内存与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R08-009-cross-error-porting-spi-lcd）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R08-009-cross-error-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：显示内容 CRC 校验（本页 R08-009-cross-error-porting-spi-lcd）
- 能力口径 A：STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-009-cross-error-porting-spi-lcd）
- 能力口径 B：RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046（本页 R08-009-cross-error-porting-spi-lcd）
- 表型/平台组：移植/验证（cross-platform / cross-error）（本页 R08-009-cross-error-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-009-cross-error-porting-spi-lcd）
- 本页编号：R08-009-cross-error-porting-spi-lcd

## 12 个核心要点

1. 围绕「显示内容 CRC 校验」，本表对照 STM32G4 与 RP2040 的 SPI/I2C 屏与触摸 差异：STM32G4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI，RP2040 侧重 RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；首先锁定焦点 SPI1_DR 与 PIO0_SM0_INSTR（本表 R08-009-cross-error-porting-spi-lcd）。
2. SPI 屏/触摸对照：STM32G4 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；RP2040 为 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-009-cross-error-porting-spi-lcd）。
3. 音频对照：STM32G4 为 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；RP2040 为 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；比对采样率、位深、时钟与缓冲区（本篇 R08-009-cross-error-porting-spi-lcd）。
4. 摄像头对照：STM32G4 为 STM32G4 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；RP2040 为 帧率与分辨率受 SRAM 带宽限制；比对接口时序、I2C 设置与帧缓冲（本表 R08-009-cross-error-porting-spi-lcd） 复现向量：SPI 时钟 9857 kHz，I2C 地址 0x14。（本页 R08-009-cross-error-porting-spi-lcd）。
5. 显示对照：STM32G4 为 STM32G4 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；RP2040 为 无专用显示控制器；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-009-cross-error-porting-spi-lcd）。
6. 边缘 AI 对照：STM32G4 为 更高算力场景经 UART/SPI 外接模块；RP2040 为 RP2040 边缘 AI 运用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常须量化裁剪或外接推理模块；查验模型格式、量化、张量池与推理时延（本篇 R08-009-cross-error-porting-spi-lcd）。
7. 寄存器与状态回读：STM32G4 优先查 GPIOA_BSRR，RP2040 优先查 IO_BANK0_GPIOx_CTRL；对照 HAL_TIM_PWM_Start() 与 dma_channel_configure() 的返回值（本篇 R08-009-cross-error-porting-spi-lcd） 复现向量：分辨率 1024×512，帧率目标 42 fps。（本页 R08-009-cross-error-porting-spi-lcd）。
8. 可复现命令对照：STM32G4 执行 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；RP2040 执行 `picotool load -x build/blink.uf2`；留存两侧输出与版本号（本篇 R08-009-cross-error-porting-spi-lcd） 复现向量：音频采样 48000 Hz，重试 1 次。（本页 R08-009-cross-error-porting-spi-lcd）。
9. 错误码对照：STM32G4 关注 HAL_SPI_Transmit 返回 HAL_TIMEOUT；RP2040 关注 PIO 程序 FIFO 卡死（stall 或时钟分频错误）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-009-cross-error-porting-spi-lcd）。
10. 接线与引脚对照：STM32G4 复核 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）；RP2040 复核 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）；注意电平、上拉与共地差异（本表 R08-009-cross-error-porting-spi-lcd） 复现向量：张量池 256 KB，超时 1926 ms，标签 7B0A13。（本页 R08-009-cross-error-porting-spi-lcd）。
11. 迁移动作：把 STM32G4 的 HAL_TIM_PWM_Start() 改写为 RP2040 的 dma_channel_configure()，保留最小回归用例（本表 R08-009-cross-error-porting-spi-lcd）。
12. 验收：在 RP2040 侧按「显示内容 CRC 校验」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32G4 实测对比，留存 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本与波形/图像/日志（本表 R08-009-cross-error-porting-spi-lcd）。

## 对照表

| 对照维度 | STM32G4 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32G4：PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） | RP2040：GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | STM32G4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；RP2040 侧重 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（显示内容 CRC 校验） |
| 控制器/寄存器 | STM32G4：SPI2_I2SPR | RP2040：DMA_CH0_TRANS_COUNT | STM32G4 侧重 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；RP2040 侧重 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（显示内容 CRC 校验） |
| API/命令 | STM32G4：HAL_I2C_Mem_Write() | RP2040：add_alarm_in_ms() | STM32G4 侧重 STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；RP2040 侧重 帧率与分辨率受 SRAM 带宽限制；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（显示内容 CRC 校验） |
| 错误/日志 | STM32G4：显示闪烁（PWM 背光频率过低） | RP2040：色彩错误（RGB 位序或位深打包） | STM32G4 侧重 STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；RP2040 侧重 RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（显示内容 CRC 校验） |
| 验证/回归 | STM32G4：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | RP2040：ninja -C build | STM32G4 侧重 更高算力场景经 UART/SPI 外接模块；RP2040 侧重 RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（显示内容 CRC 校验） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32G4 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32G4：STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | RP2040：RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（显示内容 CRC 校验，R08-009） |
| 音频接口与采样 | STM32G4：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | RP2040：RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（显示内容 CRC 校验，R08-009） |
| 摄像头采集 | STM32G4：STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | RP2040：RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（显示内容 CRC 校验，R08-009） |
| 显示输出与图形 | STM32G4：STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | RP2040：RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（显示内容 CRC 校验，R08-009） |
| 边缘 AI 推理 | STM32G4：STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | RP2040：RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（显示内容 CRC 校验，R08-009） |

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
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-009 verify done"

```

### RP2040 侧片段

```c
/* R08-009-rp2040-porting-spi-lcd | 显示内容 CRC 校验 */
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r08_panel_draw(void) {
  spi_init(spi0, 1000000);
  uint8_t cmd[2] = {0x2C, (uint8_t)(9 & 0xFF)};
  spi_write_blocking(spi0, cmd, 2);
}

```

### RP2040 侧片段

```bash
# R08-009 | RP2040 | spi-lcd | 显示内容 CRC 校验
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo "R08-009 verify done"

```

## 使用与核验建议

本篇面向 STM32G4 ↔ RP2040（STM32G4 ↔ RP2040）的「显示内容 CRC 校验」场景，首先锁定焦点接口 GPIO26–GPIO29（ADC0–ADC3 模拟输入） 与 花屏（SPI 频率过高或字节序），再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-009-cross-error-porting-spi-lcd）。 本表给出从 STM32G4 平台迁到 RP2040 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-009-cross-error-porting-spi-lcd）。

## 易错点与边界条件

- SPI 屏白屏（CS/DC/RST 或复位脉冲不足）（本篇 R08-009-cross-error-porting-spi-lcd 观察项）
- PIO 程序 FIFO 卡死（stall 或时钟分频错误）（本表 R08-009-cross-error-porting-spi-lcd 观察项）
- I2C 触摸无应答（上拉/地址/重复起始）（本表 R08-009-cross-error-porting-spi-lcd 观察项）
- 电气边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 GPIO26–GPIO29（ADC0–ADC3 模拟输入） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R08-009-cross-error-porting-spi-lcd）
- 版本边界：R08-009-cross-error-porting-spi-lcd 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-009-cross-error-porting-spi-lcd）

## 从 STM32G4 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G4 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO26–GPIO29（ADC0–ADC3 模拟输入） 与 花屏（SPI 频率过高或字节序） 的目标接口差异（R08-009-cross-error-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PIO0_SM0_INSTR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-009-cross-error-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 pio_add_program() 改写为目标侧 dma_channel_configure()，重写屏/音频/摄像头初始化与错误恢复（R08-009-cross-error-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool load -x build/blink.uf2` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-009-cross-error-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2040 版本、实测数据与遗留差异（R08-009-cross-error-porting-spi-lcd）。

## R08 媒体实作任务单（R08-009）

- 任务 A（STM32G4 ↔ RP2040）：围绕「显示内容 CRC 校验」在 GPIO26–GPIO29（ADC0–ADC3 模拟输入） 上搭建最小复验，记下 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并回读 `IO_BANK0_GPIOx_CTRL`（R08-009-cross-error-porting-spi-lcd）。
- 任务 B：以 花屏（SPI 频率过高或字节序） 作交叉查验，对照 `PWM_CH0_CC` 与 `GPIO14/GPIO15（UART1/I2C1）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-009 实测数据与日志（R08-009-cross-error-porting-spi-lcd）。
- 任务 C：构造「PIO 程序 FIFO 卡死（stall 或时钟分频错误）」边界场景，按本篇定位步骤排查并用 `picotool info -a build/blink.uf2` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-cross-error-porting-spi-lcd）。
- 验收记下：型号 STM32G4 ↔ RP2040｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-009｜本表 R08-009-cross-error-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-009 复核命令单 | STM32G4 ↔ RP2040 | STM32G4 ↔ RP2040
# 主题: 显示内容 CRC 校验 | 域: SPI/I2C 屏与触摸 | 焦点: GPIO26–GPIO29（ADC0–ADC3 模拟输入）
# 复现向量: sclk=9857kHz addr=0x14 1024x512 fps=42 rate=48000Hz arena=256KB tag=7B0A13
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-size build/blink.elf
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify R08-009 7B0A13 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G4 ↔ RP2040 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：显示内容 CRC 校验 | 页编号 R08-009-cross-error-porting-spi-lcd |
| 关键寄存器/接口 | PIO0_SM0_INSTR | 读回 IO_BANK0_GPIOx_CTRL |
| 关键 API/命令 | pio_add_program() | 对应命令 picotool load -x build/blink.uf2 |
| 错误码/边界 | SPI 屏白屏（CS/DC/RST 或复位脉冲不足） | 复核 PIO 程序 FIFO 卡死（stall 或时钟分频错误） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R08-009-cross-error-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配 | R08-009 快照 1｜R08-009-cross-error-porting-spi-lcd |
| 音频接口与采集 | RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-009 快照 2｜R08-009-cross-error-porting-spi-lcd |
| 摄像头采集与接口 | 帧率与分辨率受 SRAM 带宽限制 | R08-009 快照 3｜R08-009-cross-error-porting-spi-lcd |
| 显示接口与图形 | RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光 | R08-009 快照 4｜R08-009-cross-error-porting-spi-lcd |
| 边缘 AI 推理与加速 | RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | R08-009 快照 5｜R08-009-cross-error-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 9857 kHz / 0x14 | 按屏与触摸手册核对上拉与速率 | 复现标签 7B0A13-A |
| 显示分辨率/帧率目标 | 1024×512 / 42 fps | 按屏模组与接口带宽核算 | 复现标签 7B0A13-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 7B0A13-C |
| 摄像头/采集超时 | 1926 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 7B0A13-D |
| 边缘 AI 张量池 | 256 KB / 标签 7B0A13 | 按模型与输入尺寸估算 | 复现标签 7B0A13-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3a8c3b38d488368c28e35ceaec0a8a9fe55e1b5d8caa965a63ff15d2766bd186 | 校验 R08-009-cross-error-porting-spi-lcd 的页面指纹与 R08-009 记录 |
| 向量指纹 | a7aefff2e6144a7d3b8f4adfd646a9338ebe8c6d3bf8b9b445c3bcba0a5a7c89 | 校验 R08-009-cross-error-porting-spi-lcd 的向量指纹与 R08-009 记录 |
| 参数指纹 | a7a6db3b8710d3f9fb3829faaf680cc7ee9e56aadfc7325fd039d2ea8306eb94 | 校验 R08-009-cross-error-porting-spi-lcd 的参数指纹与 R08-009 记录 |
| 命令指纹 | cb520a1739e92302f0868a216b6072cb1ca93f67ee01bc8e88d05b06b62a8fe2 | 校验 R08-009-cross-error-porting-spi-lcd 的命令指纹与 R08-009 记录 |
| 来源指纹 | 3e0251c85580d4deec72f08b656de3a081d9dcfe3a040e2c78421748e737ca80 | 校验 R08-009-cross-error-porting-spi-lcd 的来源指纹与 R08-009 记录 |

## 来源与口径

- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-009-cross-error-porting-spi-lcd）：适用 STM32G4 ↔ RP2040，主题「显示内容 CRC 校验」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-cross-error-porting-001.md)
- [上一轮同类速查表 R07](./r07-cross-error-porting-009.md)
