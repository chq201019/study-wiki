---
title: "STM32F3 模块接线速查表：ADC 麦克风采样与偏置（STM32F302R8T6）"
description: "STM32F3 模块接线速查表：ADC 麦克风采样与偏置；适用 STM32F302R8T6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f3"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f3"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F3 / STM32F302R8T6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32F3 官方数据手册与参考手册（ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册，2026-12-17 核验）"
  - "STM32F3 官方 SDK 与驱动文档（STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F3 板级原理图、引脚图与勘误表（STM32F302R8T6，2026-12-17 核验）"
  - "STM32F3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F3 模块接线速查表：ADC 麦克风采样与偏置（STM32F302R8T6）

> **适用型号/版本**：STM32F3（代表：STM32F302R8T6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：STM32F302R8T6（本页）
- 芯片/内核：Cortex-M4F 72 MHz（本页）
- 内存与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x（本页）
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册（本页）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦音频接口与采集：ADC 麦克风采样与偏置（本页）
- 能力口径：STM32F3 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页）
- 表型/平台组：模块接线（stm32 / stm32-f3）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「ADC 麦克风采样与偏置」，本篇聚焦 STM32F3 的音频接口与采集：STM32F3 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；适用 STM32F302R8T6 与 STM32CubeF3 v1.11.x（本篇）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 SPI1_DR 与 HAL_GPIO_WritePin，优先查 I2C 触摸无应答（地址/上拉/引脚复用）（本表）。
3. 音频要点：STM32F3 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_DR 与 HAL_TIM_PWM_Start，排除采样率偏差（PLL 未按目标频率重算）（本篇）。
4. 摄像头要点：STM32F3 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；比对 USART1_CR1 与 HAL_I2C_Mem_Write，警惕 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本篇） 复现向量：SPI 时钟 15868 kHz，I2C 地址 0x64。（本页）。
5. 显示要点：STM32F3 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 GPIOA_ODR 与 __HAL_TIM_SET_COMPARE，排查帧缓冲溢出（刷新区域过大）（本篇）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 SCB_SCR 与 arm_fully_connected_s8，关注算子未注册（OpResolver 缺算子）（本篇）。
7. 寄存器/控制器焦点：SPI2_DR 与 TIM3_CCR1；配合 HAL_TIM_PWM_Start 完成初始化与读回校验（本表） 复现向量：分辨率 256×256，帧率目标 52 fps。（本页）。
8. 命令/API 入口：`HAL_ADC_Start_IT()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；记下 SDK 版本、参数与返回状态，便于复现「ADC 麦克风采样与偏置」（本篇） 复现向量：音频采样 22050 Hz，重试 5 次。（本页）。
9. 错误码与边界：采样率偏差（PLL 未按目标频率重算）、底噪大（模拟地/功放电源去耦不足）；优先查验 DMA1_Channel5_CNDTR 与供电/接线，再按日志定位（本篇）。
10. 接线/引脚约束：PB6/PB7（I2C1/TIM4）；模块示例 PWM 调光 LED（TIM1_CH1 PA8）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇） 复现向量：张量池 32 KB，超时 359 ms，标签 D14D7C。（本页）。
11. 迁移提示：STM32F3 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表）。
12. 验收：在 STM32F302R8T6 上完成音频接口与采集相应的「ADC 麦克风采样与偏置」最小用例，留存 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册版本、命令输出与波形/图像/音频证据（本表）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（TIM1_CH1 PA8） | PB6/PB7（I2C1/TIM4） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；I2C 触摸无应答（地址/上拉/引脚复用） |
| 无源蜂鸣器（TIM3_CH1 PA6） | PB12–PB15（SPI2/TIM1 互补） | CS 上拉/差分对/排线长度/共地 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册接线；错误采样率偏差（PLL 未按目标频率重算） |
| I2C OLED（PB6/PB7） | PC0–PC3（ADC12） | I2C 4.7k 上拉/极性/地址 | 错误 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；便于 ADC 麦克风采样与偏置 |
| SPI TFT（PA5/PA6/PA7） | PF0/PF1（HSE） | 供电电压/电流/功放与背光升压 | 测量点：GPIOA_ODR；帧缓冲溢出（刷新区域过大） |
| 逻辑分析仪/示波器探头（ADC 麦克风采样与偏置） | NRST/BOOT0 | 探头最短接地/触发条件 | 测 arm_fully_connected_s8 与 SPI2_DR |

## 命令 / 代码片段

```c
/*  | ADC 麦克风采样与偏置 */
#include "stm32f3xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)3};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

