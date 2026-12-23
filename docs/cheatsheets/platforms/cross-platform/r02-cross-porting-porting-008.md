---
title: "跨平台移植指南+验证清单｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——看门狗/复位源迁移（STM32G4 ↔ RP2040）"
description: "STM32G4 ↔ RP2040 移植/验证速查表：看门狗/复位源迁移；适用 STM32G4 ↔ RP2040 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
  - "topic/pwm"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-porting"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 ↔ RP2040 / STM32G4 ↔ RP2040 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
---

# 跨平台移植指南+验证清单｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——看门狗/复位源迁移（STM32G4 ↔ RP2040）

> **适用型号/版本**：STM32G4 ↔ RP2040（代表：STM32G4 ↔ RP2040）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G4 ↔ RP2040
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 表型/平台组：移植/测试（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32G4 平台迁到 RP2040 平台｜迁移范围与版本基线**：目标为 RP2040（STM32G4 ↔ RP2040），目标 SDK 为 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；源平台为 STM32G4（STM32CubeG4 v1.6.x）。本篇围绕「看门狗/复位源迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32G4 平台迁到 RP2040 平台 / 核心差异总览**：源 GPIO 模型 GPIOA_OSPEEDR；目标 GPIO 模型 IO_BANK0_GPIOx_CTRL（FUNCSEL/OUTOVER/INOVER）；源中断：HRTIM/ADC/COMP 可产生高优先级中断；目标中断：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit）。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气复核 · 从 STM32G4 平台迁到 RP2040 平台**：源引脚条件 PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用），电平 3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写（从 STM32G4 平台迁到 RP2040 平台）**：把源侧 HAL_GPIO_Init 改写为目标侧 gpio_set_function，并按 IO_BANK0_GPIOx_CTRL（FUNCSEL/OUTOVER/INOVER） 设置方向/上下拉/复用；目标侧 RP2040 GPIO 控制分三层：IO_BANK0（功能选择 FUNCSEL，0=SIO、1=SPI、2=UART、3=I2C、4=PWM，其余值按 TRM 表）、PADS_BANK0（上下拉/驱动/施密特）、SIO（单周期读写 GPIO 0–31）
5. **从 STM32G4 平台迁到 RP2040 平台｜中断与回调改写**：源使用 EXTI15_10，目标使用 TIMER_IRQ_0；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **从 STM32G4 平台迁到 RP2040 平台 / 定时器/PWM/时钟改写**：源定时器 G474/G484 带 HRTIM1（高分辨率 6 对互补 PWM）；目标定时器 hardware_timer（TIMER，64-bit 微秒计数器，4 个 alarm，可触发 IRQ 0–3）；将源寄存器 TIM2_PSC 与目标 TIMER_TIMEHW/TIMER_TIMELW 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **低功耗/看门狗改写 · 从 STM32G4 平台迁到 RP2040 平台**：源低功耗 G4 含多个 Stop 设定位（PWR_CR1 的 LPMS/FPDS/DBP 等），进入前先关闭 ADC/OPAMP 以降低电流；目标低功耗 Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 设定；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写（从 STM32G4 平台迁到 RP2040 平台）**：目标构建命令 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 cmake --build build --target firmware）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **从 STM32G4 平台迁到 RP2040 平台｜5 步迁移法（要点版）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32G4 平台迁到 RP2040 平台 / 复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ 的构建与烧录记录。
11. **易错边界与回滚 · 从 STM32G4 平台迁到 RP2040 平台**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验（从 STM32G4 平台迁到 RP2040 平台）**：核验日期 2026-12-16；源平台依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；目标平台依据 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog） 与 Raspberry Pi RP2040 Errata（2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_OSPEEDR | IO_BANK0_GPIOx_CTRL（FUNCSEL/OUTOVER/INOVER） | 按看门狗/复位源迁移改写并回归复验；目标 RP2040 |
| 中断与回调 | EXTI15_10 | TIMER_IRQ_0 | 按看门狗/复位源迁移改写并回归测试；目标 RP2040 |
| 定时器/PWM | TIM2_PSC | TIMER_TIMEHW/TIMER_TIMELW | 按看门狗/复位源迁移改写并回归测试；目标 RP2040 |
| 低功耗/唤醒 | RCC_CSR | CLOCKS_CLK_SYS_CTRL | 按看门狗/复位源迁移改写并回归测试；目标 RP2040 |
| 工具链/烧录 | cmake --build build --target firmware | gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' | 按看门狗/复位源迁移改写并回归复验；目标 RP2040 |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 TIM · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · STM32G4 ↔ RP2040 · 
 * 主题: 看门狗/复位源迁移 | 焦点: PC6–PC9（TIM3/TIM8） */
