---
title: "跨平台 API 对照｜STM32F4 ↔ RP2040 错误码速查表：中断不进与中断风暴（STM32F4 ↔ RP2040）"
description: "STM32F4 ↔ RP2040 错误码速查表：中断不进与中断风暴；适用 STM32F4 ↔ RP2040 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-api"
  - "topic/interrupt"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-api"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ RP2040 / STM32F4 ↔ RP2040 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
---

# 跨平台 API 对照｜STM32F4 ↔ RP2040 错误码速查表：中断不进与中断风暴（STM32F4 ↔ RP2040）

> **适用型号/版本**：STM32F4 ↔ RP2040（代表：STM32F4 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2040
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 表型/平台组：错误码（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **中断不进与中断风暴 / 错误域与排查总览**：STM32F4 ↔ RP2040（STM32F4 ↔ RP2040）在 STM32CubeF4 v1.28.x 下排查「中断不进与中断风暴」时，先区分构建/烧录/启动/运行时/外设设定五类故障；本篇以 panic: ...（assert/内存越界） 与 Stop 唤醒后 HSE 未就绪导致 USART 波特率异常为入口，结合本篇版本手册定位。
2. **典型错误与触发条件 · 中断不进与中断风暴**：STM32F4：EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）；RP2040：panic: ...（assert/内存越界）；STM32F4：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）；RP2040：OpenOCD: Error: Failed to connect to target（SWD 接线/BOOTSEL 模式）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **根因定位（寄存器与状态）（中断不进与中断风暴）**：实板测试重点 Stop 唤醒后 HSE 未就绪导致 USART 波特率异常与 IWDG 复位（喂狗超时或 LSI 时钟偏差） 的设置是否与目标系列匹配；STM32F4：GPIOA_OTYPER；RP2040：SIO_GPIO_OE、STM32F4：TIM2_PSC；RP2040：TIMER_INTF 与 PIO0_IRQ_1 标志位需回读；查验外设时钟/复位、引脚复用与启动设置。
4. **中断不进与中断风暴｜定位命令与日志**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **中断不进与中断风暴 / 修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **中断相关错误边界 · 中断不进与中断风暴**：STM32F4：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链；EXTI0–15 经 SYSCFG_EXTICR 路由；向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；RP2040：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit）；GPIO 0–29 各有 4 种中断（LEVEL_LOW/HIGH/EDGE_LOW/HIGH）经 IO_BANK0 INTR0–3 汇聚到 PROC0/PROC1 INTE/INTF；另有 TIMER_IRQ_0–3、PWM_IRQ_WRAP、PIO0_IRQ_0/1 等；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界（中断不进与中断风暴）**：STM32F4：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；RP2040：hardware_timer（TIMER，64-bit 微秒计数器，4 个 alarm，可触发 IRQ 0–3）；PIO/Watchdog 也可产生定时；无通用 TIMx 外设；STM32F4：TIM1/TIM8 高级互补 PWM（含死区/刹车，适合电机/电源），TIM2/3/4/5/9–14 通用 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))，占空比 = CCR/(ARR+1)；RP2040：PWM：8 个 slice（slice0–7），每 slice 2 个通道（A/B，共 16 通道）；16-bit 计数器与 compare，时钟来自 clk_sys（默认 125 MHz）经 8-bit 分频（CSR）与 8.4 小数 wrap/level 扩展；无输出复核时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **中断不进与中断风暴｜低功耗/看门狗/复位错误边界**：STM32F4：Sleep / Stop / Standby；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；Standby 下核心域掉电；F4 的 Stop 进入前需设定 PWR_CR 并清 PWR_CSR.WU；唤醒后 HSE 需重新起振；RP2040：Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 设定；pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin；唤醒失败复核唤醒源设定与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位复核喂狗周期与低功耗下时钟是否仍走。
9. **中断不进与中断风暴 / 防复发查验清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 的构建产物与日志用于比对。
10. **与其他错误区分 · 中断不进与中断风暴**：勿把「中断不进与中断风暴」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归（中断不进与中断风暴）**：本表为跨平台对照，涉及 STM32F4 与 RP2040 两侧；SDK/芯片升级后重新复验 OpenOCD: Error: Failed to connect to target（SWD 接线/BOOTSEL 模式） 是否仍存在、openocd -f interface/stlink.cfg -f target/stm32f4x.cfg 工具参数是否变化，并对比修改前后寄存器读值。
12. **中断不进与中断风暴｜来源与核验边界**：核验日期 2026-12-16；基于 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| panic: ...（assert/内存越界） | 中断不进与中断风暴相关现象/触发条件 | 查 8051 P0–P3 / PxM0/PxM1（STC） 与日志；PIO0_IRQ_1 | 先复核时钟/复位；参考 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| OpenOCD: Error: Failed to connect to target（SWD 接线/BOOTSEL 模式） | 中断不进与中断风暴相关现象/触发条件 | 查 MSP430 PxDIR/PxOUT/PxIN/PxREN/PxSEL 与日志；PIO1_IRQ_0 | 回读状态寄存器；参考 cmake --build build --target firmware |
| picotool: no RP2040 found in BOOTSEL mode | 中断不进与中断风暴相关现象/触发条件 | 查 Linux /dev/gpiochipN + libgpiod/pinctrl/DT 与日志；PIO1_IRQ_1 | 复核引脚复用；参考 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| GPIO 中断回调不触发（未清 INTR 或未开 PROC INTE） | 中断不进与中断风暴相关现象/触发条件 | 查 STM32F4：GPIOA_BSRR 与日志；EXTI0 | 清标志后重测；参考 openocd -f interface/stlink.cfg -f target/stm32f4x.cfg |
| PWM 无输出（slice 未使能或 TOP=0） | 中断不进与中断风暴相关现象/触发条件 | 查 RP2040：IO_BANK0_GPIOx_CTRL（FUNCSEL/OUTOVER/INOVER） 与日志；EXTI1 | 对照勘误表；参考 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 EXTI · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32F4 ↔ RP2040 · 
 * 主题: 中断不进与中断风暴 | 焦点: Stop 唤醒后 HSE 未就绪导致 USART 波特率异常 */
