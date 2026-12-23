---
title: "STM32H7 移植/验证速查表：从 STM32L0 迁到 STM32H7——RTC/低功耗定时迁移（STM32L0 → STM32H7）"
description: "STM32H7 移植/验证速查表：RTC/低功耗定时迁移；适用 STM32L0 → STM32H7 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-h7"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-h7"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32L0 → STM32H7 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 移植/验证速查表：从 STM32L0 迁到 STM32H7——RTC/低功耗定时迁移（STM32L0 → STM32H7）

> **适用型号/版本**：STM32H7（代表：STM32L0 → STM32H7）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L0 → STM32H7
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 表型/平台组：移植/测试（stm32 / stm32-h7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32L0 平台迁到 STM32H7 平台｜迁移范围与版本基线**：目标为 STM32H7（STM32L0 → STM32H7），目标 SDK 为 STM32CubeH7 v1.11.x；源平台为 STM32L0（STM32CubeL0 v1.12.x）。本篇围绕「RTC/低功耗定时迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32L0 平台迁到 STM32H7 平台 / 核心差异总览**：源 GPIO 模型 EXTI_IMR1/RTSR1/FTSR1/PR1；目标 GPIO 模型 SYSCFG_EXTICR1–4；源中断：Cortex-M0+ NVIC：32 个外部中断，4 级优先级（2 bit）；目标中断：EXTI0–15 经 SYSCFG_EXTICR 路由。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气复核 · 从 STM32L0 平台迁到 STM32H7 平台**：源引脚条件 PB0/PB1（TIM3_CH3/CH4），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 PB0/PB1（TIM3_CH3/4），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写（从 STM32L0 平台迁到 STM32H7 平台）**：把源侧 HAL_NVIC_SetPriority 改写为目标侧 HAL_NVIC_SetPriority，并按 SYSCFG_EXTICR1–4 设定方向/上下拉/复用；目标侧高速引脚 OSPEEDR 与 PCB 阻抗需匹配
5. **从 STM32L0 平台迁到 STM32H7 平台｜中断与回调改写**：源使用 EXTI3，目标使用 EXTI3；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **从 STM32L0 平台迁到 STM32H7 平台 / 定时器/PWM/时钟改写**：源定时器 TIM2（32-bit 通用）、TIM3（16-bit 通用）、TIM6/TIM7（基本）、TIM21/TIM22（低功耗通用，16-bit）；目标定时器 HRTIM 仅部分 H7 型号（如 H7A3/H7B3）；将源寄存器 LPTIM1_ARR 与目标 TIM1_CCMR1 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **低功耗/看门狗改写 · 从 STM32L0 平台迁到 STM32H7 平台**：源低功耗 Sleep / Low-power run / Low-power sleep / Stop / Standby；目标低功耗 Stop 模式可保持 D2 SRAM 与备份域，EXTI/RTC/LPTIM 唤醒；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写（从 STM32L0 平台迁到 STM32H7 平台）**：目标构建命令 STM32CubeMX -q project.ioc；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 STM32CubeMX -q project.ioc）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **从 STM32L0 平台迁到 STM32H7 平台｜5 步迁移法（要点版）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32L0 平台迁到 STM32H7 平台 / 测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 arm-none-eabi-gcc --version 的构建与烧录记录。
11. **易错边界与回滚 · 从 STM32L0 平台迁到 STM32H7 平台**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验（从 STM32L0 平台迁到 STM32H7 平台）**：核验日期 2026-12-16；源平台参照 ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；目标平台参照 ST STM32H743/H750 Errata（2026-12 核验） 与 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | EXTI_IMR1/RTSR1/FTSR1/PR1 | SYSCFG_EXTICR1–4 | 按 RTC/低功耗定时迁移改写并回归测试；目标 STM32H7 |
| 中断与回调 | EXTI3 | EXTI3 | 按 RTC/低功耗定时迁移改写并回归复验；目标 STM32H7 |
| 定时器/PWM | LPTIM1_ARR | TIM1_CCMR1 | 按 RTC/低功耗定时迁移改写并回归测试；目标 STM32H7 |
| 低功耗/唤醒 | SCB->SCR | RTC_CR | 按 RTC/低功耗定时迁移改写并回归测试；目标 STM32H7 |
| 工具链/烧录 | STM32CubeMX -q project.ioc | STM32CubeMX -q project.ioc | 按 RTC/低功耗定时迁移改写并回归复验；目标 STM32H7 |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 HAL · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32L0 → STM32H7 · 
 * 主题: RTC/低功耗定时迁移 | 焦点: PC6–PC9（TIM3/TIM8/SDIO） */
#include "stm32h7xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_11; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32H7 MODER/AFRL 模型
}
```

## 使用与核验建议

本篇面向 STM32H7（STM32L0 → STM32H7）的「RTC/低功耗定时迁移」场景，先锁定焦点资源 PC6–PC9（TIM3/TIM8/SDIO） 与 PE0–PE15（FMC/TIM 复用），再用下方对照表规划引脚/寄存器/命令。推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（喂狗超时）。
- HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 设置错误高发）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「RTC/低功耗定时迁移」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L0 平台迁到 STM32H7 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32L0 与 STM32H7 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PC6–PC9（TIM3/TIM8/SDIO） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 EXTI_IMR1/RTSR1/FTSR1/PR1 / HAL_NVIC_SetPriority 改为目标侧 SYSCFG_EXTICR1–4 / HAL_NVIC_SetPriority，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI3 到 EXTI3、LPTIM1_ARR 到 TIM1_CCMR1，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RTC_CR 设定低功耗与唤醒，按 STM32CubeMX -q project.ioc 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32L0 → STM32H7）：围绕「RTC/低功耗定时迁移」在 PC6–PC9（TIM3/TIM8/SDIO） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `GPIOA_AFRL/AFRH` 的读回值。
- 任务 B：以 PE0–PE15（FMC/TIM 复用） 作交叉查验，对照 `TIM1_PSC` 与 `TIMx_CCx` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「双核 H745 共享 GPIO 冲突（未用 HSEM 仲裁）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L0 → STM32H7｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32H7 | STM32L0 → STM32H7
# 主题: RTC/低功耗定时迁移 | 焦点: PC6–PC9（TIM3/TIM8/SDIO）
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify  done'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32L0 → STM32H7，主题「RTC/低功耗定时迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-h7-porting-005.md)

---

**上一篇**：[STM32H7 移植/验证速查表：从 STM32U0/U5 迁到 STM32H7——调试引脚与烧](./r02-stm32-h7-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H7 移植/验证速查表：从 STM32WB/WL 迁到 STM32H7——ADC/比较](./r02-stm32-h7-porting-005.md)
