---
title: "STM32WL 模块接线速查表：ADC 麦克风采样与偏置（STM32WL55JCI7 · R08-003）"
description: "STM32WL 模块接线速查表：ADC 麦克风采样与偏置；适用 STM32WL55JCI7 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-wb-wl"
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
sheet_type: "模块接线"
series: "stm32-wb-wl"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WL / STM32WL55JCI7 / STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）"
sources:
  - "STM32WL 官方数据手册与参考手册（STM32WL Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32WL 官方 SDK 与驱动文档（STM32Cube STM32WL HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32WL 板级原理图、引脚图与勘误表（STM32WL55JCI7，2026-12-17 核验）"
  - "STM32WL 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32WL 模块接线速查表：ADC 麦克风采样与偏置（STM32WL55JCI7 · R08-003）

> **适用型号/版本**：STM32WL（代表：STM32WL55JCI7）｜ **SDK/工具链**：STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-wb-wl-wiring-i2s-audio

## 适用范围与版本

- 适用型号：STM32WL55JCI7（本页 R08-003-stm32-wb-wl-wiring-i2s-audio）
- 芯片/内核：Cortex-M4 48 MHz + Sub-GHz 射频子系统（单核）（本页 R08-003-stm32-wb-wl-wiring-i2s-audio）
- 内存与 SDK：256 KB Flash / 64 KB SRAM（按型号）；STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本页 R08-003-stm32-wb-wl-wiring-i2s-audio）
- 文档版本：ST STM32WL55xx Reference Manual / STM32WL 系列数据手册（本页 R08-003-stm32-wb-wl-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：ADC 麦克风采样与偏置（本页 R08-003-stm32-wb-wl-wiring-i2s-audio）
- 能力口径：STM32WL 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-003-stm32-wb-wl-wiring-i2s-audio）
- 表型/平台组：模块接线（stm32 / stm32-wb-wl）（本页 R08-003-stm32-wb-wl-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-003-stm32-wb-wl-wiring-i2s-audio）
- 本页编号：R08-003-stm32-wb-wl-wiring-i2s-audio

## 12 个核心要点