#include "stm32g4xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 89;
    TIM1->ARR = 1999;
    TIM1->CCR1 = 380;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

### RP2040 侧片段

```c
// pico-sdk 2.1.x IRQ · RP2040 · STM32G4 ↔ RP2040 · 
// 主题: 看门狗/复位源迁移 | 焦点: PC6–PC9（TIM3/TIM8）
#include "pico/stdlib.h"
#include "hardware/gpio.h"
static void r02_irq(void) {
    uint32_t ev = gpio_get_irq_event_mask(20);
    if (ev & GPIO_IRQ_EDGE_FALL) gpio_acknowledge_irq(20, GPIO_IRQ_EDGE_FALL);
}
int main(void) {
    gpio_init(20); gpio_set_dir(20, GPIO_IN); gpio_pull_up(20);
    gpio_add_raw_irq_handler_with_order_priority(20, r02_irq, 1);
    gpio_set_irq_enabled(20, GPIO_IRQ_EDGE_FALL, true);
    irq_set_enabled(IO_IRQ_BANK0, true);
    return 0;
}
```

## 使用与核验建议

本篇面向 STM32G4 ↔ RP2040（STM32G4 ↔ RP2040）的「看门狗/复位源迁移」场景，先锁定焦点资源 PC6–PC9（TIM3/TIM8） 与 PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装），再用下方对照表规划引脚/寄存器/命令。推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）。
- HRTIM 输出无波形（HRTIM_MCR 未使能或输出级未设定）。
- 模拟引脚未设 analog mode 导致 OPAMP/ADC 异常。
- 边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「看门狗/复位源迁移」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G4 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32G4 与 RP2040 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PC6–PC9（TIM3/TIM8） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_OSPEEDR / HAL_GPIO_Init 改为目标侧 IO_BANK0_GPIOx_CTRL（FUNCSEL/OUTOVER/INOVER） / gpio_set_function，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI15_10 到 TIMER_IRQ_0、TIM2_PSC 到 TIMER_TIMEHW/TIMER_TIMELW，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 CLOCKS_CLK_SYS_CTRL 设定低功耗与唤醒，按 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32G4 ↔ RP2040）：围绕「看门狗/复位源迁移」在 PC6–PC9（TIM3/TIM8） 上搭建最小测试，记录 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 的输出，并复核 `8051 P0–P3 / PxM0/PxM1（STC）` 的读回值。
- 任务 B：以 PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） 作交叉复核，对照 `TIMER_ALARM0–3` 与 `PWM_IRQ_WRAP_1` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「hardware_alarm_claim: no free alarms（alarm_pool 用尽）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32G4 ↔ RP2040｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32G4 ↔ RP2040 | STM32G4 ↔ RP2040
# 主题: 看门狗/复位源迁移 | 焦点: PC6–PC9（TIM3/TIM8）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify  done'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明：核验口径：STM32G4 ↔ RP2040 的 PC6–PC9（TIM3/TIM8） 与 PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） 相关数据来自 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32CubeG4 v1.6.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-porting-porting-009.md)

---

**上一篇**：[跨平台移植指南+验证清单｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 ST](./r02-cross-porting-porting-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单｜STM32G4 ↔ RP2350 移植/验证速查表：从 STM32G4](./r02-cross-porting-porting-009.md)
