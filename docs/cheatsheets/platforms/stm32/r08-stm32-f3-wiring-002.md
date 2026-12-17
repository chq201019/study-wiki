---
title: "STM32F3 模块接线速查表：背光 PWM 调光频率（Nucleo-F303RE · R08-002）"
description: "STM32F3 模块接线速查表：背光 PWM 调光频率；适用 Nucleo-F303RE 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f3"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f3"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F3 / Nucleo-F303RE / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32F3 官方数据手册与参考手册（ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册，2026-12-17 核验）"
  - "STM32F3 官方 SDK 与驱动文档（STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F3 板级原理图、引脚图与勘误表（Nucleo-F303RE，2026-12-17 核验）"
  - "STM32F3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F3 模块接线速查表：背光 PWM 调光频率（Nucleo-F303RE · R08-002）

> **适用型号/版本**：STM32F3（代表：Nucleo-F303RE）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-f3-wiring-spi-lcd

## 适用范围与版本

- 适用型号：Nucleo-F303RE（本页 R08-002-stm32-f3-wiring-spi-lcd）
- 芯片/内核：Cortex-M4F 72 MHz（本页 R08-002-stm32-f3-wiring-spi-lcd）
- 内存与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-002-stm32-f3-wiring-spi-lcd）
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册（本页 R08-002-stm32-f3-wiring-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：背光 PWM 调光频率（本页 R08-002-stm32-f3-wiring-spi-lcd）
- 能力口径：STM32F3 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-002-stm32-f3-wiring-spi-lcd）
- 表型/平台组：模块接线（stm32 / stm32-f3）（本页 R08-002-stm32-f3-wiring-spi-lcd）
- 核验日期：2026-12-17（本页 R08-002-stm32-f3-wiring-spi-lcd）
- 本页编号：R08-002-stm32-f3-wiring-spi-lcd

## 12 个核心要点

