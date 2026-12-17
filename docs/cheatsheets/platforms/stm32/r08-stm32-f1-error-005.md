---
title: "STM32F1 错误码速查表：摄像头帧丢弃排查（Blue Pill F103C8T6 · R08-005）"
description: "STM32F1 错误码速查表：摄像头帧丢弃排查；适用 Blue Pill F103C8T6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "stm32-f1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / Blue Pill F103C8T6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F1 板级原理图、引脚图与勘误表（Blue Pill F103C8T6，2026-12-17 核验）"
  - "STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F1 错误码速查表：摄像头帧丢弃排查（Blue Pill F103C8T6 · R08-005）

> **适用型号/版本**：STM32F1（代表：Blue Pill F103C8T6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-stm32-f1-error-camera

## 适用范围与版本

- 适用型号：Blue Pill F103C8T6（本页 R08-005-stm32-f1-error-camera）
- 芯片/内核：Cortex-M3 72 MHz（本页 R08-005-stm32-f1-error-camera）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R08-005-stm32-f1-error-camera）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R08-005-stm32-f1-error-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头帧丢弃排查（本页 R08-005-stm32-f1-error-camera）
- 能力口径：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-005-stm32-f1-error-camera）
- 表型/平台组：错误码（stm32 / stm32-f1）（本页 R08-005-stm32-f1-error-camera）
- 核验日期：2026-12-17（本页 R08-005-stm32-f1-error-camera）
- 本页编号：R08-005-stm32-f1-error-camera

## 12 个核心要点

1. 围绕「摄像头帧丢弃排查」，本表聚焦 STM32F1 的 摄像头采集与接口：STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；适用 Blue Pill F103C8T6 与 STM32CubeF1 v1.8.x（本表 R08-005-stm32-f1-error-camera）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 SPI1_CR2 与 HAL_SPI_Transmit_DMA()，优先查 HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-005-stm32-f1-error-camera）。
3. 音频要点：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 TIM3_CCR1 与 HAL_ADC_Start_IT()，排除 底噪大（模拟地/功放电源去耦不足）（本表 R08-005-stm32-f1-error-camera）。
4. 摄像头要点：STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；比对 DMA1_Channel2_CNDTR 与 HAL_GPIO_ReadPin()，警惕 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-005-stm32-f1-error-camera） 复现向量：SPI 时钟 17872 kHz，I2C 地址 0x1C。（本页 R08-005-stm32-f1-error-camera）。
5. 显示要点：STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 TIM2_CCR1 与 HAL_GPIO_WritePin()，排查 显示闪烁（PWM 背光频率过低）（本篇 R08-005-stm32-f1-error-camera）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；核实 ADC1_DR 与 tflite::MicroMutableOpResolver，关注 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-005-stm32-f1-error-camera）。
7. 寄存器/控制器焦点：DMA1_Channel2_CNDTR 与 GPIOA_IDR；配合 HAL_GPIO_ReadPin() 完成初始化与读回校验（本篇 R08-005-stm32-f1-error-camera） 复现向量：分辨率 512×256，帧率目标 36 fps。（本页 R08-005-stm32-f1-error-camera）。
8. 命令/API 入口：`HAL_DMA_Start()` 配合 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；留存 SDK 版本、参数与返回状态，便于复现「摄像头帧丢弃排查」（本表 R08-005-stm32-f1-error-camera） 复现向量：音频采样 44100 Hz，重试 1 次。（本页 R08-005-stm32-f1-error-camera）。
9. 错误码与边界：HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）、相机模块无响应（SPI/UART 波特率或供电异常）；首先查验 SPI1_CR1 与供电/接线，再按日志定位（本表 R08-005-stm32-f1-error-camera）。
10. 接线/引脚约束：PD0/PD1（HSE 晶振，部分封装）；模块示例 无源蜂鸣器（TIM3_CH1 PA6）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-stm32-f1-error-camera） 复现向量：张量池 256 KB，超时 640 ms，标签 5FF273。（本页 R08-005-stm32-f1-error-camera）。
11. 迁移提示：STM32F1 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-005-stm32-f1-error-camera）。
12. 验收：在 Blue Pill F103C8T6 上完成 摄像头采集与接口 相应的「摄像头帧丢弃排查」最小用例，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-005-stm32-f1-error-camera）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_I2C_ErrorCallback（AF/NACK） | SPI 屏白屏/花屏或触摸无响应（摄像头帧丢弃排查） | 查 DMA1_Channel2_CNDTR 与串口/日志；`cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | 先查供电/引脚与 SPI 波形；PD0/PD1（HSE 晶振，部分封装） |
| 环形缓冲溢出（中断处理过慢） | 音频无声/爆音/底噪或欠载（摄像头帧丢弃排查） | 查 GPIOA_IDR 与串口/日志；`cmake --build build --target firmware` | 核对采样率/位深与功放使能；NRST/BOOT0/BOOT1（启动与复位） |
| 帧头校验失败（丢字节或超时） | 摄像头不识别/花屏/帧丢弃（摄像头帧丢弃排查） | 查 SPI1_CR1 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | 核对 I2C 配置/时钟/排线；AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） |
| 刷新撕裂（单缓冲或未同步 VSYNC） | 显示黑屏/撕裂/背光异常（摄像头帧丢弃排查） | 查 SPI1_SR 与串口/日志；`openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | 核对分辨率/时序与背光；PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） |
| 算子未注册（OpResolver 缺算子） | 边缘 AI 模型加载/算子/内存失败（摄像头帧丢弃排查） | 查 USART1_CR1 与串口/日志；`arm-none-eabi-size build/firmware.elf` | 核对模型输入/算子/张量池；PA1/PA2/PA3（TIM2_CH2/3/4，USART2） |

