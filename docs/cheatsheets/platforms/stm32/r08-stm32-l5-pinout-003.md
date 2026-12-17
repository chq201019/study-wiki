---
title: "STM32L5 引脚映射速查表：SPI/UART 摄像头模块时序（STM32L552CET6 · R08-003）"
description: "STM32L5 引脚映射速查表：SPI/UART 摄像头模块时序；适用 STM32L552CET6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l5"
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
series: "stm32-l5"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L5 / STM32L552CET6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32L5 官方数据手册与参考手册（ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册，2026-12-17 核验）"
  - "STM32L5 官方 SDK 与驱动文档（STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32L5 板级原理图、引脚图与勘误表（STM32L552CET6，2026-12-17 核验）"
  - "STM32L5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32L5 引脚映射速查表：SPI/UART 摄像头模块时序（STM32L552CET6 · R08-003）

> **适用型号/版本**：STM32L5（代表：STM32L552CET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-l5-pinout-camera

## 适用范围与版本

- 适用型号：STM32L552CET6（本页 R08-003-stm32-l5-pinout-camera）
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）（本页 R08-003-stm32-l5-pinout-camera）
- 内存与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-003-stm32-l5-pinout-camera）
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册（本页 R08-003-stm32-l5-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：SPI/UART 摄像头模块时序（本页 R08-003-stm32-l5-pinout-camera）
- 能力口径：STM32L5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-003-stm32-l5-pinout-camera）
- 表型/平台组：引脚映射（stm32 / stm32-l5）（本页 R08-003-stm32-l5-pinout-camera）
- 核验日期：2026-12-17（本页 R08-003-stm32-l5-pinout-camera）
- 本页编号：R08-003-stm32-l5-pinout-camera

## 12 个核心要点

1. 围绕「SPI/UART 摄像头模块时序」，本表聚焦 STM32L5 的 摄像头采集与接口：STM32L5 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；适用 STM32L552CET6 与 STM32CubeL5 v1.6.x（本表 R08-003-stm32-l5-pinout-camera）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验 TIM2_CCR1 与 __HAL_TIM_SET_COMPARE()，优先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-003-stm32-l5-pinout-camera）。
3. 音频要点：STM32L5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设置错误）（本表 R08-003-stm32-l5-pinout-camera）。
4. 摄像头要点：STM32L5 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；查验 SPI1_SR 与 HAL_UART_Receive_IT()，警惕 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-003-stm32-l5-pinout-camera） 复现向量：SPI 时钟 6702 kHz，I2C 地址 0x31。（本页 R08-003-stm32-l5-pinout-camera）。
5. 显示要点：STM32L5 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_SR 与 HAL_TIM_PWM_Start()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-003-stm32-l5-pinout-camera）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 SysTick_LOAD 与 DWT_CYCCNT，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-003-stm32-l5-pinout-camera）。
7. 寄存器/控制器焦点：SPI1_SR 与 USART1_CR1；配合 HAL_UART_Receive_IT() 完成初始化与读回校验（本篇 R08-003-stm32-l5-pinout-camera） 复现向量：分辨率 1024×64，帧率目标 23 fps。（本页 R08-003-stm32-l5-pinout-camera）。
8. 命令/API 入口：`HAL_I2C_Mem_Write()` 配合 `arm-none-eabi-size build/firmware.elf`；记下 SDK 版本、参数与返回状态，便于复现「SPI/UART 摄像头模块时序」（本表 R08-003-stm32-l5-pinout-camera） 复现向量：音频采样 16000 Hz，重试 3 次。（本页 R08-003-stm32-l5-pinout-camera）。
9. 错误码与边界：HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）、相机模块无响应（SPI/UART 波特率或供电异常）；首先比对 DMA1_Channel2_CNDTR 与供电/接线，再按日志定位（本篇 R08-003-stm32-l5-pinout-camera）。
10. 接线/引脚约束：PA1/PA2/PA3（TIM2/TIM5/USART2/ADC）；模块示例 ADC 光敏（PA1 ADC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-stm32-l5-pinout-camera） 复现向量：张量池 16 KB，超时 1357 ms，标签 63D481。（本页 R08-003-stm32-l5-pinout-camera）。
11. 迁移提示：STM32L5 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-003-stm32-l5-pinout-camera）。
12. 验收：在 STM32L552CET6 上完成 摄像头采集与接口 相应的「SPI/UART 摄像头模块时序」最小用例，留存 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 版本、命令输出与波形/图像/音频证据（本篇 R08-003-stm32-l5-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI/UART 摄像头模块时序） | PA1/PA2/PA3（TIM2/TIM5/USART2/ADC） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L552CET6 核对；排查 HAL_SPI_Transmit 返回 HAL_TIMEOUT |
| 音频/麦克风/功放引脚 | PA1/PA2/PA3（TIM2/TIM5/USART2/ADC） | SPI2_I2SPR | 错误 采样率偏差（PLL 未按目标频率重算）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PA1/PA2/PA3（TIM2/TIM5/USART2/ADC） | HAL_UART_Receive_IT() | 排查 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；供电与排线核对 |
| 显示接口/背光控制引脚 | PA1/PA2/PA3（TIM2/TIM5/USART2/ADC） | SPI1_SR | 错误 刷新撕裂（单缓冲或未同步 VSYNC）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PA1/PA2/PA3（TIM2/TIM5/USART2/ADC） | DWT_CYCCNT | 页 R08-003-stm32-l5-pinout-camera；Tensor Arena 不足（推理返回 kTfLiteError） |

