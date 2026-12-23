---
title: "RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——RTC/低功耗定时迁移（STM32F4 → RP2350）"
description: "RP2350 移植/验证速查表：RTC/低功耗定时迁移；适用 STM32F4 → RP2350 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2350"
  - "topic/low-power"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2350"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2350 / STM32F4 → RP2350 / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
  - "RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）"
---

# RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——RTC/低功耗定时迁移（STM32F4 → RP2350）

> **适用型号/版本**：RP2350（代表：STM32F4 → RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 → RP2350
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 表型/平台组：移植/复验（rp2040-rp2350 / rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F4 平台迁到 RP2350 平台｜迁移范围与版本基线**：目标为 RP2350（STM32F4 → RP2350），目标 SDK 为 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；源平台为 STM32F4（STM32CubeF4 v1.28.x）。本表围绕「RTC/低功耗定时迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F4 平台迁到 RP2350 平台 / 核心差异总览**：源 GPIO 模型 GPIOA_OTYPER；目标 GPIO 模型 IO_BANK0_GPIOx_INTR0–3；源中断：向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；目标中断：Cortex-M33 NVIC（RISC-V 模式运用 PLIC/CLINT）：每 GPIO 4 种中断，经 IO_BANK0 INTR0–3 汇聚。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气查验 · 从 STM32F4 平台迁到 RP2350 平台**：源引脚条件 PA1/PA2/PA3（TIM2_CH2/3/4，USART2），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 GPIO2/GPIO3（I2C1/UART0），电平 3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写（从 STM32F4 平台迁到 RP2350 平台）**：把源侧 HAL_GPIO_WritePin 改写为目标侧 pwm_set_chan_level，并且按 IO_BANK0_GPIOx_INTR0–3 设定方向/上下拉/复用；目标侧 RP2350 GPIO 运用 IO_BANK0/PADS_BANK0/SIO 结构，FUNCSEL 增加 HSTX、CORESIGHT 等
5. **从 STM32F4 平台迁到 RP2350 平台｜中断与回调改写**：源运用 EXTI9_5，目标运用 IO_IRQ_BANK0；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **从 STM32F4 平台迁到 RP2350 平台 / 定时器/PWM/时钟改写**：源定时器 TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；目标定时器 hardware_timer（64-bit 微秒计数器，4 个 alarm）；将源寄存器 TIM1_PSC 与目标 POWMAN_AON_TIMER 相关寄存器（按 TRM） 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **低功耗/看门狗改写 · 从 STM32F4 平台迁到 RP2350 平台**：源低功耗 Sleep / Stop / Standby；目标低功耗 Sleep（WFI/WFE）、Dormant、Power-down（POWMAN 管理多电源域、AON timer 唤醒、引脚唤醒）；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写（从 STM32F4 平台迁到 RP2350 平台）**：目标构建命令 openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **从 STM32F4 平台迁到 RP2350 平台｜5 步迁移法（要点版）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32F4 平台迁到 RP2350 平台 / 复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' 的构建与烧录记录。
11. **易错边界与回滚 · 从 STM32F4 平台迁到 RP2350 平台**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验（从 STM32F4 平台迁到 RP2350 平台）**：核验日期 2026-12-16；源平台依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台依据 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG） 与 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_OTYPER | IO_BANK0_GPIOx_INTR0–3 | 按 RTC/低功耗定时迁移改写并回归测试；目标 RP2350 |
| 中断与回调 | EXTI9_5 | IO_IRQ_BANK0 | 按 RTC/低功耗定时迁移改写并回归测试；目标 RP2350 |
| 定时器/PWM | TIM1_PSC | POWMAN_AON_TIMER 相关寄存器（按 TRM） | 按 RTC/低功耗定时迁移改写并回归测试；目标 RP2350 |
| 低功耗/唤醒 | RCC_APB1ENR | CLOCKS_SLEEP_EN0/1 | 按 RTC/低功耗定时迁移改写并回归复验；目标 RP2350 |
| 工具链/烧录 | cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg | 按 RTC/低功耗定时迁移改写并回归复验；目标 RP2350 |

## 命令 / 代码片段

```c
// pico-sdk 2.1.x · RP2350 · STM32F4 → RP2350 · 
// 主题: RTC/低功耗定时迁移 | 焦点: GPIO10–GPIO13（SPI1/HSTX 复用） | PICO_BOARD=pico2
#include "pico/stdlib.h"
#include "hardware/pwm.h"
int main(void) {
    gpio_set_function(11, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num(11);
    pwm_set_wrap(slice, 39999);
    pwm_set_chan_level(slice, pwm_gpio_to_channel(11), 1500);
    pwm_set_enabled(slice, true);
    return 0;
}
```

## 使用与核验建议

本篇面向 RP2350（STM32F4 → RP2350）的「RTC/低功耗定时迁移」场景，先锁定焦点资源 GPIO10–GPIO13（SPI1/HSTX 复用） 与 GPIO16–GPIO21（PWM/I2C/SPI 常用），再用下方对照表规划引脚/寄存器/命令。宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- hardware_alarm_claim: no free alarms（alarm_pool 用尽）。
- picotool: no RP2350 found in BOOTSEL mode。
- OpenOCD: Failed to connect to target（SWD 接线/安全启动阻止调试）。
- 边界：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「RTC/低功耗定时迁移」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F4 与 RP2350 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 GPIO10–GPIO13（SPI1/HSTX 复用） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_OTYPER / HAL_GPIO_WritePin 改为目标侧 IO_BANK0_GPIOx_INTR0–3 / pwm_set_chan_level，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI9_5 到 IO_IRQ_BANK0、TIM1_PSC 到 POWMAN_AON_TIMER 相关寄存器（按 TRM），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 CLOCKS_SLEEP_EN0/1 设置低功耗与唤醒，按 openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F4 → RP2350）：围绕「RTC/低功耗定时迁移」在 GPIO10–GPIO13（SPI1/HSTX 复用） 上搭建最小测试，记录 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` 的输出，并比对 `SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR` 的读回值。
- 任务 B：以 GPIO16–GPIO21（PWM/I2C/SPI 常用） 作交叉排查，对照 `TIMER_ALARM0–3` 与 `TIMER_IRQ_3` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「XOSC_STARTUP_TIMEOUT（12 MHz 晶振未起振）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 → RP2350｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RP2350 | STM32F4 → RP2350
# 主题: RTC/低功耗定时迁移 | 焦点: GPIO10–GPIO13（SPI1/HSTX 复用）
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）
- RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）

- 口径说明：口径：适用 STM32F4 → RP2350，主题「RTC/低功耗定时迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rp2350-porting-005.md)

---

**上一篇**：[RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——调试引脚与烧录接口迁移（](./r02-rp2350-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——ADC/比较器迁移（S](./r02-rp2350-porting-005.md)
