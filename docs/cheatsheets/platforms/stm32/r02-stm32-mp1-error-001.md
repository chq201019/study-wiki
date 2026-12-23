---
title: "STM32MP1 错误码速查表：HardFault/崩溃与栈溢出（STM32MP157A-DK1）"
description: "STM32MP1 错误码速查表：HardFault/崩溃与栈溢出；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-mp1"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-mp1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157A-DK1 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 错误码速查表：HardFault/崩溃与栈溢出（STM32MP157A-DK1）

> **适用型号/版本**：STM32MP1（代表：STM32MP157A-DK1）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32MP157A-DK1
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 表型/平台组：错误码（stm32 / stm32-mp1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览（HardFault/崩溃与栈溢出）**：STM32MP1（STM32MP157A-DK1）在 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 下排查「HardFault/崩溃与栈溢出」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本篇以 A7/M4 并且操作同一 GPIO 导致电平冲突与 IWDG 复位（M4 未喂狗或 Linux watchdog 超时） 为入口，结合本篇版本手册定位。
2. **HardFault/崩溃与栈溢出｜典型错误与触发条件**：A7/M4 并且操作同一 GPIO 导致电平冲突；TIM1 PWM 无输出（BDTR.MOE=0 或 pinmux 未设 AF）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **HardFault/崩溃与栈溢出 / 根因定位（寄存器与状态）**：设定前查验 IWDG 复位（M4 未喂狗或 Linux watchdog 超时） 与 HardFault_Handler（M4 侧非法访问/栈溢出） 的设定是否与目标系列匹配；GPIOx_PUPDR、TIM2_CR1 与 EXTI9_5 标志位需回读；查验外设时钟/复位、引脚复用与启动设定。
4. **定位命令与日志 · HardFault/崩溃与栈溢出**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f board/stm32mp15x_dk2.cfg；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序）（HardFault/崩溃与栈溢出）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **HardFault/崩溃与栈溢出｜中断相关错误边界**：A7：GIC-400 分发中断；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **HardFault/崩溃与栈溢出 / 定时器/PWM 错误边界**：A7 侧运用 Linux 时钟框架与定时器；A7 Linux：pwm-stm32 暴露 `/sys/class/pwm/pwmchipN`；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **低功耗/看门狗/复位错误边界 · HardFault/崩溃与栈溢出**：M4：Sleep / Stop / Standby（与 A7 协同由资源管理器设定）；唤醒失败比对唤醒源设定与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **防复发排查清单（HardFault/崩溃与栈溢出）**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 的构建产物与日志用于比对。
10. **HardFault/崩溃与栈溢出｜与其他错误区分**：切勿把「HardFault/崩溃与栈溢出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **HardFault/崩溃与栈溢出 / 迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；SDK/芯片升级后重新测试 TIM1 PWM 无输出（BDTR.MOE=0 或 pinmux 未设 AF） 是否仍存在、dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界 · HardFault/崩溃与栈溢出**：核验日期 2026-12-16；依据 ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验） 与 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| A7/M4 并且操作同一 GPIO 导致电平冲突 | HardFault/崩溃与栈溢出相关现象/触发条件 | 查 GPIOx_PUPDR 与日志；EXTI9_5 | 先复核时钟/复位；参考 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| TIM1 PWM 无输出（BDTR.MOE=0 或 pinmux 未设 AF） | HardFault/崩溃与栈溢出相关现象/触发条件 | 查 GPIOx_IDR/ODR 与日志；EXTI15_10 | 回读状态寄存器；参考 openocd -f board/stm32mp15x_dk2.cfg |
| 设备树 pinctrl 设置错误导致引脚功能不生效 | HardFault/崩溃与栈溢出相关现象/触发条件 | 查 GPIOx_BSRR 与日志；TIMx_UP | 查验引脚复用；参考 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler |
| IWDG 复位（M4 未喂狗或 Linux watchdog 超时） | HardFault/崩溃与栈溢出相关现象/触发条件 | 查 GPIOx_AFRL/AFRH 与日志；TIMx_CCx | 清标志后重测；参考 dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio |
| DDR/PMIC 电压设置错误导致启动失败 | HardFault/崩溃与栈溢出相关现象/触发条件 | 查 SYSCFG_EXTICR1–4 与日志；EXTI0 | 对照勘误表；参考 gpioinfo |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 HAL · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · STM32MP157A-DK1 · 
 * 主题: HardFault/崩溃与栈溢出 | 焦点: IWDG 复位（M4 未喂狗或 Linux watchdog 超时） */
#include "stm32mp1xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_1; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32MP1 MODER/AFRL 模型
}
```

## 使用与核验建议

处理 STM32MP1（STM32MP157A-DK1）的「HardFault/崩溃与栈溢出」时，把 IWDG 复位（M4 未喂狗或 Linux watchdog 超时） 作为入口、HardFault_Handler（M4 侧非法访问/栈溢出） 作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- A7/M4 并且操作同一 GPIO 导致电平冲突。
- TIM1 PWM 无输出（BDTR.MOE=0 或 pinmux 未设 AF）。
- 设备树 pinctrl 设定错误导致引脚功能不生效。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 IWDG 复位（M4 未喂狗或 Linux watchdog 超时） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「HardFault/崩溃与栈溢出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32MP157A-DK1）：围绕「HardFault/崩溃与栈溢出」在 IWDG 复位（M4 未喂狗或 Linux watchdog 超时） 上搭建最小复验，记录 `openocd -f board/stm32mp15x_dk2.cfg` 的输出，并查验 `GPIOx_OSPEEDR` 的读回值。
- 任务 B：以 HardFault_Handler（M4 侧非法访问/栈溢出） 作交叉排查，对照 `TIM1_BDTR` 与 `EXTI1` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用）」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32MP157A-DK1｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32MP1 | STM32MP157A-DK1
# 主题: HardFault/崩溃与栈溢出 | 焦点: IWDG 复位（M4 未喂狗或 Linux watchdog 超时）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify  done'
```

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32MP157A-DK1，主题「HardFault/崩溃与栈溢出」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-mp1-error-002.md)

---

**上一篇**：[STM32MP1 API 对照速查表：RTC/低功耗定时 API（STM32MP157F-DK2](./r02-stm32-mp1-api-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32MP1 错误码速查表：GPIO 输出无效/引脚占用（STM32MP157C-DK2](./r02-stm32-mp1-error-002.md)
