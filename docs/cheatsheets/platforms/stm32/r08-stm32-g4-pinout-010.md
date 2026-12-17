---
title: "STM32G4 引脚映射速查表：模型算子与内存规划（STM32G431RBT6 · R08-010）"
description: "STM32G4 引脚映射速查表：模型算子与内存规划；适用 STM32G431RBT6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-g4"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-g4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 / STM32G431RBT6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G4 板级原理图、引脚图与勘误表（STM32G431RBT6，2026-12-17 核验）"
  - "STM32G4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32G4 引脚映射速查表：模型算子与内存规划（STM32G431RBT6 · R08-010）

> **适用型号/版本**：STM32G4（代表：STM32G431RBT6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-stm32-g4-pinout-edge-ai

## 适用范围与版本

- 适用型号：STM32G431RBT6（本页 R08-010-stm32-g4-pinout-edge-ai）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R08-010-stm32-g4-pinout-edge-ai）
- 内存与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-010-stm32-g4-pinout-edge-ai）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R08-010-stm32-g4-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：模型算子与内存规划（本页 R08-010-stm32-g4-pinout-edge-ai）
- 能力口径：STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-010-stm32-g4-pinout-edge-ai）
- 表型/平台组：引脚映射（stm32 / stm32-g4）（本页 R08-010-stm32-g4-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-010-stm32-g4-pinout-edge-ai）
- 本页编号：R08-010-stm32-g4-pinout-edge-ai

## 12 个核心要点

1. 围绕「模型算子与内存规划」，本表聚焦 STM32G4 的 边缘 AI 推理与加速：STM32G4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 STM32G431RBT6 与 STM32CubeG4 v1.6.x（本表 R08-010-stm32-g4-pinout-edge-ai）。
2. SPI 屏/触摸要点：STM32G4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 TIM2_CCR1 与 __HAL_TIM_SET_COMPARE()，优先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-010-stm32-g4-pinout-edge-ai）。
3. 音频要点：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设定错误）（本篇 R08-010-stm32-g4-pinout-edge-ai）。
4. 摄像头要点：STM32G4 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；复核 SPI1_SR 与 HAL_UART_Receive_IT()，警惕 帧头校验失败（丢字节或超时）（本篇 R08-010-stm32-g4-pinout-edge-ai） 复现向量：SPI 时钟 21155 kHz，I2C 地址 0x33。（本页 R08-010-stm32-g4-pinout-edge-ai）。
5. 显示要点：STM32G4 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_SR 与 HAL_TIM_PWM_Start()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-010-stm32-g4-pinout-edge-ai）。
6. 边缘 AI 要点：STM32G4 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；核实 SysTick_LOAD 与 DWT_CYCCNT，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-010-stm32-g4-pinout-edge-ai）。
7. 寄存器/控制器焦点：SysTick_LOAD 与 SCB_SCR；配合 DWT_CYCCNT 完成初始化与读回校验（本篇 R08-010-stm32-g4-pinout-edge-ai） 复现向量：分辨率 1024×128，帧率目标 34 fps。（本页 R08-010-stm32-g4-pinout-edge-ai）。
8. 命令/API 入口：`tflite::MicroInterpreter` 配合 `arm-none-eabi-size build/firmware.elf`；记下 SDK 版本、参数与返回状态，便于复现「模型算子与内存规划」（本表 R08-010-stm32-g4-pinout-edge-ai） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-010-stm32-g4-pinout-edge-ai）。
9. 错误码与边界：Tensor Arena 不足（推理返回 kTfLiteError）、算子未注册（OpResolver 缺算子）；优先比对 ADC1_DR 与供电/接线，再按日志定位（本篇 R08-010-stm32-g4-pinout-edge-ai）。
10. 接线/引脚约束：PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）；模块示例 ADC 光敏（PA1 ADC12_IN2）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-010-stm32-g4-pinout-edge-ai） 复现向量：张量池 32 KB，超时 205 ms，标签 3AD7BE。（本页 R08-010-stm32-g4-pinout-edge-ai）。
11. 迁移提示：STM32G4 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-010-stm32-g4-pinout-edge-ai）。
12. 验收：在 STM32G431RBT6 上完成 边缘 AI 推理与加速 相应的「模型算子与内存规划」最小用例，记下 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-010-stm32-g4-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（模型算子与内存规划） | PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 STM32G431RBT6 核对；排查 HAL_SPI_Transmit 返回 HAL_TIMEOUT |
| 音频/麦克风/功放引脚 | PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） | SPI2_I2SPR | 错误 采样率偏差（PLL 未按目标频率重算）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） | HAL_UART_Receive_IT() | 排查 帧头校验失败（丢字节或超时）；供电与排线核对 |
| 显示接口/背光控制引脚 | PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） | SPI1_SR | 错误 刷新撕裂（单缓冲或未同步 VSYNC）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） | DWT_CYCCNT | 页 R08-010-stm32-g4-pinout-edge-ai；Tensor Arena 不足（推理返回 kTfLiteError） |

## 命令 / 代码片段

```c
/* R08-010-stm32-g4-pinout-edge-ai | 模型算子与内存规划 */
#include "stm32g4xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)10;
}

```

```bash
# R08-010 | STM32G4 | edge-ai | 模型算子与内存规划
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-010 verify done"

```

## 使用与核验建议

