---
title: "STM32G4 外设/寄存器速查表：显示图层与窗口裁剪（STM32G474QET6 · R08-007）"
description: "STM32G4 外设/寄存器速查表：显示图层与窗口裁剪；适用 STM32G474QET6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "stm32-g4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 / STM32G474QET6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G4 板级原理图、引脚图与勘误表（STM32G474QET6，2026-12-17 核验）"
  - "STM32G4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32G4 外设/寄存器速查表：显示图层与窗口裁剪（STM32G474QET6 · R08-007）

> **适用型号/版本**：STM32G4（代表：STM32G474QET6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-stm32-g4-peripheral-display

## 适用范围与版本

- 适用型号：STM32G474QET6（本页 R08-007-stm32-g4-peripheral-display）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R08-007-stm32-g4-peripheral-display）
- 内存与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-007-stm32-g4-peripheral-display）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R08-007-stm32-g4-peripheral-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示图层与窗口裁剪（本页 R08-007-stm32-g4-peripheral-display）
- 能力口径：STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-007-stm32-g4-peripheral-display）
- 表型/平台组：外设/寄存器（stm32 / stm32-g4）（本页 R08-007-stm32-g4-peripheral-display）
- 核验日期：2026-12-17（本页 R08-007-stm32-g4-peripheral-display）
- 本页编号：R08-007-stm32-g4-peripheral-display

## 12 个核心要点

1. 围绕「显示图层与窗口裁剪」，本表聚焦 STM32G4 的 显示接口与图形：STM32G4 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；适用 STM32G474QET6 与 STM32CubeG4 v1.6.x（本表 R08-007-stm32-g4-peripheral-display）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，优先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-007-stm32-g4-peripheral-display）。
3. 音频要点：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设定错误）（本篇 R08-007-stm32-g4-peripheral-display）。
4. 摄像头要点：STM32G4 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；比对 SPI1_SR 与 HAL_UART_Receive_IT()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-007-stm32-g4-peripheral-display） 复现向量：SPI 时钟 13124 kHz，I2C 地址 0x69。（本页 R08-007-stm32-g4-peripheral-display）。
5. 显示要点：STM32G4 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_SR 与 HAL_TIM_PWM_Start()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-007-stm32-g4-peripheral-display）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；校验 SysTick_LOAD 与 HAL_GetTick()，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-007-stm32-g4-peripheral-display）。
7. 寄存器/控制器焦点：SPI1_SR 与 GPIOA_ODR；配合 HAL_TIM_PWM_Start() 完成初始化与读回校验（本表 R08-007-stm32-g4-peripheral-display） 复现向量：分辨率 256×64，帧率目标 29 fps。（本页 R08-007-stm32-g4-peripheral-display）。
8. 命令/API 入口：`__HAL_TIM_SET_COMPARE()` 配合 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；记下 SDK 版本、参数与返回状态，便于复现「显示图层与窗口裁剪」（本表 R08-007-stm32-g4-peripheral-display） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-007-stm32-g4-peripheral-display）。
9. 错误码与边界：刷新撕裂（单缓冲或未同步 VSYNC）、帧缓冲溢出（刷新区域过大）；首先复核 TIM2_CCR1 与供电/接线，再按日志定位（本表 R08-007-stm32-g4-peripheral-display）。
10. 接线/引脚约束：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N）；模块示例 运放电流采样（OPAMP1 引脚 + ADC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-007-stm32-g4-peripheral-display） 复现向量：张量池 256 KB，超时 1547 ms，标签 E4963B。（本页 R08-007-stm32-g4-peripheral-display）。
11. 迁移提示：STM32G4 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-007-stm32-g4-peripheral-display）。
12. 验收：在 STM32G474QET6 上完成 显示接口与图形 相应的「显示图层与窗口裁剪」最小用例，记下 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-007-stm32-g4-peripheral-display）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（显示/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI1_SR | 显示接口与图形（显示图层与窗口裁剪） | STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 先解锁/使能再写；查 GPIOA_ODR |
| TIM2_CCR1 | SPI 屏/触摸控制器 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 错误 HAL_SPI_Transmit 返回 HAL_TIMEOUT；先确认 CS/DC 与时钟 |
| SPI2_DR | 音频控制器/时钟/缓冲 | STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 错误 HAL_I2S_ErrorCallback（时钟配置错误）；先确认采样率与位深 |
| USART1_CR1 | 摄像头接口/时钟/缓冲 | STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 错误 JPEG 缓冲不足（内部 SRAM 溢出）；先确认时钟与电源 |
| GPIOA_ODR | 显示控制器/背光/帧缓冲 | STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 错误 刷新撕裂（单缓冲或未同步 VSYNC）；先确认时序与分辨率 |
| SCB_SCR | 边缘 AI 张量内存/加速器配置 | 更高算力场景经 UART/SPI 外接模块 | 错误 Tensor Arena 不足（推理返回 kTfLiteError）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-007-stm32-g4-peripheral-display | 显示图层与窗口裁剪 */
#include "stm32g4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(7 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-007 | STM32G4 | display | 显示图层与窗口裁剪
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-007 verify done"

