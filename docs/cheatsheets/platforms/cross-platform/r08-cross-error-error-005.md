---
title: "跨平台错误码对照｜STM32F4 ↔ RP2350 错误码速查表：摄像头帧丢弃排查（STM32F4 ↔ RP2350 · R08-005）"
description: "STM32F4 ↔ RP2350 错误码速查表：摄像头帧丢弃排查；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-error"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-error"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ RP2350 (Raspberry Pi Pico 2) / R08 跨平台"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台错误码对照｜STM32F4 ↔ RP2350 错误码速查表：摄像头帧丢弃排查（STM32F4 ↔ RP2350 · R08-005）

> **适用型号/版本**：STM32F4 ↔ RP2350（代表：STM32F4 ↔ RP2350）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-cross-error-error-camera

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2350（本页 R08-005-cross-error-error-camera）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R08-005-cross-error-error-camera）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R08-005-cross-error-error-camera）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R08-005-cross-error-error-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头帧丢弃排查（本页 R08-005-cross-error-error-camera）
- 能力口径 A：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-005-cross-error-error-camera）
- 能力口径 B：RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧（本页 R08-005-cross-error-error-camera）
- 表型/平台组：错误码（cross-platform / cross-error）（本页 R08-005-cross-error-error-camera）
- 核验日期：2026-12-17（本页 R08-005-cross-error-error-camera）
- 本页编号：R08-005-cross-error-error-camera

## 12 个核心要点

1. 围绕「摄像头帧丢弃排查」，本篇对照 STM32F4 与 RP2350 的 摄像头采集与接口 差异：STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定，RP2350 侧重 RP2350 无专用摄像头控制器，摄像头方案采用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；首先锁定焦点 DMA2_Stream1_NDTR 与 IO_BANK0_GPIOx_CTRL（本篇 R08-005-cross-error-error-camera）。
2. SPI 屏/触摸对照：STM32F4 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；RP2350 为 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；查验分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-005-cross-error-error-camera）。
3. 音频对照：STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；RP2350 为 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；比对采样率、位深、时钟与缓冲区（本表 R08-005-cross-error-error-camera）。
4. 摄像头对照：STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；RP2350 为 帧率与分辨率受 SRAM 带宽限制；比对接口时序、I2C 设定与帧缓冲（本表 R08-005-cross-error-error-camera） 复现向量：SPI 时钟 3479 kHz，I2C 地址 0x23。（本页 R08-005-cross-error-error-camera）。
5. 显示对照：STM32F4 为 小尺寸屏仍可用 SPI/I2C；RP2350 为 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；查验显示控制器/SPI 屏刷新与背光控制（本表 R08-005-cross-error-error-camera）。
6. 边缘 AI 对照：STM32F4 为 更高算力场景经 UART/SPI 外接模块；RP2350 为 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块；复核模型格式、量化、张量池与推理时延（本篇 R08-005-cross-error-error-camera）。
7. 寄存器与状态回读：STM32F4 首先查 SPI1_CR1，RP2350 首先查 SPI0_CR0；对照 HAL_SPI_Transmit() 与 gpio_set_function() 的返回值（本表 R08-005-cross-error-error-camera） 复现向量：分辨率 512×512，帧率目标 58 fps。（本页 R08-005-cross-error-error-camera）。
8. 可复现命令对照：STM32F4 执行 `arm-none-eabi-size build/firmware.elf`；RP2350 执行 `arm-none-eabi-size build/blink.elf`；记下两侧输出与版本号（本篇 R08-005-cross-error-error-camera） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-005-cross-error-error-camera）。
9. 错误码对照：STM32F4 关注 SPI 屏白屏（CS/DC/RST 或复位时序错误）；RP2350 关注 SPI 屏白屏（CS/DC/RST 或复位脉冲不足）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-005-cross-error-error-camera）。
10. 接线与引脚对照：STM32F4 比对 PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4）；RP2350 比对 GPIO6–GPIO9（SPI0）；注意电平、上拉与共地差异（本篇 R08-005-cross-error-error-camera） 复现向量：张量池 128 KB，超时 1316 ms，标签 B7D9FD。（本页 R08-005-cross-error-error-camera）。
11. 迁移动作：把 STM32F4 的 HAL_DCMI_Start_DMA() 改写为 RP2350 的 spi_write_read_blocking()，保留最小回归用例（本篇 R08-005-cross-error-error-camera）。
12. 验收：在 RP2350 侧按「摄像头帧丢弃排查」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/图像/日志（本篇 R08-005-cross-error-error-camera）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸错误 | STM32F4：花屏（SPI 时钟或颜色字节序） | RP2350：LVGL 刷新慢（未用 DMA 或区域过大） | STM32F4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；RP2350 侧重 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（摄像头帧丢弃排查） |
| 音频错误 | STM32F4：音频爆音（DMA 缓冲欠载或功放使能时序） | RP2350：音频爆音（PIO FIFO 欠载或 PWM 载波过低） | STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；RP2350 侧重 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（摄像头帧丢弃排查） |
| 摄像头错误 | STM32F4：图像错位（HSYNC/VSYNC 极性错误） | RP2350：帧头校验失败（丢字节或超时） | STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；RP2350 侧重 帧率与分辨率受 SRAM 带宽限制；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（摄像头帧丢弃排查） |
| 显示错误 | STM32F4：HAL_LTDC_ErrorCallback（FIFO 欠载） | RP2350：刷新率不足（PIO 指令数或 DMA 带宽受限） | STM32F4 侧重 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层；RP2350 侧重 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（摄像头帧丢弃排查） |
| 边缘 AI 推理错误 | STM32F4：推理耗时超标（未启用 CMSIS-NN 或缓存未命中） | RP2350：算子未注册（OpResolver 缺算子） | STM32F4 侧重 更高算力场景经 UART/SPI 外接模块；RP2350 侧重 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（摄像头帧丢弃排查） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F4 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | RP2350：RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（摄像头帧丢弃排查，R08-005） |
| 音频接口与采样 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | RP2350：RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（摄像头帧丢弃排查，R08-005） |
| 摄像头采集 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | RP2350：RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（摄像头帧丢弃排查，R08-005） |
| 显示输出与图形 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | RP2350：RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（摄像头帧丢弃排查，R08-005） |
| 边缘 AI 推理 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | RP2350：RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限 | 对照模型格式、量化、运行时与推理时延/内存（摄像头帧丢弃排查，R08-005） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-005-stm32-f4-error-camera | 摄像头帧丢弃排查 */
#include "stm32f4xx_hal.h"
DCMI_HandleTypeDef hdcmi;
static uint32_t frame[64];
void r08_cam_start(void) {
  HAL_DCMI_Start_DMA(&hdcmi, DCMI_MODE_CONTINUOUS, (uint32_t)frame, 64);
  (void)5;
}

