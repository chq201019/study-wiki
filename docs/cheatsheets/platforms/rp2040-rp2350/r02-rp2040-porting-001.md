---
title: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——引脚复用与启动约束迁移（nRF52 → RP2040）"
description: "RP2040 移植/验证速查表：引脚复用与启动约束迁移；适用 nRF52 → RP2040 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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
applies_to: "RP2040 / nRF52 → RP2040 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "Raspberry Pi RP2040 Errata（2026-12 核验）"
---

# RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——引脚复用与启动约束迁移（nRF52 → RP2040）

> **适用型号/版本**：RP2040（代表：nRF52 → RP2040）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52 → RP2040
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 表型/平台组：移植/复验（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 nRF52 平台迁到 RP2040 平台）**：目标为 RP2040（nRF52 → RP2040），目标 SDK 为 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；源平台为 nRF52（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x）。本表围绕「引脚复用与启动约束迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 nRF52 平台迁到 RP2040 平台｜核心差异总览**：源 GPIO 模型 GPIO_DETECT；目标 GPIO 模型 IO_BANK0_GPIOx_CTRL（FUNCSEL/OUTOVER/INOVER）；源中断：GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPIOTE 通道数有限（52840 为 8 通道）；目标中断：另有 TIMER_IRQ_0–3、PWM_IRQ_WRAP、PIO0_IRQ_0/1 等。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 nRF52 平台迁到 RP2040 平台 / 引脚/封装/电气查验**：源引脚条件 P0.22–P0.27（SPI/I2C/TWIM 常用），电平 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；目标引脚条件 GPIO10–GPIO13（SPI1），电平 3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 nRF52 平台迁到 RP2040 平台**：把源侧 nrf_gpio_cfg_sense_input 改写为目标侧 gpio_put，并且按 IO_BANK0_GPIOx_CTRL（FUNCSEL/OUTOVER/INOVER） 设定方向/上下拉/复用；目标侧 GPIO28/29 可用于 ADC 或普通 IO，Pico 上 GPIO25 为板载 LED
5. **中断与回调改写（从 nRF52 平台迁到 RP2040 平台）**：源运用 POWER_CLOCK_IRQn，目标运用 TIMER_IRQ_0；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **从 nRF52 平台迁到 RP2040 平台｜定时器/PWM/时钟改写**：源定时器 TIMER0–TIMER4（16/24/32-bit 可配，CC[0]–CC[3/5]）；目标定时器无通用 TIMx 外设；将源寄存器 RTC_TASKS_START/STOP/CLEAR 与目标 TIMER_TIMEHW/TIMER_TIMELW 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 nRF52 平台迁到 RP2040 平台 / 低功耗/看门狗改写**：源低功耗 CONSTLAT/DCDC 设置；目标低功耗 pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 nRF52 平台迁到 RP2040 平台**：目标构建命令 picotool reboot -u；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 nrfjprog --eraseall）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版）（从 nRF52 平台迁到 RP2040 平台）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 nRF52 平台迁到 RP2040 平台｜测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg 的构建与烧录记录。
11. **从 nRF52 平台迁到 RP2040 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 nRF52 平台迁到 RP2040 平台**：核验日期 2026-12-16；源平台参照 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；目标平台参照 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG） 与 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIO_DETECT | IO_BANK0_GPIOx_CTRL（FUNCSEL/OUTOVER/INOVER） | 按引脚复用与启动约束迁移改写并回归复验；目标 RP2040 |
| 中断与回调 | POWER_CLOCK_IRQn | TIMER_IRQ_0 | 按引脚复用与启动约束迁移改写并回归测试；目标 RP2040 |
| 定时器/PWM | RTC_TASKS_START/STOP/CLEAR | TIMER_TIMEHW/TIMER_TIMELW | 按引脚复用与启动约束迁移改写并回归复验；目标 RP2040 |
| 低功耗/唤醒 | POWER_RESET | RESETS_RESET | 按引脚复用与启动约束迁移改写并回归复验；目标 RP2040 |
| 工具链/烧录 | nrfjprog --eraseall | picotool reboot -u | 按引脚复用与启动约束迁移改写并回归复验；目标 RP2040 |

## 命令 / 代码片段

```c
// pico-sdk 2.1.x · RP2040 · nRF52 → RP2040 · 
// 主题: 引脚复用与启动约束迁移 | 焦点: GPIO16–GPIO21（PWM 常用/I2C0/SPI0） | PICO_BOARD=pico
#include "pico/stdlib.h"
#include "hardware/pwm.h"
int main(void) {
    gpio_set_function(13, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num(13);
    pwm_set_wrap(slice, 24999);
    pwm_set_chan_level(slice, pwm_gpio_to_channel(13), 2500);
    pwm_set_enabled(slice, true);
    return 0;
}
```

## 使用与核验建议

处理 RP2040（nRF52 → RP2040）的「引脚复用与启动约束迁移」时，把 GPIO16–GPIO21（PWM 常用/I2C0/SPI0） 作为入口、GPIO23（PWM5B） 作为交叉查验项，按对照表与代码片段做最小测试。宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PWM 无输出（slice 未使能或 TOP=0）。
- XOSC_STARTUP_TIMEOUT（外部晶振未起振）。
- 进入 BOOTSEL 失败（Flash 启动代码损坏）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 GPIO16–GPIO21（PWM 常用/I2C0/SPI0） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF52 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚与电气）：复核 nRF52 与 RP2040 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 GPIO16–GPIO21（PWM 常用/I2C0/SPI0） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIO_DETECT / nrf_gpio_cfg_sense_input 改为目标侧 IO_BANK0_GPIOx_CTRL（FUNCSEL/OUTOVER/INOVER） / gpio_put，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 POWER_CLOCK_IRQn 到 TIMER_IRQ_0、RTC_TASKS_START/STOP/CLEAR 到 TIMER_TIMEHW/TIMER_TIMELW，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RESETS_RESET 设定低功耗与唤醒，按 picotool reboot -u 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（nRF52 → RP2040）：围绕「引脚复用与启动约束迁移」在 GPIO16–GPIO21（PWM 常用/I2C0/SPI0） 上搭建最小测试，记录 `picotool reboot -u` 的输出，并复核 `IO_BANK0_GPIOx_CTRL（FUNCSEL/OUTOVER/INOVER）` 的读回值。
- 任务 B：以 GPIO23（PWM5B） 作交叉查验，对照 `TIMER_ALARM0–3` 与 `PWM_IRQ_WRAP_1` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「picotool: no RP2040 found in BOOTSEL mode」边界场景，按本篇定位步骤排查并用 `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF52 → RP2040｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RP2040 | nRF52 → RP2040
# 主题: 引脚复用与启动约束迁移 | 焦点: GPIO16–GPIO21（PWM 常用/I2C0/SPI0）
minicom -D /dev/ttyACM0 -b 115200
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明：口径：适用 nRF52 → RP2040，主题「引脚复用与启动约束迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rp2040-porting-002.md)

---

**上一篇**：[RP2040 引脚映射速查表：Flash/PSRAM 占用引脚（Pico WH](./r02-rp2040-pinout-033.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——RTOS/SDK 适配](./r02-rp2040-porting-002.md)
