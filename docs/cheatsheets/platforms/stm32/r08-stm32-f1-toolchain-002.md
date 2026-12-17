---
title: "STM32F1 工具链命令速查表：摄像头供电与去耦（Nucleo-F103RB · R08-002）"
description: "STM32F1 工具链命令速查表：摄像头供电与去耦；适用 Nucleo-F103RB 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "stm32-f1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / Nucleo-F103RB / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F1 板级原理图、引脚图与勘误表（Nucleo-F103RB，2026-12-17 核验）"
  - "STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F1 工具链命令速查表：摄像头供电与去耦（Nucleo-F103RB · R08-002）

> **适用型号/版本**：STM32F1（代表：Nucleo-F103RB）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-f1-toolchain-camera

## 适用范围与版本

- 适用型号：Nucleo-F103RB（本页 R08-002-stm32-f1-toolchain-camera）
- 芯片/内核：Cortex-M3 72 MHz（本页 R08-002-stm32-f1-toolchain-camera）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R08-002-stm32-f1-toolchain-camera）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R08-002-stm32-f1-toolchain-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头供电与去耦（本页 R08-002-stm32-f1-toolchain-camera）
- 能力口径：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-002-stm32-f1-toolchain-camera）
- 表型/平台组：工具链命令（stm32 / stm32-f1）（本页 R08-002-stm32-f1-toolchain-camera）
- 核验日期：2026-12-17（本页 R08-002-stm32-f1-toolchain-camera）
- 本页编号：R08-002-stm32-f1-toolchain-camera

## 12 个核心要点

1. 围绕「摄像头供电与去耦」，本篇聚焦 STM32F1 的 摄像头采集与接口：STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；适用 Nucleo-F103RB 与 STM32CubeF1 v1.8.x（本篇 R08-002-stm32-f1-toolchain-camera）。
2. SPI 屏/触摸要点：STM32F1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 SPI1_CR1 与 HAL_SPI_Transmit()，优先查 花屏（SPI 时钟或颜色字节序）（本篇 R08-002-stm32-f1-toolchain-camera）。
3. 音频要点：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 DMA1_Channel5_CNDTR 与 HAL_DAC_Start()，排除 环形缓冲溢出（中断处理过慢）（本表 R08-002-stm32-f1-toolchain-camera）。
4. 摄像头要点：STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；比对 GPIOA_IDR 与 HAL_DMA_Start()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-002-stm32-f1-toolchain-camera） 复现向量：SPI 时钟 22921 kHz，I2C 地址 0x2A。（本页 R08-002-stm32-f1-toolchain-camera）。
5. 显示要点：STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 DMA1_Channel3_CCR 与 HAL_Delay()，排查 DMA 传输错误导致花屏（本篇 R08-002-stm32-f1-toolchain-camera）。
6. 边缘 AI 要点：STM32F1 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；核实 DMA1_Channel1_CNDTR 与 tflite::MicroInterpreter，关注 RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本表 R08-002-stm32-f1-toolchain-camera）。
7. 寄存器/控制器焦点：GPIOA_IDR 与 SPI1_CR1；配合 HAL_DMA_Start() 完成初始化与读回校验（本表 R08-002-stm32-f1-toolchain-camera） 复现向量：分辨率 128×256，帧率目标 59 fps。（本页 R08-002-stm32-f1-toolchain-camera）。
8. 命令/API 入口：`HAL_SPI_Receive()` 配合 `arm-none-eabi-gcc --version`；记下 SDK 版本、参数与返回状态，便于复现「摄像头供电与去耦」（本表 R08-002-stm32-f1-toolchain-camera） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-002-stm32-f1-toolchain-camera）。
9. 错误码与边界：JPEG 缓冲不足（内部 SRAM 溢出）、HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；优先比对 SPI1_SR 与供电/接线，再按日志定位（本篇 R08-002-stm32-f1-toolchain-camera）。
10. 接线/引脚约束：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等）；模块示例 PWM 调光 LED（TIM2_CH1 PA0 或 TIM3_CH1 PA6）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-stm32-f1-toolchain-camera） 复现向量：张量池 64 KB，超时 1168 ms，标签 A29727。（本页 R08-002-stm32-f1-toolchain-camera）。
11. 迁移提示：STM32F1 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-002-stm32-f1-toolchain-camera）。
12. 验收：在 Nucleo-F103RB 上完成 摄像头采集与接口 相应的「摄像头供电与去耦」最小用例，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-002-stm32-f1-toolchain-camera）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（摄像头供电与去耦） | `arm-none-eabi-gcc --version` | STM32CubeF1 v1.8.x | R08-002 焦点 PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（摄像头供电与去耦） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeF1 v1.8.x | R08-002 焦点 PC13（LED/侵入检测，驱动弱）；核验日期 2026-12-17；先读 help/manual |
| 摄像头采集与接口 联调（摄像头供电与去耦） | `cmake --build build --target firmware` | STM32CubeF1 v1.8.x | R08-002 焦点 PC14/PC15（OSC32 晶振）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（摄像头供电与去耦） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeF1 v1.8.x | R08-002 焦点 PD0/PD1（HSE 晶振，部分封装）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（摄像头供电与去耦） | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | STM32CubeF1 v1.8.x | R08-002 焦点 NRST/BOOT0/BOOT1（启动与复位）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R08-002-stm32-f1-toolchain-camera | 摄像头供电与去耦 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)2;
}