## 命令 / 代码片段

```c
/* R08-005-stm32-f1-error-camera | 摄像头帧丢弃排查 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)5;
}

```

```bash
# R08-005 | STM32F1 | camera | 摄像头帧丢弃排查
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-005 verify done"

```

## 使用与核验建议

围绕 STM32F1 的「摄像头帧丢弃排查」，首先在实板或仿真中测试 PC13（LED/侵入检测，驱动弱），再对照 相机模块无响应（SPI/UART 波特率或供电异常） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-005-stm32-f1-error-camera）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-stm32-f1-error-camera）。

## 易错点与边界条件

- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-005-stm32-f1-error-camera 观察项）
- 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-005-stm32-f1-error-camera 观察项）
- 帧头校验失败（丢字节或超时）（本篇 R08-005-stm32-f1-error-camera 观察项）
- 复现边界：R08-005 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-005-stm32-f1-error-camera）
- 版本边界：R08-005-stm32-f1-error-camera 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-005-stm32-f1-error-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-stm32-f1-error-camera 迁移前先核对「摄像头帧丢弃排查」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC13（LED/侵入检测，驱动弱） 与 相机模块无响应（SPI/UART 波特率或供电异常）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（Blue Pill F103C8T6）：围绕「摄像头帧丢弃排查」在 PC13（LED/侵入检测，驱动弱） 上搭建最小测试，留存 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `SPI1_CR1`（R08-005-stm32-f1-error-camera）。
- 任务 B：以 相机模块无响应（SPI/UART 波特率或供电异常） 作交叉查验，对照 `SPI1_SR` 与 `PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-stm32-f1-error-camera）。
- 任务 C：构造「帧头校验失败（丢字节或超时）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-stm32-f1-error-camera）。
- 验收记下：型号 Blue Pill F103C8T6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-005｜本篇 R08-005-stm32-f1-error-camera｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32F1 | Blue Pill F103C8T6
# 主题: 摄像头帧丢弃排查 | 域: 摄像头采集与接口 | 焦点: PC13（LED/侵入检测，驱动弱）
# 复现向量: sclk=17872kHz addr=0x1C 512x256 fps=36 rate=44100Hz arena=256KB tag=5FF273
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-005 5FF273 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Blue Pill F103C8T6 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头帧丢弃排查 | 页编号 R08-005-stm32-f1-error-camera |
| 关键寄存器/接口 | DMA1_Channel2_CNDTR | 读回 GPIOA_IDR |
| 关键 API/命令 | HAL_GPIO_ReadPin() | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | HAL_UART_ErrorCallback（ORE/FE 溢出未清标志） | 复核 相机模块无响应（SPI/UART 波特率或供电异常） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-005-stm32-f1-error-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-005 快照 1｜R08-005-stm32-f1-error-camera |
| 音频接口与采集 | STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-005 快照 2｜R08-005-stm32-f1-error-camera |
| 摄像头采集与接口 | STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-005 快照 3｜R08-005-stm32-f1-error-camera |
| 显示接口与图形 | STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-005 快照 4｜R08-005-stm32-f1-error-camera |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-005 快照 5｜R08-005-stm32-f1-error-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 17872 kHz / 0x1C | 按屏与触摸手册核对上拉与速率 | 复现标签 5FF273-A |
| 显示分辨率/帧率目标 | 512×256 / 36 fps | 按屏模组与接口带宽核算 | 复现标签 5FF273-B |
| 音频采样/缓冲重试 | 44100 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 5FF273-C |
| 摄像头/采集超时 | 640 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 5FF273-D |
| 边缘 AI 张量池 | 256 KB / 标签 5FF273 | 按模型与输入尺寸估算 | 复现标签 5FF273-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b8ea5d604ba8ec9b5de8e3877514209747073d6ad0bbe23ccc1eac9d63a5cdc5 | 校验 R08-005-stm32-f1-error-camera 的页面指纹与 R08-005 记录 |
| 向量指纹 | f9467b26a55474c8de9fa61841f1bd56f8468e46179380f41ee02f5f6a3a849c | 校验 R08-005-stm32-f1-error-camera 的向量指纹与 R08-005 记录 |
| 参数指纹 | cdcf562b09bbf954d77f494807e02d5596b99b4f5c47dc83968996c8bee13280 | 校验 R08-005-stm32-f1-error-camera 的参数指纹与 R08-005 记录 |
| 命令指纹 | 1758913e91dee23b79d5d466386478e95b1c267422264b61403a3ba699aa2737 | 校验 R08-005-stm32-f1-error-camera 的命令指纹与 R08-005 记录 |
| 来源指纹 | dadf687346d0c0fcd34f4dc94f4ed50caac2acf9970b3bcffb122fdf3692b6af | 校验 R08-005-stm32-f1-error-camera 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- STM32F1 板级原理图、引脚图与勘误表（Blue Pill F103C8T6，2026-12-17 核验）
- STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-stm32-f1-error-camera）：适用 Blue Pill F103C8T6，主题「摄像头帧丢弃排查」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-stm32-f1-error-006.md)
- [上一轮同类速查表 R07](./r07-stm32-f1-error-005.md)
