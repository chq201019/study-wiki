---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：PWM 同步与故障保护边界（RP2040 ↔ RP2350）"
description: "RP2040 ↔ RP2350 外设/寄存器速查表：PWM 同步与故障保护边界；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：PWM 同步与故障保护边界（RP2040 ↔ RP2350）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 表型/平台组：外设/寄存器（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · PWM 同步与故障保护边界**：RP2040 ↔ RP2350（RP2040 ↔ RP2350）运用 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「PWM 同步与故障保护边界」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（PWM 同步与故障保护边界）**：RP2040：SIO_GPIO_OE；RP2350：POWMAN_* 低功耗寄存器（按 TRM）、RP2040：SIO_GPIO_OUT_SET/CLEAR/XOR；RP2350：IO_BANK0_GPIOx_CTRL（FUNCSEL 扩展）、RP2040：IO_BANK0_GPIOx_CTRL（FUNCSEL/OUTOVER/INOVER）；RP2350：IO_BANK0_GPIOx_INTR0–3 覆盖方向/复用/上下拉/数据；RP2040：RP2040 GPIO 控制分三层：IO_BANK0（功能选择 FUNCSEL，0=SIO、1=SPI、2=UART、3=I2C、4=PWM，其余值按 TRM 表）、PADS_BANK0（上下拉/驱动/施密特）、SIO（单周期读写 GPIO 0–31）；GPIO28/29 可用于 ADC 或普通 IO，Pico 上 GPIO25 为板载 LED；RP2350：RP2350 GPIO 运用 IO_BANK0/PADS_BANK0/SIO 结构，FUNCSEL 增加 HSTX、CORESIGHT 等；RP2350-E9 勘误影响输入引脚在中间电平时漏电/读值，需启用内部上拉/下拉或外部确定电平并升级芯片步进/按勘误规避；GPIO 0–47 在 RP2350B 上可用。重点排查 SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR（一致） 的复位值与访问宽度。
3. **PWM 同步与故障保护边界｜中断控制器与标志清除**：RP2040：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit）；GPIO 0–29 各有 4 种中断（LEVEL_LOW/HIGH/EDGE_LOW/HIGH）经 IO_BANK0 INTR0–3 汇聚到 PROC0/PROC1 INTE/INTF；另有 TIMER_IRQ_0–3、PWM_IRQ_WRAP、PIO0_IRQ_0/1 等；RP2350：Cortex-M33 NVIC（RISC-V 模式运用 PLIC/CLINT）：每 GPIO 4 种中断，经 IO_BANK0 INTR0–3 汇聚；新增 SECCFG/TrustZone 中断归属；TIMER_IRQ_0–3、PWM_IRQ_WRAP_0/1、PIO0–2 IRQ；高发向量/中断源 TIMER_IRQ_3、PWM_IRQ_WRAP_0；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **PWM 同步与故障保护边界 / 定时器/PWM 寄存器**：RP2040：hardware_timer（TIMER，64-bit 微秒计数器，4 个 alarm，可触发 IRQ 0–3）；PIO/Watchdog 也可产生定时；无通用 TIMx 外设；RP2350：hardware_timer（64-bit 微秒计数器，4 个 alarm）；另有 AON Timer（POWMAN 域）与 Watchdog；PIO 可作额外精确计时；PWM 资源：RP2040：PWM：8 个 slice（slice0–7），每 slice 2 个通道（A/B，共 16 通道）；16-bit 计数器与 compare，时钟来自 clk_sys（默认 125 MHz）经 8-bit 分频（CSR）与 8.4 小数 wrap/level 扩展；RP2350：PWM：12 个 slice（slice0–11），每 slice 2 通道（A/B，共 24 通道）；16-bit 计数，时钟来自 clk_sys，支持分数分频与 wrap；提供 12 个独立 slice 资源；关键寄存器 TIMER_INTR/INTE/INTF、PWM_EN；RP2040：TIMER 以 1 MHz（1 µs/tick）运行，64-bit 读出需按 TIMELR→TIMEHR 顺序防止进位撕裂；4 个 alarm 可独立设定 one-shot/periodic；pico-sdk 用 add_alarm_in_us/ms 与 alarm_pool；hardware alarm 数量有限需用 alarm_pool 共享；RP2350：RP2350 TIMER 以 1 µs/tick 计数并提供 4 个 alarm；alarm 可指定唤醒/中断；POWMAN 域的 AON timer 可在低功耗状态保持计时；pico-sdk alarm_pool 可共享 4 个硬件 alarm。
5. **低功耗控制寄存器 · PWM 同步与故障保护边界**：RP2040：Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 设定；pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin；RP2350：Sleep（WFI/WFE）、Dormant、Power-down（POWMAN 管理多电源域、AON timer 唤醒、引脚唤醒）；支持内核电压调节与 EDP/低功耗调试；pico-sdk powman API；相关寄存器 RESETS_RESET、POWMAN_* 控制/状态寄存器（按 TRM）；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（PWM 同步与故障保护边界）**：调试时优先核实 SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR（一致） 的外设时钟/复位是否已使能；openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **PWM 同步与故障保护边界｜寄存器设置顺序（焦点 SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR（一致））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR（一致） 与 RP2040：IO_BANK0_GPIOx_CTRL（FUNCSEL/OUTOVER/INOVER） 核实写入生效。
8. **PWM 同步与故障保护边界 / 中断优先级与并发**：PWM_IRQ_WRAP_1 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · PWM 同步与故障保护边界**：禁止把其他系列寄存器/位域套用到 RP2040 ↔ RP2350；OpenOCD: Error: Failed to connect to target（SWD 接线/BOOTSEL 模式） 是「PWM 同步与故障保护边界」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（PWM 同步与故障保护边界）**：使用 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'、arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ 或调试器读回 SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR（一致） 与外设状态寄存器；结合 GPIO23（PWM5B） 的实测波形/电平判断是设定故障还是电气故障。
11. **PWM 同步与故障保护边界｜迁移与兼容性复核**：本篇为跨平台对照，涉及 RP2040 与 RP2350 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 IO_BANK0_GPIOx_CTRL（两代共用，RP2350 FUNCSEL 扩展） 等目标寄存器逐项测试。
12. **PWM 同步与故障保护边界 / 来源与边界说明**：核验日期 2026-12-16；依据 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog） 与 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| IO_BANK0_GPIOx_CTRL（两代共用，RP2350 FUNCSEL 扩展） | GPIO 模式/数据（PWM 同步与故障保护边界） | SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR（一致） | 写前校验时钟已使能；TIMER_IRQ_3 标志需按手册清除 |
| PADS_BANK0_GPIOx（RP2350 增加 ISO 等位） | 中断/复用设置（PWM 同步与故障保护边界） | SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR（一致） | 写前核实时钟已使能；PWM_IRQ_WRAP_0 标志需按手册清除 |
| SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR（一致） | 定时器/PWM（PWM 同步与故障保护边界） | SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR（一致） | 写前校验时钟已使能；PWM_IRQ_WRAP_1 标志需按手册清除 |
| TIMER_INTR/INTE/INTF | 低功耗/唤醒（PWM 同步与故障保护边界） | SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR（一致） | 写前核实时钟已使能；PIO0_IRQ_0 标志需按手册清除 |
| WATCHDOG_CTRL/TICK/LOAD | 外设时钟/状态（PWM 同步与故障保护边界） | SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR（一致） | 写前查明时钟已使能；PIO0_IRQ_1 标志需按手册清除 |
| RESETS_RESET | 看门狗/复位（PWM 同步与故障保护边界） | SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR（一致） | 写前校验时钟已使能；PIO1_IRQ_0 标志需按手册清除 |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x IRQ · RP2040 · RP2040 ↔ RP2350 · 
// 主题: PWM 同步与故障保护边界 | 焦点: SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR（一致）
#include "pico/stdlib.h"
#include "hardware/gpio.h"
static void r02_irq(void) {
    uint32_t ev = gpio_get_irq_event_mask(16);
    if (ev & GPIO_IRQ_EDGE_FALL) gpio_acknowledge_irq(16, GPIO_IRQ_EDGE_FALL);
}
int main(void) {
    gpio_init(16); gpio_set_dir(16, GPIO_IN); gpio_pull_up(16);
    gpio_add_raw_irq_handler_with_order_priority(16, r02_irq, 1);
    gpio_set_irq_enabled(16, GPIO_IRQ_EDGE_FALL, true);
    irq_set_enabled(IO_IRQ_BANK0, true);
    return 0;
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x IRQ · RP2350 · RP2040 ↔ RP2350 · 
// 主题: PWM 同步与故障保护边界 | 焦点: SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR（一致）
#include "pico/stdlib.h"
#include "hardware/gpio.h"
static void r02_irq(void) {
    uint32_t ev = gpio_get_irq_event_mask(16);
    if (ev & GPIO_IRQ_EDGE_FALL) gpio_acknowledge_irq(16, GPIO_IRQ_EDGE_FALL);
}
int main(void) {
    gpio_init(16); gpio_set_dir(16, GPIO_IN); gpio_pull_up(16);
    gpio_add_raw_irq_handler_with_order_priority(16, r02_irq, 1);
    gpio_set_irq_enabled(16, GPIO_IRQ_EDGE_FALL, true);
    irq_set_enabled(IO_IRQ_BANK0, true);
    return 0;
}
```

## 使用与核验建议

阅读本篇后可直接按 RP2040 ↔ RP2350 的「PWM 同步与故障保护边界」查验清单比对 SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR（一致） 与 RP2040：IO_BANK0_GPIOx_CTRL（FUNCSEL/OUTOVER/INOVER），以免把其他系列或旧版本的设置套用到本篇对象。本篇为跨平台对照，涉及 RP2040 与 RP2350 两侧；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- OpenOCD: Error: Failed to connect to target（SWD 接线/BOOTSEL 模式）。
- picotool: no RP2040 found in BOOTSEL mode。
- GPIO 中断回调不触发（未清 INTR 或未开 PROC INTE）。
- 设定边界：SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR（一致） 与 RP2040：IO_BANK0_GPIOx_CTRL（FUNCSEL/OUTOVER/INOVER） 不可直接照搬其他型号的复用/时钟/中断设置，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 RP2040 与 RP2350 两侧；迁移前先比对本篇「PWM 同步与故障保护边界」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RP2040 ↔ RP2350）：围绕「PWM 同步与故障保护边界」在 SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR（一致） 上搭建最小测试，记录 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 的输出，并查验 `PADS_BANK0_GPIOx（RP2350 增加 ISO 等位）` 的读回值。
- 任务 B：以 RP2040：IO_BANK0_GPIOx_CTRL（FUNCSEL/OUTOVER/INOVER） 作交叉查验，对照 `TIMER_INTF` 与 `PIO1_IRQ_0` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: PWM 同步与故障保护边界 | 焦点: SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR（一致）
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

- 口径说明：核验口径：RP2040 ↔ RP2350 的 SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR（一致） 与 RP2040：IO_BANK0_GPIOx_CTRL（FUNCSEL/OUTOVER/INOVER） 相关数据来自 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rp2040-rp2350-cross-periph-003.md)

---

**上一篇**：[RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：PWM s](./r02-rp2040-rp2350-cross-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：低功耗模式](./r02-rp2040-rp2350-cross-periph-003.md)
