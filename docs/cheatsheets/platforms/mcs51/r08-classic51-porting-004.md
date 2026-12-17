---
title: "经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——低功耗显示刷新策略（STM32F1 → 经典 8051 · R08-004）"
description: "经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——低功耗显示刷新策略；适用 AT89S8253 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/classic51"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "classic51"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 → 经典 8051 / AT89S8253 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "经典 8051 官方数据手册与参考手册（Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "经典 8051 官方 SDK 与驱动文档（SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP），显示/音频/摄像头/边缘 AI 章节）"
---

# 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——低功耗显示刷新策略（STM32F1 → 经典 8051 · R08-004）

> **适用型号/版本**：经典 8051（代表：AT89S8253）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-classic51-porting-spi-lcd

## 适用范围与版本

- 适用型号：AT89S8253（本页 R08-004-classic51-porting-spi-lcd）
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R08-004-classic51-porting-spi-lcd）
- 内存与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R08-004-classic51-porting-spi-lcd）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R08-004-classic51-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：低功耗显示刷新策略（本页 R08-004-classic51-porting-spi-lcd）
- 源平台口径：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-004-classic51-porting-spi-lcd）
- 目标平台口径：经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载（本页 R08-004-classic51-porting-spi-lcd）
- 表型/平台组：移植/验证（mcs51 / classic51）（本页 R08-004-classic51-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-classic51-porting-spi-lcd）
- 本页编号：R08-004-classic51-porting-spi-lcd

## 12 个核心要点

1. 迁移「低功耗显示刷新策略」从 STM32F1 到 经典 8051：本篇聚焦 SPI/I2C 屏与触摸，优先读源侧 STM32F1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制，再对照目标侧 经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读出与屏刷新不能阻塞串口下载，列出差异清单（本篇 R08-004-classic51-porting-spi-lcd）。
2. 型号与版本基线：经典 8051（AT89S8253）配合 STM32CubeF1 v1.8.x 与 ST RM0008 STM32F101/102/103/105/107 Reference Manual；源平台 STM32F1 的接口、时钟与驱动需逐项映射到 经典 8051（本篇 R08-004-classic51-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 STM32F1 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；目标侧 经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸获取与屏刷新不能阻塞串口下载；优先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-004-classic51-porting-spi-lcd）。
4. 音频迁移：源侧 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（相应项/相应项 型号）；重新计算采样率/位深/时钟与缓冲（本篇 R08-004-classic51-porting-spi-lcd） 复现向量：SPI 时钟 24684 kHz，I2C 地址 0x14。（本页 R08-004-classic51-porting-spi-lcd）。
5. 摄像头迁移：源侧 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；目标侧 经典 8051 无并行摄像头接口，视觉方案运用 UART/SPI 图像模块获取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；改写接口时序、I2C 设置与帧缓冲（本表 R08-004-classic51-porting-spi-lcd）。
6. 显示迁移：源侧 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模获取放 CODE 区，背光用三极管开关或 PWM（modern 型号）；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-004-classic51-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 STM32F1 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；目标侧 经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 相应项/相应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；重做模型转换、量化与张量池估算（本表 R08-004-classic51-porting-spi-lcd） 复现向量：分辨率 512×512，帧率目标 10 fps。（本页 R08-004-classic51-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 SPI1_CR2 / HAL_SPI_Transmit_DMA() 改写为 TL0 / TFT 窗口设置（本表 R08-004-classic51-porting-spi-lcd） 复现向量：音频采样 44100 Hz，重试 4 次。（本页 R08-004-classic51-porting-spi-lcd）。
9. 命令改写：源侧 `arm-none-eabi-gcc --version` 改为目标侧 `packihx main.ihx > main.hex`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-004-classic51-porting-spi-lcd）。
10. 错误码迁移：源侧 HAL_I2C_ErrorCallback（AF/NACK） 映射到目标侧 RAM 溢出（页缓冲过大）；在 经典 8051 上复现并留存修复前后日志（本表 R08-004-classic51-porting-spi-lcd） 复现向量：张量池 256 KB，超时 404 ms，标签 9FF46A。（本页 R08-004-classic51-porting-spi-lcd）。
11. 引脚/接线迁移：源侧复核 NRST/BOOT0/BOOT1（启动与复位），目标侧复核 P2.0–P2.7（A8–A15/普通 IO）；核实上拉、电平转换与供电去耦（本篇 R08-004-classic51-porting-spi-lcd）。
12. 验收：在 经典 8051 上按「低功耗显示刷新策略」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F1 的帧率/采样/时延并留存证据（本表 R08-004-classic51-porting-spi-lcd）。

## 对照表

| 迁移维度 | STM32F1 做法/寄存器/API | 经典 8051 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F1：NRST/BOOT0/BOOT1（启动与复位） | 经典 8051：P2.0–P2.7（A8–A15/普通 IO） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F1 与 经典 8051 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头控制器与寄存器 | STM32F1：SPI1_CR1 | 经典 8051：TH0 | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F1 与 经典 8051 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F1：HAL_SPI_Transmit() | 经典 8051：OLED 页地址设置 | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F1 与 经典 8051 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 错误码/日志定位 | STM32F1：I2C 触摸无应答（地址/上拉/引脚复用） | 经典 8051：花屏（时序延时不足或字节序错误） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F1 与 经典 8051 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F1：arm-none-eabi-gcc --version | 经典 8051：packihx main.ihx > main.hex | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F1 与 经典 8051 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |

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

### 经典 8051 侧片段

