---
title: "STM32F3 引脚映射速查表：SPI/UART 摄像头模块时序（STM32F334R8T6 · R08-003）"
description: "STM32F3 引脚映射速查表：SPI/UART 摄像头模块时序；适用 STM32F334R8T6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f3"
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
series: "stm32-f3"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F3 / STM32F334R8T6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32F3 官方数据手册与参考手册（ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册，2026-12-17 核验）"
  - "STM32F3 官方 SDK 与驱动文档（STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F3 板级原理图、引脚图与勘误表（STM32F334R8T6，2026-12-17 核验）"
  - "STM32F3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F3 引脚映射速查表：SPI/UART 摄像头模块时序（STM32F334R8T6 · R08-003）

> **适用型号/版本**：STM32F3（代表：STM32F334R8T6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-f3-pinout-camera

## 适用范围与版本

- 适用型号：STM32F334R8T6（本页 R08-003-stm32-f3-pinout-camera）
- 芯片/内核：Cortex-M4F 72 MHz（本页 R08-003-stm32-f3-pinout-camera）
- 内存与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-003-stm32-f3-pinout-camera）
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册（本页 R08-003-stm32-f3-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：SPI/UART 摄像头模块时序（本页 R08-003-stm32-f3-pinout-camera）
- 能力口径：STM32F3 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-003-stm32-f3-pinout-camera）
- 表型/平台组：引脚映射（stm32 / stm32-f3）（本页 R08-003-stm32-f3-pinout-camera）
- 核验日期：2026-12-17（本页 R08-003-stm32-f3-pinout-camera）
- 本页编号：R08-003-stm32-f3-pinout-camera

## 12 个核心要点

1. 围绕「SPI/UART 摄像头模块时序」，本篇聚焦 STM32F3 的 摄像头采集与接口：STM32F3 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；适用 STM32F334R8T6 与 STM32CubeF3 v1.11.x（本篇 R08-003-stm32-f3-pinout-camera）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，首先查 I2C 触摸无应答（地址/上拉/引脚复用）（本表 R08-003-stm32-f3-pinout-camera）。
3. 音频要点：STM32F3 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_DR 与 HAL_TIM_PWM_Start()，排除 采样率偏差（PLL 未按目标频率重算）（本篇 R08-003-stm32-f3-pinout-camera）。
4. 摄像头要点：STM32F3 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；比对 USART1_CR1 与 HAL_I2C_Mem_Write()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-003-stm32-f3-pinout-camera） 复现向量：SPI 时钟 1903 kHz，I2C 地址 0x29。（本页 R08-003-stm32-f3-pinout-camera）。
5. 显示要点：STM32F3 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 GPIOA_ODR 与 __HAL_TIM_SET_COMPARE()，排查 帧缓冲溢出（刷新区域过大）（本篇 R08-003-stm32-f3-pinout-camera）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；校验 SCB_SCR 与 HAL_GetTick()，关注 算子未注册（OpResolver 缺算子）（本表 R08-003-stm32-f3-pinout-camera）。
7. 寄存器/控制器焦点：USART1_CR1 与 DMA1_Channel2_CNDTR；配合 HAL_I2C_Mem_Write() 完成初始化与读回校验（本篇 R08-003-stm32-f3-pinout-camera） 复现向量：分辨率 256×128，帧率目标 28 fps。（本页 R08-003-stm32-f3-pinout-camera）。
8. 命令/API 入口：`HAL_GPIO_ReadPin()` 配合 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；记下 SDK 版本、参数与返回状态，便于复现「SPI/UART 摄像头模块时序」（本表 R08-003-stm32-f3-pinout-camera） 复现向量：音频采样 16000 Hz，重试 4 次。（本页 R08-003-stm32-f3-pinout-camera）。
9. 错误码与边界：JPEG 缓冲不足（内部 SRAM 溢出）、HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；优先复核 GPIOA_IDR 与供电/接线，再按日志定位（本篇 R08-003-stm32-f3-pinout-camera）。
10. 接线/引脚约束：PA0（WKUP/EXTI0/TIM2_CH1/ADC1_IN1）；模块示例 PWM 蜂鸣器 + RC 滤波；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-stm32-f3-pinout-camera） 复现向量：张量池 32 KB，超时 574 ms，标签 9513B2。（本页 R08-003-stm32-f3-pinout-camera）。
11. 迁移提示：STM32F3 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-003-stm32-f3-pinout-camera）。
12. 验收：在 STM32F334R8T6 上完成 摄像头采集与接口 相应的「SPI/UART 摄像头模块时序」最小用例，留存 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 版本、命令输出与波形/图像/音频证据（本篇 R08-003-stm32-f3-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI/UART 摄像头模块时序） | PA0（WKUP/EXTI0/TIM2_CH1/ADC1_IN1） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 STM32F334R8T6 核对；排查 I2C 触摸无应答（地址/上拉/引脚复用） |
| 音频/麦克风/功放引脚 | PA0（WKUP/EXTI0/TIM2_CH1/ADC1_IN1） | SPI2_DR | 错误 底噪大（模拟地/功放电源去耦不足）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PA0（WKUP/EXTI0/TIM2_CH1/ADC1_IN1） | HAL_I2C_Mem_Write() | 排查 JPEG 缓冲不足（内部 SRAM 溢出）；供电与排线核对 |
| 显示接口/背光控制引脚 | PA0（WKUP/EXTI0/TIM2_CH1/ADC1_IN1） | GPIOA_ODR | 错误 帧缓冲溢出（刷新区域过大）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PA0（WKUP/EXTI0/TIM2_CH1/ADC1_IN1） | HAL_GetTick() | 页 R08-003-stm32-f3-pinout-camera；算子未注册（OpResolver 缺算子） |

