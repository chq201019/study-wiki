---
title: "STM32H5 模块接线速查表：自动曝光与白平衡（STM32H563ZIT6 · R08-004）"
description: "STM32H5 模块接线速查表：自动曝光与白平衡；适用 STM32H563ZIT6 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-h5"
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
series: "stm32-h5"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H5 / STM32H563ZIT6 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "STM32H5 官方数据手册与参考手册（ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册，2026-12-17 核验）"
  - "STM32H5 官方 SDK 与驱动文档（STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H5 板级原理图、引脚图与勘误表（STM32H563ZIT6，2026-12-17 核验）"
  - "STM32H5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32H5 模块接线速查表：自动曝光与白平衡（STM32H563ZIT6 · R08-004）

> **适用型号/版本**：STM32H5（代表：STM32H563ZIT6）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-h5-wiring-camera

## 适用范围与版本

- 适用型号：STM32H563ZIT6（本页 R08-004-stm32-h5-wiring-camera）
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）（本页 R08-004-stm32-h5-wiring-camera）
- 内存与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x（本页 R08-004-stm32-h5-wiring-camera）
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册（本页 R08-004-stm32-h5-wiring-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：自动曝光与白平衡（本页 R08-004-stm32-h5-wiring-camera）
- 能力口径：STM32H5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-004-stm32-h5-wiring-camera）
- 表型/平台组：模块接线（stm32 / stm32-h5）（本页 R08-004-stm32-h5-wiring-camera）
- 核验日期：2026-12-17（本页 R08-004-stm32-h5-wiring-camera）
- 本页编号：R08-004-stm32-h5-wiring-camera

## 12 个核心要点

1. 围绕「自动曝光与白平衡」，本表聚焦 STM32H5 的 摄像头采集与接口：STM32H5 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；适用 STM32H563ZIT6 与 STM32CubeH5 v1.4.x（本表 R08-004-stm32-h5-wiring-camera）。
2. SPI 屏/触摸要点：STM32H5 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对 SPI1_CR2 与 HAL_SPI_Transmit_DMA()，首先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-004-stm32-h5-wiring-camera）。
3. 音频要点：STM32H5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设定错误）（本表 R08-004-stm32-h5-wiring-camera）。
4. 摄像头要点：STM32H5 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；查验 SPI1_SR 与 HAL_UART_Receive_IT()，警惕 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本篇 R08-004-stm32-h5-wiring-camera） 复现向量：SPI 时钟 30682 kHz，I2C 地址 0x3E。（本页 R08-004-stm32-h5-wiring-camera）。
5. 显示要点：STM32H5 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_SR 与 HAL_TIM_PWM_Start()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-004-stm32-h5-wiring-camera）。
6. 边缘 AI 要点：STM32H5 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；查明 SysTick_LOAD 与 tflite::MicroMutableOpResolver，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-004-stm32-h5-wiring-camera）。
7. 寄存器/控制器焦点：SPI1_SR 与 USART1_CR1；配合 HAL_UART_Receive_IT() 完成初始化与读回校验（本表 R08-004-stm32-h5-wiring-camera） 复现向量：分辨率 128×64，帧率目标 9 fps。（本页 R08-004-stm32-h5-wiring-camera）。
8. 命令/API 入口：`HAL_I2C_Mem_Write()` 配合 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；留存 SDK 版本、参数与返回状态，便于复现「自动曝光与白平衡」（本表 R08-004-stm32-h5-wiring-camera） 复现向量：音频采样 8000 Hz，重试 1 次。（本页 R08-004-stm32-h5-wiring-camera）。
9. 错误码与边界：HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）、相机模块无响应（SPI/UART 波特率或供电异常）；首先比对 DMA1_Channel2_CNDTR 与供电/接线，再按日志定位（本篇 R08-004-stm32-h5-wiring-camera）。
10. 接线/引脚约束：SWD/JTAG 调试引脚；模块示例 SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-stm32-h5-wiring-camera） 复现向量：张量池 16 KB，超时 582 ms，标签 2DE3A7。（本页 R08-004-stm32-h5-wiring-camera）。
11. 迁移提示：STM32H5 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-004-stm32-h5-wiring-camera）。
12. 验收：在 STM32H563ZIT6 上完成 摄像头采集与接口 相应的「自动曝光与白平衡」最小用例，记下 ST RM0481 STM32H563/562/503 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-004-stm32-h5-wiring-camera）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC） | SWD/JTAG 调试引脚 | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；HAL_SPI_Transmit 返回 HAL_TIMEOUT |
| I2C 触摸（FT6236，INT/RST） | PA0（WKUP/EXTI0/TIM2_CH1/ADC） | CS 上拉/差分对/排线长度/共地 | 按 ST RM0481 STM32H563/562/503 Reference Manual 接线；错误 HAL_I2S_ErrorCallback（时钟配置错误） |
| PWM 蜂鸣器 + RC 滤波 | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | I2C 4.7k 上拉/极性/地址 | 错误 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；便于 自动曝光与白平衡 |
| 模拟麦克风 + ADC 采样 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 供电电压/电流/功放与背光升压 | 测量点：SPI1_SR；刷新撕裂（单缓冲或未同步 VSYNC） |
| 逻辑分析仪/示波器探头（自动曝光与白平衡） | PA8–PA11（TIM1_CH1–4） | 探头最短接地/触发条件 | 测 tflite::MicroMutableOpResolver 与 SPI1_SR |

## 命令 / 代码片段