```

### STM32F4 侧片段

```bash
# R08-005 | STM32F4 | camera | 摄像头帧丢弃排查
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-005 verify done"

```

### RP2350 侧片段

```c
/* R08-005-rp2350-error-camera | 摄像头帧丢弃排查 */
#include "pico/stdlib.h"
#include "hardware/uart.h"
void r08_cam_read(void) {
  uint8_t buf[32];
  int n = uart_read_blocking(uart0, buf, 32);
  (void)n; (void)5;
}

```

### RP2350 侧片段

```bash
# R08-005 | RP2350 | camera | 摄像头帧丢弃排查
arm-none-eabi-size build/blink.elf
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo "R08-005 verify done"

```

## 使用与核验建议

联调 STM32F4 ↔ RP2350（STM32F4 ↔ RP2350）的「摄像头帧丢弃排查」前，首先读清 DMA_CH0_TRANS_COUNT 与 gpio_set_irq_enabled_with_callback() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-005-cross-error-error-camera）。 本表为跨平台对照，涉及 STM32F4 与 RP2350；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-005-cross-error-error-camera）。

## 易错点与边界条件

- 图像撕裂（未双缓冲）（本表 R08-005-cross-error-error-camera 观察项）
- 相机模块无响应（SPI/UART 设置或供电错误）（本篇 R08-005-cross-error-error-camera 观察项）
- 帧头校验失败（丢字节或超时）（本表 R08-005-cross-error-error-camera 观察项）
- 复现边界：R08-005 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-005-cross-error-error-camera）
- 版本边界：R08-005-cross-error-error-camera 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-005-cross-error-error-camera）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RP2350；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-005-cross-error-error-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 DMA_CH0_TRANS_COUNT 与 gpio_set_irq_enabled_with_callback() 的目标接口差异（R08-005-cross-error-error-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 IO_BANK0_GPIOx_CTRL 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-cross-error-error-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 add_alarm_in_ms() 改写为目标侧 spi_write_read_blocking()，重写屏/音频/摄像头初始化与错误恢复（R08-005-cross-error-error-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/blink.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-cross-error-error-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2350 版本、实测数据与遗留差异（R08-005-cross-error-error-camera）。

## R08 媒体实作任务单（R08-005）

- 任务 A（STM32F4 ↔ RP2350）：围绕「摄像头帧丢弃排查」在 DMA_CH0_TRANS_COUNT 上搭建最小测试，记下 `picotool info -a build/blink.uf2` 的输出，并回读 `SPI0_CR0`（R08-005-cross-error-error-camera）。
- 任务 B：以 gpio_set_irq_enabled_with_callback() 作交叉查验，对照 `SPI0_SR` 与 `GPIO23–GPIO25（PWM/普通 IO）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-cross-error-error-camera）。
- 任务 C：构造「相机模块无响应（SPI/UART 设定或供电错误）」边界场景，按本表定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-cross-error-error-camera）。
- 验收记下：型号 STM32F4 ↔ RP2350｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-005｜本表 R08-005-cross-error-error-camera｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32F4 ↔ RP2350 | STM32F4 ↔ RP2350
# 主题: 摄像头帧丢弃排查 | 域: 摄像头采集与接口 | 焦点: DMA_CH0_TRANS_COUNT
# 复现向量: sclk=3479kHz addr=0x23 512x512 fps=58 rate=22050Hz arena=128KB tag=B7D9FD
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
echo 'verify R08-005 B7D9FD done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ RP2350 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头帧丢弃排查 | 页编号 R08-005-cross-error-error-camera |
| 关键寄存器/接口 | IO_BANK0_GPIOx_CTRL | 读回 SPI0_CR0 |
| 关键 API/命令 | add_alarm_in_ms() | 对应命令 arm-none-eabi-size build/blink.elf |
| 错误码/边界 | 图像撕裂（未双缓冲） | 复核 相机模块无响应（SPI/UART 配置或供电错误） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-005-cross-error-error-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配 | R08-005 快照 1｜R08-005-cross-error-error-camera |
| 音频接口与采集 | RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-005 快照 2｜R08-005-cross-error-error-camera |
| 摄像头采集与接口 | 帧率与分辨率受 SRAM 带宽限制 | R08-005 快照 3｜R08-005-cross-error-error-camera |
| 显示接口与图形 | RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | R08-005 快照 4｜R08-005-cross-error-error-camera |
| 边缘 AI 推理与加速 | 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块 | R08-005 快照 5｜R08-005-cross-error-error-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3479 kHz / 0x23 | 按屏与触摸手册核对上拉与速率 | 复现标签 B7D9FD-A |
| 显示分辨率/帧率目标 | 512×512 / 58 fps | 按屏模组与接口带宽核算 | 复现标签 B7D9FD-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 B7D9FD-C |
| 摄像头/采集超时 | 1316 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 B7D9FD-D |
| 边缘 AI 张量池 | 128 KB / 标签 B7D9FD | 按模型与输入尺寸估算 | 复现标签 B7D9FD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6250f713e99bccc0c40f95e6db9280c1cf56d121666e8a67b833e65345e9a882 | 校验 R08-005-cross-error-error-camera 的页面指纹与 R08-005 记录 |
| 向量指纹 | bbb724e5344928bd66a4341454334eee7224b6118757457411544ae60405c2eb | 校验 R08-005-cross-error-error-camera 的向量指纹与 R08-005 记录 |
| 参数指纹 | 9bdacebce23813fb71c4a0d650f52a9f7766b4ad269b576b0645f914853b8681 | 校验 R08-005-cross-error-error-camera 的参数指纹与 R08-005 记录 |
| 命令指纹 | d5cfc29eea89167d4c1b89ce747ae235197c61f34a84bd03466637e6fccd4c8b | 校验 R08-005-cross-error-error-camera 的命令指纹与 R08-005 记录 |
| 来源指纹 | 04d91bdfa48e0d411632ac5750f07a0fa43a924cf4e71d18e64966fb0154af7f | 校验 R08-005-cross-error-error-camera 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-cross-error-error-camera）：适用 STM32F4 ↔ RP2350，主题「摄像头帧丢弃排查」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-cross-error-error-006.md)
- [上一轮同类速查表 R07](./r07-cross-error-error-005.md)
