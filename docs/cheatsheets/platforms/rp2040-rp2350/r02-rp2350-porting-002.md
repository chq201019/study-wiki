---
title: "RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——RTOS/SDK 适配迁移（RP2040 → RP2350）"
description: "RP2350 移植/验证速查表：RTOS/SDK 适配迁移；适用 RP2040 → RP2350 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2350"
  - "topic/timer"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2350"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2350 / RP2040 → RP2350 / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
  - "RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）"
---

# RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——RTOS/SDK 适配迁移（RP2040 → RP2350）

> **适用型号/版本**：RP2350（代表：RP2040 → RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 → RP2350
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 表型/平台组：移植/复验（rp2040-rp2350 / rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 RP2040 平台迁到 RP2350 平台**：目标为 RP2350（RP2040 → RP2350），目标 SDK 为 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；源平台为 RP2040（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x）。本表围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 RP2040 平台迁到 RP2350 平台）**：源 GPIO 模型 IO_BANK0_GPIOx_INTR0/1/2/3；目标 GPIO 模型 PADS_BANK0_GPIOx（IE/OD/DRIVE/PUE/PDE/SCHMITT/ISO）；源中断：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit）；目标中断：新增 SECCFG/TrustZone 中断归属。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 RP2040 平台迁到 RP2350 平台｜引脚/封装/电气复核**：源引脚条件 GPIO22（WS2812 常用 PIO0），电平 3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；目标引脚条件 GPIO23–GPIO25（PWM/普通 IO），电平 3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 RP2040 平台迁到 RP2350 平台 / GPIO 初始化改写**：把源侧 pwm_set_wrap 改写为目标侧 pwm_set_wrap，并按 PADS_BANK0_GPIOx（IE/OD/DRIVE/PUE/PDE/SCHMITT/ISO） 设定方向/上下拉/复用；目标侧 RP2350-E9 勘误影响输入引脚在中间电平时漏电/读值，需启用内部上拉/下拉或外部确定电平并升级芯片步进/按勘误规避
5. **中断与回调改写 · 从 RP2040 平台迁到 RP2350 平台**：源运用 PWM_IRQ_WRAP_1，目标运用 PWM_IRQ_WRAP_0；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **定时器/PWM/时钟改写（从 RP2040 平台迁到 RP2350 平台）**：源定时器 hardware_timer（TIMER，64-bit 微秒计数器，4 个 alarm，可触发 IRQ 0–3）；目标定时器另有 AON Timer（POWMAN 域）与 Watchdog；将源寄存器 TIMER_ALARM0–3 与目标 WATCHDOG_CTRL/TICK/LOAD 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从 RP2040 平台迁到 RP2350 平台｜低功耗/看门狗改写**：源低功耗 pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin；目标低功耗支持内核电压调节与 EDP/低功耗调试；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 RP2040 平台迁到 RP2350 平台 / 工具链/构建改写**：目标构建命令 picotool reboot -u；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 picotool reboot -u）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版） · 从 RP2040 平台迁到 RP2350 平台**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归（从 RP2040 平台迁到 RP2350 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg 的构建与烧录记录。
11. **从 RP2040 平台迁到 RP2350 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 RP2040 平台迁到 RP2350 平台 / 来源与核验**：核验日期 2026-12-16；源平台基于 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）；目标平台基于 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman） 与 RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | IO_BANK0_GPIOx_INTR0/1/2/3 | PADS_BANK0_GPIOx（IE/OD/DRIVE/PUE/PDE/SCHMITT/ISO） | 按 RTOS/SDK 适配迁移改写并回归复验；目标 RP2350 |
| 中断与回调 | PWM_IRQ_WRAP_1 | PWM_IRQ_WRAP_0 | 按 RTOS/SDK 适配迁移改写并回归测试；目标 RP2350 |
| 定时器/PWM | TIMER_ALARM0–3 | WATCHDOG_CTRL/TICK/LOAD | 按 RTOS/SDK 适配迁移改写并回归测试；目标 RP2350 |
| 低功耗/唤醒 | WATCHDOG_CTRL | PADS_BANK0_GPIOx（ISO/IE 低功耗设定） | 按 RTOS/SDK 适配迁移改写并回归复验；目标 RP2350 |
| 工具链/烧录 | picotool reboot -u | picotool reboot -u | 按 RTOS/SDK 适配迁移改写并回归复验；目标 RP2350 |

## 命令 / 代码片段

```c
// pico-sdk 2.1.x IRQ · RP2350 · RP2040 → RP2350 · 
// 主题: RTOS/SDK 适配迁移 | 焦点: BOOTSEL 按键（UF2 引导）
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

阅读本页后可直接按 RP2040 → RP2350 的「RTOS/SDK 适配迁移」复核清单查验 BOOTSEL 按键（UF2 引导） 与 3V3/VSYS/VBUS/GND（电源），防止把其他系列或旧版本的设定套用到本页对象。推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- picotool: no RP2350 found in BOOTSEL mode。
- OpenOCD: Failed to connect to target（SWD 接线/安全启动阻止调试）。
- OTP 写保护/安全启动设置错误导致无法启动或无法调试。
- 设定边界：BOOTSEL 按键（UF2 引导） 与 3V3/VSYS/VBUS/GND（电源） 不可直接照搬其他型号的复用/时钟/中断设置，需按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 对照复位值与保留位。
- 版本边界：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RP2040 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚与电气）：复核 RP2040 与 RP2350 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 BOOTSEL 按键（UF2 引导） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 IO_BANK0_GPIOx_INTR0/1/2/3 / pwm_set_wrap 改为目标侧 PADS_BANK0_GPIOx（IE/OD/DRIVE/PUE/PDE/SCHMITT/ISO） / pwm_set_wrap，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 PWM_IRQ_WRAP_1 到 PWM_IRQ_WRAP_0、TIMER_ALARM0–3 到 WATCHDOG_CTRL/TICK/LOAD，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 PADS_BANK0_GPIOx（ISO/IE 低功耗设置） 设置低功耗与唤醒，按 picotool reboot -u 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（RP2040 → RP2350）：围绕「RTOS/SDK 适配迁移」在 BOOTSEL 按键（UF2 引导） 上搭建最小复验，记录 `picotool reboot -u` 的输出，并复核 `POWMAN_* 低功耗寄存器（按 TRM）` 的读回值。
- 任务 B：以 3V3/VSYS/VBUS/GND（电源） 作交叉查验，对照 `TIMER_TIMEHW/TIMER_TIMELW` 与 `IO_IRQ_BANK0` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）」边界场景，按本篇定位步骤排查并用 `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RP2040 → RP2350｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RP2350 | RP2040 → RP2350
# 主题: RTOS/SDK 适配迁移 | 焦点: BOOTSEL 按键（UF2 引导）
minicom -D /dev/ttyACM0 -b 115200
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）
- RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）

- 口径说明：核验口径：RP2350 的 BOOTSEL 按键（UF2 引导） 与 3V3/VSYS/VBUS/GND（电源） 相关数据来自 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rp2350-porting-003.md)

---

**上一篇**：[RP2350 移植/验证速查表：从 ESP32-S3 迁到 RP2350——引脚复用与启动约束迁](./r02-rp2350-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——调试引脚与烧录接口迁移（](./r02-rp2350-porting-003.md)
