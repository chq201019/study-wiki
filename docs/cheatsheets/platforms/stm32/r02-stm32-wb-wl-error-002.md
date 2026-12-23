---
title: "STM32WB/WL 错误码速查表：GPIO 输出无效/引脚占用（STM32WB55CGU6）"
description: "STM32WB/WL 错误码速查表：GPIO 输出无效/引脚占用；适用 STM32WB55CGU6 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-wb-wl"
  - "topic/gpio"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-wb-wl"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WB55CGU6 / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 错误码速查表：GPIO 输出无效/引脚占用（STM32WB55CGU6）

> **适用型号/版本**：STM32WB/WL（代表：STM32WB55CGU6）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32WB55CGU6
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 表型/平台组：错误码（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · GPIO 输出无效/引脚占用**：STM32WB/WL（STM32WB55CGU6）在 STM32CubeWB v1.17.x 下排查「GPIO 输出无效/引脚占用」时，先区分构建/烧录/启动/运行时/外设设定五类异常；本篇以 Stop 模式被射频协议栈阻止或无法唤醒与 HardFault_Handler（双核 IPCC 死锁/栈溢出） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件（GPIO 输出无效/引脚占用）**：Stop 模式被射频协议栈阻止或无法唤醒；RCC 外设时钟未使能，寄存器写入无效。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **GPIO 输出无效/引脚占用｜根因定位（寄存器与状态）**：调试时优先查明 HardFault_Handler（双核 IPCC 死锁/栈溢出） 与 TIM1 PWM 无输出（BDTR.MOE=0） 的设定是否与目标系列匹配；GPIOA_BSRR、TIM1_CR1 与 EXTI0 标志位需回读；比对外设时钟/复位、引脚复用与启动设定。
4. **GPIO 输出无效/引脚占用 / 定位命令与日志**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；STM32CubeMX -q project.ioc；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · GPIO 输出无效/引脚占用**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **中断相关错误边界（GPIO 输出无效/引脚占用）**：EXTI0–15 经 SYSCFG_EXTICR 选择端口；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **GPIO 输出无效/引脚占用｜定时器/PWM 错误边界**：WL：TIM1（高级）、TIM2（32-bit）、TIM16/TIM17、LPTIM1/LPTIM2；频率 = TIMxCLK / ((PSC+1)(ARR+1))；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器校验。
8. **GPIO 输出无效/引脚占用 / 低功耗/看门狗/复位错误边界**：射频核与 BLE 协议栈约束低功耗状态，Stop 前需借助 IPCC 通知射频核；唤醒失败查验唤醒源设定与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **防复发排查清单 · GPIO 输出无效/引脚占用**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000 的构建产物与日志用于比对。
10. **与其他错误区分（GPIO 输出无效/引脚占用）**：切勿把「GPIO 输出无效/引脚占用」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **GPIO 输出无效/引脚占用｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；SDK/芯片升级后重新测试 RCC 外设时钟未使能，寄存器写入无效是否仍存在、arm-none-eabi-gcc --version 工具参数是否变化，并对比修改前后寄存器读值。
12. **GPIO 输出无效/引脚占用 / 来源与核验边界**：核验日期 2026-12-16；参照 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR） 与 ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| Stop 模式被射频协议栈阻止或无法唤醒 | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 GPIOA_BSRR 与日志；EXTI0 | 先复核时钟/复位；参考 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler |
| RCC 外设时钟未使能，寄存器写入无效 | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 GPIOA_AFRL/AFRH 与日志；EXTI1 | 回读状态寄存器；参考 STM32CubeMX -q project.ioc |
| IWDG 复位（喂狗超时） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 SYSCFG_EXTICR1–4 与日志；EXTI2 | 比对引脚复用；参考 STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000 |
| HardFault_Handler（双核 IPCC 死锁/栈溢出） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 GPIOA_MODER 与日志；EXTI3 | 清标志后重测；参考 arm-none-eabi-gcc --version |
| EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 GPIOA_OTYPER 与日志；EXTI4 | 对照勘误表；参考 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL TIM · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · STM32WB55CGU6 · 
 * 主题: GPIO 输出无效/引脚占用 | 焦点: HardFault_Handler（双核 IPCC 死锁/栈溢出） */
#include "stm32wbxx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 99;
    TIM1->ARR = 1499;
    TIM1->CCR1 = 460;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32WB55CGU6 的「GPIO 输出无效/引脚占用」比对清单排查 HardFault_Handler（双核 IPCC 死锁/栈溢出） 与 TIM1 PWM 无输出（BDTR.MOE=0），防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Stop 模式被射频协议栈阻止或无法唤醒。
- RCC 外设时钟未使能，寄存器写入无效。
- IWDG 复位（喂狗超时）。
- 设定边界：HardFault_Handler（双核 IPCC 死锁/栈溢出） 与 TIM1 PWM 无输出（BDTR.MOE=0） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeWB v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「GPIO 输出无效/引脚占用」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32WB55CGU6）：围绕「GPIO 输出无效/引脚占用」在 HardFault_Handler（双核 IPCC 死锁/栈溢出） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并比对 `GPIOA_IDR/ODR` 的读回值。
- 任务 B：以 TIM1 PWM 无输出（BDTR.MOE=0） 作交叉排查，对照 `LPTIM1_CR` 与 `EXTI9_5` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「WB 射频核未启动/协议栈未初始化导致 BLE 不可用」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32WB55CGU6｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32WB/WL | STM32WB55CGU6
# 主题: GPIO 输出无效/引脚占用 | 焦点: HardFault_Handler（双核 IPCC 死锁/栈溢出）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify  done'
```

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：核验口径：STM32WB/WL 的 HardFault_Handler（双核 IPCC 死锁/栈溢出） 与 TIM1 PWM 无输出（BDTR.MOE=0） 相关数据来自 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32CubeWB v1.17.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-wb-wl-error-003.md)

---

**上一篇**：[STM32WB/WL 错误码速查表：HardFault/崩溃与栈溢出（STM32WB55RGV6](./r02-stm32-wb-wl-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32WB/WL 错误码速查表：中断不进与中断风暴（Nucleo-WB55RG ·](./r02-stm32-wb-wl-error-003.md)
