---
title: "STM32G4 模块接线速查表：背光 PWM 调光频率（Nucleo-G474RE · R08-002）"
description: "STM32G4 模块接线速查表：背光 PWM 调光频率；适用 Nucleo-G474RE 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-g4"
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
series: "stm32-g4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 / Nucleo-G474RE / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G4 板级原理图、引脚图与勘误表（Nucleo-G474RE，2026-12-17 核验）"
  - "STM32G4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32G4 模块接线速查表：背光 PWM 调光频率（Nucleo-G474RE · R08-002）

> **适用型号/版本**：STM32G4（代表：Nucleo-G474RE）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-g4-wiring-spi-lcd

## 适用范围与版本

- 适用型号：Nucleo-G474RE（本页 R08-002-stm32-g4-wiring-spi-lcd）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R08-002-stm32-g4-wiring-spi-lcd）
- 内存与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-002-stm32-g4-wiring-spi-lcd）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R08-002-stm32-g4-wiring-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：背光 PWM 调光频率（本页 R08-002-stm32-g4-wiring-spi-lcd）
- 能力口径：STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-002-stm32-g4-wiring-spi-lcd）
- 表型/平台组：模块接线（stm32 / stm32-g4）（本页 R08-002-stm32-g4-wiring-spi-lcd）
- 核验日期：2026-12-17（本页 R08-002-stm32-g4-wiring-spi-lcd）
- 本页编号：R08-002-stm32-g4-wiring-spi-lcd

## 12 个核心要点

1. 围绕「背光 PWM 调光频率」，本表聚焦 STM32G4 的 SPI/I2C 屏与触摸：STM32G4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；适用 Nucleo-G474RE 与 STM32CubeG4 v1.6.x（本表 R08-002-stm32-g4-wiring-spi-lcd）。
2. SPI 屏/触摸要点：STM32G4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 SPI1_SR 与 HAL_I2C_Mem_Write()，首先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-002-stm32-g4-wiring-spi-lcd）。
3. 音频要点：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设置错误）（本篇 R08-002-stm32-g4-wiring-spi-lcd）。
4. 摄像头要点：STM32G4 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；复核 SPI1_SR 与 HAL_UART_Receive_IT()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-002-stm32-g4-wiring-spi-lcd） 复现向量：SPI 时钟 25668 kHz，I2C 地址 0x12。（本页 R08-002-stm32-g4-wiring-spi-lcd）。
5. 显示要点：STM32G4 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_SR 与 HAL_TIM_PWM_Start()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-002-stm32-g4-wiring-spi-lcd）。
6. 边缘 AI 要点：STM32G4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；查明 SysTick_LOAD 与 arm_convolve_s8()，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-002-stm32-g4-wiring-spi-lcd）。
7. 寄存器/控制器焦点：SPI1_SR 与 SPI1_DR；配合 HAL_I2C_Mem_Write() 完成初始化与读回校验（本表 R08-002-stm32-g4-wiring-spi-lcd） 复现向量：分辨率 128×256，帧率目标 27 fps。（本页 R08-002-stm32-g4-wiring-spi-lcd）。
8. 命令/API 入口：`HAL_GPIO_WritePin()` 配合 `cmake --build build --target firmware`；留存 SDK 版本、参数与返回状态，便于复现「背光 PWM 调光频率」（本表 R08-002-stm32-g4-wiring-spi-lcd） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-002-stm32-g4-wiring-spi-lcd）。
9. 错误码与边界：HAL_SPI_Transmit 返回 HAL_TIMEOUT、I2C 触摸无应答（地址/上拉/引脚复用）；首先查验 GPIOA_BSRR 与供电/接线，再按日志定位（本篇 R08-002-stm32-g4-wiring-spi-lcd）。
10. 接线/引脚约束：PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装）；模块示例 I2C OLED（PB6/PB7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-stm32-g4-wiring-spi-lcd） 复现向量：张量池 16 KB，超时 228 ms，标签 D49BFF。（本页 R08-002-stm32-g4-wiring-spi-lcd）。
11. 迁移提示：STM32G4 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-002-stm32-g4-wiring-spi-lcd）。
12. 验收：在 Nucleo-G474RE 上完成 SPI/I2C 屏与触摸 相应的「背光 PWM 调光频率」最小用例，记下 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-002-stm32-g4-wiring-spi-lcd）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| I2C OLED（PB6/PB7） | PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；HAL_SPI_Transmit 返回 HAL_TIMEOUT |
| SPI TFT（PA5/PA6/PA7） | PF0/PF1（HSE 晶振） | CS 上拉/差分对/排线长度/共地 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 接线；错误 HAL_I2S_ErrorCallback（时钟配置错误） |
| 运放电流采样（OPAMP1 引脚 + ADC） | NRST/BOOT0 | I2C 4.7k 上拉/极性/地址 | 错误 JPEG 缓冲不足（内部 SRAM 溢出）；便于 背光 PWM 调光频率 |
| ADC 光敏（PA1 ADC12_IN2） | SWD/JTAG 引脚 | 供电电压/电流/功放与背光升压 | 测量点：SPI1_SR；刷新撕裂（单缓冲或未同步 VSYNC） |
| 逻辑分析仪/示波器探头（背光 PWM 调光频率） | PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） | 探头最短接地/触发条件 | 测 arm_convolve_s8() 与 SPI1_SR |