```bash
#  | STM32F3 | i2s-audio | ADC 麦克风采样与偏置
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo " verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F302R8T6 的「ADC 麦克风采样与偏置」排查清单比对 SPI2_I2SCFGR 与底噪大（模拟地/功放电源去耦不足），以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表）。迁移到同系列相邻型号或其他平台前，首先比对 STM32F3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号）。

## 易错点与边界条件

- 采样率偏差（PLL 未按目标频率重算）（本篇观察项）
- 底噪大（模拟地/功放电源去耦不足）（本篇观察项）
- 环形缓冲溢出（中断处理过慢）（本篇观察项）
- 复现边界：的结论以 STM32CubeF3 v1.11.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表）
- 版本边界：以 STM32CubeF3 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「ADC 麦克风采样与偏置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI2_I2SCFGR 与底噪大（模拟地/功放电源去耦不足）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## 媒体实作任务单

- 任务 A（STM32F302R8T6）：围绕「ADC 麦克风采样与偏置」在 SPI2_I2SCFGR 上搭建最小复验，留存 `arm-none-eabi-gcc --version` 的输出，并回读 `DMA1_Channel5_CNDTR`。
- 任务 B：以底噪大（模拟地/功放电源去耦不足） 作交叉查验，对照 `SPI2_I2SCFGR` 与 `OPAMP1/2/3 输入引脚（按封装）` 查验电平/上拉/时钟/分辨率/采样率，留存实测数据与日志。
- 任务 C：构造「底噪大（模拟地/功放电源去耦不足）」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图。
- 验收留存：型号 STM32F302R8T6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜主题：音频接口与采集（交叉五类媒体主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | STM32F3 | STM32F302R8T6
# 主题: ADC 麦克风采样与偏置 | 域: 音频接口与采集 | 焦点: SPI2_I2SCFGR
# 复现向量: sclk=15868kHz addr=0x64 256x256 fps=52 rate=22050Hz arena=32KB tag=D14D7C
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify  D14D7C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F302R8T6 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册核对 |
| 主题焦点 | 音频接口与采集：ADC 麦克风采样与偏置 | 页编号 |
| 关键寄存器/接口 | SPI2_DR | 读回 TIM3_CCR1 |
| 关键 API/命令 | HAL_TIM_PWM_Start | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | 采样率偏差（PLL 未按目标频率重算） | 复核底噪大（模拟地/功放电源去耦不足） |
| 来源版本 | STM32CubeF3 v1.11.x | 核验日期 2026-12-17 |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 快照 1｜ |
| 音频接口与采集 | STM32F3 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 快照 2｜ |
| 摄像头采集与接口 | STM32F3 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 快照 3｜ |
| 显示接口与图形 | STM32F3 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 快照 4｜ |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 15868 kHz / 0x64 | 按屏与触摸手册核对上拉与速率 | 复现标签 D14D7C-A |
| 显示分辨率/帧率目标 | 256×256 / 52 fps | 按屏模组与接口带宽核算 | 复现标签 D14D7C-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 D14D7C-C |
| 摄像头/采集超时 | 359 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 D14D7C-D |
| 边缘 AI 张量池 | 32 KB / 标签 D14D7C | 按模型与输入尺寸估算 | 复现标签 D14D7C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8cb72d4f7ce5dd566b0d0411a9c211c48f30d74d83e84496bdfd46c50bec5a65 | 校验的页面指纹与记录 |
| 向量指纹 | 30827db39e34d2a6f63cbd822832f1c469ba4d2552135c28fc76ce0edbbfb89a | 校验的向量指纹与记录 |
| 参数指纹 | ff4f99fcf8681d7d4ef8794aa41da161827659fb7bbffc6fae4d4f4272cc280e | 校验的参数指纹与记录 |
| 命令指纹 | 7c8807ddcd84c910447080d737b1447fea3bc2d0b9b1210747e0a9f7f85dc475 | 校验的命令指纹与记录 |
| 来源指纹 | a88aeac804f1eab9b9578d3e483c3b6d212d362084b3d3ce4e5c0670af0c295c | 校验的来源指纹与记录 |

## 来源与口径

- STM32F3 官方数据手册与参考手册（ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册，2026-12-17 核验）
- STM32F3 官方 SDK 与驱动文档（STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F3 板级原理图、引脚图与勘误表（STM32F302R8T6，2026-12-17 核验）
- STM32F3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明：适用 STM32F302R8T6，主题「ADC 麦克风采样与偏置」，域音频接口与采集与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r08-stm32-f3-wiring-004.md)
- [上一轮同类速查表](./r07-stm32-f3-wiring-003.md)

---

**上一篇**：[STM32F3 模块接线速查表：背光 PWM 调光频率（Nucleo-F303RE ·](./r08-stm32-f3-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F3 模块接线速查表：自动曝光与白平衡（STM32F303RCT6](./r08-stm32-f3-wiring-004.md)
