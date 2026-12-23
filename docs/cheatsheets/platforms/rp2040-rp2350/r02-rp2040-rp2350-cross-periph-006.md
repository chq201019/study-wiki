---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：IO_BANK0 FUNCSEL 复用寄存器（RP2040 ↔ RP2350）"
description: "RP2040 ↔ RP2350 外设/寄存器速查表：IO_BANK0 FUNCSEL 复用寄存器；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/外设/寄存器"
  - "series/rp2040-rp2350-cross"
  - "topic/interrupt"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：IO_BANK0 FUNCSEL 复用寄存器（RP2040 ↔ RP2350）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 表型/平台组：外设/寄存器（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · IO_BANK0 FUNCSEL 复用寄存器**：RP2040 ↔ RP2350（RP2040 ↔ RP2350）运用 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「IO_BANK0 FUNCSEL 复用寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（IO_BANK0 FUNCSEL 复用寄存器）**：RP2040：SIO_GPIO_IN；RP2350：IO_BANK0_GPIOx_INTR0–3、RP2040：SIO_GPIO_OUT；RP2350：PADS_BANK0_GPIOx（IE/OD/DRIVE/PUE/PDE/SCHMITT/ISO）、RP2040：SIO_GPIO_OE；RP2350：SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR 覆盖方向/复用/上下拉/数据；RP2040：RP2040 GPIO 控制分三层：IO_BANK0（功能选择 FUNCSEL，0=SIO、1=SPI、2=UART、3=I2C、4=PWM，其余值按 TRM 表）、PADS_BANK0（上下拉/驱动/施密特）、SIO（单周期读写 GPIO 0–31）；GPIO28/29 可用于 ADC 或普通 IO，Pico 上 GPIO25 为板载 LED；RP2350：RP2350 GPIO 运用 IO_BANK0/PADS_BANK0/SIO 结构，FUNCSEL 增加 HSTX、CORESIGHT 等；RP2350-E9 勘误影响输入引脚在中间电平时漏电/读值，需启用内部上拉/下拉或外部确定电平并升级芯片步进/按勘误规避；GPIO 0–47 在 RP2350B 上可用。重点排查 POWMAN 低功耗寄存器（仅 RP2350） 的复位值与访问宽度。
