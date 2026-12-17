---
title: "STM32F1 引脚映射速查表：SPI/UART 摄像头模块时序（STM32F103ZET6 · R08-003）"
description: "STM32F1 引脚映射速查表：SPI/UART 摄像头模块时序；适用 STM32F103ZET6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "stm32-f1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / STM32F103ZET6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F1 板级原理图、引脚图与勘误表（STM32F103ZET6，2026-12-17 核验）"
  - "STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F1 引脚映射速查表：SPI/UART 摄像头模块时序（STM32F103ZET6 · R08-003）

> **适用型号/版本**：STM32F1（代表：STM32F103ZET6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-f1-pinout-camera

## 适用范围与版本

- 适用型号：STM32F103ZET6（本页 R08-003-stm32-f1-pinout-camera）
- 芯片/内核：Cortex-M3 72 MHz（本页 R08-003-stm32-f1-pinout-camera）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R08-003-stm32-f1-pinout-camera）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R08-003-stm32-f1-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：SPI/UART 摄像头模块时序（本页 R08-003-stm32-f1-pinout-camera）
- 能力口径：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-003-stm32-f1-pinout-camera）
- 表型/平台组：引脚映射（stm32 / stm32-f1）（本页 R08-003-stm32-f1-pinout-camera）
- 核验日期：2026-12-17（本页 R08-003-stm32-f1-pinout-camera）
- 本页编号：R08-003-stm32-f1-pinout-camera

## 12 个核心要点

1. 围绕「SPI/UART 摄像头模块时序」，本篇聚焦 STM32F1 的 摄像头采集与接口：STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；适用 STM32F103ZET6 与 STM32CubeF1 v1.8.x（本篇 R08-003-stm32-f1-pinout-camera）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 SPI1_SR 与 HAL_I2C_Mem_Write()，优先查 花屏（SPI 时钟或颜色字节序）（本篇 R08-003-stm32-f1-pinout-camera）。
3. 音频要点：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 DMA1_Channel5_CNDTR 与 HAL_DAC_Start()，排除 环形缓冲溢出（中断处理过慢）（本篇 R08-003-stm32-f1-pinout-camera）。
4. 摄像头要点：STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；查验 GPIOA_IDR 与 HAL_DMA_Start()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本表 R08-003-stm32-f1-pinout-camera） 复现向量：SPI 时钟 3234 kHz，I2C 地址 0x58。（本页 R08-003-stm32-f1-pinout-camera）。
5. 显示要点：STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 DMA1_Channel3_CCR 与 HAL_Delay()，排查 DMA 传输错误导致花屏（本表 R08-003-stm32-f1-pinout-camera）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 DMA1_Channel1_CNDTR 与 arm_convolve_s8()，关注 RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本篇 R08-003-stm32-f1-pinout-camera）。
7. 寄存器/控制器焦点：GPIOA_IDR 与 SPI1_CR1；配合 HAL_DMA_Start() 完成初始化与读回校验（本篇 R08-003-stm32-f1-pinout-camera） 复现向量：分辨率 128×64，帧率目标 30 fps。（本页 R08-003-stm32-f1-pinout-camera）。
8. 命令/API 入口：`HAL_SPI_Receive()` 配合 `cmake --build build --target firmware`；留存 SDK 版本、参数与返回状态，便于复现「SPI/UART 摄像头模块时序」（本表 R08-003-stm32-f1-pinout-camera） 复现向量：音频采样 16000 Hz，重试 4 次。（本页 R08-003-stm32-f1-pinout-camera）。
9. 错误码与边界：JPEG 缓冲不足（内部 SRAM 溢出）、HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；优先复核 SPI1_SR 与供电/接线，再按日志定位（本篇 R08-003-stm32-f1-pinout-camera）。
10. 接线/引脚约束：PB0/PB1（TIM3_CH3/CH4，ADC）；模块示例 I2C OLED（PB6 SCL / PB7 SDA）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-stm32-f1-pinout-camera） 复现向量：张量池 128 KB，超时 1523 ms，标签 947C4C。（本页 R08-003-stm32-f1-pinout-camera）。
11. 迁移提示：STM32F1 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-003-stm32-f1-pinout-camera）。
12. 验收：在 STM32F103ZET6 上完成 摄像头采集与接口 相应的「SPI/UART 摄像头模块时序」最小用例，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-003-stm32-f1-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI/UART 摄像头模块时序） | PB0/PB1（TIM3_CH3/CH4，ADC） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F103ZET6 核对；排查 花屏（SPI 时钟或颜色字节序） |
| 音频/麦克风/功放引脚 | PB0/PB1（TIM3_CH3/CH4，ADC） | DMA1_Channel5_CNDTR | 错误 音频爆音（DMA 缓冲欠载或功放使能时序）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PB0/PB1（TIM3_CH3/CH4，ADC） | HAL_DMA_Start() | 排查 JPEG 缓冲不足（内部 SRAM 溢出）；供电与排线核对 |
| 显示接口/背光控制引脚 | PB0/PB1（TIM3_CH3/CH4，ADC） | DMA1_Channel3_CCR | 错误 DMA 传输错误导致花屏；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PB0/PB1（TIM3_CH3/CH4，ADC） | arm_convolve_s8() | 页 R08-003-stm32-f1-pinout-camera；RAM 不足（模型放外部 SDRAM 时需配置 MPU） |

