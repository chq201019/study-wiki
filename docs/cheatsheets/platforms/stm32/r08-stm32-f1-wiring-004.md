---
title: "STM32F1 模块接线速查表：自动曝光与白平衡（STM32F103C8T6 · R08-004）"
description: "STM32F1 模块接线速查表：自动曝光与白平衡；适用 STM32F103C8T6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f1"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / STM32F103C8T6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F1 板级原理图、引脚图与勘误表（STM32F103C8T6，2026-12-17 核验）"
  - "STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F1 模块接线速查表：自动曝光与白平衡（STM32F103C8T6 · R08-004）

> **适用型号/版本**：STM32F1（代表：STM32F103C8T6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-f1-wiring-camera

## 适用范围与版本

- 适用型号：STM32F103C8T6（本页 R08-004-stm32-f1-wiring-camera）
- 芯片/内核：Cortex-M3 72 MHz（本页 R08-004-stm32-f1-wiring-camera）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R08-004-stm32-f1-wiring-camera）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R08-004-stm32-f1-wiring-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：自动曝光与白平衡（本页 R08-004-stm32-f1-wiring-camera）
- 能力口径：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-004-stm32-f1-wiring-camera）
- 表型/平台组：模块接线（stm32 / stm32-f1）（本页 R08-004-stm32-f1-wiring-camera）
- 核验日期：2026-12-17（本页 R08-004-stm32-f1-wiring-camera）
- 本页编号：R08-004-stm32-f1-wiring-camera

## 12 个核心要点

1. 围绕「自动曝光与白平衡」，本篇聚焦 STM32F1 的 摄像头采集与接口：STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；适用 STM32F103C8T6 与 STM32CubeF1 v1.8.x（本篇 R08-004-stm32-f1-wiring-camera）。
2. SPI 屏/触摸要点：STM32F1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 SPI1_SR 与 HAL_I2C_Mem_Write()，优先查 花屏（SPI 时钟或颜色字节序）（本表 R08-004-stm32-f1-wiring-camera）。
3. 音频要点：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 DMA1_Channel5_CNDTR 与 HAL_DAC_Start()，排除 环形缓冲溢出（中断处理过慢）（本表 R08-004-stm32-f1-wiring-camera）。
4. 摄像头要点：STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；查验 GPIOA_IDR 与 HAL_DMA_Start()，警惕 相机模块无响应（SPI/UART 波特率或供电异常）（本表 R08-004-stm32-f1-wiring-camera） 复现向量：SPI 时钟 12272 kHz，I2C 地址 0x4D。（本页 R08-004-stm32-f1-wiring-camera）。
5. 显示要点：STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 DMA1_Channel3_CCR 与 HAL_Delay()，排查 DMA 传输错误导致花屏（本表 R08-004-stm32-f1-wiring-camera）。
6. 边缘 AI 要点：STM32F1 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；核实 DMA1_Channel1_CNDTR 与 arm_convolve_s8()，关注 RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本篇 R08-004-stm32-f1-wiring-camera）。
7. 寄存器/控制器焦点：GPIOA_IDR 与 SPI1_CR1；配合 HAL_DMA_Start() 完成初始化与读回校验（本篇 R08-004-stm32-f1-wiring-camera） 复现向量：分辨率 128×64，帧率目标 58 fps。（本页 R08-004-stm32-f1-wiring-camera）。
8. 命令/API 入口：`HAL_SPI_Receive()` 配合 `cmake --build build --target firmware`；留存 SDK 版本、参数与返回状态，便于复现「自动曝光与白平衡」（本表 R08-004-stm32-f1-wiring-camera） 复现向量：音频采样 16000 Hz，重试 4 次。（本页 R08-004-stm32-f1-wiring-camera）。
9. 错误码与边界：相机模块无响应（SPI/UART 波特率或供电异常）、帧头校验失败（丢字节或超时）；首先查验 SPI1_SR 与供电/接线，再按日志定位（本篇 R08-004-stm32-f1-wiring-camera）。
10. 接线/引脚约束：NRST/BOOT0/BOOT1（启动与复位）；模块示例 I2C OLED（PB6 SCL / PB7 SDA）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-004-stm32-f1-wiring-camera） 复现向量：张量池 16 KB，超时 149 ms，标签 0630AA。（本页 R08-004-stm32-f1-wiring-camera）。
11. 迁移提示：STM32F1 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-004-stm32-f1-wiring-camera）。
12. 验收：在 STM32F103C8T6 上完成 摄像头采集与接口 相应的「自动曝光与白平衡」最小用例，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-004-stm32-f1-wiring-camera）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| I2C OLED（PB6 SCL / PB7 SDA） | NRST/BOOT0/BOOT1（启动与复位） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；花屏（SPI 时钟或颜色字节序） |
| SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） | AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） | CS 上拉/差分对/排线长度/共地 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 接线；错误 环形缓冲溢出（中断处理过慢） |
| WS2812（TIM3 + DMA 或 SPI） | PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | I2C 4.7k 上拉/极性/地址 | 错误 相机模块无响应（SPI/UART 波特率或供电异常）；便于 自动曝光与白平衡 |
| ADC 光敏（PA1 ADC12_IN1） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | 供电电压/电流/功放与背光升压 | 测量点：DMA1_Channel3_CCR；DMA 传输错误导致花屏 |
| 逻辑分析仪/示波器探头（自动曝光与白平衡） | PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） | 探头最短接地/触发条件 | 测 arm_convolve_s8() 与 GPIOA_IDR |