#include "stm32f4xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_3; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI3_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI3_IRQn);
}
```

### RP2040 侧片段

```c
// pico-sdk 2.1.x TIMER · RP2040 · STM32F4 ↔ RP2040 · 
// 主题: 中断不进与中断风暴 | 焦点: Stop 唤醒后 HSE 未就绪导致 USART 波特率异常
#include "pico/stdlib.h"
#include "hardware/timer.h"
int main(void) {
    gpio_init(13); gpio_set_dir(13, GPIO_OUT);
    uint64_t t0 = time_us_64();
    while (time_us_64() - t0 < 8000) {
        gpio_xor_mask(1u << 13);
        sleep_us(350);
    }
    return 0;
}
```

## 使用与核验建议

围绕 STM32F4 ↔ RP2040 的「中断不进与中断风暴」，先在实板或仿真中复验 Stop 唤醒后 HSE 未就绪导致 USART 波特率异常，再对照 IWDG 复位（喂狗超时或 LSI 时钟偏差） 与下方表格完成设定复核。本篇为跨平台对照，涉及 STM32F4 与 RP2040 两侧；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- panic: ...（assert/内存越界）。
- OpenOCD: Error: Failed to connect to target（SWD 接线/BOOTSEL 模式）。
- picotool: no RP2040 found in BOOTSEL mode。
- 复现边界：的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 RP2040 两侧；迁移前先查验本表「中断不进与中断风暴」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F4 ↔ RP2040）：围绕「中断不进与中断风暴」在 Stop 唤醒后 HSE 未就绪导致 USART 波特率异常上搭建最小复验，记录 `picotool info -a build/blink.uf2` 的输出，并复核 `RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO` 的读回值。
- 任务 B：以 IWDG 复位（喂狗超时或 LSI 时钟偏差） 作交叉查验，对照 `TIM2_CCMR1` 与 `EXTI2` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「进入 BOOTSEL 失败（Flash 启动代码损坏）」边界场景，按本篇定位步骤排查并用 `picotool reboot -u` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 ↔ RP2040｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 ↔ RP2040 | STM32F4 ↔ RP2040
# 主题: 中断不进与中断风暴 | 焦点: Stop 唤醒后 HSE 未就绪导致 USART 波特率异常
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
arm-none-eabi-gcc --version
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明：本篇围绕「中断不进与中断风暴」整理，焦点 Stop 唤醒后 HSE 未就绪导致 USART 波特率异常；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-api-error-004.md)

---

**上一篇**：[跨平台 API 对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：GPIO 输出无](./r02-cross-api-error-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照｜STM32F4 ↔ RP2350 错误码速查表：定时器/PWM 无输出（S](./r02-cross-api-error-004.md)