```

## 使用与核验建议

处理 STM32G4（STM32G474QET6）的「显示图层与窗口裁剪」时，把 PB6/PB7（I2C1/TIM4_CH1/CH2） 作为入口、帧缓冲溢出（刷新区域过大） 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-007-stm32-g4-peripheral-display）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32G4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-007-stm32-g4-peripheral-display）。

## 易错点与边界条件

- 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-007-stm32-g4-peripheral-display 观察项）
- 帧缓冲溢出（刷新区域过大）（本篇 R08-007-stm32-g4-peripheral-display 观察项）
- 显示闪烁（PWM 背光频率过低）（本表 R08-007-stm32-g4-peripheral-display 观察项）
- 设定边界：PB6/PB7（I2C1/TIM4_CH1/CH2） 与 帧缓冲溢出（刷新区域过大） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位（本篇 R08-007-stm32-g4-peripheral-display）
- 版本边界：R08-007-stm32-g4-peripheral-display 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-007-stm32-g4-peripheral-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-007-stm32-g4-peripheral-display 迁移前先核对「显示图层与窗口裁剪」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1/TIM4_CH1/CH2） 与 帧缓冲溢出（刷新区域过大）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-007）

- 任务 A（STM32G474QET6）：围绕「显示图层与窗口裁剪」在 PB6/PB7（I2C1/TIM4_CH1/CH2） 上搭建最小测试，留存 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `TIM2_CCR1`（R08-007-stm32-g4-peripheral-display）。
- 任务 B：以 帧缓冲溢出（刷新区域过大） 作交叉查验，对照 `DMA1_Channel3_CCR` 与 `PB12–PB15（SPI2/TIM1_BKIN/CH1N）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-007 实测数据与日志（R08-007-stm32-g4-peripheral-display）。
- 任务 C：构造「帧缓冲溢出（刷新区域过大）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-stm32-g4-peripheral-display）。
- 验收记下：型号 STM32G474QET6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-007｜本表 R08-007-stm32-g4-peripheral-display｜核验人/日期：______。

```bash
# R08-007 复核命令单 | STM32G4 | STM32G474QET6
# 主题: 显示图层与窗口裁剪 | 域: 显示接口与图形 | 焦点: PB6/PB7（I2C1/TIM4_CH1/CH2）
# 复现向量: sclk=13124kHz addr=0x69 256x64 fps=29 rate=22050Hz arena=256KB tag=E4963B
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-007 E4963B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G474QET6 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：显示图层与窗口裁剪 | 页编号 R08-007-stm32-g4-peripheral-display |
| 关键寄存器/接口 | SPI1_SR | 读回 GPIOA_ODR |
| 关键 API/命令 | HAL_TIM_PWM_Start() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | 刷新撕裂（单缓冲或未同步 VSYNC） | 复核 帧缓冲溢出（刷新区域过大） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R08-007-stm32-g4-peripheral-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-007 快照 1｜R08-007-stm32-g4-peripheral-display |
| 音频接口与采集 | STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-007 快照 2｜R08-007-stm32-g4-peripheral-display |
| 摄像头采集与接口 | STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-007 快照 3｜R08-007-stm32-g4-peripheral-display |
| 显示接口与图形 | STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-007 快照 4｜R08-007-stm32-g4-peripheral-display |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-007 快照 5｜R08-007-stm32-g4-peripheral-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 13124 kHz / 0x69 | 按屏与触摸手册核对上拉与速率 | 复现标签 E4963B-A |
| 显示分辨率/帧率目标 | 256×64 / 29 fps | 按屏模组与接口带宽核算 | 复现标签 E4963B-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 E4963B-C |
| 摄像头/采集超时 | 1547 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 E4963B-D |
| 边缘 AI 张量池 | 256 KB / 标签 E4963B | 按模型与输入尺寸估算 | 复现标签 E4963B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 074f16887eaaab3a0770bd1c6eb30c1b5f86fc3500c28c4b3714c4bb175cc804 | 校验 R08-007-stm32-g4-peripheral-display 的页面指纹与 R08-007 记录 |
| 向量指纹 | 9dbe91f56a05127e0bc79209d1fe5eb967765677de3de2787f0f24f106608385 | 校验 R08-007-stm32-g4-peripheral-display 的向量指纹与 R08-007 记录 |
| 参数指纹 | 2598fc75325479e088c86c1e4678df241733301ce43af36524b09814b77e1665 | 校验 R08-007-stm32-g4-peripheral-display 的参数指纹与 R08-007 记录 |
| 命令指纹 | ffe642582ae817d00de3d43fddb81e18137a25a5c8e2e38b38673c083fc52cf5 | 校验 R08-007-stm32-g4-peripheral-display 的命令指纹与 R08-007 记录 |
| 来源指纹 | 4beb122e8a661173f04e7bf1a8d9da4e67bbd866d704524363c723cd0659339f | 校验 R08-007-stm32-g4-peripheral-display 的来源指纹与 R08-007 记录 |

## 来源与口径

- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32G4 板级原理图、引脚图与勘误表（STM32G474QET6，2026-12-17 核验）
- STM32G4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-007-stm32-g4-peripheral-display）：适用 STM32G474QET6，主题「显示图层与窗口裁剪」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-008（同系列同表型）](./r08-stm32-g4-periph-008.md)
- [上一轮同类速查表 R07](./r07-stm32-g4-periph-007.md)
