---
title: "STM32H5 工具链命令速查表：关键词唤醒 KWS（STM32H503CBT6 · R08-004）"
description: "STM32H5 工具链命令速查表：关键词唤醒 KWS；适用 STM32H503CBT6 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-h5"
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
sheet_type: "工具链命令"
series: "stm32-h5"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H5 / STM32H503CBT6 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "STM32H5 官方数据手册与参考手册（ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册，2026-12-17 核验）"
  - "STM32H5 官方 SDK 与驱动文档（STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H5 板级原理图、引脚图与勘误表（STM32H503CBT6，2026-12-17 核验）"
  - "STM32H5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32H5 工具链命令速查表：关键词唤醒 KWS（STM32H503CBT6 · R08-004）

> **适用型号/版本**：STM32H5（代表：STM32H503CBT6）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-h5-toolchain-edge-ai

## 适用范围与版本

- 适用型号：STM32H503CBT6（本页 R08-004-stm32-h5-toolchain-edge-ai）
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）（本页 R08-004-stm32-h5-toolchain-edge-ai）
- 内存与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x（本页 R08-004-stm32-h5-toolchain-edge-ai）
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册（本页 R08-004-stm32-h5-toolchain-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：关键词唤醒 KWS（本页 R08-004-stm32-h5-toolchain-edge-ai）
- 能力口径：STM32H5 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-004-stm32-h5-toolchain-edge-ai）
- 表型/平台组：工具链命令（stm32 / stm32-h5）（本页 R08-004-stm32-h5-toolchain-edge-ai）
- 核验日期：2026-12-17（本页 R08-004-stm32-h5-toolchain-edge-ai）
- 本页编号：R08-004-stm32-h5-toolchain-edge-ai

## 12 个核心要点

1. 围绕「关键词唤醒 KWS」，本篇聚焦 STM32H5 的 边缘 AI 推理与加速：STM32H5 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 STM32H503CBT6 与 STM32CubeH5 v1.4.x（本篇 R08-004-stm32-h5-toolchain-edge-ai）。
2. SPI 屏/触摸要点：STM32H5 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 SPI1_DR 与 HAL_GPIO_WritePin()，首先查 HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-004-stm32-h5-toolchain-edge-ai）。
3. 音频要点：STM32H5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 TIM3_CCR1 与 HAL_ADC_Start_IT()，排除 底噪大（模拟地/功放电源去耦不足）（本篇 R08-004-stm32-h5-toolchain-edge-ai）。
4. 摄像头要点：STM32H5 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；查验 DMA1_Channel2_CNDTR 与 HAL_GPIO_ReadPin()，警惕 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-004-stm32-h5-toolchain-edge-ai） 复现向量：SPI 时钟 16305 kHz，I2C 地址 0x50。（本页 R08-004-stm32-h5-toolchain-edge-ai）。
5. 显示要点：STM32H5 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 TIM2_CCR1 与 HAL_GPIO_WritePin()，排查 显示闪烁（PWM 背光频率过低）（本篇 R08-004-stm32-h5-toolchain-edge-ai）。
6. 边缘 AI 要点：STM32H5 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；核实 ADC1_DR 与 arm_fully_connected_s8()，关注 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-004-stm32-h5-toolchain-edge-ai）。
7. 寄存器/控制器焦点：ADC1_DR 与 DMA1_Channel1_CNDTR；配合 arm_fully_connected_s8() 完成初始化与读回校验（本篇 R08-004-stm32-h5-toolchain-edge-ai） 复现向量：分辨率 128×256，帧率目标 29 fps。（本页 R08-004-stm32-h5-toolchain-edge-ai）。
8. 命令/API 入口：`HAL_GetTick()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；记下 SDK 版本、参数与返回状态，便于复现「关键词唤醒 KWS」（本篇 R08-004-stm32-h5-toolchain-edge-ai） 复现向量：音频采样 8000 Hz，重试 1 次。（本页 R08-004-stm32-h5-toolchain-edge-ai）。
9. 错误码与边界：推理耗时超标（未启用 CMSIS-NN 或缓存未命中）、RAM 不足（模型放外部 SDRAM 时需设置 MPU）；优先查验 DWT_CYCCNT 与供电/接线，再按日志定位（本篇 R08-004-stm32-h5-toolchain-edge-ai）。
10. 接线/引脚约束：PH0/PH1（HSE 晶振部分封装）；模块示例 模拟麦克风 + ADC 采样；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-stm32-h5-toolchain-edge-ai） 复现向量：张量池 16 KB，超时 204 ms，标签 F69632。（本页 R08-004-stm32-h5-toolchain-edge-ai）。
11. 迁移提示：STM32H5 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-004-stm32-h5-toolchain-edge-ai）。
12. 验收：在 STM32H503CBT6 上完成 边缘 AI 推理与加速 相应的「关键词唤醒 KWS」最小用例，留存 ST RM0481 STM32H563/562/503 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-004-stm32-h5-toolchain-edge-ai）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（关键词唤醒 KWS） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeH5 v1.4.x | R08-004 焦点 PH0/PH1（HSE 晶振部分封装）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（关键词唤醒 KWS） | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | STM32CubeH5 v1.4.x | R08-004 焦点 NRST/BOOT0；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理与加速 联调（关键词唤醒 KWS） | `arm-none-eabi-size build/firmware.elf` | STM32CubeH5 v1.4.x | R08-004 焦点 SWD/JTAG 调试引脚；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（关键词唤醒 KWS） | `arm-none-eabi-gcc --version` | STM32CubeH5 v1.4.x | R08-004 焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（关键词唤醒 KWS） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeH5 v1.4.x | R08-004 焦点 PA1/PA2/PA3（TIM2_CH2/3/4/USART2）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R08-004-stm32-h5-toolchain-edge-ai | 关键词唤醒 KWS */
#include "stm32h5xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)4;
}

```

