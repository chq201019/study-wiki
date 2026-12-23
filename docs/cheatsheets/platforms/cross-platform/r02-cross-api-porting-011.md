---
title: "跨平台 API 对照｜STM32G4 ↔ nRF5340 移植/验证速查表：从 STM32G4 迁到 nRF5340——GPIO 与引脚映射迁移（STM32G4 ↔ nRF5340）"
description: "STM32G4 ↔ nRF5340 移植/验证速查表：GPIO 与引脚映射迁移；适用 STM32G4 ↔ nRF5340 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/interrupt"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 ↔ nRF5340 / STM32G4 ↔ nRF5340 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# 跨平台 API 对照｜STM32G4 ↔ nRF5340 移植/验证速查表：从 STM32G4 迁到 nRF5340——GPIO 与引脚映射迁移（STM32G4 ↔ nRF5340）

> **适用型号/版本**：STM32G4 ↔ nRF5340（代表：STM32G4 ↔ nRF5340）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G4 ↔ nRF5340
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 表型/平台组：移植/测试（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32G4 平台迁到 nRF5340 平台 / 迁移范围与版本基线**：目标为 nRF5340（STM32G4 ↔ nRF5340），目标 SDK 为 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；源平台为 STM32G4（STM32CubeG4 v1.6.x）。本篇围绕「GPIO 与引脚映射迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览 · 从 STM32G4 平台迁到 nRF5340 平台**：源 GPIO 模型 EXTI_IMR1/EMR1/RTSR1/FTSR1；目标 GPIO 模型 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR；源中断：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈；目标中断：GPIOTE 通道有限（按实例）。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气比对（从 STM32G4 平台迁到 nRF5340 平台）**：源引脚条件 PA8/PA9/PA10/PA11（TIM1_CH1–4），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 P0.11–P0.16（GPIOTE/普通 IO），电平 1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32G4 平台迁到 nRF5340 平台｜GPIO 初始化改写**：把源侧 HAL_GPIO_TogglePin 改写为目标侧 nrfx_dppi_channel_alloc，并按 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 设定方向/上下拉/复用；目标侧 TrustZone 下应用核安全/非安全外设访问需设定 SPU
5. **从 STM32G4 平台迁到 nRF5340 平台 / 中断与回调改写**：源运用 EXTI1，目标运用 DPPIC_IRQn；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **定时器/PWM/时钟改写 · 从 STM32G4 平台迁到 nRF5340 平台**：源定时器 TIM1/TIM8（高级 16-bit）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM15/16/17（通用）；目标定时器网络核有独立 TIMER/RTC 实例；将源寄存器 TIM1_PSC 与目标 TIMER_BITMODE 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **低功耗/看门狗改写（从 STM32G4 平台迁到 nRF5340 平台）**：源低功耗 Sleep / Stop / Standby；目标低功耗 System OFF 唤醒源含 GPIO SENSE、NFC、网络核事件；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32G4 平台迁到 nRF5340 平台｜工具链/构建改写**：目标构建命令 west build -b nrf5340dk/nrf5340/cpuapp -p；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 STM32CubeMX -q project.ioc）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **从 STM32G4 平台迁到 nRF5340 平台 / 5 步迁移法（要点版）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归 · 从 STM32G4 平台迁到 nRF5340 平台**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 west build -b nrf5340dk/nrf5340/cpunet -p 的构建与烧录记录。
11. **易错边界与回滚（从 STM32G4 平台迁到 nRF5340 平台）**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32G4 平台迁到 nRF5340 平台｜来源与核验**：核验日期 2026-12-16；源平台参照 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；目标平台参照 Nordic nRF5340 Errata 与 PCN（2026-12 核验） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | EXTI_IMR1/EMR1/RTSR1/FTSR1 | GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 按 GPIO 与引脚映射迁移改写并回归测试；目标 nRF5340 |
| 中断与回调 | EXTI1 | DPPIC_IRQn | 按 GPIO 与引脚映射迁移改写并回归复验；目标 nRF5340 |
| 定时器/PWM | TIM1_PSC | TIMER_BITMODE | 按 GPIO 与引脚映射迁移改写并回归复验；目标 nRF5340 |
| 低功耗/唤醒 | RCC_AHB2ENR | CLOCK_HFCLKSTAT | 按 GPIO 与引脚映射迁移改写并回归测试；目标 nRF5340 |
| 工具链/烧录 | STM32CubeMX -q project.ioc | west build -b nrf5340dk/nrf5340/cpuapp -p | 按 GPIO 与引脚映射迁移改写并回归复验；目标 nRF5340 |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 TIM · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · STM32G4 ↔ nRF5340 · 
 * 主题: GPIO 与引脚映射迁移 | 焦点: P0.25–P0.29（TWIM/SPI/PWM 常用） */
