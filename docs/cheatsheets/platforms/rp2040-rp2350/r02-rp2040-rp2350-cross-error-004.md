---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：定时器/PWM 无输出（RP2040 ↔ RP2350）"
description: "RP2040 ↔ RP2350 错误码速查表：定时器/PWM 无输出；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/错误码"
  - "series/rp2040-rp2350-cross"
  - "topic/timer"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：定时器/PWM 无输出（RP2040 ↔ RP2350）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 表型/平台组：错误码（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器/PWM 无输出｜错误域与排查总览**：RP2040 ↔ RP2350（RP2040 ↔ RP2350）在 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 下排查「定时器/PWM 无输出」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本篇以 hardware_alarm_claim: no free alarms（alarm_pool 用尽） 与 GPIO 中断回调不触发（未清 INTR 或未开 PROC INTE） 为入口，结合本篇版本手册定位。
2. **定时器/PWM 无输出 / 典型错误与触发条件**：RP2040：panic: ...（assert/内存越界）；RP2350：hardware_alarm_claim: no free alarms（alarm_pool 用尽）；RP2040：OpenOCD: Error: Failed to connect to target（SWD 接线/BOOTSEL 模式）；RP2350：picotool: no RP2350 found in BOOTSEL mode。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **根因定位（寄存器与状态） · 定时器/PWM 无输出**：写代码前先锁定 GPIO 中断回调不触发（未清 INTR 或未开 PROC INTE） 与 XOSC_STARTUP_TIMEOUT（外部晶振未起振） 的设定是否与目标系列匹配；RP2040：SIO_GPIO_OUT；RP2350：IO_BANK0_GPIOx_INTR0–3、RP2040：TIMER_INTE；RP2350：TIMER_INTR/INTE/INTF 与 PWM_IRQ_WRAP_0 标志位需回读；排查外设时钟/复位、引脚复用与启动设定。
4. **定位命令与日志（定时器/PWM 无输出）**：picotool load -x build/blink.uf2；picotool reboot -u；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **定时器/PWM 无输出｜修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **定时器/PWM 无输出 / 中断相关错误边界**：RP2040：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit）；GPIO 0–29 各有 4 种中断（LEVEL_LOW/HIGH/EDGE_LOW/HIGH）经 IO_BANK0 INTR0–3 汇聚到 PROC0/PROC1 INTE/INTF；另有 TIMER_IRQ_0–3、PWM_IRQ_WRAP、PIO0_IRQ_0/1 等；RP2350：Cortex-M33 NVIC（RISC-V 模式运用 PLIC/CLINT）：每 GPIO 4 种中断，经 IO_BANK0 INTR0–3 汇聚；新增 SECCFG/TrustZone 中断归属；TIMER_IRQ_0–3、PWM_IRQ_WRAP_0/1、PIO0–2 IRQ；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界 · 定时器/PWM 无输出**：RP2040：hardware_timer（TIMER，64-bit 微秒计数器，4 个 alarm，可触发 IRQ 0–3）；PIO/Watchdog 也可产生定时；无通用 TIMx 外设；RP2350：hardware_timer（64-bit 微秒计数器，4 个 alarm）；另有 AON Timer（POWMAN 域）与 Watchdog；PIO 可作额外精确计时；RP2040：PWM：8 个 slice（slice0–7），每 slice 2 个通道（A/B，共 16 通道）；16-bit 计数器与 compare，时钟来自 clk_sys（默认 125 MHz）经 8-bit 分频（CSR）与 8.4 小数 wrap/level 扩展；RP2350：PWM：12 个 slice（slice0–11），每 slice 2 通道（A/B，共 24 通道）；16-bit 计数，时钟来自 clk_sys，支持分数分频与 wrap；提供 12 个独立 slice 资源；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **低功耗/看门狗/复位错误边界（定时器/PWM 无输出）**：RP2040：Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 设定；pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin；RP2350：Sleep（WFI/WFE）、Dormant、Power-down（POWMAN 管理多电源域、AON timer 唤醒、引脚唤醒）；支持内核电压调节与 EDP/低功耗调试；pico-sdk powman API；唤醒失败复核唤醒源设定与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位复核喂狗周期与低功耗下时钟是否仍走。
9. **定时器/PWM 无输出｜防复发排查清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg 的构建产物与日志用于比对。
10. **定时器/PWM 无输出 / 与其他错误区分**：勿把「定时器/PWM 无输出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归 · 定时器/PWM 无输出**：本表为跨平台对照，涉及 RP2040 与 RP2350 两侧；SDK/芯片升级后重新测试 picotool: no RP2350 found in BOOTSEL mode 是否仍存在、gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界（定时器/PWM 无输出）**：核验日期 2026-12-16；依据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| hardware_alarm_claim: no free alarms（alarm_pool 用尽） | 定时器/PWM 无输出相关现象/触发条件 | 查 PADS_BANK0_GPIOx（RP2350 增加 ISO 等位） 与日志；PWM_IRQ_WRAP_0 | 先复核时钟/复位；参考 picotool load -x build/blink.uf2 |
| picotool: no RP2350 found in BOOTSEL mode | 定时器/PWM 无输出相关现象/触发条件 | 查 SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR（一致） 与日志；PWM_IRQ_WRAP_1 | 回读状态寄存器；参考 picotool reboot -u |
| OpenOCD: Failed to connect to target（SWD 接线/安全启动阻止调试） | 定时器/PWM 无输出相关现象/触发条件 | 查 POWMAN 低功耗寄存器（仅 RP2350） 与日志；PIO0_IRQ_0 | 复核引脚复用；参考 openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg |
| OTP 写保护/安全启动设定错误导致无法启动或无法调试 | 定时器/PWM 无输出相关现象/触发条件 | 查 RP2040：SIO_GPIO_OUT_SET/CLEAR/XOR 与日志；PIO0_IRQ_1 | 清标志后重测；参考 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' |
| GPIO 中断不触发（INTR 未清或 PROC INTE 未使能） | 定时器/PWM 无输出相关现象/触发条件 | 查 RP2350：POWMAN_* 低功耗寄存器（按 TRM） 与日志；PIO1_IRQ_0 | 对照勘误表；参考 arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · RP2040 ↔ RP2350 · 
// 主题: 定时器/PWM 无输出 | 焦点: GPIO 中断回调不触发（未清 INTR 或未开 PROC INTE） | PICO_BOARD=pico
#include "pico/stdlib.h"
#include "hardware/pwm.h"
int main(void) {
    gpio_set_function(15, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num(15);
    pwm_set_wrap(slice, 39999);
    pwm_set_chan_level(slice, pwm_gpio_to_channel(15), 1500);
    pwm_set_enabled(slice, true);
    return 0;
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · RP2040 ↔ RP2350 · 
// 主题: 定时器/PWM 无输出 | 焦点: GPIO 中断回调不触发（未清 INTR 或未开 PROC INTE） | PICO_BOARD=pico2
#include "pico/stdlib.h"
#include "hardware/pwm.h"
int main(void) {
    gpio_set_function(15, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num(15);
    pwm_set_wrap(slice, 39999);
    pwm_set_chan_level(slice, pwm_gpio_to_channel(15), 1500);
    pwm_set_enabled(slice, true);
    return 0;
}
```

## 使用与核验建议

本篇面向 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「定时器/PWM 无输出」场景，先锁定焦点资源 GPIO 中断回调不触发（未清 INTR 或未开 PROC INTE） 与 XOSC_STARTUP_TIMEOUT（外部晶振未起振），再用下方对照表规划引脚/寄存器/命令。本篇为跨平台对照，涉及 RP2040 与 RP2350 两侧；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- hardware_alarm_claim: no free alarms（alarm_pool 用尽）。
- picotool: no RP2350 found in BOOTSEL mode。
- OpenOCD: Failed to connect to target（SWD 接线/安全启动阻止调试）。
- 边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「定时器/PWM 无输出」结果，超出本页手册范围的操作不得作为量产基于。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 RP2040 与 RP2350 两侧；迁移前先查验本篇「定时器/PWM 无输出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RP2040 ↔ RP2350）：围绕「定时器/PWM 无输出」在 GPIO 中断回调不触发（未清 INTR 或未开 PROC INTE） 上搭建最小测试，记录 `picotool load -x build/blink.uf2` 的输出，并查验 `SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR（一致）` 的读回值。
- 任务 B：以 XOSC_STARTUP_TIMEOUT（外部晶振未起振） 作交叉查验，对照 `TIMER_INTF` 与 `PIO1_IRQ_1` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「XOSC_STARTUP_TIMEOUT（12 MHz 晶振未起振）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: 定时器/PWM 无输出 | 焦点: GPIO 中断回调不触发（未清 INTR 或未开 PROC INTE）
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：口径：适用 RP2040 ↔ RP2350，主题「定时器/PWM 无输出」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rp2040-rp2350-cross-error-005.md)

---

**上一篇**：[RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：中断不进与中断风](./r02-rp2040-rp2350-cross-error-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：时钟/波特率偏差](./r02-rp2040-rp2350-cross-error-005.md)
