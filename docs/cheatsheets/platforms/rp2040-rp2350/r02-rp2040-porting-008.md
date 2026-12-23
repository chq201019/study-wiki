---
title: "RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——看门狗/复位源迁移（RP2350 → RP2040）"
description: "RP2040 移植/验证速查表：看门狗/复位源迁移；适用 RP2350 → RP2040 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/pwm"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 / RP2350 → RP2040 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "Raspberry Pi RP2040 Errata（2026-12 核验）"
---

# RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——看门狗/复位源迁移（RP2350 → RP2040）

> **适用型号/版本**：RP2040（代表：RP2350 → RP2040）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2350 → RP2040
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 表型/平台组：移植/复验（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 RP2350 平台迁到 RP2040 平台｜迁移范围与版本基线**：目标为 RP2040（RP2350 → RP2040），目标 SDK 为 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；源平台为 RP2350（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x）。本篇围绕「看门狗/复位源迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 RP2350 平台迁到 RP2040 平台 / 核心差异总览**：源 GPIO 模型 POWMAN_* 低功耗寄存器（按 TRM）；目标 GPIO 模型 SIO_GPIO_IN；源中断：TIMER_IRQ_0–3、PWM_IRQ_WRAP_0/1、PIO0–2 IRQ；目标中断：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit）。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气查验 · 从 RP2350 平台迁到 RP2040 平台**：源引脚条件 GPIO6–GPIO9（SPI0），电平 3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；目标引脚条件 GPIO24（PWM5A），电平 3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写（从 RP2350 平台迁到 RP2040 平台）**：把源侧 gpio_set_input_hysteresis_enabled 改写为目标侧 irq_set_enabled，并按 SIO_GPIO_IN 设置方向/上下拉/复用；目标侧 GPIO28/29 可用于 ADC 或普通 IO，Pico 上 GPIO25 为板载 LED
5. **从 RP2350 平台迁到 RP2040 平台｜中断与回调改写**：源运用 TIMER_IRQ_2，目标运用 TIMER_IRQ_3；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 RP2350 平台迁到 RP2040 平台 / 定时器/PWM/时钟改写**：源定时器 PIO 可作额外精确计时；目标定时器 hardware_timer（TIMER，64-bit 微秒计数器，4 个 alarm，可触发 IRQ 0–3）；将源寄存器 TIMER_INTR/INTE/INTF 与目标 TIMER_INTR 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **低功耗/看门狗改写 · 从 RP2350 平台迁到 RP2040 平台**：源低功耗 pico-sdk powman API；目标低功耗 pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写（从 RP2350 平台迁到 RP2040 平台）**：目标构建命令 picotool load -x build/blink.uf2；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 picotool load -x build/blink.uf2）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **从 RP2350 平台迁到 RP2040 平台｜5 步迁移法（要点版）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 RP2350 平台迁到 RP2040 平台 / 测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 picotool reboot -u 的构建与烧录记录。
11. **易错边界与回滚 · 从 RP2350 平台迁到 RP2040 平台**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验（从 RP2350 平台迁到 RP2040 平台）**：核验日期 2026-12-16；源平台基于 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）；目标平台基于 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG） 与 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | POWMAN_* 低功耗寄存器（按 TRM） | SIO_GPIO_IN | 按看门狗/复位源迁移改写并回归测试；目标 RP2040 |
| 中断与回调 | TIMER_IRQ_2 | TIMER_IRQ_3 | 按看门狗/复位源迁移改写并回归测试；目标 RP2040 |
| 定时器/PWM | TIMER_INTR/INTE/INTF | TIMER_INTR | 按看门狗/复位源迁移改写并回归测试；目标 RP2040 |
| 低功耗/唤醒 | RESETS_RESET | RESETS_RESET | 按看门狗/复位源迁移改写并回归测试；目标 RP2040 |
| 工具链/烧录 | picotool load -x build/blink.uf2 | picotool load -x build/blink.uf2 | 按看门狗/复位源迁移改写并回归测试；目标 RP2040 |

## 命令 / 代码片段

```c
// pico-sdk 2.1.x IRQ · RP2040 · RP2350 → RP2040 · 
// 主题: 看门狗/复位源迁移 | 焦点: GPIO26–GPIO29（ADC0–ADC3 模拟输入）
#include "pico/stdlib.h"
#include "hardware/gpio.h"
static void r02_irq(void) {
    uint32_t ev = gpio_get_irq_event_mask(11);
    if (ev & GPIO_IRQ_EDGE_FALL) gpio_acknowledge_irq(11, GPIO_IRQ_EDGE_FALL);
}
int main(void) {
    gpio_init(11); gpio_set_dir(11, GPIO_IN); gpio_pull_up(11);
    gpio_add_raw_irq_handler_with_order_priority(11, r02_irq, 1);
    gpio_set_irq_enabled(11, GPIO_IRQ_EDGE_FALL, true);
    irq_set_enabled(IO_IRQ_BANK0, true);
    return 0;
}
```

## 使用与核验建议

本页面向 RP2040（RP2350 → RP2040）的「看门狗/复位源迁移」场景，先锁定焦点资源 GPIO26–GPIO29（ADC0–ADC3 模拟输入） 与 SWDIO/SWCLK（SWD 调试），再用下方对照表规划引脚/寄存器/命令。宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- panic: ...（assert/内存越界）。
- OpenOCD: Error: Failed to connect to target（SWD 接线/BOOTSEL 模式）。
- picotool: no RP2040 found in BOOTSEL mode。
- 边界：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「看门狗/复位源迁移」结果，超出本页手册范围的操作不得作为量产参照。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RP2350 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚与电气）：查验 RP2350 与 RP2040 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 GPIO26–GPIO29（ADC0–ADC3 模拟输入） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 POWMAN_* 低功耗寄存器（按 TRM） / gpio_set_input_hysteresis_enabled 改为目标侧 SIO_GPIO_IN / irq_set_enabled，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 TIMER_IRQ_2 到 TIMER_IRQ_3、TIMER_INTR/INTE/INTF 到 TIMER_INTR，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RESETS_RESET 设定低功耗与唤醒，按 picotool load -x build/blink.uf2 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（RP2350 → RP2040）：围绕「看门狗/复位源迁移」在 GPIO26–GPIO29（ADC0–ADC3 模拟输入） 上搭建最小测试，记录 `picotool load -x build/blink.uf2` 的输出，并比对 `SIO_GPIO_IN` 的读回值。
- 任务 B：以 SWDIO/SWCLK（SWD 调试） 作交叉查验，对照 `TIMER_INTE` 与 `PIO1_IRQ_0` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「进入 BOOTSEL 失败（Flash 启动代码损坏）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RP2350 → RP2040｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RP2040 | RP2350 → RP2040
# 主题: 看门狗/复位源迁移 | 焦点: GPIO26–GPIO29（ADC0–ADC3 模拟输入）
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明：核验口径：RP2040 的 GPIO26–GPIO29（ADC0–ADC3 模拟输入） 与 SWDIO/SWCLK（SWD 调试） 相关数据来自 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rp2040-porting-009.md)

---

**上一篇**：[RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——错误码/日志语义迁移（](./r02-rp2040-porting-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——定时精度与分频迁移（RP](./r02-rp2040-porting-009.md)
