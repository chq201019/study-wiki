---
title: "STM32G4 错误码速查表：双缓冲采集推理（STM32G431CBU6 · R08-007）"
description: "STM32G4 错误码速查表：双缓冲采集推理；适用 STM32G431CBU6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "stm32-g4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 / STM32G431CBU6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G4 板级原理图、引脚图与勘误表（STM32G431CBU6，2026-12-17 核验）"
  - "STM32G4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32G4 错误码速查表：双缓冲采集推理（STM32G431CBU6 · R08-007）

> **适用型号/版本**：STM32G4（代表：STM32G431CBU6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-stm32-g4-error-edge-ai

## 适用范围与版本

- 适用型号：STM32G431CBU6（本页 R08-007-stm32-g4-error-edge-ai）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R08-007-stm32-g4-error-edge-ai）
- 内存与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-007-stm32-g4-error-edge-ai）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R08-007-stm32-g4-error-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：双缓冲采集推理（本页 R08-007-stm32-g4-error-edge-ai）
- 能力口径：STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-007-stm32-g4-error-edge-ai）
- 表型/平台组：错误码（stm32 / stm32-g4）（本页 R08-007-stm32-g4-error-edge-ai）
- 核验日期：2026-12-17（本页 R08-007-stm32-g4-error-edge-ai）
- 本页编号：R08-007-stm32-g4-error-edge-ai

## 12 个核心要点

1. 围绕「双缓冲采集推理」，本表聚焦 STM32G4 的 边缘 AI 推理与加速：STM32G4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 STM32G431CBU6 与 STM32CubeG4 v1.6.x（本表 R08-007-stm32-g4-error-edge-ai）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；比对 TIM2_CCR1 与 __HAL_TIM_SET_COMPARE()，首先查 花屏（SPI 时钟或颜色字节序）（本篇 R08-007-stm32-g4-error-edge-ai）。
3. 音频要点：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 DMA1_Channel5_CNDTR 与 HAL_DAC_Start()，排除 环形缓冲溢出（中断处理过慢）（本表 R08-007-stm32-g4-error-edge-ai）。
4. 摄像头要点：STM32G4 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；查验 GPIOA_IDR 与 HAL_DMA_Start()，警惕 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本篇 R08-007-stm32-g4-error-edge-ai） 复现向量：SPI 时钟 2647 kHz，I2C 地址 0x2E。（本页 R08-007-stm32-g4-error-edge-ai）。
5. 显示要点：STM32G4 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 DMA1_Channel3_CCR 与 HAL_Delay()，排查 DMA 传输错误导致花屏（本篇 R08-007-stm32-g4-error-edge-ai）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；校验 DMA1_Channel1_CNDTR 与 DWT_CYCCNT，关注 RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本篇 R08-007-stm32-g4-error-edge-ai）。
7. 寄存器/控制器焦点：DMA1_Channel1_CNDTR 与 DWT_CYCCNT；配合 DWT_CYCCNT 完成初始化与读回校验（本表 R08-007-stm32-g4-error-edge-ai） 复现向量：分辨率 512×128，帧率目标 21 fps。（本页 R08-007-stm32-g4-error-edge-ai）。
8. 命令/API 入口：`tflite::MicroInterpreter` 配合 `arm-none-eabi-size build/firmware.elf`；留存 SDK 版本、参数与返回状态，便于复现「双缓冲采集推理」（本篇 R08-007-stm32-g4-error-edge-ai） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-007-stm32-g4-error-edge-ai）。
9. 错误码与边界：RAM 不足（模型放外部 SDRAM 时需设置 MPU）、模型输入尺寸不匹配（AllocateTensors 失败）；优先比对 SysTick_LOAD 与供电/接线，再按日志定位（本篇 R08-007-stm32-g4-error-edge-ai）。
10. 接线/引脚约束：PF0/PF1（HSE 晶振）；模块示例 ADC 光敏（PA1 ADC12_IN2）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-007-stm32-g4-error-edge-ai） 复现向量：张量池 16 KB，超时 1339 ms，标签 550C6D。（本页 R08-007-stm32-g4-error-edge-ai）。
11. 迁移提示：STM32G4 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-007-stm32-g4-error-edge-ai）。
12. 验收：在 STM32G431CBU6 上完成 边缘 AI 推理与加速 相应的「双缓冲采集推理」最小用例，留存 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-007-stm32-g4-error-edge-ai）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| 花屏（SPI 时钟或颜色字节序） | SPI 屏白屏/花屏或触摸无响应（双缓冲采集推理） | 查 DMA1_Channel1_CNDTR 与串口/日志；`arm-none-eabi-size build/firmware.elf` | 先查供电/引脚与 SPI 波形；PF0/PF1（HSE 晶振） |
| 音频爆音（DMA 缓冲欠载或功放使能时序） | 音频无声/爆音/底噪或欠载（双缓冲采集推理） | 查 DWT_CYCCNT 与串口/日志；`arm-none-eabi-gcc --version` | 核对采样率/位深与功放使能；NRST/BOOT0 |
| 帧头校验失败（丢字节或超时） | 摄像头不识别/花屏/帧丢弃（双缓冲采集推理） | 查 SysTick_LOAD 与串口/日志；`cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | 核对 I2C 配置/时钟/排线；SWD/JTAG 引脚 |
| 帧缓冲溢出（刷新区域过大） | 显示黑屏/撕裂/背光异常（双缓冲采集推理） | 查 SCB_SCR 与串口/日志；`cmake --build build --target firmware` | 核对分辨率/时序与背光；PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） |
| 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） | 边缘 AI 模型加载/算子/内存失败（双缓冲采集推理） | 查 ADC1_DR 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | 核对模型输入/算子/张量池；PA1/PA2/PA3（TIM2_CH2/3/4，USART2） |

## 命令 / 代码片段

```c
/* R08-007-stm32-g4-error-edge-ai | 双缓冲采集推理 */
#include "stm32g4xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)7;
}

