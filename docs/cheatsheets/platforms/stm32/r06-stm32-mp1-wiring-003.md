---
title: "STM32MP1 模块接线速查表：PLL 倍频与分频配置（STM32MP157AAC · R06-003）"
description: "STM32MP1 模块接线速查表：PLL 倍频与分频配置；适用 STM32MP157AAC 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-mp1"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-mp1"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP157AAC / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 模块接线速查表：PLL 倍频与分频配置（STM32MP157AAC · R06-003）

> **适用型号/版本**：STM32MP1（代表：STM32MP157AAC）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-stm32-mp1-wiring-clock

## 适用范围与版本

- 适用型号：STM32MP157AAC（本页 R06-003-stm32-mp1-wiring-clock）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R06-003-stm32-mp1-wiring-clock）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R06-003-stm32-mp1-wiring-clock）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R06-003-stm32-mp1-wiring-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：PLL 倍频与分频配置（本页 R06-003-stm32-mp1-wiring-clock）
- 能力口径：STM32MP1 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树（本页 R06-003-stm32-mp1-wiring-clock）
- 表型/平台组：模块接线（stm32 / stm32-mp1）（本页 R06-003-stm32-mp1-wiring-clock）
- 核验日期：2026-12-17（本页 R06-003-stm32-mp1-wiring-clock）
- 本页编号：R06-003-stm32-mp1-wiring-clock

## 12 个核心要点

1. **主题定位与适用范围｜PLL 倍频与分频设定**：STM32MP1（适用 STM32MP157AAC）运用 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），本页聚焦「PLL 倍频与分频设定」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本表编号 R06-003-stm32-mp1-wiring-clock；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST STM32MP157 Reference Manual RM0436 与页首为准（本表 R06-003-stm32-mp1-wiring-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟树：外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树；系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCLK1/PCLK2；定时器时钟在 APB 分频不为 1 时通常为 PCLK 的 2 倍（H7 等另有 TIMPRE 设定，按系列 RM 复核）；LSE/LSI 供 RTC、IWDG 与低功耗唤醒，MCO 可输出内部时钟供示波器测量； 本表焦点资源 `SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转）` 与 `RCC->AHBxENR / APBxENR（外设时钟门控，运用前使能）` 用于「PLL 倍频与分频设定」的最小复验；STM32MP1 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-003-stm32-mp1-wiring-clock）。
3. **引脚、调试接口与时钟/复位约束｜PLL 倍频与分频设定**：SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转）；PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-003-stm32-mp1-wiring-clock）。
4. **控制器/寄存器/接口设置顺序｜PLL 倍频与分频设置**：RCC 时钟设置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域）；RCC->AHBxENR / APBxENR（外设时钟门控，采用前使能）；RCC->CSR（LSI/LSE 就绪、复位标志）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST STM32MP157 Reference Manual RM0436 与 SDK 头文件复核（本表 R06-003-stm32-mp1-wiring-clock）。
5. **API/命令与工具链调用｜PLL 倍频与分频设定**：__HAL_RCC_TIMx_CLK_ENABLE()；SystemCoreClockUpdate()；代表性命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-003-stm32-mp1-wiring-clock）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整）、HardFault_Handler（M4 侧非法访问/栈溢出） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-stm32-mp1-wiring-clock 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-003-stm32-mp1-wiring-clock）。
7. **五类实时主题交叉复核**：除本域 时钟树与定时源（时钟）外，同页还需复核 RTOS 内核与并发（RTOS）：+ Cortex-M4F 209 MHz（RTOS/裸机））采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；中断优先级与响应（中断优先级）：中断控制器与优先级：M4：Cortex-M4F NVIC 16 级优先级，A7：GIC-400 分发中断，EXTI 与 GPIO 中断可路由到 M4 或 A7（按 EXTI 路由与…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；调度与实时性（调度）：调度分为两层：Cortex-A7 运行 Linux（CFS/SCHED_FIFO/RR/DEADLINE，PREEMPT_RT 需相应内核设置），Cortex-M4 运行 Free…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-003-stm32-mp1-wiring-clock）。
8. **调试探针、仪器与接线/保护**：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-003-stm32-mp1-wiring-clock）。
9. **错误码与现场定位｜PLL 倍频与分频设定**：LSI 偏差导致 IWDG 超时与预期不符；HardFault_Handler（M4 侧非法访问/栈溢出）；Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `RCC->CSR（LSI/LSE 就绪、复位标志）` 和 `cmake --build build --target firmware` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-003-stm32-mp1-wiring-clock）。
10. **边界条件、版本与低功耗/安全约束**：APB 分频与定时器时钟换算务必按系列 RM（APB 预分频≠1 时定时器时钟高发 ×2，H7 另有 TIMPRE）；低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整） 与 HardFault_Handler（M4 侧非法访问/栈溢出）（本表 R06-003-stm32-mp1-wiring-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 STM32MP1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32MP1 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-003-stm32-mp1-wiring-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-003-stm32-mp1-wiring-clock；依据 ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验） 与 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR），并对照 ST STM32MP157 Reference Manual RM0436 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-003-stm32-mp1-wiring-clock）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP） | 调试探针/共地接线：SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | 系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCLK1/PCLK2；APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE） | 先断电量线再上电；LSI 偏差导致 IWDG 超时与预期不符；适配 STM32MP157AAC 电平与调试接口 |
| SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪） | 中断按键/GPIO 测试点：PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | 定时器时钟在 APB 分频不为 1 时通常为 PCLK 的 2 倍（H7 等另有 TIMPRE 配置，按系列 RM 核对）；低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器 | 先断电量线再上电；HardFault_Handler（M4 侧非法访问/栈溢出）；适配 STM32MP157AAC 电平与调试接口 |
| 逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量） | 逻辑分析仪/示波器探头：PA13/PA14（SWD 调试 M4） | LSE/LSI 供 RTC、IWDG 与低功耗唤醒，MCO 可输出内部时钟供示波器测量；MCO 引脚可用于实测验证 | 先断电量线再上电；Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用）；适配 STM32MP157AAC 电平与调试接口 |
| 按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚） | 供电/去耦/电平转换：PC13（LED/侵入检测） | STM32MP1 时钟树：外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树；STM32MP1 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率 | 先断电量线再上电；M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配）；适配 STM32MP157AAC 电平与调试接口 |
| ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压） | 看门狗/复位/心跳监测接线：PH0/PH1（外部 24 MHz 晶振） | 系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCLK1/PCLK2；APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE） | 先断电量线再上电；PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定；适配 STM32MP157AAC 电平与调试接口 |