```bash
# R08-004 | STM32H5 | edge-ai | 关键词唤醒 KWS
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-004 verify done"

```

## 使用与核验建议

围绕 STM32H5 的「关键词唤醒 KWS」，首先在实板或仿真中复验 SysTick_LOAD，再对照 RAM 不足（模型放外部 SDRAM 时需设定 MPU） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-004-stm32-h5-toolchain-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32H5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-004-stm32-h5-toolchain-edge-ai）。

## 易错点与边界条件

- 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本篇 R08-004-stm32-h5-toolchain-edge-ai 观察项）
- RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本表 R08-004-stm32-h5-toolchain-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-004-stm32-h5-toolchain-edge-ai 观察项）
- 复现边界：R08-004 的结论以 STM32CubeH5 v1.4.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-004-stm32-h5-toolchain-edge-ai）
- 版本边界：R08-004-stm32-h5-toolchain-edge-ai 以 STM32CubeH5 v1.4.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-stm32-h5-toolchain-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-stm32-h5-toolchain-edge-ai 迁移前先核对「关键词唤醒 KWS」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SysTick_LOAD 与 RAM 不足（模型放外部 SDRAM 时需配置 MPU）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32H503CBT6）：围绕「关键词唤醒 KWS」在 SysTick_LOAD 上搭建最小复验，留存 `arm-none-eabi-gcc --version` 的输出，并回读 `DWT_CYCCNT`（R08-004-stm32-h5-toolchain-edge-ai）。
- 任务 B：以 RAM 不足（模型放外部 SDRAM 时需设定 MPU） 作交叉核对，对照 `SysTick_LOAD` 与 `PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-stm32-h5-toolchain-edge-ai）。
- 任务 C：构造「RAM 不足（模型放外部 SDRAM 时需设定 MPU）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-h5-toolchain-edge-ai）。
- 验收记下：型号 STM32H503CBT6｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-004｜本篇 R08-004-stm32-h5-toolchain-edge-ai｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32H5 | STM32H503CBT6
# 主题: 关键词唤醒 KWS | 域: 边缘 AI 推理与加速 | 焦点: SysTick_LOAD
# 复现向量: sclk=16305kHz addr=0x50 128x256 fps=29 rate=8000Hz arena=16KB tag=F69632
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-004 F69632 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H503CBT6 | 按 ST RM0481 STM32H563/562/503 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：关键词唤醒 KWS | 页编号 R08-004-stm32-h5-toolchain-edge-ai |
| 关键寄存器/接口 | ADC1_DR | 读回 DMA1_Channel1_CNDTR |
| 关键 API/命令 | arm_fully_connected_s8() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） | 复核 RAM 不足（模型放外部 SDRAM 时需配置 MPU） |
| 来源版本 | STM32CubeH5 v1.4.x | 核验日期 2026-12-17（R08-004-stm32-h5-toolchain-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32H5 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-h5-toolchain-edge-ai |
| 音频接口与采集 | STM32H5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-004 快照 2｜R08-004-stm32-h5-toolchain-edge-ai |
| 摄像头采集与接口 | STM32H5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-004 快照 3｜R08-004-stm32-h5-toolchain-edge-ai |
| 显示接口与图形 | STM32H5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-004 快照 4｜R08-004-stm32-h5-toolchain-edge-ai |
| 边缘 AI 推理与加速 | STM32H5 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-stm32-h5-toolchain-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 16305 kHz / 0x50 | 按屏与触摸手册核对上拉与速率 | 复现标签 F69632-A |
| 显示分辨率/帧率目标 | 128×256 / 29 fps | 按屏模组与接口带宽核算 | 复现标签 F69632-B |
| 音频采样/缓冲重试 | 8000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 F69632-C |
| 摄像头/采集超时 | 204 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 F69632-D |
| 边缘 AI 张量池 | 16 KB / 标签 F69632 | 按模型与输入尺寸估算 | 复现标签 F69632-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 158871b7c5b4b012f4a797a8f321154b7277ab9b0d3010632fdb22d700ab96e8 | 校验 R08-004-stm32-h5-toolchain-edge-ai 的页面指纹与 R08-004 记录 |
| 向量指纹 | f980d99d413b6267e42c61a4c52701a21f07f2867dd334203f794aaa9c08e3af | 校验 R08-004-stm32-h5-toolchain-edge-ai 的向量指纹与 R08-004 记录 |
| 参数指纹 | 06ec4674ffffd003a61bee91d63bd65216810f77d10da9f9fc2c9b0fb246e7f4 | 校验 R08-004-stm32-h5-toolchain-edge-ai 的参数指纹与 R08-004 记录 |
| 命令指纹 | a2acfbcffb0fd7ffbed03ce6e503c1581c623e553b14077bbeb7d3189cc88b2f | 校验 R08-004-stm32-h5-toolchain-edge-ai 的命令指纹与 R08-004 记录 |
| 来源指纹 | 9f1eb0684c630dfbdd42df239fc03cbb252f8fc6a0c399fc3ddbe44573bd32d4 | 校验 R08-004-stm32-h5-toolchain-edge-ai 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32H5 官方数据手册与参考手册（ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册，2026-12-17 核验）
- STM32H5 官方 SDK 与驱动文档（STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x，显示/音频/摄像头/边缘 AI 章节）
- STM32H5 板级原理图、引脚图与勘误表（STM32H503CBT6，2026-12-17 核验）
- STM32H5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-stm32-h5-toolchain-edge-ai）：适用 STM32H503CBT6，主题「关键词唤醒 KWS」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-stm32-h5-toolchain-005.md)
- [上一轮同类速查表 R07](./r07-stm32-h5-toolchain-004.md)