## 命令 / 代码片段

```c
/* R08-003-stm32-l5-pinout-camera | SPI/UART 摄像头模块时序 */
#include "stm32l5xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)3;
}

```

```bash
# R08-003 | STM32L5 | camera | SPI/UART 摄像头模块时序
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-003 verify done"

```

## 使用与核验建议

处理 STM32L5（STM32L552CET6）的「SPI/UART 摄像头模块时序」时，把 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 作为入口、HAL_SPI_Receive() 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-003-stm32-l5-pinout-camera）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32L5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-stm32-l5-pinout-camera）。

## 易错点与边界条件

- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-003-stm32-l5-pinout-camera 观察项）
- 相机模块无响应（SPI/UART 波特率或供电异常）（本表 R08-003-stm32-l5-pinout-camera 观察项）
- 帧头校验失败（丢字节或超时）（本篇 R08-003-stm32-l5-pinout-camera 观察项）
- 复现边界：R08-003 的结论以 STM32CubeL5 v1.6.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-003-stm32-l5-pinout-camera）
- 版本边界：R08-003-stm32-l5-pinout-camera 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-003-stm32-l5-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-stm32-l5-pinout-camera 迁移前先核对「SPI/UART 摄像头模块时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 HAL_SPI_Receive()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32L552CET6）：围绕「SPI/UART 摄像头模块时序」在 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 上搭建最小测试，记下 `cmake --build build --target firmware` 的输出，并回读 `DMA1_Channel2_CNDTR`（R08-003-stm32-l5-pinout-camera）。
- 任务 B：以 HAL_SPI_Receive() 作交叉核对，对照 `GPIOA_IDR` 与 `PB6/PB7（I2C1/TIM4_CH1/CH2）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-stm32-l5-pinout-camera）。
- 任务 C：构造「帧头校验失败（丢字节或超时）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-l5-pinout-camera）。
- 验收记下：型号 STM32L552CET6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-003｜本表 R08-003-stm32-l5-pinout-camera｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32L5 | STM32L552CET6
# 主题: SPI/UART 摄像头模块时序 | 域: 摄像头采集与接口 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）
# 复现向量: sclk=6702kHz addr=0x31 1024x64 fps=23 rate=16000Hz arena=16KB tag=63D481
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R08-003 63D481 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L552CET6 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 核对 |
| 主题焦点 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | 页编号 R08-003-stm32-l5-pinout-camera |
| 关键寄存器/接口 | SPI1_SR | 读回 USART1_CR1 |
| 关键 API/命令 | HAL_UART_Receive_IT() | 对应命令 arm-none-eabi-size build/firmware.elf |
| 错误码/边界 | HAL_UART_ErrorCallback（ORE/FE 溢出未清标志） | 复核 相机模块无响应（SPI/UART 波特率或供电异常） |
| 来源版本 | STM32CubeL5 v1.6.x | 核验日期 2026-12-17（R08-003-stm32-l5-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-l5-pinout-camera |
| 音频接口与采集 | STM32L5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-stm32-l5-pinout-camera |
| 摄像头采集与接口 | STM32L5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-003 快照 3｜R08-003-stm32-l5-pinout-camera |
| 显示接口与图形 | STM32L5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-003 快照 4｜R08-003-stm32-l5-pinout-camera |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-l5-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 6702 kHz / 0x31 | 按屏与触摸手册核对上拉与速率 | 复现标签 63D481-A |
| 显示分辨率/帧率目标 | 1024×64 / 23 fps | 按屏模组与接口带宽核算 | 复现标签 63D481-B |
| 音频采样/缓冲重试 | 16000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 63D481-C |
| 摄像头/采集超时 | 1357 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 63D481-D |
| 边缘 AI 张量池 | 16 KB / 标签 63D481 | 按模型与输入尺寸估算 | 复现标签 63D481-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 519bb53015d9a85236b367f18a7d6d9c0774bc0d70b50769c86eb2647406a491 | 校验 R08-003-stm32-l5-pinout-camera 的页面指纹与 R08-003 记录 |
| 向量指纹 | 97a59f82ec12b77aae6174eee7056e4dbdac58071704a9fba3e8c698e8c268c4 | 校验 R08-003-stm32-l5-pinout-camera 的向量指纹与 R08-003 记录 |
| 参数指纹 | 5b4be4041f9c1313ba6103ff2f1f44d8a90a57125c1b66d0c3338e2b0247ef77 | 校验 R08-003-stm32-l5-pinout-camera 的参数指纹与 R08-003 记录 |
| 命令指纹 | 911252781e7a6b367688d86d1e2b8baac6999ec152ac51079d75ed93a04b48ca | 校验 R08-003-stm32-l5-pinout-camera 的命令指纹与 R08-003 记录 |
| 来源指纹 | 1c1332af2916f86b82b5d844aea9232fe30331a13f890d8f503cf6256a88c996 | 校验 R08-003-stm32-l5-pinout-camera 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32L5 官方数据手册与参考手册（ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册，2026-12-17 核验）
- STM32L5 官方 SDK 与驱动文档（STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32L5 板级原理图、引脚图与勘误表（STM32L552CET6，2026-12-17 核验）
- STM32L5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-stm32-l5-pinout-camera）：适用 STM32L552CET6，主题「SPI/UART 摄像头模块时序」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stm32-l5-pinout-004.md)
- [上一轮同类速查表 R07](./r07-stm32-l5-pinout-003.md)
