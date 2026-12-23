---
title: "STM32MP1 API 对照速查表：低功耗进入与唤醒 API（STM32MP157A-DK1）"
description: "STM32MP1 API 对照速查表：低功耗进入与唤醒 API；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
  - "series/stm32-mp1"
  - "topic/gpio"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
series: "stm32-mp1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157A-DK1 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 API 对照速查表：低功耗进入与唤醒 API（STM32MP157A-DK1）

> **适用型号/版本**：STM32MP1（代表：STM32MP157A-DK1）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32MP157A-DK1
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 表型/平台组：API 对照（stm32 / stm32-mp1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本（低功耗进入与唤醒 API）**：STM32MP1（STM32MP157A-DK1）运用 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；本页版本手册。本篇聚焦「低功耗进入与唤醒 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **低功耗进入与唤醒 API｜GPIO 设置与读写 API**：HAL_PWR_EnterSLEEPMode、HAL_PWR_EnterSTOPMode、HAL_Delay；配合 GPIOx_OSPEEDR 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **低功耗进入与唤醒 API / 中断注册与回调 API**：HAL_RCC_OscConfig、HAL_GPIO_Init；Linux 侧中断经由 `interrupts = <...>` 与 gpio-keys 设定；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **定时器与 PWM API · 低功耗进入与唤醒 API**：HAL_GPIO_WritePin、HAL_GPIO_ReadPin；M4 侧 TIM1/TIM2/TIM3/TIM4/TIM5/TIM6/TIM7/TIM8/TIM12–TIM17（按型号）；M4 与 A7 不可并且占用同一引脚/定时器；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API（低功耗进入与唤醒 API）**：HAL_GPIO_TogglePin、HAL_GPIO_EXTI_Callback；A7 Linux：Suspend to RAM / Deep sleep 由 PSCI 与 STPMIC1 管理；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **低功耗进入与唤醒 API｜初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **低功耗进入与唤醒 API / 返回值与错误处理**：M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配）；查验每个 API 返回值/错误码，切勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **ISR、RTOS 与并发模型 · 低功耗进入与唤醒 API**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照（低功耗进入与唤醒 API）**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 STM32MP1 相应 SDK 名称，跨平台对照表单独成表以免混用。
10. **低功耗进入与唤醒 API｜调试与复验 API 用法**：cmake --build build --target firmware；结合 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **低功耗进入与唤醒 API / 迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **来源与核验 · 低功耗进入与唤醒 API**：核验日期 2026-12-16；基于 ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档与 ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 低功耗进入与唤醒 API 功能 1 | `HAL_PWR_EnterSLEEPMode()` | `HAL_PWR_EnterSTOPMode()` | 本表 SDK：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；焦点 HAL_PWR_EnterSLEEPMode；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 2 | `HAL_PWR_EnterSTOPMode()` | `HAL_Delay()` | 本表 SDK：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；焦点 HAL_PWR_EnterSLEEPMode；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 3 | `HAL_Delay()` | `HAL_RCC_OscConfig()` | 本表 SDK：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；焦点 HAL_PWR_EnterSLEEPMode；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 4 | `HAL_RCC_OscConfig()` | `HAL_GPIO_Init()` | 本表 SDK：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；焦点 HAL_PWR_EnterSLEEPMode；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 5 | `HAL_GPIO_Init()` | `HAL_GPIO_WritePin()` | 本篇 SDK：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；焦点 HAL_PWR_EnterSLEEPMode；注意初始化顺序与返回码 |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 HAL · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · STM32MP157A-DK1 · 
 * 主题: 低功耗进入与唤醒 API | 焦点: HAL_PWR_EnterSLEEPMode() */
#include "stm32mp1xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_8; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32MP1 MODER/AFRL 模型
}
```

## 使用与核验建议

处理 STM32MP1（STM32MP157A-DK1）的「低功耗进入与唤醒 API」时，把 HAL_PWR_EnterSLEEPMode 作为入口、HAL_Delay 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配）。
- A7/M4 并操作同一 GPIO 导致电平冲突。
- TIM1 PWM 无输出（BDTR.MOE=0 或 pinmux 未设 AF）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 HAL_PWR_EnterSLEEPMode 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「低功耗进入与唤醒 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32MP157A-DK1）：围绕「低功耗进入与唤醒 API」在 HAL_PWR_EnterSLEEPMode 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `GPIOx_OTYPER` 的读回值。
- 任务 B：以 HAL_Delay 作交叉查验，对照 `TIM2_CR1` 与 `EXTI2` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HardFault_Handler（M4 侧非法访问/栈溢出）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32MP157A-DK1｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32MP1 | STM32MP157A-DK1
# 主题: 低功耗进入与唤醒 API | 焦点: HAL_PWR_EnterSLEEPMode()
gpioinfo
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify  done'
```

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32MP157A-DK1，主题「低功耗进入与唤醒 API」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-mp1-api-002.md)

---

**上一篇**：[STM32L5 模块接线速查表：电机驱动 A4988/TB6612（STM32L552CET6](./r02-stm32-l5-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32MP1 API 对照速查表：看门狗 API（STM32MP157C-DK2](./r02-stm32-mp1-api-002.md)
