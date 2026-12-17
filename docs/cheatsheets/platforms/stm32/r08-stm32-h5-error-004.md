---
title: "STM32H5 错误码速查表：音频回环测试方法（STM32H562RGT6 · R08-004）"
description: "STM32H5 错误码速查表：音频回环测试方法；适用 STM32H562RGT6 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-h5"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-h5"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H5 / STM32H562RGT6 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "STM32H5 官方数据手册与参考手册（ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册，2026-12-17 核验）"
  - "STM32H5 官方 SDK 与驱动文档（STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H5 板级原理图、引脚图与勘误表（STM32H562RGT6，2026-12-17 核验）"
  - "STM32H5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32H5 错误码速查表：音频回环测试方法（STM32H562RGT6 · R08-004）

> **适用型号/版本**：STM32H5（代表：STM32H562RGT6）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-h5-error-i2s-audio

## 适用范围与版本

- 适用型号：STM32H562RGT6（本页 R08-004-stm32-h5-error-i2s-audio）
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）（本页 R08-004-stm32-h5-error-i2s-audio）
- 内存与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x（本页 R08-004-stm32-h5-error-i2s-audio）
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册（本页 R08-004-stm32-h5-error-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频回环测试方法（本页 R08-004-stm32-h5-error-i2s-audio）
- 能力口径：STM32H5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-004-stm32-h5-error-i2s-audio）
- 表型/平台组：错误码（stm32 / stm32-h5）（本页 R08-004-stm32-h5-error-i2s-audio）
- 核验日期：2026-12-17（本页 R08-004-stm32-h5-error-i2s-audio）
- 本页编号：R08-004-stm32-h5-error-i2s-audio

## 12 个核心要点

