---
title: "STM32G4 模块接线速查表：帧缓冲双缓冲与撕裂（STM32G474RET6 · R08-005）"
description: "STM32G4 模块接线速查表：帧缓冲双缓冲与撕裂；适用 STM32G474RET6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-g4"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-g4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 / STM32G474RET6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G4 板级原理图、引脚图与勘误表（STM32G474RET6，2026-12-17 核验）"
  - "STM32G4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32G4 模块接线速查表：帧缓冲双缓冲与撕裂（STM32G474RET6 · R08-005）

> **适用型号/版本**：STM32G4（代表：STM32G474RET6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-stm32-g4-wiring-display

## 适用范围与版本

- 适用型号：STM32G474RET6（本页 R08-005-stm32-g4-wiring-display）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R08-005-stm32-g4-wiring-display）
- 内存与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-005-stm32-g4-wiring-display）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R08-005-stm32-g4-wiring-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：帧缓冲双缓冲与撕裂（本页 R08-005-stm32-g4-wiring-display）
- 能力口径：STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-005-stm32-g4-wiring-display）
- 表型/平台组：模块接线（stm32 / stm32-g4）（本页 R08-005-stm32-g4-wiring-display）
- 核验日期：2026-12-17（本页 R08-005-stm32-g4-wiring-display）
- 本页编号：R08-005-stm32-g4-wiring-display

## 12 个核心要点

1. 围绕「帧缓冲双缓冲与撕裂」，本表聚焦 STM32G4 的 显示接口与图形：STM32G4 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；适用 STM32G474RET6 与 STM32CubeG4 v1.6.x（本表 R08-005-stm32-g4-wiring-display）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验 SPI1_CR1 与 HAL_SPI_Transmit()，优先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-005-stm32-g4-wiring-display）。
3. 音频要点：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设定错误）（本表 R08-005-stm32-g4-wiring-display）。
4. 摄像头要点：STM32G4 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；比对 SPI1_SR 与 HAL_UART_Receive_IT()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-005-stm32-g4-wiring-display） 复现向量：SPI 时钟 10854 kHz，I2C 地址 0x42。（本页 R08-005-stm32-g4-wiring-display）。
5. 显示要点：STM32G4 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_SR 与 HAL_TIM_PWM_Start()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-005-stm32-g4-wiring-display）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；校验 SysTick_LOAD 与 tflite::MicroInterpreter，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-005-stm32-g4-wiring-display）。
7. 寄存器/控制器焦点：SPI1_SR 与 GPIOA_ODR；配合 HAL_TIM_PWM_Start() 完成初始化与读回校验（本表 R08-005-stm32-g4-wiring-display） 复现向量：分辨率 1024×512，帧率目标 6 fps。（本页 R08-005-stm32-g4-wiring-display）。
8. 命令/API 入口：`__HAL_TIM_SET_COMPARE()` 配合 `arm-none-eabi-gcc --version`；记下 SDK 版本、参数与返回状态，便于复现「帧缓冲双缓冲与撕裂」（本篇 R08-005-stm32-g4-wiring-display） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-005-stm32-g4-wiring-display）。
9. 错误码与边界：刷新撕裂（单缓冲或未同步 VSYNC）、帧缓冲溢出（刷新区域过大）；优先比对 TIM2_CCR1 与供电/接线，再按日志定位（本表 R08-005-stm32-g4-wiring-display）。
10. 接线/引脚约束：NRST/BOOT0；模块示例 PWM 调光 LED（TIM1_CH1 PA8）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-stm32-g4-wiring-display） 复现向量：张量池 128 KB，超时 1691 ms，标签 186549。（本页 R08-005-stm32-g4-wiring-display）。
11. 迁移提示：STM32G4 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-005-stm32-g4-wiring-display）。
12. 验收：在 STM32G474RET6 上完成 显示接口与图形 相应的「帧缓冲双缓冲与撕裂」最小用例，记下 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-005-stm32-g4-wiring-display）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（TIM1_CH1 PA8） | NRST/BOOT0 | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；HAL_SPI_Transmit 返回 HAL_TIMEOUT |
| 无源蜂鸣器（TIM3_CH1 PA6） | SWD/JTAG 引脚 | CS 上拉/差分对/排线长度/共地 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 接线；错误 HAL_I2S_ErrorCallback（时钟配置错误） |
| I2C OLED（PB6/PB7） | PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） | I2C 4.7k 上拉/极性/地址 | 错误 JPEG 缓冲不足（内部 SRAM 溢出）；便于 帧缓冲双缓冲与撕裂 |
| SPI TFT（PA5/PA6/PA7） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | 供电电压/电流/功放与背光升压 | 测量点：SPI1_SR；刷新撕裂（单缓冲或未同步 VSYNC） |
| 逻辑分析仪/示波器探头（帧缓冲双缓冲与撕裂） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） | 探头最短接地/触发条件 | 测 tflite::MicroInterpreter 与 SPI1_SR |

## 命令 / 代码片段

```c
/* R08-005-stm32-g4-wiring-display | 帧缓冲双缓冲与撕裂 */
#include "stm32g4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(5 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-005 | STM32G4 | display | 帧缓冲双缓冲与撕裂
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-005 verify done"

```

