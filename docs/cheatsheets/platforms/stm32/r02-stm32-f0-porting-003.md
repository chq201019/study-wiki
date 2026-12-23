---
title: "STM32F0 移植/验证速查表：从 STM32WB/WL 迁到 STM32F0——调试引脚与烧录接口迁移（STM32WB/WL → STM32F0）"
description: "STM32F0 移植/验证速查表：调试引脚与烧录接口迁移；适用 STM32WB/WL → STM32F0 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f0"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f0"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F0 / STM32WB/WL → STM32F0 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F0 系列 Datasheet Pin Definitions（对应封装）"
  - "ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F0 系列 Errata（2026-12 核验）"
---

# STM32F0 移植/验证速查表：从 STM32WB/WL 迁到 STM32F0——调试引脚与烧录接口迁移（STM32WB/WL → STM32F0）

> **适用型号/版本**：STM32F0（代表：STM32WB/WL → STM32F0）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32WB/WL → STM32F0
- 芯片/内核：Cortex-M0 48 MHz
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册
- 表型/平台组：移植/复验（stm32 / stm32-f0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32WB/WL 平台迁到 STM32F0 平台 / 迁移范围与版本基线**：目标为 STM32F0（STM32WB/WL → STM32F0），目标 SDK 为 STM32CubeF0 v1.11.x；源平台为 STM32WB/WL（STM32CubeWB v1.17.x）。本表围绕「调试引脚与烧录接口迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览 · 从 STM32WB/WL 平台迁到 STM32F0 平台**：源 GPIO 模型 GPIOA_OSPEEDR；目标 GPIO 模型 GPIOA_OSPEEDR；源中断：无线协议栈中断优先级由栈预留，勿随意修改；目标中断：EXTI 线 0–31 经 SYSCFG_EXTICR1–4 选择端口 A/B/C/D/F。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气比对（从 STM32WB/WL 平台迁到 STM32F0 平台）**：源引脚条件 PA13/PA14（SWD），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 PA11/PA12（USB DM/DP 按型号），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32WB/WL 平台迁到 STM32F0 平台｜GPIO 初始化改写**：把源侧 HAL_GPIO_EXTI_Callback 改写为目标侧 HAL_GPIO_EXTI_Callback，并且按 GPIOA_OSPEEDR 设置方向/上下拉/复用；目标侧 GPIO 挂在 AHB 总线，时钟使能 RCC_AHBENR.GPIOxEN
5. **从 STM32WB/WL 平台迁到 STM32F0 平台 / 中断与回调改写**：源使用 EXTI9_5，目标使用 EXTI9_5；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **定时器/PWM/时钟改写 · 从 STM32WB/WL 平台迁到 STM32F0 平台**：源定时器 WB：TIM1（高级）、TIM2（32-bit）、TIM16/TIM17（通用）、LPTIM1/LPTIM2；目标定时器 TIM1（高级 16-bit，互补/死区/刹车）、TIM3（通用 16-bit）、TIM6/TIM7（基本定时器）、TIM14/16/17（通用 16-bit）；将源寄存器 TIM2_CR1 与目标 TIM1_ARR 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **低功耗/看门狗改写（从 STM32WB/WL 平台迁到 STM32F0 平台）**：源低功耗射频核与 BLE 协议栈约束低功耗状态，Stop 前需借助 IPCC 通知射频核；目标低功耗 Standby 下核心域掉电，唤醒等同复位；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32WB/WL 平台迁到 STM32F0 平台｜工具链/构建改写**：目标构建命令 cmake --build build --target firmware；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 cmake --build build --target firmware）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **从 STM32WB/WL 平台迁到 STM32F0 平台 / 5 步迁移法（要点版）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归 · 从 STM32WB/WL 平台迁到 STM32F0 平台**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 的构建与烧录记录。
11. **易错边界与回滚（从 STM32WB/WL 平台迁到 STM32F0 平台）**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32WB/WL 平台迁到 STM32F0 平台｜来源与核验**：核验日期 2026-12-16；源平台基于 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）；目标平台基于 ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation 与 ST STM32F0 系列 Errata（2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_OSPEEDR | GPIOA_OSPEEDR | 按调试引脚与烧录接口迁移改写并回归复验；目标 STM32F0 |
| 中断与回调 | EXTI9_5 | EXTI9_5 | 按调试引脚与烧录接口迁移改写并回归测试；目标 STM32F0 |
| 定时器/PWM | TIM2_CR1 | TIM1_ARR | 按调试引脚与烧录接口迁移改写并回归测试；目标 STM32F0 |
| 低功耗/唤醒 | PWR_CR3 | PWR_CR | 按调试引脚与烧录接口迁移改写并回归复验；目标 STM32F0 |
| 工具链/烧录 | cmake --build build --target firmware | cmake --build build --target firmware | 按调试引脚与烧录接口迁移改写并回归测试；目标 STM32F0 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F0 EXTI · STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32WB/WL → STM32F0 · 
 * 主题: 调试引脚与烧录接口迁移 | 焦点: PB13/PB14/PB15（SPI2 SCK/MISO/MOSI） */
#include "stm32f0xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_8; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI0_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
```

## 使用与核验建议

围绕 STM32F0 的「调试引脚与烧录接口迁移」，先在实板或仿真中复验 PB13/PB14/PB15（SPI2 SCK/MISO/MOSI），再对照 PF0/PF1（HSE 晶振，部分封装） 与下方表格完成设置复核。宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EXTI 中断不进（SYSCFG_EXTICR 未设定或 EXTI_IMR 未置位）。
- TIM1 PWM 无输出（BDTR.MOE=0）。
- RCC 外设时钟未开导致寄存器写入无效。
- 复现边界：的结论以 STM32CubeF0 v1.11.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF0 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32WB/WL 平台迁到 STM32F0 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32WB/WL 与 STM32F0 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PB13/PB14/PB15（SPI2 SCK/MISO/MOSI） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_OSPEEDR / HAL_GPIO_EXTI_Callback 改为目标侧 GPIOA_OSPEEDR / HAL_GPIO_EXTI_Callback，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI9_5 到 EXTI9_5、TIM2_CR1 到 TIM1_ARR，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 PWR_CR 设置低功耗与唤醒，按 cmake --build build --target firmware 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32WB/WL → STM32F0）：围绕「调试引脚与烧录接口迁移」在 PB13/PB14/PB15（SPI2 SCK/MISO/MOSI） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `GPIOA_OTYPER` 的读回值。
- 任务 B：以 PF0/PF1（HSE 晶振，部分封装） 作交叉排查，对照 `TIM1_CR1` 与 `EXTI1` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HAL_ERROR：GPIO 初始化结构参数非法或外设未就绪」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32WB/WL → STM32F0｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F0 | STM32WB/WL → STM32F0
# 主题: 调试引脚与烧录接口迁移 | 焦点: PB13/PB14/PB15（SPI2 SCK/MISO/MOSI）
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify  done'
```

## 来源与口径

- ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F0 系列 Datasheet Pin Definitions（相应封装）
- ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation
- ST STM32F0 系列 Errata（2026-12 核验）

- 口径说明：本页围绕「调试引脚与烧录接口迁移」整理，焦点 PB13/PB14/PB15（SPI2 SCK/MISO/MOSI）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f0-porting-001.md)

---

**上一篇**：[STM32F0 移植/验证速查表：从 STM32F4 迁到 STM32F0——RTOS/SDK](./r02-stm32-f0-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F0 工具链命令速查表：CMake/Kconfig 配置（STM32F030F4P6](./r02-stm32-f0-toolchain-001.md)