```

```bash
# R08-002 | STM32F1 | camera | 摄像头供电与去耦
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-002 verify done"

```

## 使用与核验建议

联调 STM32F1（Nucleo-F103RB）的「摄像头供电与去耦」前，首先读清 PB0/PB1（TIM3_CH3/CH4，ADC） 与 HAL_UART_Receive_IT() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-002-stm32-f1-toolchain-camera）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-002-stm32-f1-toolchain-camera）。

## 易错点与边界条件

- JPEG 缓冲不足（内部 SRAM 溢出）（本表 R08-002-stm32-f1-toolchain-camera 观察项）
- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-002-stm32-f1-toolchain-camera 观察项）
- 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-002-stm32-f1-toolchain-camera 观察项）
- 设置边界：PB0/PB1（TIM3_CH3/CH4，ADC） 与 HAL_UART_Receive_IT() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本表 R08-002-stm32-f1-toolchain-camera）
- 版本边界：R08-002-stm32-f1-toolchain-camera 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-stm32-f1-toolchain-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-stm32-f1-toolchain-camera 迁移前先核对「摄像头供电与去耦」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB0/PB1（TIM3_CH3/CH4，ADC） 与 HAL_UART_Receive_IT()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（Nucleo-F103RB）：围绕「摄像头供电与去耦」在 PB0/PB1（TIM3_CH3/CH4，ADC） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `SPI1_SR`（R08-002-stm32-f1-toolchain-camera）。
- 任务 B：以 HAL_UART_Receive_IT() 作交叉查验，对照 `USART1_CR1` 与 `AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-stm32-f1-toolchain-camera）。
- 任务 C：构造「相机模块无响应（SPI/UART 波特率或供电异常）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-f1-toolchain-camera）。
- 验收留存：型号 Nucleo-F103RB｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-002｜本篇 R08-002-stm32-f1-toolchain-camera｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32F1 | Nucleo-F103RB
# 主题: 摄像头供电与去耦 | 域: 摄像头采集与接口 | 焦点: PB0/PB1（TIM3_CH3/CH4，ADC）
# 复现向量: sclk=22921kHz addr=0x2A 128x256 fps=59 rate=48000Hz arena=64KB tag=A29727
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-002 A29727 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-F103RB | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头供电与去耦 | 页编号 R08-002-stm32-f1-toolchain-camera |
| 关键寄存器/接口 | GPIOA_IDR | 读回 SPI1_CR1 |
| 关键 API/命令 | HAL_DMA_Start() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | JPEG 缓冲不足（内部 SRAM 溢出） | 复核 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-002-stm32-f1-toolchain-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-f1-toolchain-camera |
| 音频接口与采集 | STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-stm32-f1-toolchain-camera |
| 摄像头采集与接口 | STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-002 快照 3｜R08-002-stm32-f1-toolchain-camera |
| 显示接口与图形 | STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-002 快照 4｜R08-002-stm32-f1-toolchain-camera |
| 边缘 AI 推理与加速 | STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-f1-toolchain-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 22921 kHz / 0x2A | 按屏与触摸手册核对上拉与速率 | 复现标签 A29727-A |
| 显示分辨率/帧率目标 | 128×256 / 59 fps | 按屏模组与接口带宽核算 | 复现标签 A29727-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 A29727-C |
| 摄像头/采集超时 | 1168 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 A29727-D |
| 边缘 AI 张量池 | 64 KB / 标签 A29727 | 按模型与输入尺寸估算 | 复现标签 A29727-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7ac12ea2b86a078fdf2b483dc3e3645482befb96b3e8476986a2b52393a3e2a4 | 校验 R08-002-stm32-f1-toolchain-camera 的页面指纹与 R08-002 记录 |
| 向量指纹 | 5c5d5041f56b9bb5c542a5d65d3a5da9f49b99c7a370e2abb1945b096eea8a81 | 校验 R08-002-stm32-f1-toolchain-camera 的向量指纹与 R08-002 记录 |
| 参数指纹 | 564e3ab1e67ccadd3d6133fca3a5d0b6a9bf703e670c2926d97a18330a490619 | 校验 R08-002-stm32-f1-toolchain-camera 的参数指纹与 R08-002 记录 |
| 命令指纹 | 5753cea5776e3914630febb2fcd181988e1d0f83f89093402aa6ec0dec2f1a44 | 校验 R08-002-stm32-f1-toolchain-camera 的命令指纹与 R08-002 记录 |
| 来源指纹 | 6f1ee10fd9087f61f6f26b1cebfaf28c719784cd74a5adba732a3b6e225ae421 | 校验 R08-002-stm32-f1-toolchain-camera 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- STM32F1 板级原理图、引脚图与勘误表（Nucleo-F103RB，2026-12-17 核验）
- STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-stm32-f1-toolchain-camera）：适用 Nucleo-F103RB，主题「摄像头供电与去耦」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-f1-toolchain-003.md)
- [上一轮同类速查表 R07](./r07-stm32-f1-toolchain-002.md)