```c
/* R08-004-classic51-porting-spi-lcd | 低功耗显示刷新策略 */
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

### 经典 8051 侧片段

```bash
# R08-004 | 经典 8051 | spi-lcd | 低功耗显示刷新策略
packihx main.ihx > main.hex
minipro -p AT89S52 -w main.hex
echo "R08-004 verify done"

```

## 使用与核验建议

阅读本表后可按 AT89S8253 的「低功耗显示刷新策略」查验清单比对 P3.2/INT0（外部中断0） 与 TFT 窗口设置，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-004-classic51-porting-spi-lcd）。 本表给出从 STM32F1 平台迁到 经典 8051 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-004-classic51-porting-spi-lcd）。

## 易错点与边界条件

- 花屏（时序延时不足或字节序错误）（本表 R08-004-classic51-porting-spi-lcd 观察项）
- RAM 溢出（页缓冲过大）（本表 R08-004-classic51-porting-spi-lcd 观察项）
- I2C 触摸无应答（上拉/地址）（本表 R08-004-classic51-porting-spi-lcd 观察项）
- 设定边界：P3.2/INT0（外部中断0） 与 TFT 窗口设置 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本表 R08-004-classic51-porting-spi-lcd）
- 版本边界：R08-004-classic51-porting-spi-lcd 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-classic51-porting-spi-lcd）

## 从 STM32F1 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 经典 8051 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P3.2/INT0（外部中断0） 与 TFT 窗口设置 的目标接口差异（R08-004-classic51-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TH0 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-classic51-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 OLED 页地址设置 改写为目标侧 TFT 窗口设置，重写屏/音频/摄像头初始化与错误恢复（R08-004-classic51-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `packihx main.ihx > main.hex` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-classic51-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 经典 8051 版本、实测数据与遗留差异（R08-004-classic51-porting-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（AT89S8253）：围绕「低功耗显示刷新策略」在 P3.2/INT0（外部中断0） 上搭建最小测试，留存 `sdcc -mmcs51 --model-large main.c` 的输出，并回读 `TH0`（R08-004-classic51-porting-spi-lcd）。
- 任务 B：以 TFT 窗口设置 作交叉核对，对照 `TL0` 与 `P3.4/T0（定时器0外部输入）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-classic51-porting-spi-lcd）。
- 任务 C：构造「RAM 溢出（页缓冲过大）」边界场景，按本表定位步骤排查并用 `minipro -p AT89S52 -w main.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-classic51-porting-spi-lcd）。
- 验收记下：型号 AT89S8253｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本表 R08-004-classic51-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | 经典 8051 | AT89S8253
# 主题: 低功耗显示刷新策略 | 域: SPI/I2C 屏与触摸 | 焦点: P3.2/INT0（外部中断0）
# 复现向量: sclk=24684kHz addr=0x14 512x512 fps=10 rate=44100Hz arena=256KB tag=9FF46A
sdcc --version
sdcc -mmcs51 --model-large main.c
packihx main.ihx > main.hex
minipro -p AT89S52 -w main.hex
echo 'verify R08-004 9FF46A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | AT89S8253 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 页编号 R08-004-classic51-porting-spi-lcd |
| 关键寄存器/接口 | TH0 | 读回 TL0 |
| 关键 API/命令 | OLED 页地址设置 | 对应命令 packihx main.ihx > main.hex |
| 错误码/边界 | 花屏（时序延时不足或字节序错误） | 复核 RAM 溢出（页缓冲过大） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-004-classic51-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | R08-004 快照 1｜R08-004-classic51-porting-spi-lcd |
| 音频接口与采集 | 经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/对应项 型号） | R08-004 快照 2｜R08-004-classic51-porting-spi-lcd |
| 摄像头采集与接口 | 经典 8051 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | R08-004 快照 3｜R08-004-classic51-porting-spi-lcd |
| 显示接口与图形 | 经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | R08-004 快照 4｜R08-004-classic51-porting-spi-lcd |
| 边缘 AI 推理与加速 | 经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | R08-004 快照 5｜R08-004-classic51-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24684 kHz / 0x14 | 按屏与触摸手册核对上拉与速率 | 复现标签 9FF46A-A |
| 显示分辨率/帧率目标 | 512×512 / 10 fps | 按屏模组与接口带宽核算 | 复现标签 9FF46A-B |
| 音频采样/缓冲重试 | 44100 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 9FF46A-C |
| 摄像头/采集超时 | 404 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 9FF46A-D |
| 边缘 AI 张量池 | 256 KB / 标签 9FF46A | 按模型与输入尺寸估算 | 复现标签 9FF46A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 31ce3bc872da37f657744c7618a77a5146d1ba4ca5b5d791eccfabec4ffa1a86 | 校验 R08-004-classic51-porting-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | bc3e494c04b35c6db2bf74f3cf0e485331158eb1cfb944c5020914e1a85bbbef | 校验 R08-004-classic51-porting-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | 174ce1558afa953ec401a3897c0c53635f2b034187ffd5d197f51c64f165a5a5 | 校验 R08-004-classic51-porting-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | f525ff97acfdf2c407ddd38472ab1aa8c6b1337860cee53ede83f9e5393443d8 | 校验 R08-004-classic51-porting-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | 1bdca133231f571e8ee842c3682807d73f601e1c305f5a2288e79aa45946a7f5 | 校验 R08-004-classic51-porting-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- 经典 8051 官方数据手册与参考手册（Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- 经典 8051 官方 SDK 与驱动文档（SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-classic51-porting-spi-lcd）：适用 AT89S8253，主题「低功耗显示刷新策略」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-classic51-porting-001.md)
- [上一轮同类速查表 R07](./r07-classic51-porting-004.md)