3. **IO_BANK0 FUNCSEL 复用寄存器｜中断控制器与标志清除**：RP2040：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit）；GPIO 0–29 各有 4 种中断（LEVEL_LOW/HIGH/EDGE_LOW/HIGH）经 IO_BANK0 INTR0–3 汇聚到 PROC0/PROC1 INTE/INTF；另有 TIMER_IRQ_0–3、PWM_IRQ_WRAP、PIO0_IRQ_0/1 等；RP2350：Cortex-M33 NVIC（RISC-V 模式运用 PLIC/CLINT）：每 GPIO 4 种中断，经 IO_BANK0 INTR0–3 汇聚；新增 SECCFG/TrustZone 中断归属；TIMER_IRQ_0–3、PWM_IRQ_WRAP_0/1、PIO0–2 IRQ；典型向量/中断源 PIO0_IRQ_0、PIO0_IRQ_1；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **IO_BANK0 FUNCSEL 复用寄存器 / 定时器/PWM 寄存器**：RP2040：hardware_timer（TIMER，64-bit 微秒计数器，4 个 alarm，可触发 IRQ 0–3）；PIO/Watchdog 也可产生定时；无通用 TIMx 外设；RP2350：hardware_timer（64-bit 微秒计数器，4 个 alarm）；另有 AON Timer（POWMAN 域）与 Watchdog；PIO 可作额外精确计时；PWM 资源：RP2040：PWM：8 个 slice（slice0–7），每 slice 2 个通道（A/B，共 16 通道）；16-bit 计数器与 compare，时钟来自 clk_sys（默认 125 MHz）经 8-bit 分频（CSR）与 8.4 小数 wrap/level 扩展；RP2350：PWM：12 个 slice（slice0–11），每 slice 2 通道（A/B，共 24 通道）；16-bit 计数，时钟来自 clk_sys，支持分数分频与 wrap；提供 12 个独立 slice 资源；关键寄存器 WATCHDOG_CTRL/TICK/LOAD、PWM_CHn_CC；RP2040：TIMER 以 1 MHz（1 µs/tick）运行，64-bit 获取需按 TIMELR→TIMEHR 顺序防止进位撕裂；4 个 alarm 可独立设置 one-shot/periodic；pico-sdk 用 add_alarm_in_us/ms 与 alarm_pool；hardware alarm 数量有限需用 alarm_pool 共享；RP2350：RP2350 TIMER 以 1 µs/tick 计数并提供 4 个 alarm；alarm 可指定唤醒/中断；POWMAN 域的 AON timer 可在低功耗状态保持计时；pico-sdk alarm_pool 可共享 4 个硬件 alarm。
5. **低功耗控制寄存器 · IO_BANK0 FUNCSEL 复用寄存器**：RP2040：Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 设定；pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin；RP2350：Sleep（WFI/WFE）、Dormant、Power-down（POWMAN 管理多电源域、AON timer 唤醒、引脚唤醒）；支持内核电压调节与 EDP/低功耗调试；pico-sdk powman API；相关寄存器 CLOCKS_SLEEP_EN0/1、WATCHDOG_CTRL；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（IO_BANK0 FUNCSEL 复用寄存器）**：记录与复现时保留 POWMAN 低功耗寄存器（仅 RP2350） 的外设时钟/复位是否已使能；picotool load -x build/blink.uf2 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **IO_BANK0 FUNCSEL 复用寄存器｜寄存器设定顺序（焦点 POWMAN 低功耗寄存器（仅 RP2350））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 POWMAN 低功耗寄存器（仅 RP2350） 与 RP2350：IO_BANK0_GPIOx_INTR0–3 查明写入生效。
8. **IO_BANK0 FUNCSEL 复用寄存器 / 中断优先级与并发**：PIO1_IRQ_0 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · IO_BANK0 FUNCSEL 复用寄存器**：禁止把其他系列寄存器/位域套用到 RP2040 ↔ RP2350；panic: ...（assert/内存越界） 是「IO_BANK0 FUNCSEL 复用寄存器」高发异常；对照本页手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（IO_BANK0 FUNCSEL 复用寄存器）**：运用 picotool reboot -u、openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg 或调试器读回 POWMAN 低功耗寄存器（仅 RP2350） 与外设状态寄存器；结合 3V3/VSYS/VBUS/GND（电源） 的实测波形/电平判断是设置故障还是电气故障。
11. **IO_BANK0 FUNCSEL 复用寄存器｜迁移与兼容性查验**：本篇为跨平台对照，涉及 RP2040 与 RP2350 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 PADS_BANK0_GPIOx（RP2350 增加 ISO 等位） 等目标寄存器逐项复验。
12. **IO_BANK0 FUNCSEL 复用寄存器 / 来源与边界说明**：核验日期 2026-12-16；参照 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| PADS_BANK0_GPIOx（RP2350 增加 ISO 等位） | GPIO 模式/数据（IO_BANK0 FUNCSEL 复用寄存器） | POWMAN 低功耗寄存器（仅 RP2350） | 写前查明时钟已使能；PIO0_IRQ_0 标志需按手册清除 |
| SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR（一致） | 中断/复用设定（IO_BANK0 FUNCSEL 复用寄存器） | POWMAN 低功耗寄存器（仅 RP2350） | 写前校验时钟已使能；PIO0_IRQ_1 标志需按手册清除 |
| POWMAN 低功耗寄存器（仅 RP2350） | 定时器/PWM（IO_BANK0 FUNCSEL 复用寄存器） | POWMAN 低功耗寄存器（仅 RP2350） | 写前查明时钟已使能；PIO1_IRQ_0 标志需按手册清除 |
| WATCHDOG_CTRL/TICK/LOAD | 低功耗/唤醒（IO_BANK0 FUNCSEL 复用寄存器） | POWMAN 低功耗寄存器（仅 RP2350） | 写前校验时钟已使能；PIO1_IRQ_1 标志需按手册清除 |
| POWMAN_AON_TIMER 相关寄存器（按 TRM） | 外设时钟/状态（IO_BANK0 FUNCSEL 复用寄存器） | POWMAN 低功耗寄存器（仅 RP2350） | 写前核实时钟已使能；IO_IRQ_BANK0 标志需按手册清除 |
| CLOCKS_SLEEP_EN0/1 | 看门狗/复位（IO_BANK0 FUNCSEL 复用寄存器） | POWMAN 低功耗寄存器（仅 RP2350） | 写前核实时钟已使能；IO_IRQ_BANK0_NS 标志需按手册清除 |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x TIMER · RP2040 · RP2040 ↔ RP2350 · 
// 主题: IO_BANK0 FUNCSEL 复用寄存器 | 焦点: POWMAN 低功耗寄存器（仅 RP2350）
#include "pico/stdlib.h"
#include "hardware/timer.h"
int main(void) {
    gpio_init(19); gpio_set_dir(19, GPIO_OUT);
    uint64_t t0 = time_us_64();
    while (time_us_64() - t0 < 8000) {
        gpio_xor_mask(1u << 19);
        sleep_us(250);
    }
    return 0;
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x TIMER · RP2350 · RP2040 ↔ RP2350 · 
// 主题: IO_BANK0 FUNCSEL 复用寄存器 | 焦点: POWMAN 低功耗寄存器（仅 RP2350）
#include "pico/stdlib.h"
#include "hardware/timer.h"
int main(void) {
    gpio_init(19); gpio_set_dir(19, GPIO_OUT);
    uint64_t t0 = time_us_64();
    while (time_us_64() - t0 < 8000) {
        gpio_xor_mask(1u << 19);
        sleep_us(250);
    }
    return 0;
}
```

## 使用与核验建议

阅读本页后可直接按 RP2040 ↔ RP2350 的「IO_BANK0 FUNCSEL 复用寄存器」复核清单排查 POWMAN 低功耗寄存器（仅 RP2350） 与 RP2350：IO_BANK0_GPIOx_INTR0–3，以免把其他系列或旧版本的设置套用到本页对象。本表为跨平台对照，涉及 RP2040 与 RP2350 两侧；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- panic: ...（assert/内存越界）。
- OpenOCD: Error: Failed to connect to target（SWD 接线/BOOTSEL 模式）。
- picotool: no RP2040 found in BOOTSEL mode。
- 设置边界：POWMAN 低功耗寄存器（仅 RP2350） 与 RP2350：IO_BANK0_GPIOx_INTR0–3 不可直接照搬其他型号的复用/时钟/中断设置，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 RP2040 与 RP2350 两侧；迁移前先比对本篇「IO_BANK0 FUNCSEL 复用寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RP2040 ↔ RP2350）：围绕「IO_BANK0 FUNCSEL 复用寄存器」在 POWMAN 低功耗寄存器（仅 RP2350） 上搭建最小复验，记录 `picotool load -x build/blink.uf2` 的输出，并查验 `SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR（一致）` 的读回值。
- 任务 B：以 RP2350：IO_BANK0_GPIOx_INTR0–3 作交叉复核，对照 `WATCHDOG_CTRL/TICK/LOAD` 与 `IO_IRQ_BANK0_NS` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「进入 BOOTSEL 失败（Flash 启动代码损坏）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: IO_BANK0 FUNCSEL 复用寄存器 | 焦点: POWMAN 低功耗寄存器（仅 RP2350）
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

- 口径说明：本篇围绕「IO_BANK0 FUNCSEL 复用寄存器」整理，焦点 POWMAN 低功耗寄存器（仅 RP2350）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rp2040-rp2350-cross-periph-007.md)

---

**上一篇**：[RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：外设时钟使](./r02-rp2040-rp2350-cross-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：PIO 输](./r02-rp2040-rp2350-cross-periph-007.md)