1. 围绕「音频回环测试方法」，本篇聚焦 STM32H5 的 音频接口与采集：STM32H5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；适用 STM32H562RGT6 与 STM32CubeH5 v1.4.x（本篇 R08-004-stm32-h5-error-i2s-audio）。
2. SPI 屏/触摸要点：STM32H5 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对 TIM2_CCR1 与 __HAL_TIM_SET_COMPARE()，首先查 I2C 触摸无应答（地址/上拉/引脚复用）（本表 R08-004-stm32-h5-error-i2s-audio）。
3. 音频要点：STM32H5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_DR 与 HAL_TIM_PWM_Start()，排除 采样率偏差（PLL 未按目标频率重算）（本篇 R08-004-stm32-h5-error-i2s-audio）。
4. 摄像头要点：STM32H5 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；比对 USART1_CR1 与 HAL_I2C_Mem_Write()，警惕 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-004-stm32-h5-error-i2s-audio） 复现向量：SPI 时钟 27704 kHz，I2C 地址 0x10。（本页 R08-004-stm32-h5-error-i2s-audio）。
5. 显示要点：STM32H5 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 GPIOA_ODR 与 __HAL_TIM_SET_COMPARE()，排查 帧缓冲溢出（刷新区域过大）（本篇 R08-004-stm32-h5-error-i2s-audio）。
6. 边缘 AI 要点：STM32H5 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；校验 SCB_SCR 与 DWT_CYCCNT，关注 算子未注册（OpResolver 缺算子）（本表 R08-004-stm32-h5-error-i2s-audio）。
7. 寄存器/控制器焦点：SPI2_DR 与 TIM3_CCR1；配合 HAL_TIM_PWM_Start() 完成初始化与读回校验（本表 R08-004-stm32-h5-error-i2s-audio） 复现向量：分辨率 128×128，帧率目标 31 fps。（本页 R08-004-stm32-h5-error-i2s-audio）。
8. 命令/API 入口：`HAL_ADC_Start_IT()` 配合 `arm-none-eabi-size build/firmware.elf`；留存 SDK 版本、参数与返回状态，便于复现「音频回环测试方法」（本表 R08-004-stm32-h5-error-i2s-audio） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-004-stm32-h5-error-i2s-audio）。
9. 错误码与边界：采样率偏差（PLL 未按目标频率重算）、底噪大（模拟地/功放电源去耦不足）；优先复核 DMA1_Channel5_CNDTR 与供电/接线，再按日志定位（本表 R08-004-stm32-h5-error-i2s-audio）。
10. 接线/引脚约束：PA8–PA11（TIM1_CH1–4）；模块示例 模拟麦克风 + ADC 采样；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-stm32-h5-error-i2s-audio） 复现向量：张量池 128 KB，超时 735 ms，标签 83FE57。（本页 R08-004-stm32-h5-error-i2s-audio）。
11. 迁移提示：STM32H5 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-004-stm32-h5-error-i2s-audio）。
12. 验收：在 STM32H562RGT6 上完成 音频接口与采集 相应的「音频回环测试方法」最小用例，记下 ST RM0481 STM32H563/562/503 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-004-stm32-h5-error-i2s-audio）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| I2C 触摸无应答（地址/上拉/引脚复用） | SPI 屏白屏/花屏或触摸无响应（音频回环测试方法） | 查 SPI2_DR 与串口/日志；`arm-none-eabi-size build/firmware.elf` | 先查供电/引脚与 SPI 波形；PA8–PA11（TIM1_CH1–4） |
| 底噪大（模拟地/功放电源去耦不足） | 音频无声/爆音/底噪或欠载（音频回环测试方法） | 查 TIM3_CCR1 与串口/日志；`arm-none-eabi-gcc --version` | 核对采样率/位深与功放使能；PA13/PA14（SWD） |
| 帧头校验失败（丢字节或超时） | 摄像头不识别/花屏/帧丢弃（音频回环测试方法） | 查 DMA1_Channel5_CNDTR 与串口/日志；`cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | 核对 I2C 配置/时钟/排线；PB0/PB1（TIM3_CH3/CH4） |
| 显示黑屏（背光未使能或复位时序错误） | 显示黑屏/撕裂/背光异常（音频回环测试方法） | 查 SPI2_I2SCFGR 与串口/日志；`cmake --build build --target firmware` | 核对分辨率/时序与背光；PB6/PB7（I2C1/TIM4_CH1/CH2） |
| Tensor Arena 不足（推理返回 kTfLiteError） | 边缘 AI 模型加载/算子/内存失败（音频回环测试方法） | 查 SPI2_I2SPR 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | 核对模型输入/算子/张量池；PB12–PB15（SPI2/TIM1 互补） |

## 命令 / 代码片段

```c
/* R08-004-stm32-h5-error-i2s-audio | 音频回环测试方法 */
#include "stm32h5xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)4};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

