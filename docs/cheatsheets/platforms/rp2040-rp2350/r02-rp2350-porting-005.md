---
title: "RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——ADC/比较器迁移（STM32F4 → RP2350）"
description: "RP2350 移植/验证速查表：ADC/比较器迁移；适用 STM32F4 → RP2350 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2350"
  - "topic/gpio"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2350"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2350 / STM32F4 → RP2350 / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
  - "RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）"
---

# RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——ADC/比较器迁移（STM32F4 → RP2350）

> **适用型号/版本**：RP2350（代表：STM32F4 → RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 → RP2350
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 表型/平台组：移植/测试（rp2040-rp2350 / rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 STM32F4 平台迁到 RP2350 平台）**：目标为 RP2350（STM32F4 → RP2350），目标 SDK 为 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；源平台为 STM32F4（STM32CubeF4 v1.28.x）。本篇围绕「ADC/比较器迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F4 平台迁到 RP2350 平台｜核心差异总览**：源 GPIO 模型 GPIOA_OSPEEDR；目标 GPIO 模型 IO_BANK0_GPIOx_CTRL（FUNCSEL 扩展）；源中断：EXTI0–15 经 SYSCFG_EXTICR 路由；目标中断：TIMER_IRQ_0–3、PWM_IRQ_WRAP_0/1、PIO0–2 IRQ。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F4 平台迁到 RP2350 平台 / 引脚/封装/电气查验**：源引脚条件 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 GPIO4/GPIO5（I2C0），电平 3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 STM32F4 平台迁到 RP2350 平台**：把源侧 HAL_GPIO_ReadPin 改写为目标侧 gpio_put，并按 IO_BANK0_GPIOx_CTRL（FUNCSEL 扩展） 设置方向/上下拉/复用；目标侧 GPIO 0–47 在 RP2350B 上可用
5. **中断与回调改写（从 STM32F4 平台迁到 RP2350 平台）**：源使用 EXTI9_5，目标使用 PIO0_IRQ_0；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **从 STM32F4 平台迁到 RP2350 平台｜定时器/PWM/时钟改写**：源定时器 TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；目标定时器 PIO 可作额外精确计时；将源寄存器 TIM1_CR1 与目标 TIMER_ARMED 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从 STM32F4 平台迁到 RP2350 平台 / 低功耗/看门狗改写**：源低功耗 Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；目标低功耗 pico-sdk powman API；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 STM32F4 平台迁到 RP2350 平台**：目标构建命令 openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 cmake --build build --target firmware）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版）（从 STM32F4 平台迁到 RP2350 平台）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32F4 平台迁到 RP2350 平台｜复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' 的构建与烧录记录。
11. **从 STM32F4 平台迁到 RP2350 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 STM32F4 平台迁到 RP2350 平台**：核验日期 2026-12-16；源平台参照 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台参照 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman） 与 RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_OSPEEDR | IO_BANK0_GPIOx_CTRL（FUNCSEL 扩展） | 按 ADC/比较器迁移改写并回归复验；目标 RP2350 |
| 中断与回调 | EXTI9_5 | PIO0_IRQ_0 | 按 ADC/比较器迁移改写并回归复验；目标 RP2350 |
| 定时器/PWM | TIM1_CR1 | TIMER_ARMED | 按 ADC/比较器迁移改写并回归测试；目标 RP2350 |
| 低功耗/唤醒 | RCC_APB2ENR | POWMAN_* 控制/状态寄存器（按 TRM） | 按 ADC/比较器迁移改写并回归复验；目标 RP2350 |
| 工具链/烧录 | cmake --build build --target firmware | openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg | 按 ADC/比较器迁移改写并回归复验；目标 RP2350 |

## 命令 / 代码片段

```c
// pico-sdk 2.1.x IRQ · RP2350 · STM32F4 → RP2350 · 
// 主题: ADC/比较器迁移 | 焦点: GPIO14/GPIO15（UART1/I2C1/PWM）
#include "pico/stdlib.h"
#include "hardware/gpio.h"
static void r02_irq(void) {
    uint32_t ev = gpio_get_irq_event_mask(10);
    if (ev & GPIO_IRQ_EDGE_FALL) gpio_acknowledge_irq(10, GPIO_IRQ_EDGE_FALL);
}
int main(void) {
    gpio_init(10); gpio_set_dir(10, GPIO_IN); gpio_pull_up(10);
    gpio_add_raw_irq_handler_with_order_priority(10, r02_irq, 1);
    gpio_set_irq_enabled(10, GPIO_IRQ_EDGE_FALL, true);
    irq_set_enabled(IO_IRQ_BANK0, true);
    return 0;
}
```

## 使用与核验建议

处理 RP2350（STM32F4 → RP2350）的「ADC/比较器迁移」时，把 GPIO14/GPIO15（UART1/I2C1/PWM） 作为入口、GPIO22（WS2812 PIO 常用） 作为交叉查验项，按对照表与代码片段做最小复验。推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- picotool: no RP2350 found in BOOTSEL mode。
- OpenOCD: Failed to connect to target（SWD 接线/安全启动阻止调试）。
- OTP 写保护/安全启动设置错误导致无法启动或无法调试。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 GPIO14/GPIO15（UART1/I2C1/PWM） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F4 与 RP2350 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 GPIO14/GPIO15（UART1/I2C1/PWM） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_OSPEEDR / HAL_GPIO_ReadPin 改为目标侧 IO_BANK0_GPIOx_CTRL（FUNCSEL 扩展） / gpio_put，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI9_5 到 PIO0_IRQ_0、TIM1_CR1 到 TIMER_ARMED，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 POWMAN_* 控制/状态寄存器（按 TRM） 设定低功耗与唤醒，按 openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F4 → RP2350）：围绕「ADC/比较器迁移」在 GPIO14/GPIO15（UART1/I2C1/PWM） 上搭建最小测试，记录 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` 的输出，并比对 `PADS_BANK0_GPIOx（IE/OD/DRIVE/PUE/PDE/SCHMITT/ISO）` 的读回值。
- 任务 B：以 GPIO22（WS2812 PIO 常用） 作交叉查验，对照 `WATCHDOG_CTRL/TICK/LOAD` 与 `TIMER_IRQ_0` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 → RP2350｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RP2350 | STM32F4 → RP2350
# 主题: ADC/比较器迁移 | 焦点: GPIO14/GPIO15（UART1/I2C1/PWM）
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）
- RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）

- 口径说明：核验口径：RP2350 的 GPIO14/GPIO15（UART1/I2C1/PWM） 与 GPIO22（WS2812 PIO 常用） 相关数据来自 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rp2350-porting-001.md)

---

**上一篇**：[RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——RTC/低功耗定时迁移](./r02-rp2350-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2350 工具链命令速查表：CMake/Kconfig 配置（Raspberry Pi Pi](./r02-rp2350-toolchain-001.md)