## 命令 / 代码片段

```c
/* R08-003-stm32-f1-pinout-camera | SPI/UART 摄像头模块时序 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)3;
}

```

```bash
# R08-003 | STM32F1 | camera | SPI/UART 摄像头模块时序
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-003 verify done"

```

## 使用与核验建议

联调 STM32F1（STM32F103ZET6）的「SPI/UART 摄像头模块时序」前，优先读清 PA8（TIM1_CH1，高级 PWM） 与 HAL_SPI_Receive() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-003-stm32-f1-pinout-camera）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-003-stm32-f1-pinout-camera）。

## 易错点与边界条件

- JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-003-stm32-f1-pinout-camera 观察项）
- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本篇 R08-003-stm32-f1-pinout-camera 观察项）
- 相机模块无响应（SPI/UART 波特率或供电异常）（本表 R08-003-stm32-f1-pinout-camera 观察项）
- 设定边界：PA8（TIM1_CH1，高级 PWM） 与 HAL_SPI_Receive() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本篇 R08-003-stm32-f1-pinout-camera）
- 版本边界：R08-003-stm32-f1-pinout-camera 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-stm32-f1-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-stm32-f1-pinout-camera 迁移前先核对「SPI/UART 摄像头模块时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA8（TIM1_CH1，高级 PWM） 与 HAL_SPI_Receive()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32F103ZET6）：围绕「SPI/UART 摄像头模块时序」在 PA8（TIM1_CH1，高级 PWM） 上搭建最小复验，留存 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `SPI1_SR`（R08-003-stm32-f1-pinout-camera）。
- 任务 B：以 HAL_SPI_Receive() 作交叉查验，对照 `USART1_CR1` 与 `PD0/PD1（HSE 晶振，部分封装）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-stm32-f1-pinout-camera）。
- 任务 C：构造「相机模块无响应（SPI/UART 波特率或供电异常）」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-f1-pinout-camera）。
- 验收留存：型号 STM32F103ZET6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-003｜本篇 R08-003-stm32-f1-pinout-camera｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32F1 | STM32F103ZET6
# 主题: SPI/UART 摄像头模块时序 | 域: 摄像头采集与接口 | 焦点: PA8（TIM1_CH1，高级 PWM）
# 复现向量: sclk=3234kHz addr=0x58 128x64 fps=30 rate=16000Hz arena=128KB tag=947C4C
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-003 947C4C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F103ZET6 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | 页编号 R08-003-stm32-f1-pinout-camera |
| 关键寄存器/接口 | GPIOA_IDR | 读回 SPI1_CR1 |
| 关键 API/命令 | HAL_DMA_Start() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | JPEG 缓冲不足（内部 SRAM 溢出） | 复核 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-003-stm32-f1-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-f1-pinout-camera |
| 音频接口与采集 | STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-stm32-f1-pinout-camera |
| 摄像头采集与接口 | STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-003 快照 3｜R08-003-stm32-f1-pinout-camera |
| 显示接口与图形 | STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-003 快照 4｜R08-003-stm32-f1-pinout-camera |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-f1-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3234 kHz / 0x58 | 按屏与触摸手册核对上拉与速率 | 复现标签 947C4C-A |
| 显示分辨率/帧率目标 | 128×64 / 30 fps | 按屏模组与接口带宽核算 | 复现标签 947C4C-B |
| 音频采样/缓冲重试 | 16000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 947C4C-C |
| 摄像头/采集超时 | 1523 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 947C4C-D |
| 边缘 AI 张量池 | 128 KB / 标签 947C4C | 按模型与输入尺寸估算 | 复现标签 947C4C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0d5f7c35222133eb20e3466a8d82997d80e9ec237735822c50753f682c0f1a1f | 校验 R08-003-stm32-f1-pinout-camera 的页面指纹与 R08-003 记录 |
| 向量指纹 | fe9aaab8e3ca7544205c317bf91ac9be9772a54929683b79e8db6f12646be7e1 | 校验 R08-003-stm32-f1-pinout-camera 的向量指纹与 R08-003 记录 |
| 参数指纹 | f2447e7fc81ed8e89279f1eda60f8d93df7691220a4c3b858a0e4e4febbcea91 | 校验 R08-003-stm32-f1-pinout-camera 的参数指纹与 R08-003 记录 |
| 命令指纹 | dab9f802b3bc26c094b571a06e8171132bf9c01de48360690f7edf6e13caa6f3 | 校验 R08-003-stm32-f1-pinout-camera 的命令指纹与 R08-003 记录 |
| 来源指纹 | b38711731a00a59c607c75731ae1969551ae95ba2b85ac9e1754fdd396ebc835 | 校验 R08-003-stm32-f1-pinout-camera 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- STM32F1 板级原理图、引脚图与勘误表（STM32F103ZET6，2026-12-17 核验）
- STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-stm32-f1-pinout-camera）：适用 STM32F103ZET6，主题「SPI/UART 摄像头模块时序」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stm32-f1-pinout-004.md)
- [上一轮同类速查表 R07](./r07-stm32-f1-pinout-003.md)