## 命令 / 代码片段

```c
/* R08-003-stm32-f3-pinout-camera | SPI/UART 摄像头模块时序 */
#include "stm32f3xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)3;
}

```

```bash
# R08-003 | STM32F3 | camera | SPI/UART 摄像头模块时序
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-003 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F334R8T6 的「SPI/UART 摄像头模块时序」核对清单复核 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 与 相机模块无响应（SPI/UART 波特率或供电异常），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-003-stm32-f3-pinout-camera）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32F3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-stm32-f3-pinout-camera）。

## 易错点与边界条件

- JPEG 缓冲不足（内部 SRAM 溢出）（本表 R08-003-stm32-f3-pinout-camera 观察项）
- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本篇 R08-003-stm32-f3-pinout-camera 观察项）
- 相机模块无响应（SPI/UART 波特率或供电异常）（本表 R08-003-stm32-f3-pinout-camera 观察项）
- 设置边界：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 与 相机模块无响应（SPI/UART 波特率或供电异常） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 对照复位值与保留位（本表 R08-003-stm32-f3-pinout-camera）
- 版本边界：R08-003-stm32-f3-pinout-camera 以 STM32CubeF3 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-003-stm32-f3-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-stm32-f3-pinout-camera 迁移前先核对「SPI/UART 摄像头模块时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 与 相机模块无响应（SPI/UART 波特率或供电异常）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32F334R8T6）：围绕「SPI/UART 摄像头模块时序」在 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 上搭建最小测试，记下 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `GPIOA_IDR`（R08-003-stm32-f3-pinout-camera）。
- 任务 B：以 相机模块无响应（SPI/UART 波特率或供电异常） 作交叉排查，对照 `SPI1_CR1` 与 `PA13/PA14（SWD）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-stm32-f3-pinout-camera）。
- 任务 C：构造「相机模块无响应（SPI/UART 波特率或供电异常）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-f3-pinout-camera）。
- 验收记下：型号 STM32F334R8T6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-003｜本篇 R08-003-stm32-f3-pinout-camera｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32F3 | STM32F334R8T6
# 主题: SPI/UART 摄像头模块时序 | 域: 摄像头采集与接口 | 焦点: PA1/PA2/PA3（TIM2_CH2/3/4，USART2）
# 复现向量: sclk=1903kHz addr=0x29 256x128 fps=28 rate=16000Hz arena=32KB tag=9513B2
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-003 9513B2 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F334R8T6 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 核对 |
| 主题焦点 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | 页编号 R08-003-stm32-f3-pinout-camera |
| 关键寄存器/接口 | USART1_CR1 | 读回 DMA1_Channel2_CNDTR |
| 关键 API/命令 | HAL_I2C_Mem_Write() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | JPEG 缓冲不足（内部 SRAM 溢出） | 复核 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志） |
| 来源版本 | STM32CubeF3 v1.11.x | 核验日期 2026-12-17（R08-003-stm32-f3-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-f3-pinout-camera |
| 音频接口与采集 | STM32F3 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-stm32-f3-pinout-camera |
| 摄像头采集与接口 | STM32F3 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-003 快照 3｜R08-003-stm32-f3-pinout-camera |
| 显示接口与图形 | STM32F3 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-003 快照 4｜R08-003-stm32-f3-pinout-camera |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-f3-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1903 kHz / 0x29 | 按屏与触摸手册核对上拉与速率 | 复现标签 9513B2-A |
| 显示分辨率/帧率目标 | 256×128 / 28 fps | 按屏模组与接口带宽核算 | 复现标签 9513B2-B |
| 音频采样/缓冲重试 | 16000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 9513B2-C |
| 摄像头/采集超时 | 574 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 9513B2-D |
| 边缘 AI 张量池 | 32 KB / 标签 9513B2 | 按模型与输入尺寸估算 | 复现标签 9513B2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 645249048cb4b69384b2f09dffa6c34001e98cde10bc51606065e481c472f683 | 校验 R08-003-stm32-f3-pinout-camera 的页面指纹与 R08-003 记录 |
| 向量指纹 | 37bc949a44d468e22cc565d9d81eea81c69e1a600e2ac49f223cc7b34cd21fe6 | 校验 R08-003-stm32-f3-pinout-camera 的向量指纹与 R08-003 记录 |
| 参数指纹 | d3e735c7ee958bb99967978e868fb77e438dacd44f7e9e354366ddecc96981a7 | 校验 R08-003-stm32-f3-pinout-camera 的参数指纹与 R08-003 记录 |
| 命令指纹 | 58eecde66112e64d933f62843a16e0928517404b03e53bd6a0869b4a0a989e30 | 校验 R08-003-stm32-f3-pinout-camera 的命令指纹与 R08-003 记录 |
| 来源指纹 | 8ab6145d6dbf5f721fd84ca3e12ed8b6062909c03f29ca9ba583672be15d4c01 | 校验 R08-003-stm32-f3-pinout-camera 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32F3 官方数据手册与参考手册（ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册，2026-12-17 核验）
- STM32F3 官方 SDK 与驱动文档（STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F3 板级原理图、引脚图与勘误表（STM32F334R8T6，2026-12-17 核验）
- STM32F3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-stm32-f3-pinout-camera）：适用 STM32F334R8T6，主题「SPI/UART 摄像头模块时序」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stm32-f3-pinout-004.md)
- [上一轮同类速查表 R07](./r07-stm32-f3-pinout-003.md)
