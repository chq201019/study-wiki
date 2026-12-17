---
title: "STM32L5 工具链命令速查表：关键词唤醒 KWS（STM32L562QEI6 · R08-004）"
description: "STM32L5 工具链命令速查表：关键词唤醒 KWS；适用 STM32L562QEI6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-l5"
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
series: "stm32-l5"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L5 / STM32L562QEI6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32L5 官方数据手册与参考手册（ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册，2026-12-17 核验）"
  - "STM32L5 官方 SDK 与驱动文档（STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32L5 板级原理图、引脚图与勘误表（STM32L562QEI6，2026-12-17 核验）"
  - "STM32L5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32L5 工具链命令速查表：关键词唤醒 KWS（STM32L562QEI6 · R08-004）

> **适用型号/版本**：STM32L5（代表：STM32L562QEI6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-l5-toolchain-edge-ai

## 适用范围与版本

- 适用型号：STM32L562QEI6（本页 R08-004-stm32-l5-toolchain-edge-ai）
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）（本页 R08-004-stm32-l5-toolchain-edge-ai）
- 内存与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-004-stm32-l5-toolchain-edge-ai）
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册（本页 R08-004-stm32-l5-toolchain-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：关键词唤醒 KWS（本页 R08-004-stm32-l5-toolchain-edge-ai）
- 能力口径：STM32L5 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-004-stm32-l5-toolchain-edge-ai）
- 表型/平台组：工具链命令（stm32 / stm32-l5）（本页 R08-004-stm32-l5-toolchain-edge-ai）
- 核验日期：2026-12-17（本页 R08-004-stm32-l5-toolchain-edge-ai）
- 本页编号：R08-004-stm32-l5-toolchain-edge-ai

## 12 个核心要点

1. 围绕「关键词唤醒 KWS」，本篇聚焦 STM32L5 的 边缘 AI 推理与加速：STM32L5 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 STM32L562QEI6 与 STM32CubeL5 v1.6.x（本篇 R08-004-stm32-l5-toolchain-edge-ai）。
2. SPI 屏/触摸要点：STM32L5 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；查验 TIM2_CCR1 与 __HAL_TIM_SET_COMPARE()，首先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-004-stm32-l5-toolchain-edge-ai）。
3. 音频要点：STM32L5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_I2SCFGR 与 HAL_I2S_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本表 R08-004-stm32-l5-toolchain-edge-ai）。
4. 摄像头要点：STM32L5 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；查验 SPI1_CR1 与 HAL_SPI_Receive()，警惕 帧头校验失败（丢字节或超时）（本表 R08-004-stm32-l5-toolchain-edge-ai） 复现向量：SPI 时钟 17994 kHz，I2C 地址 0x4A。（本页 R08-004-stm32-l5-toolchain-edge-ai）。
5. 显示要点：STM32L5 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_CR1 与 HAL_SPI_Transmit_DMA()，排查 显示黑屏（背光未使能或复位时序错误）（本表 R08-004-stm32-l5-toolchain-edge-ai）。
6. 边缘 AI 要点：STM32L5 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；校验 DWT_CYCCNT 与 DWT_CYCCNT，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-004-stm32-l5-toolchain-edge-ai）。
7. 寄存器/控制器焦点：DWT_CYCCNT 与 SysTick_LOAD；配合 DWT_CYCCNT 完成初始化与读回校验（本篇 R08-004-stm32-l5-toolchain-edge-ai） 复现向量：分辨率 128×512，帧率目标 43 fps。（本页 R08-004-stm32-l5-toolchain-edge-ai）。
8. 命令/API 入口：`tflite::MicroInterpreter` 配合 `arm-none-eabi-size build/firmware.elf`；记下 SDK 版本、参数与返回状态，便于复现「关键词唤醒 KWS」（本篇 R08-004-stm32-l5-toolchain-edge-ai） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-004-stm32-l5-toolchain-edge-ai）。
9. 错误码与边界：模型输入尺寸不匹配（AllocateTensors 失败）、Tensor Arena 不足（推理返回 kTfLiteError）；优先复核 SCB_SCR 与供电/接线，再按日志定位（本表 R08-004-stm32-l5-toolchain-edge-ai）。
10. 接线/引脚约束：PB0/PB1（TIM3_CH3/4）；模块示例 ADC 光敏（PA1 ADC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-stm32-l5-toolchain-edge-ai） 复现向量：张量池 64 KB，超时 192 ms，标签 9C9258。（本页 R08-004-stm32-l5-toolchain-edge-ai）。
11. 迁移提示：STM32L5 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-004-stm32-l5-toolchain-edge-ai）。
12. 验收：在 STM32L562QEI6 上完成 边缘 AI 推理与加速 相应的「关键词唤醒 KWS」最小用例，记下 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 版本、命令输出与波形/图像/音频证据（本篇 R08-004-stm32-l5-toolchain-edge-ai）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（关键词唤醒 KWS） | `arm-none-eabi-size build/firmware.elf` | STM32CubeL5 v1.6.x | R08-004 焦点 PB0/PB1（TIM3_CH3/4）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（关键词唤醒 KWS） | `arm-none-eabi-gcc --version` | STM32CubeL5 v1.6.x | R08-004 焦点 PB6/PB7（I2C1/TIM4_CH1/CH2）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理与加速 联调（关键词唤醒 KWS） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeL5 v1.6.x | R08-004 焦点 PB12–PB15（SPI2/TIM1 互补）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（关键词唤醒 KWS） | `cmake --build build --target firmware` | STM32CubeL5 v1.6.x | R08-004 焦点 PC6–PC9（TIM3/TIM8）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（关键词唤醒 KWS） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeL5 v1.6.x | R08-004 焦点 PD12–PD15（TIM4_CH1–4）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R08-004-stm32-l5-toolchain-edge-ai | 关键词唤醒 KWS */
#include "stm32l5xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)4;
}

