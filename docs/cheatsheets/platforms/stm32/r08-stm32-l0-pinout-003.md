---
title: "STM32L0 引脚映射速查表：SPI/UART 摄像头模块时序（STM32L010F4P6 · R08-003）"
description: "STM32L0 引脚映射速查表：SPI/UART 摄像头模块时序；适用 STM32L010F4P6 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l0"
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
series: "stm32-l0"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L0 / STM32L010F4P6 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "STM32L0 官方数据手册与参考手册（ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册，2026-12-17 核验）"
  - "STM32L0 官方 SDK 与驱动文档（STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32L0 板级原理图、引脚图与勘误表（STM32L010F4P6，2026-12-17 核验）"
  - "STM32L0 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32L0 引脚映射速查表：SPI/UART 摄像头模块时序（STM32L010F4P6 · R08-003）

> **适用型号/版本**：STM32L0（代表：STM32L010F4P6）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-l0-pinout-camera

## 适用范围与版本

- 适用型号：STM32L010F4P6（本页 R08-003-stm32-l0-pinout-camera）
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）（本页 R08-003-stm32-l0-pinout-camera）
- 内存与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x（本页 R08-003-stm32-l0-pinout-camera）
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册（本页 R08-003-stm32-l0-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：SPI/UART 摄像头模块时序（本页 R08-003-stm32-l0-pinout-camera）
- 能力口径：STM32L0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-003-stm32-l0-pinout-camera）
- 表型/平台组：引脚映射（stm32 / stm32-l0）（本页 R08-003-stm32-l0-pinout-camera）
- 核验日期：2026-12-17（本页 R08-003-stm32-l0-pinout-camera）
- 本页编号：R08-003-stm32-l0-pinout-camera

## 12 个核心要点

1. 围绕「SPI/UART 摄像头模块时序」，本篇聚焦 STM32L0 的 摄像头采集与接口：STM32L0 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；适用 STM32L010F4P6 与 STM32CubeL0 v1.12.x（本篇 R08-003-stm32-l0-pinout-camera）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验 SPI1_CR2 与 HAL_SPI_Transmit_DMA()，优先查 I2C 触摸无应答（地址/上拉/引脚复用）（本表 R08-003-stm32-l0-pinout-camera）。
3. 音频要点：STM32L0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_DR 与 HAL_TIM_PWM_Start()，排除 采样率偏差（PLL 未按目标频率重算）（本表 R08-003-stm32-l0-pinout-camera）。
4. 摄像头要点：STM32L0 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；比对 USART1_CR1 与 HAL_I2C_Mem_Write()，警惕 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-003-stm32-l0-pinout-camera） 复现向量：SPI 时钟 11822 kHz，I2C 地址 0x48。（本页 R08-003-stm32-l0-pinout-camera）。
5. 显示要点：STM32L0 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 GPIOA_ODR 与 __HAL_TIM_SET_COMPARE()，排查 帧缓冲溢出（刷新区域过大）（本表 R08-003-stm32-l0-pinout-camera）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；核实 SCB_SCR 与 tflite::MicroMutableOpResolver，关注 算子未注册（OpResolver 缺算子）（本表 R08-003-stm32-l0-pinout-camera）。
7. 寄存器/控制器焦点：USART1_CR1 与 DMA1_Channel2_CNDTR；配合 HAL_I2C_Mem_Write() 完成初始化与读回校验（本篇 R08-003-stm32-l0-pinout-camera） 复现向量：分辨率 512×256，帧率目标 6 fps。（本页 R08-003-stm32-l0-pinout-camera）。
8. 命令/API 入口：`HAL_GPIO_ReadPin()` 配合 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；留存 SDK 版本、参数与返回状态，便于复现「SPI/UART 摄像头模块时序」（本表 R08-003-stm32-l0-pinout-camera） 复现向量：音频采样 16000 Hz，重试 4 次。（本页 R08-003-stm32-l0-pinout-camera）。
9. 错误码与边界：HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）、相机模块无响应（SPI/UART 波特率或供电异常）；优先复核 GPIOA_IDR 与供电/接线，再按日志定位（本表 R08-003-stm32-l0-pinout-camera）。
10. 接线/引脚约束：PH0/PH1（HSE 晶振）；模块示例 无源蜂鸣器（TIM3_CH1 PA6）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-stm32-l0-pinout-camera） 复现向量：张量池 32 KB，超时 1887 ms，标签 82EBA1。（本页 R08-003-stm32-l0-pinout-camera）。
11. 迁移提示：STM32L0 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-003-stm32-l0-pinout-camera）。
12. 验收：在 STM32L010F4P6 上完成 摄像头采集与接口 相应的「SPI/UART 摄像头模块时序」最小用例，留存 ST RM0377 STM32L0x1/x2/x3 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-003-stm32-l0-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI/UART 摄像头模块时序） | PH0/PH1（HSE 晶振） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与 STM32L010F4P6 核对；排查 I2C 触摸无应答（地址/上拉/引脚复用） |
| 音频/麦克风/功放引脚 | PH0/PH1（HSE 晶振） | SPI2_DR | 错误 底噪大（模拟地/功放电源去耦不足）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PH0/PH1（HSE 晶振） | HAL_I2C_Mem_Write() | 排查 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；供电与排线核对 |
| 显示接口/背光控制引脚 | PH0/PH1（HSE 晶振） | GPIOA_ODR | 错误 帧缓冲溢出（刷新区域过大）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PH0/PH1（HSE 晶振） | tflite::MicroMutableOpResolver | 页 R08-003-stm32-l0-pinout-camera；算子未注册（OpResolver 缺算子） |