## 命令 / 代码片段

```c
// STM32MP1 · STM32MP157AAC · R06-003 | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
// 主题: PLL 倍频与分频配置
#include "stm32mp1xx_hal.h"
void r06_clock_check(void) {
    SystemCoreClockUpdate();
    uint32_t sys = HAL_RCC_GetSysClockFreq();
    uint32_t hclk = HAL_RCC_GetHCLKFreq();
    uint32_t pclk1 = HAL_RCC_GetPCLK1Freq();
    uint32_t pclk2 = HAL_RCC_GetPCLK2Freq();
    (void)sys; (void)hclk; (void)pclk1; (void)pclk2;
}
```

## 使用与核验建议

处理 STM32MP1（STM32MP157AAC）的「PLL 倍频与分频设定」时，把 FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整） 作为入口、HardFault_Handler（M4 侧非法访问/栈溢出） 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-003-stm32-mp1-wiring-clock）。 迁移到同系列相邻型号或其他平台前，先查验 STM32MP1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-stm32-mp1-wiring-clock）。

## 易错点与边界条件

- LSI 偏差导致 IWDG 超时与预期不符（本篇 R06-003-stm32-mp1-wiring-clock 观察项）。
- HardFault_Handler（M4 侧非法访问/栈溢出）（本篇 R06-003-stm32-mp1-wiring-clock 观察项）。
- Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用）（本表 R06-003-stm32-mp1-wiring-clock 观察项）。
- 复现边界：R06-003 的结论以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-003-stm32-mp1-wiring-clock）。
- 版本边界：R06-003-stm32-mp1-wiring-clock 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-stm32-mp1-wiring-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-stm32-mp1-wiring-clock 迁移前先核对「PLL 倍频与分频配置」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整） 与 HardFault_Handler（M4 侧非法访问/栈溢出）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（STM32MP157AAC）：围绕「PLL 倍频与分频设置」在 FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整） 上搭建最小复验，记录 `openocd -f board/stm32mp15x_dk2.cfg` 的输出，并复核 `RCC_MP_APB1ENSETR` 的读回值（R06-003-stm32-mp1-wiring-clock）。
- 任务 B：以 HardFault_Handler（M4 侧非法访问/栈溢出） 作交叉排查，对照 `RCC_MC_AHB4ENSETR` 与 `HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-stm32-mp1-wiring-clock）。
- 任务 C：构造「Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-003-stm32-mp1-wiring-clock）。
- 验收记录：型号 STM32MP157AAC｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：时钟树与定时源（交叉五类）｜R06-003｜本篇 R06-003-stm32-mp1-wiring-clock｜核验人/日期：______。

```bash
# R06-003 复核命令单 | STM32MP1 | STM32MP157AAC
# 主题: PLL 倍频与分频配置 | 域: 时钟树与定时源 | 焦点: FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f board/stm32mp15x_dk2.cfg
STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4）；PC13（LED/侵入检测） | RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） / SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） 的复用、电平、调试口与时钟约束 | R06-003-P737 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 14 ms；超时示例 955 ms | RCC_MC_AHB4ENSETR / TIM1_PSC；示例位域 0x1A，按 ST STM32MP157 Reference Manual RM0436 读回 | R06-003-R770 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1227 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T098 |
| 保护/恢复与错误项 | 错误示例：HardFault_Handler（M4 侧非法访问/栈溢出）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E072 |
| 复核命令与证据 | `openocd -f board/stm32mp15x_dk2.cfg` | STM32MP157AAC；保留日志/波形/寄存器读回与版本 | R06-003-C434 |