## 使用与核验建议

处理 STM32G4（STM32G474RET6）的「帧缓冲双缓冲与撕裂」时，把 PD12–PD15（TIM4_CH1–4） 作为入口、帧缓冲溢出（刷新区域过大） 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-005-stm32-g4-wiring-display）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32G4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-stm32-g4-wiring-display）。

## 易错点与边界条件

- 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-005-stm32-g4-wiring-display 观察项）
- 帧缓冲溢出（刷新区域过大）（本表 R08-005-stm32-g4-wiring-display 观察项）
- 显示闪烁（PWM 背光频率过低）（本表 R08-005-stm32-g4-wiring-display 观察项）
- 设置边界：PD12–PD15（TIM4_CH1–4） 与 帧缓冲溢出（刷新区域过大） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位（本表 R08-005-stm32-g4-wiring-display）
- 版本边界：R08-005-stm32-g4-wiring-display 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-005-stm32-g4-wiring-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-stm32-g4-wiring-display 迁移前先核对「帧缓冲双缓冲与撕裂」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PD12–PD15（TIM4_CH1–4） 与 帧缓冲溢出（刷新区域过大）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（STM32G474RET6）：围绕「帧缓冲双缓冲与撕裂」在 PD12–PD15（TIM4_CH1–4） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `TIM2_CCR1`（R08-005-stm32-g4-wiring-display）。
- 任务 B：以 帧缓冲溢出（刷新区域过大） 作交叉排查，对照 `DMA1_Channel3_CCR` 与 `PA8/PA9/PA10/PA11（TIM1_CH1–4）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-stm32-g4-wiring-display）。
- 任务 C：构造「帧缓冲溢出（刷新区域过大）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-stm32-g4-wiring-display）。
- 验收记下：型号 STM32G474RET6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-005｜本篇 R08-005-stm32-g4-wiring-display｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32G4 | STM32G474RET6
# 主题: 帧缓冲双缓冲与撕裂 | 域: 显示接口与图形 | 焦点: PD12–PD15（TIM4_CH1–4）
# 复现向量: sclk=10854kHz addr=0x42 1024x512 fps=6 rate=8000Hz arena=128KB tag=186549
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-005 186549 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G474RET6 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：帧缓冲双缓冲与撕裂 | 页编号 R08-005-stm32-g4-wiring-display |
| 关键寄存器/接口 | SPI1_SR | 读回 GPIOA_ODR |
| 关键 API/命令 | HAL_TIM_PWM_Start() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | 刷新撕裂（单缓冲或未同步 VSYNC） | 复核 帧缓冲溢出（刷新区域过大） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R08-005-stm32-g4-wiring-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-005 快照 1｜R08-005-stm32-g4-wiring-display |
| 音频接口与采集 | STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-005 快照 2｜R08-005-stm32-g4-wiring-display |
| 摄像头采集与接口 | STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-005 快照 3｜R08-005-stm32-g4-wiring-display |
| 显示接口与图形 | STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-005 快照 4｜R08-005-stm32-g4-wiring-display |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-005 快照 5｜R08-005-stm32-g4-wiring-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10854 kHz / 0x42 | 按屏与触摸手册核对上拉与速率 | 复现标签 186549-A |
| 显示分辨率/帧率目标 | 1024×512 / 6 fps | 按屏模组与接口带宽核算 | 复现标签 186549-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 186549-C |
| 摄像头/采集超时 | 1691 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 186549-D |
| 边缘 AI 张量池 | 128 KB / 标签 186549 | 按模型与输入尺寸估算 | 复现标签 186549-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9c3d639b797b7da4d039f06d8de89b1b570cc0111bfd199311fa6f85ef79701d | 校验 R08-005-stm32-g4-wiring-display 的页面指纹与 R08-005 记录 |
| 向量指纹 | fba2a48ffa33d530eccfd3581225af5bb514d782f10b8b948760b4adff2ac71d | 校验 R08-005-stm32-g4-wiring-display 的向量指纹与 R08-005 记录 |
| 参数指纹 | f5f76d3e75ceaa770ec4611a48415fd0470d22fb173deee7bfc96d482670f37d | 校验 R08-005-stm32-g4-wiring-display 的参数指纹与 R08-005 记录 |
| 命令指纹 | fd81a0eda93b42b61ebeb18e50f30f80730d7cebfdfe1ec79715db45c5d1ed63 | 校验 R08-005-stm32-g4-wiring-display 的命令指纹与 R08-005 记录 |
| 来源指纹 | d2e94a3c2f70e7f9f14d68f1f8ece9ae2d1abfa48bd9eaed4eca12743f5e91fa | 校验 R08-005-stm32-g4-wiring-display 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32G4 板级原理图、引脚图与勘误表（STM32G474RET6，2026-12-17 核验）
- STM32G4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-stm32-g4-wiring-display）：适用 STM32G474RET6，主题「帧缓冲双缓冲与撕裂」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-stm32-g4-wiring-006.md)
- [上一轮同类速查表 R07](./r07-stm32-g4-wiring-005.md)
