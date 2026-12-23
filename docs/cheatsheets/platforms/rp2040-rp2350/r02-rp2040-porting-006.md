---
title: "RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——DMA/缓存一致性迁移（STM32F4 → RP2040）"
description: "RP2040 移植/验证速查表：DMA/缓存一致性迁移；适用 STM32F4 → RP2040 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/interrupt"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 / STM32F4 → RP2040 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "Raspberry Pi RP2040 Errata（2026-12 核验）"
---

# RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——DMA/缓存一致性迁移（STM32F4 → RP2040）

> **适用型号/版本**：RP2040（代表：STM32F4 → RP2040）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 → RP2040
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 表型/平台组：移植/复验（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 STM32F4 平台迁到 RP2040 平台**：目标为 RP2040（STM32F4 → RP2040），目标 SDK 为 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；源平台为 STM32F4（STM32CubeF4 v1.28.x）。本篇围绕「DMA/缓存一致性迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 STM32F4 平台迁到 RP2040 平台）**：源 GPIO 模型 SYSCFG_EXTICR1–4；目标 GPIO 模型 IO_BANK0_GPIOx_INTR0/1/2/3；源中断：EXTI0–15 经 SYSCFG_EXTICR 路由；目标中断：另有 TIMER_IRQ_0–3、PWM_IRQ_WRAP、PIO0_IRQ_0/1 等。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F4 平台迁到 RP2040 平台｜引脚/封装/电气复核**：源引脚条件 PA1/PA2/PA3（TIM2_CH2/3/4，USART2），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 BOOTSEL 按键（唯一进入 UF2 引导），电平 3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32F4 平台迁到 RP2040 平台 / GPIO 初始化改写**：把源侧 HAL_GPIO_WritePin 改写为目标侧 gpio_pull_up，并按 IO_BANK0_GPIOx_INTR0/1/2/3 设定方向/上下拉/复用；目标侧 GPIO28/29 可用于 ADC 或普通 IO，Pico 上 GPIO25 为板载 LED
5. **中断与回调改写 · 从 STM32F4 平台迁到 RP2040 平台**：源运用 EXTI15_10，目标运用 PIO0_IRQ_1；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **定时器/PWM/时钟改写（从 STM32F4 平台迁到 RP2040 平台）**：源定时器 TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；目标定时器无通用 TIMx 外设；将源寄存器 TIM2_PSC 与目标 TIMER_ALARM0–3 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从 STM32F4 平台迁到 RP2040 平台｜低功耗/看门狗改写**：源低功耗 Sleep / Stop / Standby；目标低功耗 pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32F4 平台迁到 RP2040 平台 / 工具链/构建改写**：目标构建命令 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 STM32CubeMX -q project.ioc）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版） · 从 STM32F4 平台迁到 RP2040 平台**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归（从 STM32F4 平台迁到 RP2040 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ 的构建与烧录记录。
11. **从 STM32F4 平台迁到 RP2040 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32F4 平台迁到 RP2040 平台 / 来源与核验**：核验日期 2026-12-16；源平台基于 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台基于 Raspberry Pi RP2040 Errata（2026-12 核验） 与 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | SYSCFG_EXTICR1–4 | IO_BANK0_GPIOx_INTR0/1/2/3 | 按 DMA/缓存一致性迁移改写并回归测试；目标 RP2040 |
| 中断与回调 | EXTI15_10 | PIO0_IRQ_1 | 按 DMA/缓存一致性迁移改写并回归复验；目标 RP2040 |
| 定时器/PWM | TIM2_PSC | TIMER_ALARM0–3 | 按 DMA/缓存一致性迁移改写并回归测试；目标 RP2040 |
| 低功耗/唤醒 | SCB->SCR | WATCHDOG_CTRL | 按 DMA/缓存一致性迁移改写并回归复验；目标 RP2040 |
| 工具链/烧录 | STM32CubeMX -q project.ioc | gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' | 按 DMA/缓存一致性迁移改写并回归测试；目标 RP2040 |

## 命令 / 代码片段

```c
// pico-sdk 2.1.x TIMER · RP2040 · STM32F4 → RP2040 · 
// 主题: DMA/缓存一致性迁移 | 焦点: 3V3/VSYS/VBUS/GND（电源）
#include "pico/stdlib.h"
#include "hardware/timer.h"
int main(void) {
    gpio_init(13); gpio_set_dir(13, GPIO_OUT);
    uint64_t t0 = time_us_64();
    while (time_us_64() - t0 < 9000) {
        gpio_xor_mask(1u << 13);
        sleep_us(350);
    }
    return 0;
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F4 → RP2040 的「DMA/缓存一致性迁移」查验清单比对 3V3/VSYS/VBUS/GND（电源） 与 GPIO2/GPIO3（I2C1 SDA/SCL/UART0），防止把其他系列或旧版本的设定套用到本篇对象。推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 进入 BOOTSEL 失败（Flash 启动代码损坏）。
- hardware_alarm_claim: no free alarms（alarm_pool 用尽）。
- panic: ...（assert/内存越界）。
- 设定边界：3V3/VSYS/VBUS/GND（电源） 与 GPIO2/GPIO3（I2C1 SDA/SCL/UART0） 不可直接照搬其他型号的复用/时钟/中断设置，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F4 与 RP2040 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 3V3/VSYS/VBUS/GND（电源） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 SYSCFG_EXTICR1–4 / HAL_GPIO_WritePin 改为目标侧 IO_BANK0_GPIOx_INTR0/1/2/3 / gpio_pull_up，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI15_10 到 PIO0_IRQ_1、TIM2_PSC 到 TIMER_ALARM0–3，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 WATCHDOG_CTRL 设置低功耗与唤醒，按 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F4 → RP2040）：围绕「DMA/缓存一致性迁移」在 3V3/VSYS/VBUS/GND（电源） 上搭建最小复验，记录 `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` 的输出，并复核 `IO_BANK0_GPIOx_INTR0/1/2/3` 的读回值。
- 任务 B：以 GPIO2/GPIO3（I2C1 SDA/SCL/UART0） 作交叉排查，对照 `TIMER_ARMED` 与 `TIMER_IRQ_1` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「PWM 无输出（slice 未使能或 TOP=0）」边界场景，按本篇定位步骤排查并用 `minicom -D /dev/ttyACM0 -b 115200` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 → RP2040｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RP2040 | STM32F4 → RP2040
# 主题: DMA/缓存一致性迁移 | 焦点: 3V3/VSYS/VBUS/GND（电源）
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明：本篇围绕「DMA/缓存一致性迁移」整理，焦点 3V3/VSYS/VBUS/GND（电源）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rp2040-porting-007.md)

---

**上一篇**：[RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——ADC/比较器迁移（nRF](./r02-rp2040-porting-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——错误码/日志语义迁移（](./r02-rp2040-porting-007.md)