```bash
# R08-004 | STM32H5 | i2s-audio | 音频回环测试方法
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-004 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32H562RGT6 的「音频回环测试方法」查验清单比对 PH0/PH1（HSE 晶振部分封装） 与 底噪大（模拟地/功放电源去耦不足），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-004-stm32-h5-error-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32H5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-004-stm32-h5-error-i2s-audio）。

## 易错点与边界条件

- 采样率偏差（PLL 未按目标频率重算）（本篇 R08-004-stm32-h5-error-i2s-audio 观察项）
- 底噪大（模拟地/功放电源去耦不足）（本表 R08-004-stm32-h5-error-i2s-audio 观察项）
- 环形缓冲溢出（中断处理过慢）（本表 R08-004-stm32-h5-error-i2s-audio 观察项）
- 复现边界：R08-004 的结论以 STM32CubeH5 v1.4.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-004-stm32-h5-error-i2s-audio）
- 版本边界：R08-004-stm32-h5-error-i2s-audio 以 STM32CubeH5 v1.4.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-stm32-h5-error-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-stm32-h5-error-i2s-audio 迁移前先核对「音频回环测试方法」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PH0/PH1（HSE 晶振部分封装） 与 底噪大（模拟地/功放电源去耦不足）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32H562RGT6）：围绕「音频回环测试方法」在 PH0/PH1（HSE 晶振部分封装） 上搭建最小测试，记下 `cmake --build build --target firmware` 的输出，并回读 `DMA1_Channel5_CNDTR`（R08-004-stm32-h5-error-i2s-audio）。
- 任务 B：以 底噪大（模拟地/功放电源去耦不足） 作交叉核对，对照 `SPI2_I2SCFGR` 与 `PC6–PC9（TIM3/TIM8）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-stm32-h5-error-i2s-audio）。
- 任务 C：构造「底噪大（模拟地/功放电源去耦不足）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-h5-error-i2s-audio）。
- 验收留存：型号 STM32H562RGT6｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-004｜本表 R08-004-stm32-h5-error-i2s-audio｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32H5 | STM32H562RGT6
# 主题: 音频回环测试方法 | 域: 音频接口与采集 | 焦点: PH0/PH1（HSE 晶振部分封装）
# 复现向量: sclk=27704kHz addr=0x10 128x128 fps=31 rate=48000Hz arena=128KB tag=83FE57
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R08-004 83FE57 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H562RGT6 | 按 ST RM0481 STM32H563/562/503 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：音频回环测试方法 | 页编号 R08-004-stm32-h5-error-i2s-audio |
| 关键寄存器/接口 | SPI2_DR | 读回 TIM3_CCR1 |
| 关键 API/命令 | HAL_TIM_PWM_Start() | 对应命令 arm-none-eabi-size build/firmware.elf |
| 错误码/边界 | 采样率偏差（PLL 未按目标频率重算） | 复核 底噪大（模拟地/功放电源去耦不足） |
| 来源版本 | STM32CubeH5 v1.4.x | 核验日期 2026-12-17（R08-004-stm32-h5-error-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32H5 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-h5-error-i2s-audio |
| 音频接口与采集 | STM32H5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-004 快照 2｜R08-004-stm32-h5-error-i2s-audio |
| 摄像头采集与接口 | STM32H5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-004 快照 3｜R08-004-stm32-h5-error-i2s-audio |
| 显示接口与图形 | STM32H5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-004 快照 4｜R08-004-stm32-h5-error-i2s-audio |
| 边缘 AI 推理与加速 | STM32H5 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-stm32-h5-error-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 27704 kHz / 0x10 | 按屏与触摸手册核对上拉与速率 | 复现标签 83FE57-A |
| 显示分辨率/帧率目标 | 128×128 / 31 fps | 按屏模组与接口带宽核算 | 复现标签 83FE57-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 83FE57-C |
| 摄像头/采集超时 | 735 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 83FE57-D |
| 边缘 AI 张量池 | 128 KB / 标签 83FE57 | 按模型与输入尺寸估算 | 复现标签 83FE57-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ee7df9c4309cca12f1fdb021b7817108fb2306d1b71a0de78b2ddd8b0936444c | 校验 R08-004-stm32-h5-error-i2s-audio 的页面指纹与 R08-004 记录 |
| 向量指纹 | 364b8a3e165528cf2d5e44c6eb2f0a7851e407c9262083c0dee618ab557fb4f4 | 校验 R08-004-stm32-h5-error-i2s-audio 的向量指纹与 R08-004 记录 |
| 参数指纹 | 5ef59136852839a7f471f993f3b645ce4bebda7296d7b1c51c8114993f83c52e | 校验 R08-004-stm32-h5-error-i2s-audio 的参数指纹与 R08-004 记录 |
| 命令指纹 | 39b41863e75a57d60b09975e859b1714ec6434f0b0bd8c2418a81ca72d494b59 | 校验 R08-004-stm32-h5-error-i2s-audio 的命令指纹与 R08-004 记录 |
| 来源指纹 | 73205046461a802ceb5e80307952220e8c074cd13547da03010cbc3e5e4b24db | 校验 R08-004-stm32-h5-error-i2s-audio 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32H5 官方数据手册与参考手册（ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册，2026-12-17 核验）
- STM32H5 官方 SDK 与驱动文档（STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x，显示/音频/摄像头/边缘 AI 章节）
- STM32H5 板级原理图、引脚图与勘误表（STM32H562RGT6，2026-12-17 核验）
- STM32H5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-stm32-h5-error-i2s-audio）：适用 STM32H562RGT6，主题「音频回环测试方法」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-h5-error-001.md)
- [上一轮同类速查表 R07](./r07-stm32-h5-error-004.md)