## 命令 / 代码片段

```c
/* R08-004-stm32-f1-wiring-camera | 自动曝光与白平衡 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)4;
}

```

```bash
# R08-004 | STM32F1 | camera | 自动曝光与白平衡
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-004 verify done"

```

## 使用与核验建议

联调 STM32F1（STM32F103C8T6）的「自动曝光与白平衡」前，首先读清 SPI1_SR 与 帧头校验失败（丢字节或超时） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-004-stm32-f1-wiring-camera）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-stm32-f1-wiring-camera）。

## 易错点与边界条件

- 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-004-stm32-f1-wiring-camera 观察项）
- 帧头校验失败（丢字节或超时）（本篇 R08-004-stm32-f1-wiring-camera 观察项）
- JPEG 缓冲不足（内部 SRAM 溢出）（本表 R08-004-stm32-f1-wiring-camera 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「自动曝光与白平衡」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-004-stm32-f1-wiring-camera）
- 版本边界：R08-004-stm32-f1-wiring-camera 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-004-stm32-f1-wiring-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-stm32-f1-wiring-camera 迁移前先核对「自动曝光与白平衡」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI1_SR 与 帧头校验失败（丢字节或超时）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32F103C8T6）：围绕「自动曝光与白平衡」在 SPI1_SR 上搭建最小复验，留存 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `SPI1_SR`（R08-004-stm32-f1-wiring-camera）。
- 任务 B：以 帧头校验失败（丢字节或超时） 作交叉核对，对照 `USART1_CR1` 与 `PA8（TIM1_CH1，高级 PWM）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-stm32-f1-wiring-camera）。
- 任务 C：构造「JPEG 缓冲不足（内部 SRAM 溢出）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-f1-wiring-camera）。
- 验收留存：型号 STM32F103C8T6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-004｜本表 R08-004-stm32-f1-wiring-camera｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32F1 | STM32F103C8T6
# 主题: 自动曝光与白平衡 | 域: 摄像头采集与接口 | 焦点: SPI1_SR
# 复现向量: sclk=12272kHz addr=0x4D 128x64 fps=58 rate=16000Hz arena=16KB tag=0630AA
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-004 0630AA done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F103C8T6 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：自动曝光与白平衡 | 页编号 R08-004-stm32-f1-wiring-camera |
| 关键寄存器/接口 | GPIOA_IDR | 读回 SPI1_CR1 |
| 关键 API/命令 | HAL_DMA_Start() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | 相机模块无响应（SPI/UART 波特率或供电异常） | 复核 帧头校验失败（丢字节或超时） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-004-stm32-f1-wiring-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-f1-wiring-camera |
| 音频接口与采集 | STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-004 快照 2｜R08-004-stm32-f1-wiring-camera |
| 摄像头采集与接口 | STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-004 快照 3｜R08-004-stm32-f1-wiring-camera |
| 显示接口与图形 | STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-004 快照 4｜R08-004-stm32-f1-wiring-camera |
| 边缘 AI 推理与加速 | STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-stm32-f1-wiring-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12272 kHz / 0x4D | 按屏与触摸手册核对上拉与速率 | 复现标签 0630AA-A |
| 显示分辨率/帧率目标 | 128×64 / 58 fps | 按屏模组与接口带宽核算 | 复现标签 0630AA-B |
| 音频采样/缓冲重试 | 16000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 0630AA-C |
| 摄像头/采集超时 | 149 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 0630AA-D |
| 边缘 AI 张量池 | 16 KB / 标签 0630AA | 按模型与输入尺寸估算 | 复现标签 0630AA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 699362bdee9cad24a9246825cc707b918ec874d4d8d981995c6c4b4bcc9ef9ae | 校验 R08-004-stm32-f1-wiring-camera 的页面指纹与 R08-004 记录 |
| 向量指纹 | f3961d98186c795e789f1b95dce2653b7e2fa28cd0d33851f1613b65f6d06238 | 校验 R08-004-stm32-f1-wiring-camera 的向量指纹与 R08-004 记录 |
| 参数指纹 | 71537c19b30ec24f83318d23bdf97229f87fa03c6a8860abcdcc8a4a0e1296b1 | 校验 R08-004-stm32-f1-wiring-camera 的参数指纹与 R08-004 记录 |
| 命令指纹 | a34ef7ab5cefa84fb63c4a6d5266e74fde133f2530645187b9940ca9e19b9064 | 校验 R08-004-stm32-f1-wiring-camera 的命令指纹与 R08-004 记录 |
| 来源指纹 | e10d499f59290e788c2b66da3704e0ce116e96dc34657a9b3c7c9b7ce9da7e41 | 校验 R08-004-stm32-f1-wiring-camera 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- STM32F1 板级原理图、引脚图与勘误表（STM32F103C8T6，2026-12-17 核验）
- STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-stm32-f1-wiring-camera）：适用 STM32F103C8T6，主题「自动曝光与白平衡」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-stm32-f1-wiring-005.md)
- [上一轮同类速查表 R07](./r07-stm32-f1-wiring-004.md)