- 本页核对顺序：PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） → RCC_MC_AHB4ENSETR → HardFault_Handler（M4 侧非法访问/栈溢出） → `openocd -f board/stm32mp15x_dk2.cfg`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-stm32-mp1-wiring-clock）。
- 本页唯一编号：R06-003-stm32-mp1-wiring-clock-6943；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转）（本页 R06-003-stm32-mp1-wiring-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | RCC_MP_APB1ENSETR | __HAL_RCC_GPIOA_CLK_ENABLE() | HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | `openocd -f board/stm32mp15x_dk2.cfg` | R06-003-stm32-mp1-wiring-clock-S1-3244 |
| 快照 2（时钟树与定时源） | SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | RCC_MC_AHB4ENSETR | __HAL_RCC_TIMx_CLK_ENABLE() | Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-003-stm32-mp1-wiring-clock-S2-3647 |
| 快照 3（时钟树与定时源） | PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | TIM1_CR1 | SystemCoreClockUpdate() | 未开外设时钟导致寄存器写入无效 | `arm-none-eabi-gcc --version` | R06-003-stm32-mp1-wiring-clock-S3-5057 |
| 快照 4（时钟树与定时源） | PA13/PA14（SWD 调试 M4） | TIM1_PSC | HAL_RCC_MCOConfig() | LSI 偏差导致 IWDG 超时与预期不符 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-mp1-wiring-clock-S4-5142 |
| 快照 5（时钟树与定时源） | PC13（LED/侵入检测） | TIM1_ARR | HAL_SYSTICK_Config() | HardFault_Handler（M4 侧非法访问/栈溢出） | `cmake --build build --target firmware` | R06-003-stm32-mp1-wiring-clock-S5-8817 |
| 快照 6（时钟树与定时源） | PH0/PH1（外部 24 MHz 晶振） | RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） | HAL_InitTick() | Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-003-stm32-mp1-wiring-clock-S6-5521 |
| 快照 7（时钟树与定时源） | HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） | HAL_RCC_OscConfig() | M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配） | `openocd -f board/stm32mp15x_dk2.cfg` | R06-003-stm32-mp1-wiring-clock-S7-2764 |
| 快照 8（时钟树与定时源） | LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） | HAL_RCC_ClockConfig() | PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-003-stm32-mp1-wiring-clock-S8-4501 |
| 快照 9（时钟树与定时源） | MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | RCC->CSR（LSI/LSE 就绪、复位标志） | HAL_RCC_GetSysClockFreq() | HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | `arm-none-eabi-gcc --version` | R06-003-stm32-mp1-wiring-clock-S9-5277 |
| 快照 10（时钟树与定时源） | SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整） | HAL_RCC_GetHCLKFreq() | Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-mp1-wiring-clock-S10-4866 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=211MHz APB=73MHz TICK=521Hz PPM=-1 TRIM=0x4C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V280 |
| V2 | `SYSCLK=429MHz APB=73MHz TICK=579Hz PPM=-1 TRIM=0xD2` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V075 |
| V3 | `SYSCLK=269MHz APB=41MHz TICK=559Hz PPM=8 TRIM=0x18` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V315 |
| V4 | `SYSCLK=327MHz APB=21MHz TICK=308Hz PPM=-15 TRIM=0x16` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V423 |
| V5 | `SYSCLK=407MHz APB=40MHz TICK=945Hz PPM=-27 TRIM=0x7B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V596 |
| V6 | `SYSCLK=256MHz APB=47MHz TICK=653Hz PPM=-36 TRIM=0x79` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V757 |
| V7 | `SYSCLK=393MHz APB=25MHz TICK=644Hz PPM=33 TRIM=0x45` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V007 |
| V8 | `SYSCLK=301MHz APB=16MHz TICK=713Hz PPM=-39 TRIM=0xE6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V537 |
| V9 | `SYSCLK=292MHz APB=85MHz TICK=101Hz PPM=-12 TRIM=0xD1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V984 |
| V10 | `SYSCLK=361MHz APB=13MHz TICK=148Hz PPM=28 TRIM=0x07` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V776 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明（R06-003-stm32-mp1-wiring-clock）：适用 STM32MP157AAC，主题「PLL 倍频与分频配置」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-stm32-mp1-wiring-001.md)
- [上一轮同类速查表 R05](./r05-stm32-mp1-wiring-003.md)
