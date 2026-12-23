---
title: "跨平台 API 对照｜STM32G4 ↔ RP2350 移植/验证速查表：从 STM32G4 迁到 RP2350——定时精度与分频迁移（STM32G4 ↔ RP2350）"
description: "STM32G4 ↔ RP2350 移植/验证速查表：定时精度与分频迁移；适用 STM32G4 ↔ RP2350 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/low-power"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 ↔ RP2350 / STM32G4 ↔ RP2350 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# 跨平台 API 对照｜STM32G4 ↔ RP2350 移植/验证速查表：从 STM32G4 迁到 RP2350——定时精度与分频迁移（STM32G4 ↔ RP2350）

> **适用型号/版本**：STM32G4 ↔ RP2350（代表：STM32G4 ↔ RP2350）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G4 ↔ RP2350
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 表型/平台组：移植/复验（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 STM32G4 平台迁到 RP2350 平台）**：目标为 RP2350（STM32G4 ↔ RP2350），目标 SDK 为 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；源平台为 STM32G4（STM32CubeG4 v1.6.x）。本篇围绕「定时精度与分频迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32G4 平台迁到 RP2350 平台｜核心差异总览**：源 GPIO 模型 GPIOA_OTYPER；目标 GPIO 模型 IO_BANK0_GPIOx_INTR0–3；源中断：EXTI 线经 EXTI_EXTICR1–4 选择端口，向量名 EXTI0_IRQn、EXTI1_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；目标中断：TIMER_IRQ_0–3、PWM_IRQ_WRAP_0/1、PIO0–2 IRQ。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32G4 平台迁到 RP2350 平台 / 引脚/封装/电气查验**：源引脚条件 PA1/PA2/PA3（TIM2_CH2/3/4，USART2），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 GPIO2/GPIO3（I2C1/UART0），电平 3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 STM32G4 平台迁到 RP2350 平台**：把源侧 HAL_GPIO_WritePin 改写为目标侧 gpio_set_function，并按 IO_BANK0_GPIOx_INTR0–3 设置方向/上下拉/复用；目标侧 GPIO 0–47 在 RP2350B 上可用
5. **中断与回调改写（从 STM32G4 平台迁到 RP2350 平台）**：源运用 EXTI3，目标运用 PIO0_IRQ_0；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 STM32G4 平台迁到 RP2350 平台｜定时器/PWM/时钟改写**：源定时器 TIM1/TIM8（高级 16-bit）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM15/16/17（通用）；目标定时器 PIO 可作额外精确计时；将源寄存器 TIM1_CCMR1 与目标 TIMER_INTR/INTE/INTF 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 STM32G4 平台迁到 RP2350 平台 / 低功耗/看门狗改写**：源低功耗 Stop 模式保持 SRAM 与寄存器，EXTI/RTC/LPTIM1 唤醒；目标低功耗 pico-sdk powman API；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 STM32G4 平台迁到 RP2350 平台**：目标构建命令 picotool load -x build/blink.uf2；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版）（从 STM32G4 平台迁到 RP2350 平台）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32G4 平台迁到 RP2350 平台｜复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 picotool reboot -u 的构建与烧录记录。
11. **从 STM32G4 平台迁到 RP2350 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 STM32G4 平台迁到 RP2350 平台**：核验日期 2026-12-16；源平台依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；目标平台依据 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG） 与 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_OTYPER | IO_BANK0_GPIOx_INTR0–3 | 按定时精度与分频迁移改写并回归测试；目标 RP2350 |
| 中断与回调 | EXTI3 | PIO0_IRQ_0 | 按定时精度与分频迁移改写并回归测试；目标 RP2350 |
| 定时器/PWM | TIM1_CCMR1 | TIMER_INTR/INTE/INTF | 按定时精度与分频迁移改写并回归复验；目标 RP2350 |
| 低功耗/唤醒 | RCC_APB2ENR | CLOCKS_SLEEP_EN0/1 | 按定时精度与分频迁移改写并回归复验；目标 RP2350 |
| 工具链/烧录 | cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | picotool load -x build/blink.uf2 | 按定时精度与分频迁移改写并回归复验；目标 RP2350 |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 EXTI · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · STM32G4 ↔ RP2350 · 
 * 主题: 定时精度与分频迁移 | 焦点: GPIO10–GPIO13（SPI1/HSTX 复用） */
#include "stm32g4xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_3; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI3_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI3_IRQn);
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x TIMER · RP2350 · STM32G4 ↔ RP2350 · 
// 主题: 定时精度与分频迁移 | 焦点: GPIO10–GPIO13（SPI1/HSTX 复用）
#include "pico/stdlib.h"
#include "hardware/timer.h"
int main(void) {
    gpio_init(13); gpio_set_dir(13, GPIO_OUT);
    uint64_t t0 = time_us_64();
    while (time_us_64() - t0 < 9000) {
        gpio_xor_mask(1u << 13);
        sleep_us(350);
    }
    return 0;
}
```

## 使用与核验建议

处理 STM32G4 ↔ RP2350（STM32G4 ↔ RP2350）的「定时精度与分频迁移」时，把 GPIO10–GPIO13（SPI1/HSTX 复用） 作为入口、GPIO16–GPIO21（PWM/I2C/SPI 常用） 作为交叉复核项，按对照表与代码片段做最小测试。宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）。
- HRTIM 输出无波形（HRTIM_MCR 未使能或输出级未设定）。
- 电气边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 GPIO10–GPIO13（SPI1/HSTX 复用） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G4 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32G4 与 RP2350 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 GPIO10–GPIO13（SPI1/HSTX 复用） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_OTYPER / HAL_GPIO_WritePin 改为目标侧 IO_BANK0_GPIOx_INTR0–3 / gpio_set_function，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI3 到 PIO0_IRQ_0、TIM1_CCMR1 到 TIMER_INTR/INTE/INTF，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 CLOCKS_SLEEP_EN0/1 设定低功耗与唤醒，按 picotool load -x build/blink.uf2 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32G4 ↔ RP2350）：围绕「定时精度与分频迁移」在 GPIO10–GPIO13（SPI1/HSTX 复用） 上搭建最小测试，记录 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` 的输出，并复核 `MSP430 PxDIR/PxOUT/PxIN/PxREN/PxSEL` 的读回值。
- 任务 B：以 GPIO16–GPIO21（PWM/I2C/SPI 常用） 作交叉排查，对照 `POWMAN_AON_TIMER 相关寄存器（按 TRM）` 与 `EXTI15_10` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「IWDG 复位（喂狗超时）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32G4 ↔ RP2350｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32G4 ↔ RP2350 | STM32G4 ↔ RP2350
# 主题: 定时精度与分频迁移 | 焦点: GPIO10–GPIO13（SPI1/HSTX 复用）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify  done'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：本篇围绕「定时精度与分频迁移」整理，焦点 GPIO10–GPIO13（SPI1/HSTX 复用）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-api-porting-010.md)

---

**上一篇**：[跨平台 API 对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁](./r02-cross-api-porting-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照｜STM32G4 ↔ nRF52 移植/验证速查表：从 STM32G4 迁到](./r02-cross-api-porting-010.md)
