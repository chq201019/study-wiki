---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：时钟/波特率偏差（RP2040 ↔ RP2350）"
description: "RP2040 ↔ RP2350 错误码速查表：时钟/波特率偏差；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/错误码"
  - "series/rp2040-rp2350-cross"
  - "topic/pwm"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "错误码"
series: "rp2040-rp2350-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 ↔ RP2350 / RP2040 ↔ RP2350 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：时钟/波特率偏差（RP2040 ↔ RP2350）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 表型/平台组：错误码（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览（时钟/波特率偏差）**：RP2040 ↔ RP2350（RP2040 ↔ RP2350）在 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 下排查「时钟/波特率偏差」时，先区分构建/烧录/启动/运行时/外设设定五类故障；本篇以 PWM 无输出（slice 未使能或 TOP=0） 与 hardware_alarm_claim: no free alarms（alarm_pool 用尽） 为入口，结合本篇版本手册定位。
2. **时钟/波特率偏差｜典型错误与触发条件**：RP2040：XOSC_STARTUP_TIMEOUT（外部晶振未起振）；RP2350：PWM 无输出（slice 未使能或 TOP=0）；RP2040：进入 BOOTSEL 失败（Flash 启动代码损坏）；RP2350：XOSC_STARTUP_TIMEOUT（12 MHz 晶振未起振）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **时钟/波特率偏差 / 根因定位（寄存器与状态）**：评审与测试时重点看 hardware_alarm_claim: no free alarms（alarm_pool 用尽） 与 OpenOCD: Failed to connect to target（SWD 接线/安全启动阻止调试） 的设置是否与目标系列匹配；RP2040：PADS_BANK0_GPIOx（IE/OD/DRIVE/PUE/PDE/SCHMITT）；RP2350：PADS_BANK0_GPIOx（IE/OD/DRIVE/PUE/PDE/SCHMITT/ISO）、RP2040：TIMER_ARMED；RP2350：TIMER_ARMED 与 TIMER_IRQ_3 标志位需回读；查验外设时钟/复位、引脚复用与启动设置。
4. **定位命令与日志 · 时钟/波特率偏差**：openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg；gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序）（时钟/波特率偏差）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **时钟/波特率偏差｜中断相关错误边界**：RP2040：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit）；GPIO 0–29 各有 4 种中断（LEVEL_LOW/HIGH/EDGE_LOW/HIGH）经 IO_BANK0 INTR0–3 汇聚到 PROC0/PROC1 INTE/INTF；另有 TIMER_IRQ_0–3、PWM_IRQ_WRAP、PIO0_IRQ_0/1 等；RP2350：Cortex-M33 NVIC（RISC-V 模式运用 PLIC/CLINT）：每 GPIO 4 种中断，经 IO_BANK0 INTR0–3 汇聚；新增 SECCFG/TrustZone 中断归属；TIMER_IRQ_0–3、PWM_IRQ_WRAP_0/1、PIO0–2 IRQ；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **时钟/波特率偏差 / 定时器/PWM 错误边界**：RP2040：hardware_timer（TIMER，64-bit 微秒计数器，4 个 alarm，可触发 IRQ 0–3）；PIO/Watchdog 也可产生定时；无通用 TIMx 外设；RP2350：hardware_timer（64-bit 微秒计数器，4 个 alarm）；另有 AON Timer（POWMAN 域）与 Watchdog；PIO 可作额外精确计时；RP2040：PWM：8 个 slice（slice0–7），每 slice 2 个通道（A/B，共 16 通道）；16-bit 计数器与 compare，时钟来自 clk_sys（默认 125 MHz）经 8-bit 分频（CSR）与 8.4 小数 wrap/level 扩展；RP2350：PWM：12 个 slice（slice0–11），每 slice 2 通道（A/B，共 24 通道）；16-bit 计数，时钟来自 clk_sys，支持分数分频与 wrap；提供 12 个独立 slice 资源；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **低功耗/看门狗/复位错误边界 · 时钟/波特率偏差**：RP2040：Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 设定；pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin；RP2350：Sleep（WFI/WFE）、Dormant、Power-down（POWMAN 管理多电源域、AON timer 唤醒、引脚唤醒）；支持内核电压调节与 EDP/低功耗调试；pico-sdk powman API；唤醒失败查验唤醒源设定与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **防复发比对清单（时钟/波特率偏差）**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ 的构建产物与日志用于比对。
10. **时钟/波特率偏差｜与其他错误区分**：勿把「时钟/波特率偏差」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **时钟/波特率偏差 / 迁移/升级后的回归**：本篇为跨平台对照，涉及 RP2040 与 RP2350 两侧；SDK/芯片升级后重新复验 XOSC_STARTUP_TIMEOUT（12 MHz 晶振未起振） 是否仍存在、minicom -D /dev/ttyACM0 -b 115200 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界 · 时钟/波特率偏差**：核验日期 2026-12-16；依据 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog） 与 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| PWM 无输出（slice 未使能或 TOP=0） | 时钟/波特率偏差相关现象/触发条件 | 查 IO_BANK0_GPIOx_CTRL（两代共用，RP2350 FUNCSEL 扩展） 与日志；TIMER_IRQ_3 | 先复核时钟/复位；参考 openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg |
| XOSC_STARTUP_TIMEOUT（12 MHz 晶振未起振） | 时钟/波特率偏差相关现象/触发条件 | 查 PADS_BANK0_GPIOx（RP2350 增加 ISO 等位） 与日志；PWM_IRQ_WRAP_0 | 回读状态寄存器；参考 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' |
| hardware_alarm_claim: no free alarms（alarm_pool 用尽） | 时钟/波特率偏差相关现象/触发条件 | 查 SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR（一致） 与日志；PWM_IRQ_WRAP_1 | 复核引脚复用；参考 arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ |
| panic: ...（assert/内存越界） | 时钟/波特率偏差相关现象/触发条件 | 查 POWMAN 低功耗寄存器（仅 RP2350） 与日志；PIO0_IRQ_0 | 清标志后重测；参考 minicom -D /dev/ttyACM0 -b 115200 |
| OpenOCD: Error: Failed to connect to target（SWD 接线/BOOTSEL 模式） | 时钟/波特率偏差相关现象/触发条件 | 查 RP2040：PADS_BANK0_GPIOx（IE/OD/DRIVE/PUE/PDE/SCHMITT） 与日志；PIO1_IRQ_0 | 对照勘误表；参考 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x IRQ · RP2040 · RP2040 ↔ RP2350 · 
// 主题: 时钟/波特率偏差 | 焦点: hardware_alarm_claim: no free alarms（alarm_pool 用尽）
#include "pico/stdlib.h"
#include "hardware/gpio.h"
static void r02_irq(void) {
    uint32_t ev = gpio_get_irq_event_mask(10);
    if (ev & GPIO_IRQ_EDGE_FALL) gpio_acknowledge_irq(10, GPIO_IRQ_EDGE_FALL);
}
int main(void) {
    gpio_init(10); gpio_set_dir(10, GPIO_IN); gpio_pull_up(10);
    gpio_add_raw_irq_handler_with_order_priority(10, r02_irq, 1);
    gpio_set_irq_enabled(10, GPIO_IRQ_EDGE_FALL, true);
    irq_set_enabled(IO_IRQ_BANK0, true);
    return 0;
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x IRQ · RP2350 · RP2040 ↔ RP2350 · 
// 主题: 时钟/波特率偏差 | 焦点: hardware_alarm_claim: no free alarms（alarm_pool 用尽）
#include "pico/stdlib.h"
#include "hardware/gpio.h"
static void r02_irq(void) {
    uint32_t ev = gpio_get_irq_event_mask(10);
    if (ev & GPIO_IRQ_EDGE_FALL) gpio_acknowledge_irq(10, GPIO_IRQ_EDGE_FALL);
}
int main(void) {
    gpio_init(10); gpio_set_dir(10, GPIO_IN); gpio_pull_up(10);
    gpio_add_raw_irq_handler_with_order_priority(10, r02_irq, 1);
    gpio_set_irq_enabled(10, GPIO_IRQ_EDGE_FALL, true);
    irq_set_enabled(IO_IRQ_BANK0, true);
    return 0;
}
```

## 使用与核验建议

处理 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「时钟/波特率偏差」时，把 hardware_alarm_claim: no free alarms（alarm_pool 用尽） 作为入口、OpenOCD: Failed to connect to target（SWD 接线/安全启动阻止调试） 作为交叉排查项，按对照表与代码片段做最小复验。本表为跨平台对照，涉及 RP2040 与 RP2350 两侧；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PWM 无输出（slice 未使能或 TOP=0）。
- XOSC_STARTUP_TIMEOUT（12 MHz 晶振未起振）。
- hardware_alarm_claim: no free alarms（alarm_pool 用尽）。
- 电气边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 hardware_alarm_claim: no free alarms（alarm_pool 用尽） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 RP2040 与 RP2350 两侧；迁移前先比对本篇「时钟/波特率偏差」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RP2040 ↔ RP2350）：围绕「时钟/波特率偏差」在 hardware_alarm_claim: no free alarms（alarm_pool 用尽） 上搭建最小测试，记录 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 的输出，并比对 `PADS_BANK0_GPIOx（RP2350 增加 ISO 等位）` 的读回值。
- 任务 B：以 OpenOCD: Failed to connect to target（SWD 接线/安全启动阻止调试） 作交叉查验，对照 `WATCHDOG_CTRL/TICK/LOAD` 与 `PIO2_IRQ_0` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「GPIO 中断回调不触发（未清 INTR 或未开 PROC INTE）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: 时钟/波特率偏差 | 焦点: hardware_alarm_claim: no free alarms（alarm_pool 用尽）
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：核验口径：RP2040 ↔ RP2350 的 hardware_alarm_claim: no free alarms（alarm_pool 用尽） 与 OpenOCD: Failed to connect to target（SWD 接线/安全启动阻止调试） 相关数据来自 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rp2040-rp2350-cross-error-001.md)

---

**上一篇**：[RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：定时器/PWM](./r02-rp2040-rp2350-cross-error-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：PWM s](./r02-rp2040-rp2350-cross-periph-001.md)
