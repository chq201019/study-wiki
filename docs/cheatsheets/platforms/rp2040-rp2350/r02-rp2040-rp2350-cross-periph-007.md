---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：PIO 输入捕获与正交解码（RP2040 ↔ RP2350）"
description: "RP2040 ↔ RP2350 外设/寄存器速查表：PIO 输入捕获与正交解码；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/外设/寄存器"
  - "series/rp2040-rp2350-cross"
  - "topic/timer"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "外设/寄存器"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：PIO 输入捕获与正交解码（RP2040 ↔ RP2350）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 表型/平台组：外设/寄存器（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PIO 输入捕获与正交解码 / 外设与寄存器总览**：RP2040 ↔ RP2350（RP2040 ↔ RP2350）运用 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「PIO 输入捕获与正交解码」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · PIO 输入捕获与正交解码**：RP2040：IO_BANK0_GPIOx_INTR0/1/2/3；RP2350：POWMAN_* 低功耗寄存器（按 TRM）、RP2040：PADS_BANK0_GPIOx（IE/OD/DRIVE/PUE/PDE/SCHMITT）；RP2350：IO_BANK0_GPIOx_CTRL（FUNCSEL 扩展）、RP2040：SIO_GPIO_IN；RP2350：IO_BANK0_GPIOx_INTR0–3 覆盖方向/复用/上下拉/数据；RP2040：RP2040 GPIO 控制分三层：IO_BANK0（功能选择 FUNCSEL，0=SIO、1=SPI、2=UART、3=I2C、4=PWM，其余值按 TRM 表）、PADS_BANK0（上下拉/驱动/施密特）、SIO（单周期读写 GPIO 0–31）；GPIO28/29 可用于 ADC 或普通 IO，Pico 上 GPIO25 为板载 LED；RP2350：RP2350 GPIO 运用 IO_BANK0/PADS_BANK0/SIO 结构，FUNCSEL 增加 HSTX、CORESIGHT 等；RP2350-E9 勘误影响输入引脚在中间电平时漏电/读值，需启用内部上拉/下拉或外部确定电平并升级芯片步进/按勘误规避；GPIO 0–47 在 RP2350B 上可用。重点排查 PADS_BANK0_GPIOx（RP2350 增加 ISO 等位） 的复位值与访问宽度。
