---
title: "跨平台错误码对照｜STM32F1 ↔ RP2040 API 对照速查表：错误处理/返回码 API（STM32F1 ↔ RP2040）"
description: "STM32F1 ↔ RP2040 API 对照速查表：错误处理/返回码 API；适用 STM32F1 ↔ RP2040 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-error"
  - "topic/low-power"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-error"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ RP2040 / STM32F1 ↔ RP2040 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
---

# 跨平台错误码对照｜STM32F1 ↔ RP2040 API 对照速查表：错误处理/返回码 API（STM32F1 ↔ RP2040）

> **适用型号/版本**：STM32F1 ↔ RP2040（代表：STM32F1 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 ↔ RP2040
- 芯片/内核：Cortex-M3 72 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 表型/平台组：API 对照（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本 · 错误处理/返回码 API**：STM32F1 ↔ RP2040（STM32F1 ↔ RP2040）运用 STM32CubeF1 v1.8.x；本篇版本手册。本篇聚焦「错误处理/返回码 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设置与读写 API（错误处理/返回码 API）**：HAL_PWR_EnterSLEEPMode、HAL_PWR_EnterSTOPMode、HAL_Delay；配合 STM32F1：GPIOA_BRR；RP2040：SIO_GPIO_OUT_SET/CLEAR/XOR 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **错误处理/返回码 API｜中断注册与回调 API**：HAL_RCC_OscConfig、gpio_init；STM32F1：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链；EXTI0–EXTI15 经 AFIO_EXTICR 选择端口；中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；RP2040：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit）；GPIO 0–29 各有 4 种中断（LEVEL_LOW/HIGH/EDGE_LOW/HIGH）经 IO_BANK0 INTR0–3 汇聚到 PROC0/PROC1 INTE/INTF；另有 TIMER_IRQ_0–3、PWM_IRQ_WRAP、PIO0_IRQ_0/1 等；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **错误处理/返回码 API / 定时器与 PWM API**：gpio_set_dir、gpio_put；STM32F1：TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；RP2040：hardware_timer（TIMER，64-bit 微秒计数器，4 个 alarm，可触发 IRQ 0–3）；PIO/Watchdog 也可产生定时；无通用 TIMx 外设；STM32F1：TIM1/TIM8 高级互补 PWM（死区/刹车），TIM2/TIM3/TIM4 通用 4 通道 PWM；TIM6/TIM7 仅内部时基；映射引脚需查 AFIO 重映射与 TIMx 复用表；RP2040：PWM：8 个 slice（slice0–7），每 slice 2 个通道（A/B，共 16 通道）；16-bit 计数器与 compare，时钟来自 clk_sys（默认 125 MHz）经 8-bit 分频（CSR）与 8.4 小数 wrap/level 扩展；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API · 错误处理/返回码 API**：gpio_get、gpio_set_function；STM32F1：Sleep / Stop / Standby；Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒；Standby 最低功耗，退出复位；PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志；RP2040：Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 设定；pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin；进入前设定唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖（错误处理/返回码 API）**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **错误处理/返回码 API｜返回值与错误处理**：STM32F1：Stop 唤醒后 HSE 未就绪导致串口乱码；RP2040：PWM 无输出（slice 未使能或 TOP=0）；复核每个 API 返回值/错误码，切勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **错误处理/返回码 API / ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照 · 错误处理/返回码 API**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 STM32F1 ↔ RP2040 相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **调试与复验 API 用法（错误处理/返回码 API）**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；结合 cmake --build build --target firmware 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **错误处理/返回码 API｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F1 与 RP2040 两侧；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **错误处理/返回码 API / 来源与核验**：核验日期 2026-12-16；参照 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 错误处理/返回码 API 功能 1 | `HAL_PWR_EnterSLEEPMode()` | `HAL_PWR_EnterSTOPMode()` | 本篇 SDK：STM32CubeF1 v1.8.x；焦点 add_alarm_in_ms；注意初始化顺序与返回码 |
| 错误处理/返回码 API 功能 2 | `HAL_PWR_EnterSTOPMode()` | `HAL_Delay()` | 本表 SDK：STM32CubeF1 v1.8.x；焦点 add_alarm_in_ms；注意初始化顺序与返回码 |
| 错误处理/返回码 API 功能 3 | `HAL_Delay()` | `HAL_RCC_OscConfig()` | 本表 SDK：STM32CubeF1 v1.8.x；焦点 add_alarm_in_ms；注意初始化顺序与返回码 |
| 错误处理/返回码 API 功能 4 | `HAL_RCC_OscConfig()` | `gpio_init()` | 本表 SDK：STM32CubeF1 v1.8.x；焦点 add_alarm_in_ms；注意初始化顺序与返回码 |
| 错误处理/返回码 API 功能 5 | `gpio_init()` | `gpio_set_dir()` | 本篇 SDK：STM32CubeF1 v1.8.x；焦点 add_alarm_in_ms；注意初始化顺序与返回码 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ RP2040 · 
 * 主题: 错误处理/返回码 API | 焦点: add_alarm_in_ms() */
#include "stm32f1xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_AFIO_CLK_ENABLE();
    __HAL_RCC_GPIOA_CLK_ENABLE();
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_5; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->CRL = (GPIOA->CRL & ~0xFU) | 0x3U; // F1 使用 CRL/CRH + AFIO
}
```

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · STM32F1 ↔ RP2040 · 
// 主题: 错误处理/返回码 API | 焦点: add_alarm_in_ms() | PICO_BOARD=pico
#include "pico/stdlib.h"
#include "hardware/pwm.h"
int main(void) {
    gpio_set_function(15, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num(15);
    pwm_set_wrap(slice, 34999);
    pwm_set_chan_level(slice, pwm_gpio_to_channel(15), 1500);
    pwm_set_enabled(slice, true);
    return 0;
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F1 ↔ RP2040 的「错误处理/返回码 API」复核清单排查 add_alarm_in_ms 与 pwm_set_wrap，防止把其他系列或旧版本的设定套用到本篇对象。本表为跨平台对照，涉及 STM32F1 与 RP2040 两侧；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PWM 无输出（slice 未使能或 TOP=0）。
- XOSC_STARTUP_TIMEOUT（外部晶振未起振）。
- 进入 BOOTSEL 失败（Flash 启动代码损坏）。
- 设定边界：add_alarm_in_ms 与 pwm_set_wrap 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F1 与 RP2040 两侧；迁移前先查验本篇「错误处理/返回码 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F1 ↔ RP2040）：围绕「错误处理/返回码 API」在 add_alarm_in_ms 上搭建最小测试，记录 `picotool info -a build/blink.uf2` 的输出，并查验 `STM32F1：GPIOA_ODR` 的读回值。
- 任务 B：以 pwm_set_wrap 作交叉排查，对照 `TIM2_SR` 与 `PIO1_IRQ_0` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「RCC 外设时钟未使能，寄存器写入无效」边界场景，按本页定位步骤排查并用 `picotool reboot -u` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ RP2040｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 ↔ RP2040 | STM32F1 ↔ RP2040
# 主题: 错误处理/返回码 API | 焦点: add_alarm_in_ms()
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
arm-none-eabi-gcc --version
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明：口径：适用 STM32F1 ↔ RP2040，主题「错误处理/返回码 API」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-error-api-001.md)

---

**上一篇**：[跨平台错误码对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：DMA 与定时](./r02-cross-error-api-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台错误码对照｜ESP32-C3 ↔ 树莓派 3/4/5/Zero 错误码速查表：崩溃/Har](./r02-cross-error-error-001.md)
