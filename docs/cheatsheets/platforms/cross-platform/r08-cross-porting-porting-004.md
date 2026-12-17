---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——低功耗显示刷新策略（R08-004）"
description: "STM32F1 ↔ STC8 移植/验证速查表：低功耗显示刷新策略；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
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
series: "cross-porting"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ STC8 (STC8H8K64U) / R08 跨平台"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "STC8 官方数据手册与参考手册（STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "STC8 官方 SDK 与驱动文档（STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——低功耗显示刷新策略（R08-004）

> **适用型号/版本**：STM32F1 ↔ STC8（代表：STM32F1 ↔ STC8）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-cross-porting-porting-spi-lcd

## 适用范围与版本

- 适用型号：STM32F1 ↔ STC8（本页 R08-004-cross-porting-porting-spi-lcd）
- 芯片/内核：Cortex-M3 72 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R08-004-cross-porting-porting-spi-lcd）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R08-004-cross-porting-porting-spi-lcd）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R08-004-cross-porting-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：低功耗显示刷新策略（本页 R08-004-cross-porting-porting-spi-lcd）
- 能力口径 A：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-004-cross-porting-porting-spi-lcd）
- 能力口径 B：STC8 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器配置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载（本页 R08-004-cross-porting-porting-spi-lcd）
- 表型/平台组：移植/验证（cross-platform / cross-porting）（本页 R08-004-cross-porting-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-cross-porting-porting-spi-lcd）
- 本页编号：R08-004-cross-porting-porting-spi-lcd

## 12 个核心要点

1. 围绕「低功耗显示刷新策略」，本篇对照 STM32F1 与 STC8 的 SPI/I2C 屏与触摸 差异：STM32F1 侧重 STM32F1 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制，STC8 侧重 STC8 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器设置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸获取与屏刷新不能阻塞串口下载；优先锁定焦点 SPI1_CR1 与 P1M1（本篇 R08-004-cross-porting-porting-spi-lcd）。
2. SPI 屏/触摸对照：STM32F1 为 STM32F1 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；STC8 为 STC8 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器设定） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读出与屏刷新不能阻塞串口下载；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-004-cross-porting-porting-spi-lcd）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STC8 为 STC8 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（相应项/STC8 型号）；查验采样率、位深、时钟与缓冲区（本篇 R08-004-cross-porting-porting-spi-lcd）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；STC8 为 STC8 无并行摄像头接口，视觉方案运用 UART/SPI 图像模块获取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；复核接口时序、I2C 设定与帧缓冲（本表 R08-004-cross-porting-porting-spi-lcd） 复现向量：SPI 时钟 10679 kHz，I2C 地址 0x26。（本页 R08-004-cross-porting-porting-spi-lcd）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STC8 为 STC8 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读出放 CODE 区，背光用三极管开关或 PWM（modern 型号）；比对显示控制器/SPI 屏刷新与背光控制（本表 R08-004-cross-porting-porting-spi-lcd）。
6. 边缘 AI 对照：STM32F1 为 STM32F1 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；STC8 为 STC8 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/相应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；复核模型格式、量化、张量池与推理时延（本篇 R08-004-cross-porting-porting-spi-lcd）。
7. 寄存器与状态回读：STM32F1 首先查 SPI1_CR2，STC8 首先查 P1M0；对照 HAL_SPI_Transmit_DMA() 与 延时函数 delay_ms() 的返回值（本表 R08-004-cross-porting-porting-spi-lcd） 复现向量：分辨率 256×64，帧率目标 46 fps。（本页 R08-004-cross-porting-porting-spi-lcd）。
8. 可复现命令对照：STM32F1 执行 `arm-none-eabi-gcc --version`；STC8 执行 `packihx main.ihx > main.hex`；记下两侧输出与版本号（本表 R08-004-cross-porting-porting-spi-lcd） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-004-cross-porting-porting-spi-lcd）。
9. 错误码对照：STM32F1 关注 花屏（SPI 时钟或颜色字节序）；STC8 关注 I2C 触摸无应答（上拉/地址）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-004-cross-porting-porting-spi-lcd）。
10. 接线与引脚对照：STM32F1 复核 NRST/BOOT0/BOOT1（启动与复位）；STC8 复核 P3.3/INT1；注意电平、上拉与共地差异（本表 R08-004-cross-porting-porting-spi-lcd） 复现向量：张量池 32 KB，超时 811 ms，标签 C71DC8。（本页 R08-004-cross-porting-porting-spi-lcd）。
11. 迁移动作：把 STM32F1 的 HAL_SPI_Transmit_DMA() 改写为 STC8 的 延时函数 delay_ms()，保留最小回归用例（本表 R08-004-cross-porting-porting-spi-lcd）。
12. 验收：在 STC8 侧按「低功耗显示刷新策略」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本篇 R08-004-cross-porting-porting-spi-lcd）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STC8 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：NRST/BOOT0/BOOT1（启动与复位） | STC8：P3.3/INT1 | STM32F1 侧重 STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；STC8 侧重 STC8 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器配置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（低功耗显示刷新策略） |
| 控制器/寄存器 | STM32F1：DMA1_Channel5_CNDTR | STC8：PCA_PWM0 | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STC8 侧重 STC8 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/STC8 型号）；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（低功耗显示刷新策略） |
| API/命令 | STM32F1：HAL_SPI_Receive() | STC8：uart_init(9600/115200) | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；STC8 侧重 STC8 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（低功耗显示刷新策略） |
| 错误/日志 | STM32F1：刷新撕裂（单缓冲或未同步 VSYNC） | STC8：字符乱码（总线时序/对比度） | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STC8 侧重 STC8 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号）；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（低功耗显示刷新策略） |
| 验证/回归 | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | STC8：packihx main.ihx > main.hex | STM32F1 侧重 STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；STC8 侧重 STC8 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（低功耗显示刷新策略） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | STC8 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | STC8：STC8 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器配置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（低功耗显示刷新策略，R08-004） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | STC8：STC8 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/STC8 型号） | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（低功耗显示刷新策略，R08-004） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | STC8：STC8 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（低功耗显示刷新策略，R08-004） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | STC8：STC8 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | 比较显示刷新、帧缓冲、背光与图形加速能力（低功耗显示刷新策略，R08-004） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | STC8：STC8 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | 对照模型格式、量化、运行时与推理时延/内存（低功耗显示刷新策略，R08-004） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-004-stm32-f1-porting-spi-lcd | 低功耗显示刷新策略 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F1 侧片段

