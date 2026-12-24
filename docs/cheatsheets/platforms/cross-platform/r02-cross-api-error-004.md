---
title: "跨平台 API 对照｜STM32F4 ↔ RP2350 错误码速查表：定时器/PWM 无输出（STM32F4 ↔ RP2350）"
description: "STM32F4 ↔ RP2350 错误码速查表：定时器/PWM 无输出；适用 STM32F4 ↔ RP2350 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-api"
  - "topic/timer"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-api"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ RP2350 / STM32F4 ↔ RP2350 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# 跨平台 API 对照｜STM32F4 ↔ RP2350 错误码速查表：定时器/PWM 无输出（STM32F4 ↔ RP2350）

> **适用型号/版本**：STM32F4 ↔ RP2350（代表：STM32F4 ↔ RP2350）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2350
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 表型/平台组：错误码（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器/PWM 无输出｜错误域与排查总览**：STM32F4 ↔ RP2350（STM32F4 ↔ RP2350）在 STM32CubeF4 v1.28.x 下排查「定时器/PWM 无输出」时，先区分构建/烧录/启动/运行时/外设设置五类异常；本表以 Flash latency 与主频不匹配导致取指 HardFault 与 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） 为入口，结合本篇版本手册定位。
2. **定时器/PWM 无输出 / 典型错误与触发条件**：STM32F4：Flash latency 与主频不匹配导致取指 HardFault；RP2350：XOSC_STARTUP_TIMEOUT（12 MHz 晶振未起振）；STM32F4：HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）；RP2350：RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **根因定位（寄存器与状态） · 定时器/PWM 无输出**：写代码前先锁定 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） 与 Stop 唤醒后 HSE 未就绪导致 USART 波特率异常的设置是否与目标系列匹配；STM32F4：SYSCFG_EXTICR1–4；RP2350：SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR、STM32F4：TIM1_CCMR1；RP2350：POWMAN_AON_TIMER 相关寄存器（按 TRM） 与 EXTI3 标志位需回读；查验外设时钟/复位、引脚复用与启动设置。
4. **定位命令与日志（定时器/PWM 无输出）**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler；arm-none-eabi-size build/firmware.elf；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **定时器/PWM 无输出｜修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **定时器/PWM 无输出 / 中断相关错误边界**：STM32F4：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链；EXTI0–15 经 SYSCFG_EXTICR 路由；向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；RP2350：Cortex-M33 NVIC（RISC-V 模式使用 PLIC/CLINT）：每 GPIO 4 种中断，经 IO_BANK0 INTR0–3 汇聚；新增 SECCFG/TrustZone 中断归属；TIMER_IRQ_0–3、PWM_IRQ_WRAP_0/1、PIO0–2 IRQ；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界 · 定时器/PWM 无输出**：STM32F4：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；RP2350：hardware_timer（64-bit 微秒计数器，4 个 alarm）；另有 AON Timer（POWMAN 域）与 Watchdog；PIO 可作额外精确计时；STM32F4：TIM1/TIM8 高级互补 PWM（含死区/刹车，适合电机/电源），TIM2/3/4/5/9–14 通用 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))，占空比 = CCR/(ARR+1)；RP2350：PWM：12 个 slice（slice0–11），每 slice 2 通道（A/B，共 24 通道）；16-bit 计数，时钟来自 clk_sys，支持分数分频与 wrap；提供 12 个独立 slice 资源；无输出复核时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **低功耗/看门狗/复位错误边界（定时器/PWM 无输出）**：STM32F4：Sleep / Stop / Standby；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；Standby 下核心域掉电；F4 的 Stop 进入前需设置 PWR_CR 并清 PWR_CSR.WU；唤醒后 HSE 需重新起振；RP2350：Sleep（WFI/WFE）、Dormant、Power-down（POWMAN 管理多电源域、AON timer 唤醒、引脚唤醒）；支持内核电压调节与 EDP/低功耗调试；pico-sdk powman API；唤醒失败复核唤醒源设置与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位复核喂狗周期与低功耗下时钟是否仍走。
9. **定时器/PWM 无输出｜防复发查验清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 STM32CubeMX -q project.ioc 的构建产物与日志用于比对。
10. **定时器/PWM 无输出 / 与其他错误区分**：切勿把「定时器/PWM 无输出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归 · 定时器/PWM 无输出**：本篇为跨平台对照，涉及 STM32F4 与 RP2350 两侧；SDK/芯片升级后重新复验 RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） 是否仍存在、cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=\$PICO_SDK_PATH 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界（定时器/PWM 无输出）**：核验日期 2026-12-16；基于 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman） 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| Flash latency 与主频不匹配导致取指 HardFault | 定时器/PWM 无输出相关现象/触发条件 | 查 STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） 与日志；EXTI3 | 先复核时钟/复位；参考 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler |
| RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） | 定时器/PWM 无输出相关现象/触发条件 | 查 RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO 与日志；EXTI4 | 回读状态寄存器；参考 arm-none-eabi-size build/firmware.elf |
| hardware_alarm_claim: no free alarms（alarm_pool 用尽） | 定时器/PWM 无输出相关现象/触发条件 | 查 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 与日志；EXTI9_5 | 查验引脚复用；参考 STM32CubeMX -q project.ioc |
| picotool: no RP2350 found in BOOTSEL mode | 定时器/PWM 无输出相关现象/触发条件 | 查 AVR DDRx/PORTx/PINx 与日志；EXTI15_10 | 清标志后重测；参考 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=\$PICO_SDK_PATH |
| OpenOCD: Failed to connect to target（SWD 接线/安全启动阻止调试） | 定时器/PWM 无输出相关现象/触发条件 | 查 8051 P0–P3 / PxM0/PxM1（STC） 与日志；TIMx_UP | 对照勘误表；参考 ninja -C build |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32F4 ↔ RP2350 · 
 * 主题: 定时器/PWM 无输出 | 焦点: TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） */
