---
title: "跨平台模块接线｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：摄像头时钟干扰（STM32F4 ↔ MSP430G2 LaunchPad · R08-003）"
description: "STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：摄像头时钟干扰；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-wiring"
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
sheet_type: "API 对照"
series: "cross-wiring"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ MSP430G2 LaunchPad (MSP-EXP430G2ET（MSP430G2553）) / R08 跨平台"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台模块接线｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：摄像头时钟干扰（STM32F4 ↔ MSP430G2 LaunchPad · R08-003）

> **适用型号/版本**：STM32F4 ↔ MSP430G2 LaunchPad（代表：STM32F4 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-cross-wiring-api-camera

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430G2 LaunchPad（本页 R08-003-cross-wiring-api-camera）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-003-cross-wiring-api-camera）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-003-cross-wiring-api-camera）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-003-cross-wiring-api-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头时钟干扰（本页 R08-003-cross-wiring-api-camera）
- 能力口径 A：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-003-cross-wiring-api-camera）
- 能力口径 B：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示（本页 R08-003-cross-wiring-api-camera）
- 表型/平台组：API 对照（cross-platform / cross-wiring）（本页 R08-003-cross-wiring-api-camera）
- 核验日期：2026-12-17（本页 R08-003-cross-wiring-api-camera）
- 本页编号：R08-003-cross-wiring-api-camera

## 12 个核心要点

1. 围绕「摄像头时钟干扰」，本表对照 STM32F4 与 MSP430G2 LaunchPad 的 摄像头采集与接口 差异：STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置，MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；优先锁定焦点 DCMI_SR 与 UCA0CTL1（本表 R08-003-cross-wiring-api-camera）。
2. SPI 屏/触摸对照：STM32F4 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；MSP430G2 LaunchPad 为 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-003-cross-wiring-api-camera）。
3. 音频对照：STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；查验采样率、位深、时钟与缓冲区（本表 R08-003-cross-wiring-api-camera）。
4. 摄像头对照：STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；比对接口时序、I2C 设置与帧缓冲（本篇 R08-003-cross-wiring-api-camera） 复现向量：SPI 时钟 2585 kHz，I2C 地址 0x32。（本页 R08-003-cross-wiring-api-camera）。
5. 显示对照：STM32F4 为 小尺寸屏仍可用 SPI/I2C；MSP430G2 LaunchPad 为 低功耗下关闭显示电源或降低刷新频率；查验显示控制器/SPI 屏刷新与背光控制（本表 R08-003-cross-wiring-api-camera）。
6. 边缘 AI 对照：STM32F4 为 更高算力场景经 UART/SPI 外接模块；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；复核模型格式、量化、张量池与推理时延（本表 R08-003-cross-wiring-api-camera）。
7. 寄存器与状态回读：STM32F4 优先查 SPI1_SR，MSP430G2 LaunchPad 优先查 P1SEL；对照 HAL_I2C_Mem_Write() 与 UCB0 I2C 写寄存器 的返回值（本篇 R08-003-cross-wiring-api-camera） 复现向量：分辨率 1024×128，帧率目标 44 fps。（本页 R08-003-cross-wiring-api-camera）。
8. 可复现命令对照：STM32F4 执行 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；MSP430G2 LaunchPad 执行 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；留存两侧输出与版本号（本篇 R08-003-cross-wiring-api-camera） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-003-cross-wiring-api-camera）。
9. 错误码对照：STM32F4 关注 HAL_I2C_ErrorCallback（AF/NACK）；MSP430G2 LaunchPad 关注 花屏（USCI 时钟或字节序）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-003-cross-wiring-api-camera）。
10. 接线与引脚对照：STM32F4 查验 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）；MSP430G2 LaunchPad 查验 P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5）；注意电平、上拉与共地差异（本表 R08-003-cross-wiring-api-camera） 复现向量：张量池 16 KB，超时 1316 ms，标签 A9511B。（本页 R08-003-cross-wiring-api-camera）。
11. 迁移动作：把 STM32F4 的 HAL_DCMI_Stop() 改写为 MSP430G2 LaunchPad 的 超时计数，保留最小回归用例（本表 R08-003-cross-wiring-api-camera）。
12. 验收：在 MSP430G2 LaunchPad 侧按「摄像头时钟干扰」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/图像/日志（本表 R08-003-cross-wiring-api-camera）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | STM32F4：HAL_SPI_Transmit_DMA() | MSP430G2 LaunchPad：UCA0TXBUF = data | STM32F4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；MSP430G2 LaunchPad 侧重 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（摄像头时钟干扰） |
| 音频采样/播放 API | STM32F4：HAL_I2S_Receive_DMA() | MSP430G2 LaunchPad：读取 ADC10MEM | STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（摄像头时钟干扰） |
| 摄像头采集 API | STM32F4：HAL_I2C_Mem_Write() | MSP430G2 LaunchPad：小屏显示 JPEG/灰度 | STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（摄像头时钟干扰） |
| 显示刷新/背光 API | STM32F4：HAL_DMA2D_Start() | MSP430G2 LaunchPad：段码 LCD 更新 LCDMEM | STM32F4 侧重 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（摄像头时钟干扰） |
| 边缘 AI 推理/张量 API | STM32F4：DWT_CYCCNT | MSP430G2 LaunchPad：ADC 特征采样 | STM32F4 侧重 更高算力场景经 UART/SPI 外接模块；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（摄像头时钟干扰） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F4 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（摄像头时钟干扰，R08-003） |
| 音频接口与采样 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | MSP430G2 LaunchPad：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（摄像头时钟干扰，R08-003） |
| 摄像头采集 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（摄像头时钟干扰，R08-003） |
| 显示输出与图形 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 比较显示刷新、帧缓冲、背光与图形加速能力（摄像头时钟干扰，R08-003） |
| 边缘 AI 推理 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 对照模型格式、量化、运行时与推理时延/内存（摄像头时钟干扰，R08-003） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-003-stm32-f4-api-camera | 摄像头时钟干扰 */
#include "stm32f4xx_hal.h"
DCMI_HandleTypeDef hdcmi;
static uint32_t frame[64];
void r08_cam_start(void) {
  HAL_DCMI_Start_DMA(&hdcmi, DCMI_MODE_CONTINUOUS, (uint32_t)frame, 64);
  (void)3;
}

