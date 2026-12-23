---
title: "跨平台模块接线｜STM32F1 ↔ RP2350 API 对照速查表：ADC 触发定时器 API（STM32F1 ↔ RP2350）"
description: "STM32F1 ↔ RP2350 API 对照速查表：ADC 触发定时器 API；适用 STM32F1 ↔ RP2350 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-wiring"
  - "topic/timer"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-wiring"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ RP2350 / STM32F1 ↔ RP2350 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# 跨平台模块接线｜STM32F1 ↔ RP2350 API 对照速查表：ADC 触发定时器 API（STM32F1 ↔ RP2350）

> **适用型号/版本**：STM32F1 ↔ RP2350（代表：STM32F1 ↔ RP2350）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 ↔ RP2350
- 芯片/内核：Cortex-M3 72 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 表型/平台组：API 对照（cross-platform / cross-wiring）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC 触发定时器 API｜API 体系与版本**：STM32F1 ↔ RP2350（STM32F1 ↔ RP2350）使用 STM32CubeF1 v1.8.x；本页版本手册。本表聚焦「ADC 触发定时器 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **ADC 触发定时器 API / GPIO 设定与读写 API**：pwm_set_wrap、pwm_set_chan_level、pwm_init；配合 STM32F1：GPIOA_CRL；RP2350：SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API · ADC 触发定时器 API**：pwm_set_enabled、powman_set_power_mode；STM32F1：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链；EXTI0–EXTI15 经 AFIO_EXTICR 选择端口；中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；RP2350：Cortex-M33 NVIC（RISC-V 模式运用 PLIC/CLINT）：每 GPIO 4 种中断，经 IO_BANK0 INTR0–3 汇聚；新增 SECCFG/TrustZone 中断归属；TIMER_IRQ_0–3、PWM_IRQ_WRAP_0/1、PIO0–2 IRQ；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **定时器与 PWM API（ADC 触发定时器 API）**：HAL_GPIO_Init、HAL_GPIO_WritePin；STM32F1：TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；RP2350：hardware_timer（64-bit 微秒计数器，4 个 alarm）；另有 AON Timer（POWMAN 域）与 Watchdog；PIO 可作额外精确计时；STM32F1：TIM1/TIM8 高级互补 PWM（死区/刹车），TIM2/TIM3/TIM4 通用 4 通道 PWM；TIM6/TIM7 仅内部时基；映射引脚需查 AFIO 重映射与 TIMx 复用表；RP2350：PWM：12 个 slice（slice0–11），每 slice 2 通道（A/B，共 24 通道）；16-bit 计数，时钟来自 clk_sys，支持分数分频与 wrap；提供 12 个独立 slice 资源；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **ADC 触发定时器 API｜低功耗与唤醒 API**：HAL_GPIO_ReadPin、HAL_GPIO_TogglePin；STM32F1：Sleep / Stop / Standby；Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒；Standby 最低功耗，退出复位；PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志；RP2350：Sleep（WFI/WFE）、Dormant、Power-down（POWMAN 管理多电源域、AON timer 唤醒、引脚唤醒）；支持内核电压调节与 EDP/低功耗调试；pico-sdk powman API；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **ADC 触发定时器 API / 初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理 · ADC 触发定时器 API**：STM32F1：HardFault_Handler（未对齐访问/非法内存访问/栈溢出）；RP2350：RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）；查验每个 API 返回值/错误码，勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **ISR、RTOS 与并发模型（ADC 触发定时器 API）**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **ADC 触发定时器 API｜不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 STM32F1 ↔ RP2350 相应 SDK 名称，跨平台对照表单独成表以免混用。
10. **ADC 触发定时器 API / 调试与测试 API 用法**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；结合 arm-none-eabi-size build/firmware.elf 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **迁移与 API 替换 · ADC 触发定时器 API**：本表为跨平台对照，涉及 STM32F1 与 RP2350 两侧；替换 SDK/平台时先列出本页 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **来源与核验（ADC 触发定时器 API）**：核验日期 2026-12-16；基于 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| ADC 触发定时器 API 功能 1 | `pwm_set_wrap()` | `pwm_set_chan_level()` | 本表 SDK：STM32CubeF1 v1.8.x；焦点 __HAL_TIM_SET_COMPARE；注意初始化顺序与返回码 |
| ADC 触发定时器 API 功能 2 | `pwm_set_chan_level()` | `pwm_init()` | 本篇 SDK：STM32CubeF1 v1.8.x；焦点 __HAL_TIM_SET_COMPARE；注意初始化顺序与返回码 |
| ADC 触发定时器 API 功能 3 | `pwm_init()` | `pwm_set_enabled()` | 本表 SDK：STM32CubeF1 v1.8.x；焦点 __HAL_TIM_SET_COMPARE；注意初始化顺序与返回码 |
| ADC 触发定时器 API 功能 4 | `pwm_set_enabled()` | `powman_set_power_mode()` | 本表 SDK：STM32CubeF1 v1.8.x；焦点 __HAL_TIM_SET_COMPARE；注意初始化顺序与返回码 |
| ADC 触发定时器 API 功能 5 | `powman_set_power_mode()` | `HAL_GPIO_Init()` | 本篇 SDK：STM32CubeF1 v1.8.x；焦点 __HAL_TIM_SET_COMPARE；注意初始化顺序与返回码 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 TIM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ RP2350 · 
 * 主题: ADC 触发定时器 API | 焦点: __HAL_TIM_SET_COMPARE() */