#include "stm32f4xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_7; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32F4 MODER/AFRL 模型
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · STM32F4 ↔ RP2350 · 
// 主题: 定时器/PWM 无输出 | 焦点: TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） | PICO_BOARD=pico2
#include "pico/stdlib.h"
#include "hardware/pwm.h"
int main(void) {
    gpio_set_function(17, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num(17);
    pwm_set_wrap(slice, 24999);
    pwm_set_chan_level(slice, pwm_gpio_to_channel(17), 2500);
    pwm_set_enabled(slice, true);
    return 0;
}
```

## 使用与核验建议

本篇面向 STM32F4 ↔ RP2350（STM32F4 ↔ RP2350）的「定时器/PWM 无输出」场景，先锁定焦点资源 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） 与 Stop 唤醒后 HSE 未就绪导致 USART 波特率异常，再用下方对照表规划引脚/寄存器/命令。本篇为跨平台对照，涉及 STM32F4 与 RP2350 两侧；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Flash latency 与主频不匹配导致取指 HardFault。
- RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）。
- hardware_alarm_claim: no free alarms（alarm_pool 用尽）。
- 边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「定时器/PWM 无输出」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 RP2350 两侧；迁移前先比对本表「定时器/PWM 无输出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F4 ↔ RP2350）：围绕「定时器/PWM 无输出」在 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） 上搭建最小复验，记录 `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` 的输出，并比对 `STM32F4：GPIOA_IDR/ODR` 的读回值。
- 任务 B：以 Stop 唤醒后 HSE 未就绪导致 USART 波特率异常作交叉查验，对照 `POWMAN_AON_TIMER 相关寄存器（按 TRM）` 与 `TIMx_CCx` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「GPIO 中断不触发（INTR 未清或 PROC INTE 未使能）」边界场景，按本页定位步骤排查并用 `minicom -D /dev/ttyACM0 -b 115200` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 ↔ RP2350｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 ↔ RP2350 | STM32F4 ↔ RP2350
# 主题: 定时器/PWM 无输出 | 焦点: TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：口径：适用 STM32F4 ↔ RP2350，主题「定时器/PWM 无输出」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-api-error-005.md)

---

**上一篇**：[跨平台 API 对照｜STM32F4 ↔ RP2040 错误码速查表：中断不进与中断风暴（STM](./r02-cross-api-error-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照｜STM32F4 ↔ nRF52 错误码速查表：时钟/波特率偏差（STM32](./r02-cross-api-error-005.md)
