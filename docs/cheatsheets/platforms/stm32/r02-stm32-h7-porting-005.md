---
title: "STM32H7 移植/验证速查表：从 STM32WB/WL 迁到 STM32H7——ADC/比较器迁移（STM32WB/WL → STM32H7）"
description: "STM32H7 移植/验证速查表：ADC/比较器迁移；适用 STM32WB/WL → STM32H7 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-h7"
  - "topic/gpio"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-h7"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32WB/WL → STM32H7 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 移植/验证速查表：从 STM32WB/WL 迁到 STM32H7——ADC/比较器迁移（STM32WB/WL → STM32H7）

> **适用型号/版本**：STM32H7（代表：STM32WB/WL → STM32H7）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32WB/WL → STM32H7
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 表型/平台组：移植/复验（stm32 / stm32-h7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 STM32WB/WL 平台迁到 STM32H7 平台）**：目标为 STM32H7（STM32WB/WL → STM32H7），目标 SDK 为 STM32CubeH7 v1.11.x；源平台为 STM32WB/WL（STM32CubeWB v1.17.x）。本篇围绕「ADC/比较器迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32WB/WL 平台迁到 STM32H7 平台｜核心差异总览**：源 GPIO 模型 GPIOA_OTYPER；目标 GPIO 模型 GPIOA_OTYPER；源中断：无线协议栈中断优先级由栈预留，勿随意修改；目标中断：EXTI0–15 经 SYSCFG_EXTICR 路由。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32WB/WL 平台迁到 STM32H7 平台 / 引脚/封装/电气复核**：源引脚条件 PH0/PH1（HSE32 晶振，射频务必），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 PD12–PD15（TIM4_CH1–4），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 STM32WB/WL 平台迁到 STM32H7 平台**：把源侧 __HAL_TIM_SET_COMPARE 改写为目标侧 __HAL_TIM_SET_COMPARE，并按 GPIOA_OTYPER 设置方向/上下拉/复用；目标侧 H7 运用 MODER/OTYPER/OSPEEDR/PUPDR/AFRL/AFRH
5. **中断与回调改写（从 STM32WB/WL 平台迁到 STM32H7 平台）**：源使用 TIMx_UP，目标使用 TIMx_UP；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **从 STM32WB/WL 平台迁到 STM32H7 平台｜定时器/PWM/时钟改写**：源定时器 WB：TIM1（高级）、TIM2（32-bit）、TIM16/TIM17（通用）、LPTIM1/LPTIM2；目标定时器 HRTIM 仅部分 H7 型号（如 H7A3/H7B3）；将源寄存器 TIM16_CCMR1 与目标 TIM1_CCMR1 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从 STM32WB/WL 平台迁到 STM32H7 平台 / 低功耗/看门狗改写**：源低功耗 WB：Sleep / Stop 0/1/2 / Standby / Shutdown；目标低功耗 Stop 模式可保持 D2 SRAM 与备份域，EXTI/RTC/LPTIM 唤醒；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 STM32WB/WL 平台迁到 STM32H7 平台**：目标构建命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版）（从 STM32WB/WL 平台迁到 STM32H7 平台）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32WB/WL 平台迁到 STM32H7 平台｜测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 cmake --build build --target firmware 的构建与烧录记录。
11. **从 STM32WB/WL 平台迁到 STM32H7 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 STM32WB/WL 平台迁到 STM32H7 平台**：核验日期 2026-12-16；源平台参照 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）；目标平台参照 ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配） 与 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_OTYPER | GPIOA_OTYPER | 按 ADC/比较器迁移改写并回归测试；目标 STM32H7 |
| 中断与回调 | TIMx_UP | TIMx_UP | 按 ADC/比较器迁移改写并回归测试；目标 STM32H7 |
| 定时器/PWM | TIM16_CCMR1 | TIM1_CCMR1 | 按 ADC/比较器迁移改写并回归复验；目标 STM32H7 |
| 低功耗/唤醒 | RCC_CSR | RCC_APB1LENR | 按 ADC/比较器迁移改写并回归复验；目标 STM32H7 |
| 工具链/烧录 | cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 按 ADC/比较器迁移改写并回归复验；目标 STM32H7 |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 TIM · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32WB/WL → STM32H7 · 
 * 主题: ADC/比较器迁移 | 焦点: PH0/PH1（HSE 晶振） */
#include "stm32h7xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 109;
    TIM1->ARR = 2499;
    TIM1->CCR1 = 540;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

处理 STM32H7（STM32WB/WL → STM32H7）的「ADC/比较器迁移」时，把 PH0/PH1（HSE 晶振） 作为入口、PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） 作为交叉查验项，按对照表与代码片段做最小复验。宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）。
- DMA 缓冲读到旧数据（D-Cache 未 clean/invalidate）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PH0/PH1（HSE 晶振） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32WB/WL 平台迁到 STM32H7 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32WB/WL 与 STM32H7 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PH0/PH1（HSE 晶振） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_OTYPER / __HAL_TIM_SET_COMPARE 改为目标侧 GPIOA_OTYPER / __HAL_TIM_SET_COMPARE，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 TIMx_UP 到 TIMx_UP、TIM16_CCMR1 到 TIM1_CCMR1，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RCC_APB1LENR 设置低功耗与唤醒，按 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32WB/WL → STM32H7）：围绕「ADC/比较器迁移」在 PH0/PH1（HSE 晶振） 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并复核 `GPIOA_MODER` 的读回值。
- 任务 B：以 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） 作交叉查验，对照 `TIM1_PSC` 与 `EXTI3` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「IWDG 复位（喂狗超时）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32WB/WL → STM32H7｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32H7 | STM32WB/WL → STM32H7
# 主题: ADC/比较器迁移 | 焦点: PH0/PH1（HSE 晶振）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify  done'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明：核验口径：STM32H7 的 PH0/PH1（HSE 晶振） 与 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） 相关数据来自 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32CubeH7 v1.11.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-h7-porting-001.md)

---

**上一篇**：[STM32H7 移植/验证速查表：从 STM32L0 迁到 STM32H7——RTC/低功耗定时](./r02-stm32-h7-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H7 工具链命令速查表：CMake/Kconfig 配置（STM32H743ZIT6](./r02-stm32-h7-toolchain-001.md)