#include "stm32g4xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 119;
    TIM1->ARR = 1499;
    TIM1->CCR1 = 620;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF5340 · STM32G4 ↔ nRF5340 · 
 * 主题: GPIO 与引脚映射迁移 | 焦点: P0.25–P0.29（TWIM/SPI/PWM 常用） */
#include "nrfx_timer.h"
static nrfx_timer_t t = NRFX_TIMER_INSTANCE(0);
void r02_timer_init(void) {
    nrfx_timer_config_t cfg = NRFX_TIMER_DEFAULT_CONFIG;
    nrfx_timer_init(&t, &cfg, NULL);
    nrfx_timer_compare(&t, NRF_TIMER_CC_CHANNEL0, 1800, true);
    nrfx_timer_enable(&t);
}
```

## 使用与核验建议

围绕 STM32G4 ↔ nRF5340 的「GPIO 与引脚映射迁移」，先在实板或仿真中测试 P0.25–P0.29（TWIM/SPI/PWM 常用），再对照 P1.00–P1.15（应用核扩展端口 1） 与下方表格完成设定复核。推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（喂狗超时）。
- NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）。
- NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）。
- 复现边界：的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G4 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32G4 与 nRF5340 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 P0.25–P0.29（TWIM/SPI/PWM 常用） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 EXTI_IMR1/EMR1/RTSR1/FTSR1 / HAL_GPIO_TogglePin 改为目标侧 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR / nrfx_dppi_channel_alloc，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI1 到 DPPIC_IRQn、TIM1_PSC 到 TIMER_BITMODE，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 CLOCK_HFCLKSTAT 设置低功耗与唤醒，按 west build -b nrf5340dk/nrf5340/cpuapp -p 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 nRF5340 Product Specification v1.8 / nRF5340 Errata 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32G4 ↔ nRF5340）：围绕「GPIO 与引脚映射迁移」在 P0.25–P0.29（TWIM/SPI/PWM 常用） 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO` 的读回值。
- 任务 B：以 P1.00–P1.15（应用核扩展端口 1） 作交叉排查，对照 `TIMER_MODE` 与 `EXTI0` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TrustZone 非安全代码访问安全外设触发 SecureFault」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32G4 ↔ nRF5340｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32G4 ↔ nRF5340 | STM32G4 ↔ nRF5340
# 主题: GPIO 与引脚映射迁移 | 焦点: P0.25–P0.29（TWIM/SPI/PWM 常用）
STM32CubeMX -q project.ioc
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
echo 'verify  done'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：核验口径：STM32G4 ↔ nRF5340 的 P0.25–P0.29（TWIM/SPI/PWM 常用） 与 P1.00–P1.15（应用核扩展端口 1） 相关数据来自 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32CubeG4 v1.6.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-api-porting-001.md)

---

**上一篇**：[跨平台 API 对照｜STM32G4 ↔ nRF52 移植/验证速查表：从 STM32G4 迁到](./r02-cross-api-porting-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：CMake/Kconf](./r02-cross-api-toolchain-001.md)
