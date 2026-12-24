---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：中断不进与中断风暴（RP2040 ↔ RP2350）"
description: "RP2040 ↔ RP2350 错误码速查表：中断不进与中断风暴；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/错误码"
  - "series/rp2040-rp2350-cross"
  - "topic/interrupt"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：中断不进与中断风暴（RP2040 ↔ RP2350）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 表型/平台组：错误码（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **中断不进与中断风暴 / 错误域与排查总览**：RP2040 ↔ RP2350（RP2040 ↔ RP2350）在 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 下排查「中断不进与中断风暴」时，先区分构建/烧录/启动/运行时/外设设置五类异常；本篇以 panic: ...（assert/内存越界） 与 OTP 写保护/安全启动设置错误导致无法启动或无法调试为入口，结合本篇版本手册定位。
2. **典型错误与触发条件 · 中断不进与中断风暴**：RP2040：panic: ...（assert/内存越界）；RP2350：hardware_alarm_claim: no free alarms（alarm_pool 用尽）；RP2040：OpenOCD: Error: Failed to connect to target（SWD 接线/BOOTSEL 模式）；RP2350：picotool: no RP2350 found in BOOTSEL mode。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **根因定位（寄存器与状态）（中断不进与中断风暴）**：实板测试重点 OTP 写保护/安全启动设定错误导致无法启动或无法调试与 PWM 无输出（slice 未使能或 TOP=0） 的设定是否与目标系列匹配；RP2040：IO_BANK0_GPIOx_CTRL（FUNCSEL/OUTOVER/INOVER）；RP2350：IO_BANK0_GPIOx_CTRL（FUNCSEL 扩展）、RP2040：TIMER_TIMEHW/TIMER_TIMELW；RP2350：TIMER_INTR/INTE/INTF 与 PIO1_IRQ_0 标志位需回读；查验外设时钟/复位、引脚复用与启动设定。
4. **中断不进与中断风暴｜定位命令与日志**：cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=\$PICO_SDK_PATH；ninja -C build；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **中断不进与中断风暴 / 修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **中断相关错误边界 · 中断不进与中断风暴**：RP2040：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit）；GPIO 0–29 各有 4 种中断（LEVEL_LOW/HIGH/EDGE_LOW/HIGH）经 IO_BANK0 INTR0–3 汇聚到 PROC0/PROC1 INTE/INTF；另有 TIMER_IRQ_0–3、PWM_IRQ_WRAP、PIO0_IRQ_0/1 等；RP2350：Cortex-M33 NVIC（RISC-V 模式运用 PLIC/CLINT）：每 GPIO 4 种中断，经 IO_BANK0 INTR0–3 汇聚；新增 SECCFG/TrustZone 中断归属；TIMER_IRQ_0–3、PWM_IRQ_WRAP_0/1、PIO0–2 IRQ；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界（中断不进与中断风暴）**：RP2040：hardware_timer（TIMER，64-bit 微秒计数器，4 个 alarm，可触发 IRQ 0–3）；PIO/Watchdog 也可产生定时；无通用 TIMx 外设；RP2350：hardware_timer（64-bit 微秒计数器，4 个 alarm）；另有 AON Timer（POWMAN 域）与 Watchdog；PIO 可作额外精确计时；RP2040：PWM：8 个 slice（slice0–7），每 slice 2 个通道（A/B，共 16 通道）；16-bit 计数器与 compare，时钟来自 clk_sys（默认 125 MHz）经 8-bit 分频（CSR）与 8.4 小数 wrap/level 扩展；RP2350：PWM：12 个 slice（slice0–11），每 slice 2 通道（A/B，共 24 通道）；16-bit 计数，时钟来自 clk_sys，支持分数分频与 wrap；提供 12 个独立 slice 资源；无输出比对时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **中断不进与中断风暴｜低功耗/看门狗/复位错误边界**：RP2040：Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 设定；pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin；RP2350：Sleep（WFI/WFE）、Dormant、Power-down（POWMAN 管理多电源域、AON timer 唤醒、引脚唤醒）；支持内核电压调节与 EDP/低功耗调试；pico-sdk powman API；唤醒失败比对唤醒源设定与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **中断不进与中断风暴 / 防复发查验清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 picotool info -a build/blink.uf2 的构建产物与日志用于比对。
10. **与其他错误区分 · 中断不进与中断风暴**：切勿把「中断不进与中断风暴」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归（中断不进与中断风暴）**：本篇为跨平台对照，涉及 RP2040 与 RP2350 两侧；SDK/芯片升级后重新复验 OpenOCD: Error: Failed to connect to target（SWD 接线/BOOTSEL 模式） 是否仍存在、picotool load -x build/blink.uf2 工具参数是否变化，并对比修改前后寄存器读值。
12. **中断不进与中断风暴｜来源与核验边界**：核验日期 2026-12-16；基于 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| panic: ...（assert/内存越界） | 中断不进与中断风暴相关现象/触发条件 | 查 PADS_BANK0_GPIOx（RP2350 增加 ISO 等位） 与日志；PIO1_IRQ_0 | 先复核时钟/复位；参考 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=\$PICO_SDK_PATH |
| OpenOCD: Error: Failed to connect to target（SWD 接线/BOOTSEL 模式） | 中断不进与中断风暴相关现象/触发条件 | 查 SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR（一致） 与日志；PIO1_IRQ_1 | 回读状态寄存器；参考 ninja -C build |
| picotool: no RP2040 found in BOOTSEL mode | 中断不进与中断风暴相关现象/触发条件 | 查 POWMAN 低功耗寄存器（仅 RP2350） 与日志；IO_IRQ_BANK0 | 复核引脚复用；参考 picotool info -a build/blink.uf2 |
| GPIO 中断回调不触发（未清 INTR 或未开 PROC INTE） | 中断不进与中断风暴相关现象/触发条件 | 查 RP2040：SIO_GPIO_IN 与日志；IO_IRQ_BANK0_NS | 清标志后重测；参考 picotool load -x build/blink.uf2 |
| PWM 无输出（slice 未使能或 TOP=0） | 中断不进与中断风暴相关现象/触发条件 | 查 RP2350：IO_BANK0_GPIOx_CTRL（FUNCSEL 扩展） 与日志；TIMER_IRQ_0 | 对照勘误表；参考 picotool reboot -u |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x TIMER · RP2040 · RP2040 ↔ RP2350 · 
// 主题: 中断不进与中断风暴 | 焦点: OTP 写保护/安全启动配置错误导致无法启动或无法调试
#include "pico/stdlib.h"
#include "hardware/timer.h"
int main(void) {
    gpio_init(13); gpio_set_dir(13, GPIO_OUT);
    uint64_t t0 = time_us_64();
    while (time_us_64() - t0 < 6000) {
        gpio_xor_mask(1u << 13);
        sleep_us(350);
    }
    return 0;
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x TIMER · RP2350 · RP2040 ↔ RP2350 · 
// 主题: 中断不进与中断风暴 | 焦点: OTP 写保护/安全启动配置错误导致无法启动或无法调试
#include "pico/stdlib.h"
#include "hardware/timer.h"
int main(void) {
    gpio_init(13); gpio_set_dir(13, GPIO_OUT);
    uint64_t t0 = time_us_64();
    while (time_us_64() - t0 < 6000) {
        gpio_xor_mask(1u << 13);
        sleep_us(350);
    }
    return 0;
}
```

## 使用与核验建议

围绕 RP2040 ↔ RP2350 的「中断不进与中断风暴」，先在实板或仿真中复验 OTP 写保护/安全启动设定错误导致无法启动或无法调试，再对照 PWM 无输出（slice 未使能或 TOP=0） 与下方表格完成设定复核。本表为跨平台对照，涉及 RP2040 与 RP2350 两侧；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- panic: ...（assert/内存越界）。
- OpenOCD: Error: Failed to connect to target（SWD 接线/BOOTSEL 模式）。
- picotool: no RP2040 found in BOOTSEL mode。
- 复现边界：的结论以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 RP2040 与 RP2350 两侧；迁移前先复核本表「中断不进与中断风暴」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RP2040 ↔ RP2350）：围绕「中断不进与中断风暴」在 OTP 写保护/安全启动设置错误导致无法启动或无法调试上搭建最小测试，记录 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并查验 `SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR（一致）` 的读回值。
- 任务 B：以 PWM 无输出（slice 未使能或 TOP=0） 作交叉比对，对照 `TIMER_TIMEHW/TIMER_TIMELW` 与 `TIMER_IRQ_1` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「进入 BOOTSEL 失败（Flash 启动代码损坏）」边界场景，按本篇定位步骤排查并用 `picotool info -a build/blink.uf2` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: 中断不进与中断风暴 | 焦点: OTP 写保护/安全启动配置错误导致无法启动或无法调试
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：本页围绕「中断不进与中断风暴」整理，焦点 OTP 写保护/安全启动设置错误导致无法启动或无法调试；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rp2040-rp2350-cross-error-004.md)

---

**上一篇**：[RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：GPIO 输出无](./r02-rp2040-rp2350-cross-error-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：定时器/PWM](./r02-rp2040-rp2350-cross-error-004.md)