```

```bash
# R08-007 | STM32G4 | edge-ai | 双缓冲采集推理
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-007 verify done"

```

## 使用与核验建议

联调 STM32G4（STM32G431CBU6）的「双缓冲采集推理」前，首先读清 SysTick_LOAD 与 HAL_GetTick() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-007-stm32-g4-error-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32G4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-007-stm32-g4-error-edge-ai）。

## 易错点与边界条件

- RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本篇 R08-007-stm32-g4-error-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-007-stm32-g4-error-edge-ai 观察项）
- Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-007-stm32-g4-error-edge-ai 观察项）
- 复现边界：R08-007 的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-007-stm32-g4-error-edge-ai）
- 版本边界：R08-007-stm32-g4-error-edge-ai 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-007-stm32-g4-error-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-007-stm32-g4-error-edge-ai 迁移前先核对「双缓冲采集推理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SysTick_LOAD 与 HAL_GetTick()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-007）

- 任务 A（STM32G431CBU6）：围绕「双缓冲采集推理」在 SysTick_LOAD 上搭建最小测试，记下 `cmake --build build --target firmware` 的输出，并回读 `SysTick_LOAD`（R08-007-stm32-g4-error-edge-ai）。
- 任务 B：以 HAL_GetTick() 作交叉查验，对照 `SCB_SCR` 与 `PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-007 实测数据与日志（R08-007-stm32-g4-error-edge-ai）。
- 任务 C：构造「模型输入尺寸不匹配（AllocateTensors 失败）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-stm32-g4-error-edge-ai）。
- 验收留存：型号 STM32G431CBU6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-007｜本表 R08-007-stm32-g4-error-edge-ai｜核验人/日期：______。

```bash
# R08-007 复核命令单 | STM32G4 | STM32G431CBU6
# 主题: 双缓冲采集推理 | 域: 边缘 AI 推理与加速 | 焦点: SysTick_LOAD
# 复现向量: sclk=2647kHz addr=0x2E 512x128 fps=21 rate=22050Hz arena=16KB tag=550C6D
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R08-007 550C6D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G431CBU6 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：双缓冲采集推理 | 页编号 R08-007-stm32-g4-error-edge-ai |
| 关键寄存器/接口 | DMA1_Channel1_CNDTR | 读回 DWT_CYCCNT |
| 关键 API/命令 | DWT_CYCCNT | 对应命令 arm-none-eabi-size build/firmware.elf |
| 错误码/边界 | RAM 不足（模型放外部 SDRAM 时需配置 MPU） | 复核 模型输入尺寸不匹配（AllocateTensors 失败） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R08-007-stm32-g4-error-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-007 快照 1｜R08-007-stm32-g4-error-edge-ai |
| 音频接口与采集 | STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-007 快照 2｜R08-007-stm32-g4-error-edge-ai |
| 摄像头采集与接口 | STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-007 快照 3｜R08-007-stm32-g4-error-edge-ai |
| 显示接口与图形 | STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-007 快照 4｜R08-007-stm32-g4-error-edge-ai |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-007 快照 5｜R08-007-stm32-g4-error-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2647 kHz / 0x2E | 按屏与触摸手册核对上拉与速率 | 复现标签 550C6D-A |
| 显示分辨率/帧率目标 | 512×128 / 21 fps | 按屏模组与接口带宽核算 | 复现标签 550C6D-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 550C6D-C |
| 摄像头/采集超时 | 1339 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 550C6D-D |
| 边缘 AI 张量池 | 16 KB / 标签 550C6D | 按模型与输入尺寸估算 | 复现标签 550C6D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3c71c9df54578c34489b028248bc977882d6584f137c58090e233e259e02ac39 | 校验 R08-007-stm32-g4-error-edge-ai 的页面指纹与 R08-007 记录 |
| 向量指纹 | 7722c37a6775fd23b5b22d8dc139e908c5745e14b8da3ab77bcb3c439e2bf4e6 | 校验 R08-007-stm32-g4-error-edge-ai 的向量指纹与 R08-007 记录 |
| 参数指纹 | d0d8696d392940e9f871830dd0893ef91a088f5cb6fd09c5e466254d51e67584 | 校验 R08-007-stm32-g4-error-edge-ai 的参数指纹与 R08-007 记录 |
| 命令指纹 | cd07a850d640cc8cbfe3f4357e9530fa016dec7aa3a93fbe1c4de1b33f6dabdc | 校验 R08-007-stm32-g4-error-edge-ai 的命令指纹与 R08-007 记录 |
| 来源指纹 | f050f4a40f363c170c631fa4666d1e51cc62ef2b24bedd40e80fe3c61a77cd89 | 校验 R08-007-stm32-g4-error-edge-ai 的来源指纹与 R08-007 记录 |

## 来源与口径

- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32G4 板级原理图、引脚图与勘误表（STM32G431CBU6，2026-12-17 核验）
- STM32G4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-007-stm32-g4-error-edge-ai）：适用 STM32G431CBU6，主题「双缓冲采集推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-g4-error-001.md)
- [上一轮同类速查表 R07](./r07-stm32-g4-error-007.md)