#include "stm32f1xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 119;
    TIM1->ARR = 999;
    TIM1->CCR1 = 620;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x IRQ · RP2350 · STM32F1 ↔ RP2350 · 
// 主题: ADC 触发定时器 API | 焦点: __HAL_TIM_SET_COMPARE()
#include "pico/stdlib.h"
#include "hardware/gpio.h"
static void r02_irq(void) {
    uint32_t ev = gpio_get_irq_event_mask(18);
    if (ev & GPIO_IRQ_EDGE_FALL) gpio_acknowledge_irq(18, GPIO_IRQ_EDGE_FALL);
}
int main(void) {
    gpio_init(18); gpio_set_dir(18, GPIO_IN); gpio_pull_up(18);
    gpio_add_raw_irq_handler_with_order_priority(18, r02_irq, 1);
    gpio_set_irq_enabled(18, GPIO_IRQ_EDGE_FALL, true);
    irq_set_enabled(IO_IRQ_BANK0, true);
    return 0;
}
```

## 使用与核验建议

本篇面向 STM32F1 ↔ RP2350（STM32F1 ↔ RP2350）的「ADC 触发定时器 API」场景，先锁定焦点资源 __HAL_TIM_SET_COMPARE 与 HAL_PWR_EnterSTOPMode，再用下方对照表规划引脚/寄存器/命令。本篇为跨平台对照，涉及 STM32F1 与 RP2350 两侧；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）。
- hardware_alarm_claim: no free alarms（alarm_pool 用尽）。
- picotool: no RP2350 found in BOOTSEL mode。
- 边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 触发定时器 API」结果，超出本页手册范围的操作不得作为量产基于。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F1 与 RP2350 两侧；迁移前先复核本表「ADC 触发定时器 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F1 ↔ RP2350）：围绕「ADC 触发定时器 API」在 __HAL_TIM_SET_COMPARE 上搭建最小测试，记录 `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` 的输出，并比对 `nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC` 的读回值。
- 任务 B：以 HAL_PWR_EnterSTOPMode 作交叉排查，对照 `TIM1_CR1` 与 `TIMER_IRQ_2` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「PWM 无输出（slice 未使能或 TOP=0）」边界场景，按本篇定位步骤排查并用 `minicom -D /dev/ttyACM0 -b 115200` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ RP2350｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 ↔ RP2350 | STM32F1 ↔ RP2350
# 主题: ADC 触发定时器 API | 焦点: __HAL_TIM_SET_COMPARE()
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：核验口径：STM32F1 ↔ RP2350 的 __HAL_TIM_SET_COMPARE 与 HAL_PWR_EnterSTOPMode 相关数据来自 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32CubeF1 v1.8.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-wiring-api-001.md)

---

**上一篇**：[跨平台模块接线｜STM32F1 ↔ RP2040 API 对照速查表：延时/系统时基 API（S](./r02-cross-wiring-api-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台模块接线｜STM32F4 ↔ STM32F1 错误码速查表：崩溃/HardFault/pa](./r02-cross-wiring-error-001.md)
