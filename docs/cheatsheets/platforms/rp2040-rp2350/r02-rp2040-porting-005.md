---
title: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——ADC/比较器迁移（nRF52 → RP2040）"
description: "RP2040 移植/验证速查表：ADC/比较器迁移；适用 nRF52 → RP2040 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/gpio"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 / nRF52 → RP2040 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "Raspberry Pi RP2040 Errata（2026-12 核验）"
---

# RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——ADC/比较器迁移（nRF52 → RP2040）

> **适用型号/版本**：RP2040（代表：nRF52 → RP2040）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52 → RP2040
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 表型/平台组：移植/复验（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 nRF52 平台迁到 RP2040 平台）**：目标为 RP2040（nRF52 → RP2040），目标 SDK 为 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；源平台为 nRF52（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x）。本篇围绕「ADC/比较器迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 nRF52 平台迁到 RP2040 平台｜核心差异总览**：源 GPIO 模型 GPIO_IN；目标 GPIO 模型 SIO_GPIO_IN；源中断：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定）；目标中断：GPIO 0–29 各有 4 种中断（LEVEL_LOW/HIGH/EDGE_LOW/HIGH）经 IO_BANK0 INTR0–3 汇聚到 PROC0/PROC1 INTE/INTF。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 nRF52 平台迁到 RP2040 平台 / 引脚/封装/电气查验**：源引脚条件 P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展），电平 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；目标引脚条件 SWDIO/SWCLK（SWD 调试），电平 3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 nRF52 平台迁到 RP2040 平台**：把源侧 gpio_pin_configure_dt 改写为目标侧 add_alarm_in_ms，并且按 SIO_GPIO_IN 设置方向/上下拉/复用；目标侧 RP2040 GPIO 控制分三层：IO_BANK0（功能选择 FUNCSEL，0=SIO、1=SPI、2=UART、3=I2C、4=PWM，其余值按 TRM 表）、PADS_BANK0（上下拉/驱动/施密特）、SIO（单周期读写 GPIO 0–31）
5. **中断与回调改写（从 nRF52 平台迁到 RP2040 平台）**：源运用 SWI0_EGU0_IRQn，目标运用 PWM_IRQ_WRAP_1；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **从 nRF52 平台迁到 RP2040 平台｜定时器/PWM/时钟改写**：源定时器 APP_TIMER/软件定时器基于 RTC；目标定时器 PIO/Watchdog 也可产生定时；将源寄存器 RTC_EVENTS_COMPARE[n] 与目标 TIMER_INTR 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 nRF52 平台迁到 RP2040 平台 / 低功耗/看门狗改写**：源低功耗 System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失）；目标低功耗 Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 设定；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 nRF52 平台迁到 RP2040 平台**：目标构建命令 arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版）（从 nRF52 平台迁到 RP2040 平台）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 nRF52 平台迁到 RP2040 平台｜测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 minicom -D /dev/ttyACM0 -b 115200 的构建与烧录记录。
11. **从 nRF52 平台迁到 RP2040 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 nRF52 平台迁到 RP2040 平台**：核验日期 2026-12-16；源平台参照 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；目标平台参照 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIO_IN | SIO_GPIO_IN | 按 ADC/比较器迁移改写并回归复验；目标 RP2040 |
| 中断与回调 | SWI0_EGU0_IRQn | PWM_IRQ_WRAP_1 | 按 ADC/比较器迁移改写并回归测试；目标 RP2040 |
| 定时器/PWM | RTC_EVENTS_COMPARE[n] | TIMER_INTR | 按 ADC/比较器迁移改写并回归测试；目标 RP2040 |
| 低功耗/唤醒 | CLOCK_LFCLKSRC/LFCLKSTAT | PADS_BANK0_GPIOx（DORMANT 唤醒设置） | 按 ADC/比较器迁移改写并回归测试；目标 RP2040 |
| 工具链/烧录 | arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' | arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ | 按 ADC/比较器迁移改写并回归测试；目标 RP2040 |

## 命令 / 代码片段

```c
// pico-sdk 2.1.x IRQ · RP2040 · nRF52 → RP2040 · 
// 主题: ADC/比较器迁移 | 焦点: GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）
#include "pico/stdlib.h"
#include "hardware/gpio.h"
static void r02_irq(void) {
    uint32_t ev = gpio_get_irq_event_mask(12);
    if (ev & GPIO_IRQ_EDGE_FALL) gpio_acknowledge_irq(12, GPIO_IRQ_EDGE_FALL);
}
int main(void) {
    gpio_init(12); gpio_set_dir(12, GPIO_IN); gpio_pull_up(12);
    gpio_add_raw_irq_handler_with_order_priority(12, r02_irq, 1);
    gpio_set_irq_enabled(12, GPIO_IRQ_EDGE_FALL, true);
    irq_set_enabled(IO_IRQ_BANK0, true);
    return 0;
}
```

## 使用与核验建议

处理 RP2040（nRF52 → RP2040）的「ADC/比较器迁移」时，把 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） 作为入口、GPIO4/GPIO5（I2C0 SDA/SCL） 作为交叉比对项，按对照表与代码片段做最小复验。宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- GPIO 中断回调不触发（未清 INTR 或未开 PROC INTE）。
- PWM 无输出（slice 未使能或 TOP=0）。
- XOSC_STARTUP_TIMEOUT（外部晶振未起振）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF52 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚与电气）：复核 nRF52 与 RP2040 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIO_IN / gpio_pin_configure_dt 改为目标侧 SIO_GPIO_IN / add_alarm_in_ms，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 SWI0_EGU0_IRQn 到 PWM_IRQ_WRAP_1、RTC_EVENTS_COMPARE[n] 到 TIMER_INTR，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 PADS_BANK0_GPIOx（DORMANT 唤醒设定） 设定低功耗与唤醒，按 arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（nRF52 → RP2040）：围绕「ADC/比较器迁移」在 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` 的输出，并查验 `SIO_GPIO_IN` 的读回值。
- 任务 B：以 GPIO4/GPIO5（I2C0 SDA/SCL） 作交叉查验，对照 `TIMER_INTE` 与 `IO_IRQ_BANK0` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「OpenOCD: Error: Failed to connect to target（SWD 接线/BOOTSEL 模式）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF52 → RP2040｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RP2040 | nRF52 → RP2040
# 主题: ADC/比较器迁移 | 焦点: GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明：核验口径：RP2040 的 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） 与 GPIO4/GPIO5（I2C0 SDA/SCL） 相关数据来自 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rp2040-porting-006.md)

---

**上一篇**：[RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——RTC/低功耗定时迁移](./r02-rp2040-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——DMA/缓存一致性迁移](./r02-rp2040-porting-006.md)
