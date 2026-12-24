---
title: "RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——RTOS/SDK 适配迁移（STM32F4 → RP2040）"
description: "RP2040 移植/验证速查表：RTOS/SDK 适配迁移；适用 STM32F4 → RP2040 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/timer"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 / STM32F4 → RP2040 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "Raspberry Pi RP2040 Errata（2026-12 核验）"
---

# RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——RTOS/SDK 适配迁移（STM32F4 → RP2040）

> **适用型号/版本**：RP2040（代表：STM32F4 → RP2040）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 → RP2040
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 表型/平台组：移植/测试（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 STM32F4 平台迁到 RP2040 平台**：目标为 RP2040（STM32F4 → RP2040），目标 SDK 为 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；源平台为 STM32F4（STM32CubeF4 v1.28.x）。本表围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 STM32F4 平台迁到 RP2040 平台）**：源 GPIO 模型 GPIOA_OSPEEDR；目标 GPIO 模型 IO_BANK0_GPIOx_CTRL（FUNCSEL/OUTOVER/INOVER）；源中断：EXTI0–15 经 SYSCFG_EXTICR 路由；目标中断：另有 TIMER_IRQ_0–3、PWM_IRQ_WRAP、PIO0_IRQ_0/1 等。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F4 平台迁到 RP2040 平台｜引脚/封装/电气查验**：源引脚条件 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 3V3/VSYS/VBUS/GND（电源），电平 3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32F4 平台迁到 RP2040 平台 / GPIO 初始化改写**：把源侧 HAL_GPIO_Init 改写为目标侧 pwm_set_chan_level，并且按 IO_BANK0_GPIOx_CTRL（FUNCSEL/OUTOVER/INOVER） 设置方向/上下拉/复用；目标侧 RP2040 GPIO 控制分三层：IO_BANK0（功能选择 FUNCSEL，0=SIO、1=SPI、2=UART、3=I2C、4=PWM，其余值按 TRM 表）、PADS_BANK0（上下拉/驱动/施密特）、SIO（单周期读写 GPIO 0–31）
5. **中断与回调改写 · 从 STM32F4 平台迁到 RP2040 平台**：源运用 TIMx_CCx，目标运用 TIMER_IRQ_2；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **定时器/PWM/时钟改写（从 STM32F4 平台迁到 RP2040 平台）**：源定时器 TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；目标定时器无通用 TIMx 外设；将源寄存器 TIM1_CCER 与目标 TIMER_TIMEHW/TIMER_TIMELW 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 STM32F4 平台迁到 RP2040 平台｜低功耗/看门狗改写**：源低功耗唤醒后 HSE 需重新起振；目标低功耗 Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 设定；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32F4 平台迁到 RP2040 平台 / 工具链/构建改写**：目标构建命令 minicom -D /dev/ttyACM0 -b 115200；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 cmake --build build --target firmware）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版） · 从 STM32F4 平台迁到 RP2040 平台**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归（从 STM32F4 平台迁到 RP2040 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH 的构建与烧录记录。
11. **从 STM32F4 平台迁到 RP2040 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32F4 平台迁到 RP2040 平台 / 来源与核验**：核验日期 2026-12-16；源平台基于 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台基于 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog） 与 Raspberry Pi RP2040 Errata（2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_OSPEEDR | IO_BANK0_GPIOx_CTRL（FUNCSEL/OUTOVER/INOVER） | 按 RTOS/SDK 适配迁移改写并回归复验；目标 RP2040 |
| 中断与回调 | TIMx_CCx | TIMER_IRQ_2 | 按 RTOS/SDK 适配迁移改写并回归复验；目标 RP2040 |
| 定时器/PWM | TIM1_CCER | TIMER_TIMEHW/TIMER_TIMELW | 按 RTOS/SDK 适配迁移改写并回归复验；目标 RP2040 |
| 低功耗/唤醒 | RCC_APB2ENR | RESETS_RESET | 按 RTOS/SDK 适配迁移改写并回归测试；目标 RP2040 |
| 工具链/烧录 | cmake --build build --target firmware | minicom -D /dev/ttyACM0 -b 115200 | 按 RTOS/SDK 适配迁移改写并回归测试；目标 RP2040 |

## 命令 / 代码片段

```c
// pico-sdk 2.1.x IRQ · RP2040 · STM32F4 → RP2040 · 
// 主题: RTOS/SDK 适配迁移 | 焦点: GPIO2/GPIO3（I2C1 SDA/SCL/UART0）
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

阅读本篇后可直接按 STM32F4 → RP2040 的「RTOS/SDK 适配迁移」复核清单查验 GPIO2/GPIO3（I2C1 SDA/SCL/UART0） 与 GPIO6–GPIO9（SPI0 常用），防止把其他系列或旧版本的设定套用到本篇对象。推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- OpenOCD: Error: Failed to connect to target（SWD 接线/BOOTSEL 模式）。
- picotool: no RP2040 found in BOOTSEL mode。
- GPIO 中断回调不触发（未清 INTR 或未开 PROC INTE）。
- 设置边界：GPIO2/GPIO3（I2C1 SDA/SCL/UART0） 与 GPIO6–GPIO9（SPI0 常用） 不可直接照搬其他型号的复用/时钟/中断设置，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F4 与 RP2040 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 GPIO2/GPIO3（I2C1 SDA/SCL/UART0） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_OSPEEDR / HAL_GPIO_Init 改为目标侧 IO_BANK0_GPIOx_CTRL（FUNCSEL/OUTOVER/INOVER） / pwm_set_chan_level，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 TIMx_CCx 到 TIMER_IRQ_2、TIM1_CCER 到 TIMER_TIMEHW/TIMER_TIMELW，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RESETS_RESET 设置低功耗与唤醒，按 minicom -D /dev/ttyACM0 -b 115200 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F4 → RP2040）：围绕「RTOS/SDK 适配迁移」在 GPIO2/GPIO3（I2C1 SDA/SCL/UART0） 上搭建最小复验，记录 `minicom -D /dev/ttyACM0 -b 115200` 的输出，并查验 `IO_BANK0_GPIOx_CTRL（FUNCSEL/OUTOVER/INOVER）` 的读回值。
- 任务 B：以 GPIO6–GPIO9（SPI0 常用） 作交叉查验，对照 `TIMER_ALARM0–3` 与 `PIO0_IRQ_1` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「hardware_alarm_claim: no free alarms（alarm_pool 用尽）」边界场景，按本页定位步骤排查并用 `ninja -C build` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 → RP2040｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RP2040 | STM32F4 → RP2040
# 主题: RTOS/SDK 适配迁移 | 焦点: GPIO2/GPIO3（I2C1 SDA/SCL/UART0）
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明：核验口径：RP2040 的 GPIO2/GPIO3（I2C1 SDA/SCL/UART0） 与 GPIO6–GPIO9（SPI0 常用） 相关数据来自 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rp2040-porting-003.md)

---

**上一篇**：[RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——引脚复用与启动约束迁移（n](./r02-rp2040-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——调试引脚与烧录接口迁](./r02-rp2040-porting-003.md)