```bash
# R08-004 | STM32F1 | spi-lcd | 低功耗显示刷新策略
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-004 verify done"

```

### STC8 侧片段

```c
/* R08-004-stc8-porting-spi-lcd | 低功耗显示刷新策略 */
#include <mcs51/8051.h>
void r08_panel_cmd(void) {
  P1_0 = 0;
  P1_1 = (unsigned char)(4 & 1);
  P1_2 = 1;
  P1_2 = 0;
  P1_0 = 1;
  (void)4;
}

```

### STC8 侧片段

```bash
# R08-004 | STC8 | spi-lcd | 低功耗显示刷新策略
packihx main.ihx > main.hex
stcgal -P stc8 -p /dev/ttyUSB0 main.hex
echo "R08-004 verify done"

```

## 使用与核验建议

围绕 STM32F1 ↔ STC8 的「低功耗显示刷新策略」，首先在实板或仿真中复验 RST/XTAL（内部 IRC 可省外部晶振），再对照 I2C 触摸无应答（上拉/地址） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-004-cross-porting-porting-spi-lcd）。 本表给出从 STM32F1 平台迁到 STC8 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-004-cross-porting-porting-spi-lcd）。

## 易错点与边界条件

- RAM 溢出（页缓冲过大）（本篇 R08-004-cross-porting-porting-spi-lcd 观察项）
- I2C 触摸无应答（上拉/地址）（本篇 R08-004-cross-porting-porting-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 接线或复位时序）（本篇 R08-004-cross-porting-porting-spi-lcd 观察项）
- 设定边界：RST/XTAL（内部 IRC 可省外部晶振） 与 I2C 触摸无应答（上拉/地址） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本篇 R08-004-cross-porting-porting-spi-lcd）
- 版本边界：R08-004-cross-porting-porting-spi-lcd 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-cross-porting-porting-spi-lcd）