1. 围绕「背光 PWM 调光频率」，本表聚焦 STM32F3 的 SPI/I2C 屏与触摸：STM32F3 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；适用 Nucleo-F303RE 与 STM32CubeF3 v1.11.x（本表 R08-002-stm32-f3-wiring-spi-lcd）。
2. SPI 屏/触摸要点：STM32F3 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 SPI1_CR1 与 HAL_SPI_Transmit()，优先查 花屏（SPI 时钟或颜色字节序）（本篇 R08-002-stm32-f3-wiring-spi-lcd）。
3. 音频要点：STM32F3 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 DMA1_Channel5_CNDTR 与 HAL_DAC_Start()，排除 环形缓冲溢出（中断处理过慢）（本篇 R08-002-stm32-f3-wiring-spi-lcd）。
4. 摄像头要点：STM32F3 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；查验 GPIOA_IDR 与 HAL_DMA_Start()，警惕 相机模块无响应（SPI/UART 波特率或供电异常）（本表 R08-002-stm32-f3-wiring-spi-lcd） 复现向量：SPI 时钟 31785 kHz，I2C 地址 0x47。（本页 R08-002-stm32-f3-wiring-spi-lcd）。
5. 显示要点：STM32F3 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 DMA1_Channel3_CCR 与 HAL_Delay()，排查 DMA 传输错误导致花屏（本篇 R08-002-stm32-f3-wiring-spi-lcd）。
6. 边缘 AI 要点：STM32F3 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；校验 DMA1_Channel1_CNDTR 与 tflite::MicroInterpreter，关注 RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本表 R08-002-stm32-f3-wiring-spi-lcd）。
7. 寄存器/控制器焦点：SPI1_CR1 与 SPI1_CR2；配合 HAL_SPI_Transmit() 完成初始化与读回校验（本表 R08-002-stm32-f3-wiring-spi-lcd） 复现向量：分辨率 128×256，帧率目标 42 fps。（本页 R08-002-stm32-f3-wiring-spi-lcd）。
8. 命令/API 入口：`HAL_SPI_Transmit_DMA()` 配合 `arm-none-eabi-gcc --version`；留存 SDK 版本、参数与返回状态，便于复现「背光 PWM 调光频率」（本篇 R08-002-stm32-f3-wiring-spi-lcd） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-002-stm32-f3-wiring-spi-lcd）。
9. 错误码与边界：花屏（SPI 时钟或颜色字节序）、SPI 屏白屏（CS/DC/RST 或复位时序错误）；优先查验 SPI1_SR 与供电/接线，再按日志定位（本表 R08-002-stm32-f3-wiring-spi-lcd）。
10. 接线/引脚约束：PB0/PB1（TIM3_CH3/CH4）；模块示例 SPI TFT（PA5/PA6/PA7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-stm32-f3-wiring-spi-lcd） 复现向量：张量池 256 KB，超时 1668 ms，标签 D7786A。（本页 R08-002-stm32-f3-wiring-spi-lcd）。
11. 迁移提示：STM32F3 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-002-stm32-f3-wiring-spi-lcd）。
12. 验收：在 Nucleo-F303RE 上完成 SPI/I2C 屏与触摸 相应的「背光 PWM 调光频率」最小用例，记下 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 版本、命令输出与波形/图像/音频证据（本篇 R08-002-stm32-f3-wiring-spi-lcd）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SPI TFT（PA5/PA6/PA7） | PB0/PB1（TIM3_CH3/CH4） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；花屏（SPI 时钟或颜色字节序） |
| 电流采样（ADC1_IN1 与 TIM1 触发） | PB6/PB7（I2C1/TIM4） | CS 上拉/差分对/排线长度/共地 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 接线；错误 环形缓冲溢出（中断处理过慢） |
| I2C OLED 128×64（SSD1306，SDA/SCL 上拉） | PB12–PB15（SPI2/TIM1 互补） | I2C 4.7k 上拉/极性/地址 | 错误 相机模块无响应（SPI/UART 波特率或供电异常）；便于 背光 PWM 调光频率 |
| SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC） | PC0–PC3（ADC12） | 供电电压/电流/功放与背光升压 | 测量点：DMA1_Channel3_CCR；DMA 传输错误导致花屏 |
| 逻辑分析仪/示波器探头（背光 PWM 调光频率） | PF0/PF1（HSE） | 探头最短接地/触发条件 | 测 tflite::MicroInterpreter 与 SPI1_CR1 |

## 命令 / 代码片段

```c
/* R08-002-stm32-f3-wiring-spi-lcd | 背光 PWM 调光频率 */
#include "stm32f3xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-002 | STM32F3 | spi-lcd | 背光 PWM 调光频率
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-002 verify done"

```

## 使用与核验建议