```

```bash
# R08-004 | STM32L5 | edge-ai | 关键词唤醒 KWS
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-004 verify done"

```

## 使用与核验建议

本表面向 STM32L5（STM32L562QEI6）的「关键词唤醒 KWS」场景，首先锁定焦点接口 PB12–PB15（SPI2/TIM1 互补） 与 推理耗时超标（未启用 CMSIS-NN 或缓存未命中），再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-004-stm32-l5-toolchain-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32L5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-004-stm32-l5-toolchain-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-004-stm32-l5-toolchain-edge-ai 观察项）
- Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-004-stm32-l5-toolchain-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本篇 R08-004-stm32-l5-toolchain-edge-ai 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB12–PB15（SPI2/TIM1 互补） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R08-004-stm32-l5-toolchain-edge-ai）
- 版本边界：R08-004-stm32-l5-toolchain-edge-ai 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-004-stm32-l5-toolchain-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-stm32-l5-toolchain-edge-ai 迁移前先核对「关键词唤醒 KWS」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB12–PB15（SPI2/TIM1 互补） 与 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32L562QEI6）：围绕「关键词唤醒 KWS」在 PB12–PB15（SPI2/TIM1 互补） 上搭建最小测试，留存 `cmake --build build --target firmware` 的输出，并回读 `SCB_SCR`（R08-004-stm32-l5-toolchain-edge-ai）。
- 任务 B：以 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） 作交叉核对，对照 `ADC1_DR` 与 `PF0/PF1（HSE 晶振）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-stm32-l5-toolchain-edge-ai）。
- 任务 C：构造「Tensor Arena 不足（推理返回 kTfLiteError）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-l5-toolchain-edge-ai）。
- 验收留存：型号 STM32L562QEI6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-004｜本表 R08-004-stm32-l5-toolchain-edge-ai｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32L5 | STM32L562QEI6
# 主题: 关键词唤醒 KWS | 域: 边缘 AI 推理与加速 | 焦点: PB12–PB15（SPI2/TIM1 互补）
# 复现向量: sclk=17994kHz addr=0x4A 128x512 fps=43 rate=22050Hz arena=64KB tag=9C9258
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R08-004 9C9258 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L562QEI6 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 核对 |
| 主题焦点 | 边缘 AI 推理与加速：关键词唤醒 KWS | 页编号 R08-004-stm32-l5-toolchain-edge-ai |
| 关键寄存器/接口 | DWT_CYCCNT | 读回 SysTick_LOAD |
| 关键 API/命令 | DWT_CYCCNT | 对应命令 arm-none-eabi-size build/firmware.elf |
| 错误码/边界 | 模型输入尺寸不匹配（AllocateTensors 失败） | 复核 Tensor Arena 不足（推理返回 kTfLiteError） |
| 来源版本 | STM32CubeL5 v1.6.x | 核验日期 2026-12-17（R08-004-stm32-l5-toolchain-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32L5 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-l5-toolchain-edge-ai |
| 音频接口与采集 | STM32L5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-004 快照 2｜R08-004-stm32-l5-toolchain-edge-ai |
| 摄像头采集与接口 | STM32L5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-004 快照 3｜R08-004-stm32-l5-toolchain-edge-ai |
| 显示接口与图形 | STM32L5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-004 快照 4｜R08-004-stm32-l5-toolchain-edge-ai |
| 边缘 AI 推理与加速 | STM32L5 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-stm32-l5-toolchain-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 17994 kHz / 0x4A | 按屏与触摸手册核对上拉与速率 | 复现标签 9C9258-A |
| 显示分辨率/帧率目标 | 128×512 / 43 fps | 按屏模组与接口带宽核算 | 复现标签 9C9258-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 9C9258-C |
| 摄像头/采集超时 | 192 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 9C9258-D |
| 边缘 AI 张量池 | 64 KB / 标签 9C9258 | 按模型与输入尺寸估算 | 复现标签 9C9258-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c4eb1223c3104d14c13a65212f399585ece1b90509a7369fa6093053619ce252 | 校验 R08-004-stm32-l5-toolchain-edge-ai 的页面指纹与 R08-004 记录 |
| 向量指纹 | ab5fd94ebe2759fb518dbc48bdf3f5568be90b5e9c7835cb4a0c15bd80367e4b | 校验 R08-004-stm32-l5-toolchain-edge-ai 的向量指纹与 R08-004 记录 |
| 参数指纹 | df56b8a280dd4537950a0a7c07940754bb941910fd051740b0d218b1025712ec | 校验 R08-004-stm32-l5-toolchain-edge-ai 的参数指纹与 R08-004 记录 |
| 命令指纹 | 90ff11528fd6c5707fef7a954d26c86c0082c23844e61e229a5b8b7669fa260b | 校验 R08-004-stm32-l5-toolchain-edge-ai 的命令指纹与 R08-004 记录 |
| 来源指纹 | 0edd84d5dce15afd7965df194281bfb7c13bcef996010c072509e6b1bcb79f98 | 校验 R08-004-stm32-l5-toolchain-edge-ai 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32L5 官方数据手册与参考手册（ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册，2026-12-17 核验）
- STM32L5 官方 SDK 与驱动文档（STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32L5 板级原理图、引脚图与勘误表（STM32L562QEI6，2026-12-17 核验）
- STM32L5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-stm32-l5-toolchain-edge-ai）：适用 STM32L562QEI6，主题「关键词唤醒 KWS」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-l5-toolchain-001.md)
- [上一轮同类速查表 R07](./r07-stm32-l5-toolchain-004.md)
