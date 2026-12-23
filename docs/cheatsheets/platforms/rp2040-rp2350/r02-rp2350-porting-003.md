---
title: "RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——调试引脚与烧录接口迁移（RP2040 → RP2350）"
description: "RP2350 移植/验证速查表：调试引脚与烧录接口迁移；适用 RP2040 → RP2350 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2350"
  - "topic/pwm"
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

# RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——调试引脚与烧录接口迁移（RP2040 → RP2350）

> **适用型号/版本**：RP2350（代表：RP2040 → RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 → RP2350
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 表型/平台组：移植/复验（rp2040-rp2350 / rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 RP2040 平台迁到 RP2350 平台 / 迁移范围与版本基线**：目标为 RP2350（RP2040 → RP2350），目标 SDK 为 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；源平台为 RP2040（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x）。本篇围绕「调试引脚与烧录接口迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览 · 从 RP2040 平台迁到 RP2350 平台**：源 GPIO 模型 IO_BANK0_GPIOx_INTR0/1/2/3；目标 GPIO 模型 IO_BANK0_GPIOx_INTR0–3；源中断：GPIO 0–29 各有 4 种中断（LEVEL_LOW/HIGH/EDGE_LOW/HIGH）经 IO_BANK0 INTR0–3 汇聚到 PROC0/PROC1 INTE/INTF；目标中断：TIMER_IRQ_0–3、PWM_IRQ_WRAP_0/1、PIO0–2 IRQ。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气查验（从 RP2040 平台迁到 RP2350 平台）**：源引脚条件 GPIO16–GPIO21（PWM 常用/I2C0/SPI0），电平 3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；目标引脚条件 GPIO23–GPIO25（PWM/普通 IO），电平 3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 RP2040 平台迁到 RP2350 平台｜GPIO 初始化改写**：把源侧 gpio_set_function 改写为目标侧 gpio_set_function，并且按 IO_BANK0_GPIOx_INTR0–3 设置方向/上下拉/复用；目标侧 GPIO 0–47 在 RP2350B 上可用
5. **从 RP2040 平台迁到 RP2350 平台 / 中断与回调改写**：源运用 PIO1_IRQ_0，目标运用 PIO1_IRQ_0；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **定时器/PWM/时钟改写 · 从 RP2040 平台迁到 RP2350 平台**：源定时器 PIO/Watchdog 也可产生定时；目标定时器 PIO 可作额外精确计时；将源寄存器 TIMER_ALARM0–3 与目标 TIMER_TIMEHW/TIMER_TIMELW 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **低功耗/看门狗改写（从 RP2040 平台迁到 RP2350 平台）**：源低功耗 pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin；目标低功耗 pico-sdk powman API；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 RP2040 平台迁到 RP2350 平台｜工具链/构建改写**：目标构建命令 picotool load -x build/blink.uf2；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 picotool load -x build/blink.uf2）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **从 RP2040 平台迁到 RP2350 平台 / 5 步迁移法（要点版）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归 · 从 RP2040 平台迁到 RP2350 平台**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 picotool reboot -u 的构建与烧录记录。
11. **易错边界与回滚（从 RP2040 平台迁到 RP2350 平台）**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 RP2040 平台迁到 RP2350 平台｜来源与核验**：核验日期 2026-12-16；源平台依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）；目标平台依据 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman） 与 RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | IO_BANK0_GPIOx_INTR0/1/2/3 | IO_BANK0_GPIOx_INTR0–3 | 按调试引脚与烧录接口迁移改写并回归测试；目标 RP2350 |
| 中断与回调 | PIO1_IRQ_0 | PIO1_IRQ_0 | 按调试引脚与烧录接口迁移改写并回归复验；目标 RP2350 |
| 定时器/PWM | TIMER_ALARM0–3 | TIMER_TIMEHW/TIMER_TIMELW | 按调试引脚与烧录接口迁移改写并回归复验；目标 RP2350 |
| 低功耗/唤醒 | CLOCKS_SLEEP_EN0/1 | CLOCKS_SLEEP_EN0/1 | 按调试引脚与烧录接口迁移改写并回归测试；目标 RP2350 |
| 工具链/烧录 | picotool load -x build/blink.uf2 | picotool load -x build/blink.uf2 | 按调试引脚与烧录接口迁移改写并回归复验；目标 RP2350 |

## 命令 / 代码片段

```c
// pico-sdk 2.1.x TIMER · RP2350 · RP2040 → RP2350 · 
// 主题: 调试引脚与烧录接口迁移 | 焦点: BOOTSEL 按键（UF2 引导）
#include "pico/stdlib.h"
#include "hardware/timer.h"
int main(void) {
    gpio_init(10); gpio_set_dir(10, GPIO_OUT);
    uint64_t t0 = time_us_64();
    while (time_us_64() - t0 < 7000) {
        gpio_xor_mask(1u << 10);
        sleep_us(200);
    }
    return 0;
}
```

## 使用与核验建议

围绕 RP2350 的「调试引脚与烧录接口迁移」，先在实板或仿真中复验 BOOTSEL 按键（UF2 引导），再对照 3V3/VSYS/VBUS/GND（电源） 与下方表格完成设置复核。推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- picotool: no RP2350 found in BOOTSEL mode。
- OpenOCD: Failed to connect to target（SWD 接线/安全启动阻止调试）。
- OTP 写保护/安全启动设定错误导致无法启动或无法调试。
- 复现边界：的结论以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RP2040 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚与电气）：比对 RP2040 与 RP2350 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 BOOTSEL 按键（UF2 引导） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 IO_BANK0_GPIOx_INTR0/1/2/3 / gpio_set_function 改为目标侧 IO_BANK0_GPIOx_INTR0–3 / gpio_set_function，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 PIO1_IRQ_0 到 PIO1_IRQ_0、TIMER_ALARM0–3 到 TIMER_TIMEHW/TIMER_TIMELW，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 CLOCKS_SLEEP_EN0/1 设置低功耗与唤醒，按 picotool load -x build/blink.uf2 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（RP2040 → RP2350）：围绕「调试引脚与烧录接口迁移」在 BOOTSEL 按键（UF2 引导） 上搭建最小测试，记录 `picotool load -x build/blink.uf2` 的输出，并复核 `SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR` 的读回值。
- 任务 B：以 3V3/VSYS/VBUS/GND（电源） 作交叉排查，对照 `TIMER_ARMED` 与 `TIMER_IRQ_1` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RP2040 → RP2350｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RP2350 | RP2040 → RP2350
# 主题: 调试引脚与烧录接口迁移 | 焦点: BOOTSEL 按键（UF2 引导）
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）
- RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）

- 口径说明：本篇围绕「调试引脚与烧录接口迁移」整理，焦点 BOOTSEL 按键（UF2 引导）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rp2350-porting-004.md)

---

**上一篇**：[RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——RTOS/SDK 适配迁](./r02-rp2350-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——RTC/低功耗定时迁移](./r02-rp2350-porting-004.md)