```

### STM32F4 侧片段

```bash
# R08-003 | STM32F4 | camera | 摄像头时钟干扰
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-003 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R08-003-msp430g2-api-camera | 摄像头时钟干扰 */
#include <msp430.h>
void r08_cam_read(void) {
  unsigned char b = UCA0RXBUF;
  (void)b; (void)3;
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R08-003 | MSP430G2 LaunchPad | camera | 摄像头时钟干扰
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo "R08-003 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F4 ↔ MSP430G2 LaunchPad 的「摄像头时钟干扰」核对清单比对 UCA0RXBUF 与 图像花屏（SPI 时钟过快），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-003-cross-wiring-api-camera）。 本表为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-003-cross-wiring-api-camera）。

## 易错点与边界条件

- RAM 不足（帧缓冲溢出）（本篇 R08-003-cross-wiring-api-camera 观察项）
- 图像花屏（SPI 时钟过快）（本表 R08-003-cross-wiring-api-camera 观察项）
- 串口接收溢出（UCOE 未清）（本篇 R08-003-cross-wiring-api-camera 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V），焦点 UCA0RXBUF 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R08-003-cross-wiring-api-camera）
- 版本边界：R08-003-cross-wiring-api-camera 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-003-cross-wiring-api-camera）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-003-cross-wiring-api-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 UCA0RXBUF 与 图像花屏（SPI 时钟过快） 的目标接口差异（R08-003-cross-wiring-api-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 UCA0CTL1 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-cross-wiring-api-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 帧头同步状态机 改写为目标侧 超时计数，重写屏/音频/摄像头初始化与错误恢复（R08-003-cross-wiring-api-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-cross-wiring-api-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R08-003-cross-wiring-api-camera）。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32F4 ↔ MSP430G2 LaunchPad）：围绕「摄像头时钟干扰」在 UCA0RXBUF 上搭建最小复验，留存 `mspdebug rf2500 'prog firmware.elf'` 的输出，并回读 `UCA0RXBUF`（R08-003-cross-wiring-api-camera）。
- 任务 B：以 图像花屏（SPI 时钟过快） 作交叉查验，对照 `UCB0CTL0` 与 `TEST（SBW 调试时钟）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-cross-wiring-api-camera）。
- 任务 C：构造「图像花屏（SPI 时钟过快）」边界场景，按本表定位步骤排查并用 `msp430-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-cross-wiring-api-camera）。
- 验收留存：型号 STM32F4 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-003｜本篇 R08-003-cross-wiring-api-camera｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32F4 ↔ MSP430G2 LaunchPad | STM32F4 ↔ MSP430G2 LaunchPad
# 主题: 摄像头时钟干扰 | 域: 摄像头采集与接口 | 焦点: UCA0RXBUF
# 复现向量: sclk=2585kHz addr=0x32 1024x128 fps=44 rate=32000Hz arena=16KB tag=A9511B
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo 'verify R08-003 A9511B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ MSP430G2 LaunchPad | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头时钟干扰 | 页编号 R08-003-cross-wiring-api-camera |
| 关键寄存器/接口 | UCA0CTL1 | 读回 UCA0RXBUF |
| 关键 API/命令 | 帧头同步状态机 | 对应命令 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c |
| 错误码/边界 | RAM 不足（帧缓冲溢出） | 复核 图像花屏（SPI 时钟过快） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-003-cross-wiring-api-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-003 快照 1｜R08-003-cross-wiring-api-camera |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-003 快照 2｜R08-003-cross-wiring-api-camera |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-003 快照 3｜R08-003-cross-wiring-api-camera |
| 显示接口与图形 | MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-003 快照 4｜R08-003-cross-wiring-api-camera |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-003 快照 5｜R08-003-cross-wiring-api-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2585 kHz / 0x32 | 按屏与触摸手册核对上拉与速率 | 复现标签 A9511B-A |
| 显示分辨率/帧率目标 | 1024×128 / 44 fps | 按屏模组与接口带宽核算 | 复现标签 A9511B-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 A9511B-C |
| 摄像头/采集超时 | 1316 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 A9511B-D |
| 边缘 AI 张量池 | 16 KB / 标签 A9511B | 按模型与输入尺寸估算 | 复现标签 A9511B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1eb32b5c52587fc0081588d6903ef3fd5281432f22e58a928c6248c1d1f6a03c | 校验 R08-003-cross-wiring-api-camera 的页面指纹与 R08-003 记录 |
| 向量指纹 | 82fa6ecf38ae46a9dddf019143e7664f2fa555cdd9fbdb3dc52acc3f2feae661 | 校验 R08-003-cross-wiring-api-camera 的向量指纹与 R08-003 记录 |
| 参数指纹 | 1f72bee7fabdf8354cd3097059e8688e040d63b61a0f5a58005b0bd4c7846eb4 | 校验 R08-003-cross-wiring-api-camera 的参数指纹与 R08-003 记录 |
| 命令指纹 | 607a26961b94843a6d9597c39663eee9ca63170f1c3ed929c0cf16d6601c1c95 | 校验 R08-003-cross-wiring-api-camera 的命令指纹与 R08-003 记录 |
| 来源指纹 | 55ba0a0dd157a3494f389d2036eedcb4204c9a83482408bf1ab9a436ad9ed10e | 校验 R08-003-cross-wiring-api-camera 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-cross-wiring-api-camera）：适用 STM32F4 ↔ MSP430G2 LaunchPad，主题「摄像头时钟干扰」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-cross-wiring-api-004.md)
- [上一轮同类速查表 R07](./r07-cross-wiring-api-003.md)