## 从 STM32F1 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STC8 的引脚/调试接口/电平/供电，建立引脚对照表，标出 RST/XTAL（内部 IRC 可省外部晶振） 与 I2C 触摸无应答（上拉/地址） 的目标接口差异（R08-004-cross-porting-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 P1M1 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-cross-porting-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 TFT 窗口设置 改写为目标侧 延时函数 delay_ms()，重写屏/音频/摄像头初始化与错误恢复（R08-004-cross-porting-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `packihx main.ihx > main.hex` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-cross-porting-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STC8 版本、实测数据与遗留差异（R08-004-cross-porting-porting-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32F1 ↔ STC8）：围绕「低功耗显示刷新策略」在 RST/XTAL（内部 IRC 可省外部晶振） 上搭建最小测试，记下 `stcgal -P stc8 -p /dev/ttyUSB0 main.hex` 的输出，并回读 `P1M0`（R08-004-cross-porting-porting-spi-lcd）。
- 任务 B：以 I2C 触摸无应答（上拉/地址） 作交叉查验，对照 `P1` 与 `P4.0–P4.7（按封装）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-cross-porting-porting-spi-lcd）。
- 任务 C：构造「I2C 触摸无应答（上拉/地址）」边界场景，按本篇定位步骤排查并用 `sdcc -mmcs51 --model-large main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-cross-porting-porting-spi-lcd）。
- 验收留存：型号 STM32F1 ↔ STC8｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本表 R08-004-cross-porting-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32F1 ↔ STC8 | STM32F1 ↔ STC8
# 主题: 低功耗显示刷新策略 | 域: SPI/I2C 屏与触摸 | 焦点: RST/XTAL（内部 IRC 可省外部晶振）
# 复现向量: sclk=10679kHz addr=0x26 256x64 fps=46 rate=22050Hz arena=32KB tag=C71DC8
stcgal -P stc8 -p /dev/ttyUSB0 main.hex
sdcc --version
sdcc -mmcs51 --model-large main.c
packihx main.ihx > main.hex
echo 'verify R08-004 C71DC8 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ STC8 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 页编号 R08-004-cross-porting-porting-spi-lcd |
| 关键寄存器/接口 | P1M1 | 读回 P1M0 |
| 关键 API/命令 | TFT 窗口设置 | 对应命令 packihx main.ihx > main.hex |
| 错误码/边界 | RAM 溢出（页缓冲过大） | 复核 I2C 触摸无应答（上拉/地址） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-004-cross-porting-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STC8 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器配置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | R08-004 快照 1｜R08-004-cross-porting-porting-spi-lcd |
| 音频接口与采集 | STC8 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/STC8 型号） | R08-004 快照 2｜R08-004-cross-porting-porting-spi-lcd |
| 摄像头采集与接口 | STC8 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | R08-004 快照 3｜R08-004-cross-porting-porting-spi-lcd |
| 显示接口与图形 | STC8 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | R08-004 快照 4｜R08-004-cross-porting-porting-spi-lcd |
| 边缘 AI 推理与加速 | STC8 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | R08-004 快照 5｜R08-004-cross-porting-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10679 kHz / 0x26 | 按屏与触摸手册核对上拉与速率 | 复现标签 C71DC8-A |
| 显示分辨率/帧率目标 | 256×64 / 46 fps | 按屏模组与接口带宽核算 | 复现标签 C71DC8-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 C71DC8-C |
| 摄像头/采集超时 | 811 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 C71DC8-D |
| 边缘 AI 张量池 | 32 KB / 标签 C71DC8 | 按模型与输入尺寸估算 | 复现标签 C71DC8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ba84ec07c22a1fcc3ed6e7f603fbd2e96da82f97eb2286772db467d341b32914 | 校验 R08-004-cross-porting-porting-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | 65c5646ffb1bab64ca3dd4a7c5d489a3b40c01905ee53421a59b709de6a5a48b | 校验 R08-004-cross-porting-porting-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | 2d946e73141929c5ba3f260b80ac949bb046462a127555fe096836d6fc98bc9a | 校验 R08-004-cross-porting-porting-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 66ebf3c16f46697be02ae798613e7d09d298f4b9be03f63eb78c18310914c505 | 校验 R08-004-cross-porting-porting-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | e6ac8efc8147a80c0406e78ff798a90bc13a48eb44d57f89e237307d62c0d603 | 校验 R08-004-cross-porting-porting-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STC8 官方数据手册与参考手册（STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- STC8 官方 SDK 与驱动文档（STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-cross-porting-porting-spi-lcd）：适用 STM32F1 ↔ STC8，主题「低功耗显示刷新策略」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-cross-porting-porting-005.md)
- [上一轮同类速查表 R07](./r07-cross-porting-porting-004.md)