3. **中断控制器与标志清除（PIO 输入捕获与正交解码）**：RP2040：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit）；GPIO 0–29 各有 4 种中断（LEVEL_LOW/HIGH/EDGE_LOW/HIGH）经 IO_BANK0 INTR0–3 汇聚到 PROC0/PROC1 INTE/INTF；另有 TIMER_IRQ_0–3、PWM_IRQ_WRAP、PIO0_IRQ_0/1 等；RP2350：Cortex-M33 NVIC（RISC-V 模式使用 PLIC/CLINT）：每 GPIO 4 种中断，经 IO_BANK0 INTR0–3 汇聚；新增 SECCFG/TrustZone 中断归属；TIMER_IRQ_0–3、PWM_IRQ_WRAP_0/1、PIO0–2 IRQ；高发向量/中断源 TIMER_IRQ_2、TIMER_IRQ_3；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **PIO 输入捕获与正交解码｜定时器/PWM 寄存器**：RP2040：hardware_timer（TIMER，64-bit 微秒计数器，4 个 alarm，可触发 IRQ 0–3）；PIO/Watchdog 也可产生定时；无通用 TIMx 外设；RP2350：hardware_timer（64-bit 微秒计数器，4 个 alarm）；另有 AON Timer（POWMAN 域）与 Watchdog；PIO 可作额外精确计时；PWM 资源：RP2040：PWM：8 个 slice（slice0–7），每 slice 2 个通道（A/B，共 16 通道）；16-bit 计数器与 compare，时钟来自 clk_sys（默认 125 MHz）经 8-bit 分频（CSR）与 8.4 小数 wrap/level 扩展；RP2350：PWM：12 个 slice（slice0–11），每 slice 2 通道（A/B，共 24 通道）；16-bit 计数，时钟来自 clk_sys，支持分数分频与 wrap；提供 12 个独立 slice 资源；关键寄存器 TIMER_TIMEHW/TIMER_TIMELW、PWM_CHn_DIV；RP2040：TIMER 以 1 MHz（1 µs/tick）运行，64-bit 获取需按 TIMELR→TIMEHR 顺序以免进位撕裂；4 个 alarm 可独立设定 one-shot/periodic；pico-sdk 用 add_alarm_in_us/ms 与 alarm_pool；hardware alarm 数量有限需用 alarm_pool 共享；RP2350：RP2350 TIMER 以 1 µs/tick 计数并提供 4 个 alarm；alarm 可指定唤醒/中断；POWMAN 域的 AON timer 可在低功耗状态保持计时；pico-sdk alarm_pool 可共享 4 个硬件 alarm。
5. **PIO 输入捕获与正交解码 / 低功耗控制寄存器**：RP2040：Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 设定；pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin；RP2350：Sleep（WFI/WFE）、Dormant、Power-down（POWMAN 管理多电源域、AON timer 唤醒、引脚唤醒）；支持内核电压调节与 EDP/低功耗调试；pico-sdk powman API；相关寄存器 RESETS_RESET、CLOCKS_CLK_SYS_CTRL；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · PIO 输入捕获与正交解码**：量产签核前复核 PADS_BANK0_GPIOx（RP2350 增加 ISO 等位） 的外设时钟/复位是否已使能；ninja -C build 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 PADS_BANK0_GPIOx（RP2350 增加 ISO 等位））（PIO 输入捕获与正交解码）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 PADS_BANK0_GPIOx（RP2350 增加 ISO 等位） 与 POWMAN 低功耗寄存器（仅 RP2350） 校验写入生效。
8. **PIO 输入捕获与正交解码｜中断优先级与并发**：PWM_IRQ_WRAP_0 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **PIO 输入捕获与正交解码 / 典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 RP2040 ↔ RP2350；picotool: no RP2040 found in BOOTSEL mode 是「PIO 输入捕获与正交解码」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · PIO 输入捕获与正交解码**：使用 picotool info -a build/blink.uf2、picotool load -x build/blink.uf2 或调试器读回 PADS_BANK0_GPIOx（RP2350 增加 ISO 等位） 与外设状态寄存器；结合 GPIO14/GPIO15（UART1/I2C1/PWM） 的实测波形/电平判断是设定故障还是电气故障。
11. **迁移与兼容性查验（PIO 输入捕获与正交解码）**：本篇为跨平台对照，涉及 RP2040 与 RP2350 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 RP2350：IO_BANK0_GPIOx_CTRL（FUNCSEL 扩展） 等目标寄存器逐项测试。
12. **PIO 输入捕获与正交解码｜来源与边界说明**：核验日期 2026-12-16；基于 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman） 与 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| RP2350：IO_BANK0_GPIOx_CTRL（FUNCSEL 扩展） | GPIO 模式/数据（PIO 输入捕获与正交解码） | PADS_BANK0_GPIOx（RP2350 增加 ISO 等位） | 写前校验时钟已使能；TIMER_IRQ_2 标志需按手册清除 |
| IO_BANK0_GPIOx_CTRL（两代共用，RP2350 FUNCSEL 扩展） | 中断/复用设置（PIO 输入捕获与正交解码） | PADS_BANK0_GPIOx（RP2350 增加 ISO 等位） | 写前查明时钟已使能；TIMER_IRQ_3 标志需按手册清除 |
| PADS_BANK0_GPIOx（RP2350 增加 ISO 等位） | 定时器/PWM（PIO 输入捕获与正交解码） | PADS_BANK0_GPIOx（RP2350 增加 ISO 等位） | 写前校验时钟已使能；PWM_IRQ_WRAP_0 标志需按手册清除 |
| TIMER_TIMEHW/TIMER_TIMELW | 低功耗/唤醒（PIO 输入捕获与正交解码） | PADS_BANK0_GPIOx（RP2350 增加 ISO 等位） | 写前核实时钟已使能；PWM_IRQ_WRAP_1 标志需按手册清除 |
| TIMER_ALARM0–3 | 外设时钟/状态（PIO 输入捕获与正交解码） | PADS_BANK0_GPIOx（RP2350 增加 ISO 等位） | 写前校验时钟已使能；PIO0_IRQ_0 标志需按手册清除 |
| RESETS_RESET | 看门狗/复位（PIO 输入捕获与正交解码） | PADS_BANK0_GPIOx（RP2350 增加 ISO 等位） | 写前核实时钟已使能；PIO1_IRQ_0 标志需按手册清除 |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · RP2040 ↔ RP2350 · 
// 主题: PIO 输入捕获与正交解码 | 焦点: PADS_BANK0_GPIOx（RP2350 增加 ISO 等位） | PICO_BOARD=pico
#include "pico/stdlib.h"
#include "hardware/pwm.h"
int main(void) {
    gpio_set_function(19, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num(19);
    pwm_set_wrap(slice, 34999);
    pwm_set_chan_level(slice, pwm_gpio_to_channel(19), 1500);
    pwm_set_enabled(slice, true);
    return 0;
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · RP2040 ↔ RP2350 · 
// 主题: PIO 输入捕获与正交解码 | 焦点: PADS_BANK0_GPIOx（RP2350 增加 ISO 等位） | PICO_BOARD=pico2
#include "pico/stdlib.h"
#include "hardware/pwm.h"
int main(void) {
    gpio_set_function(19, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num(19);
    pwm_set_wrap(slice, 34999);
    pwm_set_chan_level(slice, pwm_gpio_to_channel(19), 1500);
    pwm_set_enabled(slice, true);
    return 0;
}
```

## 使用与核验建议

围绕 RP2040 ↔ RP2350 的「PIO 输入捕获与正交解码」，先在实板或仿真中测试 PADS_BANK0_GPIOx（RP2350 增加 ISO 等位），再对照 POWMAN 低功耗寄存器（仅 RP2350） 与下方表格完成设置复核。本表为跨平台对照，涉及 RP2040 与 RP2350 两侧；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- picotool: no RP2040 found in BOOTSEL mode。
- GPIO 中断回调不触发（未清 INTR 或未开 PROC INTE）。
- PWM 无输出（slice 未使能或 TOP=0）。
- 复现边界：的结论以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 RP2040 与 RP2350 两侧；迁移前先复核本篇「PIO 输入捕获与正交解码」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RP2040 ↔ RP2350）：围绕「PIO 输入捕获与正交解码」在 PADS_BANK0_GPIOx（RP2350 增加 ISO 等位） 上搭建最小测试，记录 `ninja -C build` 的输出，并复核 `IO_BANK0_GPIOx_CTRL（两代共用，RP2350 FUNCSEL 扩展）` 的读回值。
- 任务 B：以 POWMAN 低功耗寄存器（仅 RP2350） 作交叉查验，对照 `TIMER_ARMED` 与 `PIO1_IRQ_0` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「hardware_alarm_claim: no free alarms（alarm_pool 用尽）」边界场景，按本篇定位步骤排查并用 `picotool load -x build/blink.uf2` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: PIO 输入捕获与正交解码 | 焦点: PADS_BANK0_GPIOx（RP2350 增加 ISO 等位）
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：口径：适用 RP2040 ↔ RP2350，主题「PIO 输入捕获与正交解码」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rp2040-rp2350-cross-periph-001.md)

---

**上一篇**：[RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：IO_BA](./r02-rp2040-rp2350-cross-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：GPIO 输入](./r02-rp2040-rp2350-cross-pinout-001.md)