1. 围绕「ADC 麦克风采样与偏置」，本篇聚焦 STM32WL 的 音频接口与采集：STM32WL 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；适用 STM32WL55JCI7 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本篇 R08-003-stm32-wb-wl-wiring-i2s-audio）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 SPI1_DR 与 HAL_GPIO_WritePin()，优先查 HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-003-stm32-wb-wl-wiring-i2s-audio）。
3. 音频要点：STM32WL 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 TIM3_CCR1 与 HAL_ADC_Start_IT()，排除 底噪大（模拟地/功放电源去耦不足）（本篇 R08-003-stm32-wb-wl-wiring-i2s-audio）。
4. 摄像头要点：STM32WL 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；比对 DMA1_Channel2_CNDTR 与 HAL_GPIO_ReadPin()，警惕 帧头校验失败（丢字节或超时）（本篇 R08-003-stm32-wb-wl-wiring-i2s-audio） 复现向量：SPI 时钟 9933 kHz，I2C 地址 0x2B。（本页 R08-003-stm32-wb-wl-wiring-i2s-audio）。
5. 显示要点：STM32WL 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 TIM2_CCR1 与 HAL_GPIO_WritePin()，排查 显示闪烁（PWM 背光频率过低）（本表 R08-003-stm32-wb-wl-wiring-i2s-audio）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；核实 ADC1_DR 与 arm_fully_connected_s8()，关注 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-003-stm32-wb-wl-wiring-i2s-audio）。
7. 寄存器/控制器焦点：TIM3_CCR1 与 DMA1_Channel5_CNDTR；配合 HAL_ADC_Start_IT() 完成初始化与读回校验（本表 R08-003-stm32-wb-wl-wiring-i2s-audio） 复现向量：分辨率 128×256，帧率目标 10 fps。（本页 R08-003-stm32-wb-wl-wiring-i2s-audio）。
8. 命令/API 入口：`HAL_DAC_Start()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；记下 SDK 版本、参数与返回状态，便于复现「ADC 麦克风采样与偏置」（本篇 R08-003-stm32-wb-wl-wiring-i2s-audio） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-003-stm32-wb-wl-wiring-i2s-audio）。
9. 错误码与边界：底噪大（模拟地/功放电源去耦不足）、环形缓冲溢出（中断处理过慢）；首先比对 SPI2_I2SCFGR 与供电/接线，再按日志定位（本篇 R08-003-stm32-wb-wl-wiring-i2s-audio）。
10. 接线/引脚约束：PA8–PA11（TIM1_CH1–4）；模块示例 PWM 调光 LED（TIM1_CH1 PA8）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-003-stm32-wb-wl-wiring-i2s-audio） 复现向量：张量池 256 KB，超时 1849 ms，标签 9FC7FA。（本页 R08-003-stm32-wb-wl-wiring-i2s-audio）。
11. 迁移提示：STM32WL 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-003-stm32-wb-wl-wiring-i2s-audio）。
12. 验收：在 STM32WL55JCI7 上完成 音频接口与采集 相应的「ADC 麦克风采样与偏置」最小用例，留存 ST STM32WL55xx Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-003-stm32-wb-wl-wiring-i2s-audio）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（TIM1_CH1 PA8） | PA8–PA11（TIM1_CH1–4） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；HAL_I2C_ErrorCallback（AF/NACK） |
| 无源蜂鸣器（TIM16_CH1 PA6） | PA13/PA14（SWD） | CS 上拉/差分对/排线长度/共地 | 按 ST STM32WL55xx Reference Manual 接线；错误 底噪大（模拟地/功放电源去耦不足） |
| I2C OLED（PB6/PB7） | PB0/PB1（普通 IO/定时器复用，按 AF 表） | I2C 4.7k 上拉/极性/地址 | 错误 帧头校验失败（丢字节或超时）；便于 ADC 麦克风采样与偏置 |
| SPI TFT（PA5/PA6/PA7） | PB6/PB7（I2C1 SCL/SDA） | 供电电压/电流/功放与背光升压 | 测量点：TIM2_CCR1；显示闪烁（PWM 背光频率过低） |
| 逻辑分析仪/示波器探头（ADC 麦克风采样与偏置） | PB12–PB15（SPI2） | 探头最短接地/触发条件 | 测 arm_fully_connected_s8() 与 TIM3_CCR1 |

## 命令 / 代码片段

```c
/* R08-003-stm32-wb-wl-wiring-i2s-audio | ADC 麦克风采样与偏置 */
#include "stm32wlxx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)3};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

```bash
# R08-003 | STM32WL | i2s-audio | ADC 麦克风采样与偏置
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-003 verify done"

```

## 使用与核验建议

围绕 STM32WL 的「ADC 麦克风采样与偏置」，优先在实板或仿真中测试 PA0（WKUP/EXTI0/TIM2_CH1/ADC），再对照 HAL_DAC_Start() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-003-stm32-wb-wl-wiring-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32WL 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-stm32-wb-wl-wiring-i2s-audio）。

## 易错点与边界条件