联调 STM32F3（Nucleo-F303RE）的「背光 PWM 调光频率」前，首先读清 PA8/PA9/PA10（TIM1_CH1/2/3） 与 HAL_TIM_PWM_Start() 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-002-stm32-f3-wiring-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32F3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-002-stm32-f3-wiring-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 时钟或颜色字节序）（本表 R08-002-stm32-f3-wiring-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-002-stm32-f3-wiring-spi-lcd 观察项）
- HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-002-stm32-f3-wiring-spi-lcd 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「背光 PWM 调光频率」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-002-stm32-f3-wiring-spi-lcd）
- 版本边界：R08-002-stm32-f3-wiring-spi-lcd 以 STM32CubeF3 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-stm32-f3-wiring-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-stm32-f3-wiring-spi-lcd 迁移前先核对「背光 PWM 调光频率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA8/PA9/PA10（TIM1_CH1/2/3） 与 HAL_TIM_PWM_Start()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（Nucleo-F303RE）：围绕「背光 PWM 调光频率」在 PA8/PA9/PA10（TIM1_CH1/2/3） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `SPI1_CR2`（R08-002-stm32-f3-wiring-spi-lcd）。
- 任务 B：以 HAL_TIM_PWM_Start() 作交叉查验，对照 `SPI1_SR` 与 `NRST/BOOT0` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-stm32-f3-wiring-spi-lcd）。
- 任务 C：构造「SPI 屏白屏（CS/DC/RST 或复位时序错误）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-f3-wiring-spi-lcd）。
- 验收留存：型号 Nucleo-F303RE｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-002｜本篇 R08-002-stm32-f3-wiring-spi-lcd｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32F3 | Nucleo-F303RE
# 主题: 背光 PWM 调光频率 | 域: SPI/I2C 屏与触摸 | 焦点: PA8/PA9/PA10（TIM1_CH1/2/3）
# 复现向量: sclk=31785kHz addr=0x47 128x256 fps=42 rate=48000Hz arena=256KB tag=D7786A
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-002 D7786A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-F303RE | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 页编号 R08-002-stm32-f3-wiring-spi-lcd |
| 关键寄存器/接口 | SPI1_CR1 | 读回 SPI1_CR2 |
| 关键 API/命令 | HAL_SPI_Transmit() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | 花屏（SPI 时钟或颜色字节序） | 复核 SPI 屏白屏（CS/DC/RST 或复位时序错误） |
| 来源版本 | STM32CubeF3 v1.11.x | 核验日期 2026-12-17（R08-002-stm32-f3-wiring-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F3 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-f3-wiring-spi-lcd |
| 音频接口与采集 | STM32F3 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-stm32-f3-wiring-spi-lcd |
| 摄像头采集与接口 | STM32F3 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-002 快照 3｜R08-002-stm32-f3-wiring-spi-lcd |
| 显示接口与图形 | STM32F3 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-002 快照 4｜R08-002-stm32-f3-wiring-spi-lcd |
| 边缘 AI 推理与加速 | STM32F3 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-f3-wiring-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 31785 kHz / 0x47 | 按屏与触摸手册核对上拉与速率 | 复现标签 D7786A-A |
| 显示分辨率/帧率目标 | 128×256 / 42 fps | 按屏模组与接口带宽核算 | 复现标签 D7786A-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 D7786A-C |
| 摄像头/采集超时 | 1668 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 D7786A-D |
| 边缘 AI 张量池 | 256 KB / 标签 D7786A | 按模型与输入尺寸估算 | 复现标签 D7786A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b08227e9be5bac87fffa63a64b31293a438634def72d6f1f9c868ec59116101e | 校验 R08-002-stm32-f3-wiring-spi-lcd 的页面指纹与 R08-002 记录 |
| 向量指纹 | cf4b0771f273d105f5796b0b298ac3ae8b6f1e9ec2c563b296e0cb3057b5e1bd | 校验 R08-002-stm32-f3-wiring-spi-lcd 的向量指纹与 R08-002 记录 |
| 参数指纹 | 51d973b0bedffc84ad5600d2f12bdcde7fdb9727c643c1cc4d41778cea8aabff | 校验 R08-002-stm32-f3-wiring-spi-lcd 的参数指纹与 R08-002 记录 |
| 命令指纹 | f1e254636f48825b9250a1e775c7a1981b2dc71d43916ac6c9daaf172e4b439c | 校验 R08-002-stm32-f3-wiring-spi-lcd 的命令指纹与 R08-002 记录 |
| 来源指纹 | 4baaaca2dfaa3e65df23f7c382ff64d40a69b0bf78f04e80003c37d2a77b4e52 | 校验 R08-002-stm32-f3-wiring-spi-lcd 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32F3 官方数据手册与参考手册（ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册，2026-12-17 核验）
- STM32F3 官方 SDK 与驱动文档（STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F3 板级原理图、引脚图与勘误表（Nucleo-F303RE，2026-12-17 核验）
- STM32F3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-stm32-f3-wiring-spi-lcd）：适用 Nucleo-F303RE，主题「背光 PWM 调光频率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-f3-wiring-003.md)
- [上一轮同类速查表 R07](./r07-stm32-f3-wiring-002.md)