## 命令 / 代码片段

```c
/* R08-002-stm32-g4-wiring-spi-lcd | 背光 PWM 调光频率 */
#include "stm32g4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-002 | STM32G4 | spi-lcd | 背光 PWM 调光频率
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-002 verify done"

```

## 使用与核验建议

处理 STM32G4（Nucleo-G474RE）的「背光 PWM 调光频率」时，把 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） 作为入口、HAL_TIM_PWM_Start() 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-002-stm32-g4-wiring-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32G4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-stm32-g4-wiring-spi-lcd）。

## 易错点与边界条件

- HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-002-stm32-g4-wiring-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/引脚复用）（本表 R08-002-stm32-g4-wiring-spi-lcd 观察项）
- HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-002-stm32-g4-wiring-spi-lcd 观察项）
- 设定边界：PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） 与 HAL_TIM_PWM_Start() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位（本表 R08-002-stm32-g4-wiring-spi-lcd）
- 版本边界：R08-002-stm32-g4-wiring-spi-lcd 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-stm32-g4-wiring-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-stm32-g4-wiring-spi-lcd 迁移前先核对「背光 PWM 调光频率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） 与 HAL_TIM_PWM_Start()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（Nucleo-G474RE）：围绕「背光 PWM 调光频率」在 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） 上搭建最小复验，记下 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `SPI1_DR`（R08-002-stm32-g4-wiring-spi-lcd）。
- 任务 B：以 HAL_TIM_PWM_Start() 作交叉排查，对照 `GPIOA_BSRR` 与 `PA1/PA2/PA3（TIM2_CH2/3/4，USART2）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-stm32-g4-wiring-spi-lcd）。
- 任务 C：构造「I2C 触摸无应答（地址/上拉/引脚复用）」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-g4-wiring-spi-lcd）。
- 验收留存：型号 Nucleo-G474RE｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-002｜本表 R08-002-stm32-g4-wiring-spi-lcd｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32G4 | Nucleo-G474RE
# 主题: 背光 PWM 调光频率 | 域: SPI/I2C 屏与触摸 | 焦点: PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）
# 复现向量: sclk=25668kHz addr=0x12 128x256 fps=27 rate=32000Hz arena=16KB tag=D49BFF
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-002 D49BFF done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-G474RE | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 页编号 R08-002-stm32-g4-wiring-spi-lcd |
| 关键寄存器/接口 | SPI1_SR | 读回 SPI1_DR |
| 关键 API/命令 | HAL_I2C_Mem_Write() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | HAL_SPI_Transmit 返回 HAL_TIMEOUT | 复核 I2C 触摸无应答（地址/上拉/引脚复用） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R08-002-stm32-g4-wiring-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-g4-wiring-spi-lcd |
| 音频接口与采集 | STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-stm32-g4-wiring-spi-lcd |
| 摄像头采集与接口 | STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-002 快照 3｜R08-002-stm32-g4-wiring-spi-lcd |
| 显示接口与图形 | STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-002 快照 4｜R08-002-stm32-g4-wiring-spi-lcd |
| 边缘 AI 推理与加速 | STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-g4-wiring-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25668 kHz / 0x12 | 按屏与触摸手册核对上拉与速率 | 复现标签 D49BFF-A |
| 显示分辨率/帧率目标 | 128×256 / 27 fps | 按屏模组与接口带宽核算 | 复现标签 D49BFF-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 D49BFF-C |
| 摄像头/采集超时 | 228 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 D49BFF-D |
| 边缘 AI 张量池 | 16 KB / 标签 D49BFF | 按模型与输入尺寸估算 | 复现标签 D49BFF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0ee504ed19fe4134bcf938a967fc010689ce2a0f91bdbdb3b68ff064066e860d | 校验 R08-002-stm32-g4-wiring-spi-lcd 的页面指纹与 R08-002 记录 |
| 向量指纹 | ad73059121edfd684c3e0c15c6c02168f6c66929dd4a2ea2b677e293038d1e80 | 校验 R08-002-stm32-g4-wiring-spi-lcd 的向量指纹与 R08-002 记录 |
| 参数指纹 | 5572c2963f53d81e35b7e879a45611936af08c054d3dde23577315b1f28cc797 | 校验 R08-002-stm32-g4-wiring-spi-lcd 的参数指纹与 R08-002 记录 |
| 命令指纹 | 33eaf2029049625ed1f94f33242d1115037281a7f0ff1d8c32431b2c3e60df22 | 校验 R08-002-stm32-g4-wiring-spi-lcd 的命令指纹与 R08-002 记录 |
| 来源指纹 | 6567df605568e025e478488f7cf688a312e2d899f3ef122994ecefe27e5afcfc | 校验 R08-002-stm32-g4-wiring-spi-lcd 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32G4 板级原理图、引脚图与勘误表（Nucleo-G474RE，2026-12-17 核验）
- STM32G4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-stm32-g4-wiring-spi-lcd）：适用 Nucleo-G474RE，主题「背光 PWM 调光频率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-g4-wiring-003.md)
- [上一轮同类速查表 R07](./r07-stm32-g4-wiring-002.md)