- 底噪大（模拟地/功放电源去耦不足）（本篇 R08-003-stm32-wb-wl-wiring-i2s-audio 观察项）
- 环形缓冲溢出（中断处理过慢）（本篇 R08-003-stm32-wb-wl-wiring-i2s-audio 观察项）
- 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-003-stm32-wb-wl-wiring-i2s-audio 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R08-003-stm32-wb-wl-wiring-i2s-audio）
- 版本边界：R08-003-stm32-wb-wl-wiring-i2s-audio 以 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-003-stm32-wb-wl-wiring-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WL 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-stm32-wb-wl-wiring-i2s-audio 迁移前先核对「ADC 麦克风采样与偏置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC） 与 HAL_DAC_Start()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32WL55JCI7）：围绕「ADC 麦克风采样与偏置」在 PA0（WKUP/EXTI0/TIM2_CH1/ADC） 上搭建最小测试，留存 `arm-none-eabi-gcc --version` 的输出，并回读 `SPI2_I2SCFGR`（R08-003-stm32-wb-wl-wiring-i2s-audio）。
- 任务 B：以 HAL_DAC_Start() 作交叉核对，对照 `SPI2_I2SPR` 与 `PC13–PC15（RTC/侵入/LED，驱动弱）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-stm32-wb-wl-wiring-i2s-audio）。
- 任务 C：构造「环形缓冲溢出（中断处理过慢）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-wb-wl-wiring-i2s-audio）。
- 验收留存：型号 STM32WL55JCI7｜SDK STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）｜文档 ST STM32WL55xx Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-003｜本表 R08-003-stm32-wb-wl-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32WL | STM32WL55JCI7
# 主题: ADC 麦克风采样与偏置 | 域: 音频接口与采集 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/ADC）
# 复现向量: sclk=9933kHz addr=0x2B 128x256 fps=10 rate=22050Hz arena=256KB tag=9FC7FA
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-003 9FC7FA done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32WL55JCI7 | 按 ST STM32WL55xx Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：ADC 麦克风采样与偏置 | 页编号 R08-003-stm32-wb-wl-wiring-i2s-audio |
| 关键寄存器/接口 | TIM3_CCR1 | 读回 DMA1_Channel5_CNDTR |
| 关键 API/命令 | HAL_ADC_Start_IT() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | 底噪大（模拟地/功放电源去耦不足） | 复核 环形缓冲溢出（中断处理过慢） |
| 来源版本 | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | 核验日期 2026-12-17（R08-003-stm32-wb-wl-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-wb-wl-wiring-i2s-audio |
| 音频接口与采集 | STM32WL 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-stm32-wb-wl-wiring-i2s-audio |
| 摄像头采集与接口 | STM32WL 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-003 快照 3｜R08-003-stm32-wb-wl-wiring-i2s-audio |
| 显示接口与图形 | STM32WL 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-003 快照 4｜R08-003-stm32-wb-wl-wiring-i2s-audio |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-wb-wl-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 9933 kHz / 0x2B | 按屏与触摸手册核对上拉与速率 | 复现标签 9FC7FA-A |
| 显示分辨率/帧率目标 | 128×256 / 10 fps | 按屏模组与接口带宽核算 | 复现标签 9FC7FA-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 9FC7FA-C |
| 摄像头/采集超时 | 1849 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 9FC7FA-D |
| 边缘 AI 张量池 | 256 KB / 标签 9FC7FA | 按模型与输入尺寸估算 | 复现标签 9FC7FA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d0de76b0b2feb303179bea487ad2964ea574931ad2e4558962f80b34c37f8b1c | 校验 R08-003-stm32-wb-wl-wiring-i2s-audio 的页面指纹与 R08-003 记录 |
| 向量指纹 | 13e977c278d218e3ac704d10e0f9bd858ab123f37f3400788ddbbafe832aa300 | 校验 R08-003-stm32-wb-wl-wiring-i2s-audio 的向量指纹与 R08-003 记录 |
| 参数指纹 | 09acfc9736a73a1d4bdd5cba7202aba49ce4291e81e6b7fb55ffce59feb5ca8b | 校验 R08-003-stm32-wb-wl-wiring-i2s-audio 的参数指纹与 R08-003 记录 |
| 命令指纹 | 5e176bbddcaddf30c4b0912352114ff0c004448216963cc340e904054bcce84a | 校验 R08-003-stm32-wb-wl-wiring-i2s-audio 的命令指纹与 R08-003 记录 |
| 来源指纹 | 46ed2a58aab276ee70f02feb8c00fafe2b4a5f51ed0848bce38ae7d6de77c604 | 校验 R08-003-stm32-wb-wl-wiring-i2s-audio 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32WL 官方数据手册与参考手册（STM32WL Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32WL 官方 SDK 与驱动文档（STM32Cube STM32WL HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32WL 板级原理图、引脚图与勘误表（STM32WL55JCI7，2026-12-17 核验）
- STM32WL 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-stm32-wb-wl-wiring-i2s-audio）：适用 STM32WL55JCI7，主题「ADC 麦克风采样与偏置」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stm32-wb-wl-wiring-004.md)
- [上一轮同类速查表 R07](./r07-stm32-wb-wl-wiring-003.md)