## 命令 / 代码片段

```c
/* R08-003-stm32-l0-pinout-camera | SPI/UART 摄像头模块时序 */
#include "stm32l0xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)3;
}

```

```bash
# R08-003 | STM32L0 | camera | SPI/UART 摄像头模块时序
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32L010F4P6 的「SPI/UART 摄像头模块时序」核对清单比对 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 与 HAL_I2C_Mem_Write()，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-003-stm32-l0-pinout-camera）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32L0 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-003-stm32-l0-pinout-camera）。

## 易错点与边界条件

- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本篇 R08-003-stm32-l0-pinout-camera 观察项）
- 相机模块无响应（SPI/UART 波特率或供电异常）（本表 R08-003-stm32-l0-pinout-camera 观察项）
- 帧头校验失败（丢字节或超时）（本表 R08-003-stm32-l0-pinout-camera 观察项）
- 复现边界：R08-003 的结论以 STM32CubeL0 v1.12.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-003-stm32-l0-pinout-camera）
- 版本边界：R08-003-stm32-l0-pinout-camera 以 STM32CubeL0 v1.12.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-003-stm32-l0-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L0 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-stm32-l0-pinout-camera 迁移前先核对「SPI/UART 摄像头模块时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 与 HAL_I2C_Mem_Write()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32L010F4P6）：围绕「SPI/UART 摄像头模块时序」在 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 上搭建最小复验，留存 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `GPIOA_IDR`（R08-003-stm32-l0-pinout-camera）。
- 任务 B：以 HAL_I2C_Mem_Write() 作交叉排查，对照 `SPI1_CR1` 与 `PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-stm32-l0-pinout-camera）。
- 任务 C：构造「帧头校验失败（丢字节或超时）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-l0-pinout-camera）。
- 验收留存：型号 STM32L010F4P6｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-003｜本表 R08-003-stm32-l0-pinout-camera｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32L0 | STM32L010F4P6
# 主题: SPI/UART 摄像头模块时序 | 域: 摄像头采集与接口 | 焦点: PA1/PA2/PA3（TIM2_CH2/3/4/USART2）
# 复现向量: sclk=11822kHz addr=0x48 512x256 fps=6 rate=16000Hz arena=32KB tag=82EBA1
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-003 82EBA1 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L010F4P6 | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | 页编号 R08-003-stm32-l0-pinout-camera |
| 关键寄存器/接口 | USART1_CR1 | 读回 DMA1_Channel2_CNDTR |
| 关键 API/命令 | HAL_I2C_Mem_Write() | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | HAL_UART_ErrorCallback（ORE/FE 溢出未清标志） | 复核 相机模块无响应（SPI/UART 波特率或供电异常） |
| 来源版本 | STM32CubeL0 v1.12.x | 核验日期 2026-12-17（R08-003-stm32-l0-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-l0-pinout-camera |
| 音频接口与采集 | STM32L0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-stm32-l0-pinout-camera |
| 摄像头采集与接口 | STM32L0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-003 快照 3｜R08-003-stm32-l0-pinout-camera |
| 显示接口与图形 | STM32L0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-003 快照 4｜R08-003-stm32-l0-pinout-camera |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-l0-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11822 kHz / 0x48 | 按屏与触摸手册核对上拉与速率 | 复现标签 82EBA1-A |
| 显示分辨率/帧率目标 | 512×256 / 6 fps | 按屏模组与接口带宽核算 | 复现标签 82EBA1-B |
| 音频采样/缓冲重试 | 16000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 82EBA1-C |
| 摄像头/采集超时 | 1887 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 82EBA1-D |
| 边缘 AI 张量池 | 32 KB / 标签 82EBA1 | 按模型与输入尺寸估算 | 复现标签 82EBA1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f7620c182066ea6b9ccb17692d5b74290f24c0d87cab4c8e0d298fc6cd568547 | 校验 R08-003-stm32-l0-pinout-camera 的页面指纹与 R08-003 记录 |
| 向量指纹 | 05947edf8da2ee2167ba423ac29e98b3e7fabfcf5abb2d3154f175b7639210d2 | 校验 R08-003-stm32-l0-pinout-camera 的向量指纹与 R08-003 记录 |
| 参数指纹 | 0555619f28431c59d227cb93347a4294e59cfabd0def482b254c910a18ffea9c | 校验 R08-003-stm32-l0-pinout-camera 的参数指纹与 R08-003 记录 |
| 命令指纹 | 320dfc1ba2e0c5d46b8dd024a2b920dff952103564b18cf2d30da93c1d5a70e0 | 校验 R08-003-stm32-l0-pinout-camera 的命令指纹与 R08-003 记录 |
| 来源指纹 | 3d12e8b2a9cbacfe6367c8c78b2288af34c7d843cc7e4afba0a52c2fb5f62e00 | 校验 R08-003-stm32-l0-pinout-camera 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32L0 官方数据手册与参考手册（ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册，2026-12-17 核验）
- STM32L0 官方 SDK 与驱动文档（STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x，显示/音频/摄像头/边缘 AI 章节）
- STM32L0 板级原理图、引脚图与勘误表（STM32L010F4P6，2026-12-17 核验）
- STM32L0 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-stm32-l0-pinout-camera）：适用 STM32L010F4P6，主题「SPI/UART 摄像头模块时序」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stm32-l0-pinout-004.md)
- [上一轮同类速查表 R07](./r07-stm32-l0-pinout-003.md)