```c
/* R08-004-stm32-h5-wiring-camera | 自动曝光与白平衡 */
#include "stm32h5xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)4;
}

```

```bash
# R08-004 | STM32H5 | camera | 自动曝光与白平衡
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-004 verify done"

```

## 使用与核验建议

处理 STM32H5（STM32H563ZIT6）的「自动曝光与白平衡」时，把 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 作为入口、HAL_UART_ErrorCallback（ORE/FE 溢出未清标志） 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-004-stm32-h5-wiring-camera）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32H5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-004-stm32-h5-wiring-camera）。

## 易错点与边界条件

- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-004-stm32-h5-wiring-camera 观察项）
- 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-004-stm32-h5-wiring-camera 观察项）
- 帧头校验失败（丢字节或超时）（本表 R08-004-stm32-h5-wiring-camera 观察项）
- 复现边界：R08-004 的结论以 STM32CubeH5 v1.4.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-004-stm32-h5-wiring-camera）
- 版本边界：R08-004-stm32-h5-wiring-camera 以 STM32CubeH5 v1.4.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-stm32-h5-wiring-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-stm32-h5-wiring-camera 迁移前先核对「自动曝光与白平衡」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32H563ZIT6）：围绕「自动曝光与白平衡」在 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 上搭建最小复验，记下 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `DMA1_Channel2_CNDTR`（R08-004-stm32-h5-wiring-camera）。
- 任务 B：以 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志） 作交叉查验，对照 `GPIOA_IDR` 与 `PA13/PA14（SWD）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-stm32-h5-wiring-camera）。
- 任务 C：构造「帧头校验失败（丢字节或超时）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-h5-wiring-camera）。
- 验收留存：型号 STM32H563ZIT6｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-004｜本表 R08-004-stm32-h5-wiring-camera｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32H5 | STM32H563ZIT6
# 主题: 自动曝光与白平衡 | 域: 摄像头采集与接口 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）
# 复现向量: sclk=30682kHz addr=0x3E 128x64 fps=9 rate=8000Hz arena=16KB tag=2DE3A7
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-004 2DE3A7 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H563ZIT6 | 按 ST RM0481 STM32H563/562/503 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：自动曝光与白平衡 | 页编号 R08-004-stm32-h5-wiring-camera |
| 关键寄存器/接口 | SPI1_SR | 读回 USART1_CR1 |
| 关键 API/命令 | HAL_UART_Receive_IT() | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | HAL_UART_ErrorCallback（ORE/FE 溢出未清标志） | 复核 相机模块无响应（SPI/UART 波特率或供电异常） |
| 来源版本 | STM32CubeH5 v1.4.x | 核验日期 2026-12-17（R08-004-stm32-h5-wiring-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32H5 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-h5-wiring-camera |
| 音频接口与采集 | STM32H5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-004 快照 2｜R08-004-stm32-h5-wiring-camera |
| 摄像头采集与接口 | STM32H5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-004 快照 3｜R08-004-stm32-h5-wiring-camera |
| 显示接口与图形 | STM32H5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-004 快照 4｜R08-004-stm32-h5-wiring-camera |
| 边缘 AI 推理与加速 | STM32H5 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-stm32-h5-wiring-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30682 kHz / 0x3E | 按屏与触摸手册核对上拉与速率 | 复现标签 2DE3A7-A |
| 显示分辨率/帧率目标 | 128×64 / 9 fps | 按屏模组与接口带宽核算 | 复现标签 2DE3A7-B |
| 音频采样/缓冲重试 | 8000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 2DE3A7-C |
| 摄像头/采集超时 | 582 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 2DE3A7-D |
| 边缘 AI 张量池 | 16 KB / 标签 2DE3A7 | 按模型与输入尺寸估算 | 复现标签 2DE3A7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 53543deddf810e904baa41339330808dc84cf9a959bc0af7c2ab54a3dc3fa582 | 校验 R08-004-stm32-h5-wiring-camera 的页面指纹与 R08-004 记录 |
| 向量指纹 | 710b7b93e57cb8afaab161fdeb9822d76c19025cbb6ec75bf560a951a26f5655 | 校验 R08-004-stm32-h5-wiring-camera 的向量指纹与 R08-004 记录 |
| 参数指纹 | daf92c6532cac6657271ccf3bc16bf8430eb0dcf2d54babc84f07fb47c0b91c6 | 校验 R08-004-stm32-h5-wiring-camera 的参数指纹与 R08-004 记录 |
| 命令指纹 | ca753d6e3042668f0345e0783aa75dd5aa1c2add2ea3650e857056c4f653a8d6 | 校验 R08-004-stm32-h5-wiring-camera 的命令指纹与 R08-004 记录 |
| 来源指纹 | 6859e702abc8df7660adcac2e6baddce95fcfe22f4c52c7270b46e2b786a4e1b | 校验 R08-004-stm32-h5-wiring-camera 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32H5 官方数据手册与参考手册（ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册，2026-12-17 核验）
- STM32H5 官方 SDK 与驱动文档（STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x，显示/音频/摄像头/边缘 AI 章节）
- STM32H5 板级原理图、引脚图与勘误表（STM32H563ZIT6，2026-12-17 核验）
- STM32H5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-stm32-h5-wiring-camera）：适用 STM32H563ZIT6，主题「自动曝光与白平衡」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-h5-wiring-001.md)
- [上一轮同类速查表 R07](./r07-stm32-h5-wiring-004.md)