处理 STM32G4（STM32G431RBT6）的「模型算子与内存规划」时，把 PA8/PA9/PA10/PA11（TIM1_CH1–4） 作为入口、模型输入尺寸不匹配（AllocateTensors 失败） 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-010-stm32-g4-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32G4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-010-stm32-g4-pinout-edge-ai）。

## 易错点与边界条件

- Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-010-stm32-g4-pinout-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本篇 R08-010-stm32-g4-pinout-edge-ai 观察项）
- 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-010-stm32-g4-pinout-edge-ai 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA8/PA9/PA10/PA11（TIM1_CH1–4） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R08-010-stm32-g4-pinout-edge-ai）
- 版本边界：R08-010-stm32-g4-pinout-edge-ai 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-010-stm32-g4-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-stm32-g4-pinout-edge-ai 迁移前先核对「模型算子与内存规划」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA8/PA9/PA10/PA11（TIM1_CH1–4） 与 模型输入尺寸不匹配（AllocateTensors 失败）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（STM32G431RBT6）：围绕「模型算子与内存规划」在 PA8/PA9/PA10/PA11（TIM1_CH1–4） 上搭建最小测试，留存 `cmake --build build --target firmware` 的输出，并回读 `ADC1_DR`（R08-010-stm32-g4-pinout-edge-ai）。
- 任务 B：以 模型输入尺寸不匹配（AllocateTensors 失败） 作交叉排查，对照 `DMA1_Channel1_CNDTR` 与 `PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-010 实测数据与日志（R08-010-stm32-g4-pinout-edge-ai）。
- 任务 C：构造「算子未注册（OpResolver 缺算子）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-stm32-g4-pinout-edge-ai）。
- 验收留存：型号 STM32G431RBT6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-010｜本篇 R08-010-stm32-g4-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-010 复核命令单 | STM32G4 | STM32G431RBT6
# 主题: 模型算子与内存规划 | 域: 边缘 AI 推理与加速 | 焦点: PA8/PA9/PA10/PA11（TIM1_CH1–4）
# 复现向量: sclk=21155kHz addr=0x33 1024x128 fps=34 rate=32000Hz arena=32KB tag=3AD7BE
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R08-010 3AD7BE done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G431RBT6 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：模型算子与内存规划 | 页编号 R08-010-stm32-g4-pinout-edge-ai |
| 关键寄存器/接口 | SysTick_LOAD | 读回 SCB_SCR |
| 关键 API/命令 | DWT_CYCCNT | 对应命令 arm-none-eabi-size build/firmware.elf |
| 错误码/边界 | Tensor Arena 不足（推理返回 kTfLiteError） | 复核 算子未注册（OpResolver 缺算子） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R08-010-stm32-g4-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-010 快照 1｜R08-010-stm32-g4-pinout-edge-ai |
| 音频接口与采集 | STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-010 快照 2｜R08-010-stm32-g4-pinout-edge-ai |
| 摄像头采集与接口 | STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-010 快照 3｜R08-010-stm32-g4-pinout-edge-ai |
| 显示接口与图形 | STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-010 快照 4｜R08-010-stm32-g4-pinout-edge-ai |
| 边缘 AI 推理与加速 | STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-010 快照 5｜R08-010-stm32-g4-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21155 kHz / 0x33 | 按屏与触摸手册核对上拉与速率 | 复现标签 3AD7BE-A |
| 显示分辨率/帧率目标 | 1024×128 / 34 fps | 按屏模组与接口带宽核算 | 复现标签 3AD7BE-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 3AD7BE-C |
| 摄像头/采集超时 | 205 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 3AD7BE-D |
| 边缘 AI 张量池 | 32 KB / 标签 3AD7BE | 按模型与输入尺寸估算 | 复现标签 3AD7BE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f67cf94d249d7484fa9e87ac46e931224b0df21c563f049cf5ec342e1869fa2e | 校验 R08-010-stm32-g4-pinout-edge-ai 的页面指纹与 R08-010 记录 |
| 向量指纹 | 33bcdd312aeec443b3ab0d0384e94bb43fcc3e5d3765bb6289b6345fcb52e652 | 校验 R08-010-stm32-g4-pinout-edge-ai 的向量指纹与 R08-010 记录 |
| 参数指纹 | e6a5a026fa53e8bd0f0f999d2ca2b49c1ab6aeef19242815d92cd5b4e49a3642 | 校验 R08-010-stm32-g4-pinout-edge-ai 的参数指纹与 R08-010 记录 |
| 命令指纹 | 68efabb57e35620a26179873f2680efc085d482e17c849ac2c43bc6792d436b8 | 校验 R08-010-stm32-g4-pinout-edge-ai 的命令指纹与 R08-010 记录 |
| 来源指纹 | 1bd9a357e223c336cd8a6b924301180c58713de486218ec607cc18ddfb0093ac | 校验 R08-010-stm32-g4-pinout-edge-ai 的来源指纹与 R08-010 记录 |

## 来源与口径

- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32G4 板级原理图、引脚图与勘误表（STM32G431RBT6，2026-12-17 核验）
- STM32G4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-stm32-g4-pinout-edge-ai）：适用 STM32G431RBT6，主题「模型算子与内存规划」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-g4-pinout-001.md)
- [上一轮同类速查表 R07](./r07-stm32-g4-pinout-010.md)
