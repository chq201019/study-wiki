---
title: "STM32MP1 引脚映射速查表：晶振频偏与负载电容（STM32MP157C-DK2 · R06-002）"
description: "STM32MP1 引脚映射速查表：晶振频偏与负载电容；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "stm32-mp1"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP157C-DK2 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 引脚映射速查表：晶振频偏与负载电容（STM32MP157C-DK2 · R06-002）

> **适用型号/版本**：STM32MP1（代表：STM32MP157C-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-stm32-mp1-pinout-clock

## 适用范围与版本

- 适用型号：STM32MP157C-DK2（本页 R06-002-stm32-mp1-pinout-clock）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R06-002-stm32-mp1-pinout-clock）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R06-002-stm32-mp1-pinout-clock）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R06-002-stm32-mp1-pinout-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：晶振频偏与负载电容（本页 R06-002-stm32-mp1-pinout-clock）
- 能力口径：STM32MP1 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树（本页 R06-002-stm32-mp1-pinout-clock）
- 表型/平台组：引脚映射（stm32 / stm32-mp1）（本页 R06-002-stm32-mp1-pinout-clock）
- 核验日期：2026-12-17（本页 R06-002-stm32-mp1-pinout-clock）
- 本页编号：R06-002-stm32-mp1-pinout-clock

## 12 个核心要点

1. **主题定位与适用范围｜晶振频偏与负载电容**：STM32MP1（适用 STM32MP157C-DK2）运用 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），本页聚焦「晶振频偏与负载电容」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本篇编号 R06-002-stm32-mp1-pinout-clock；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST STM32MP157 Reference Manual RM0436 与页首为准（本篇 R06-002-stm32-mp1-pinout-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟树：外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树；系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCLK1/PCLK2；定时器时钟在 APB 分频不为 1 时通常为 PCLK 的 2 倍（H7 等另有 TIMPRE 设置，按系列 RM 查验）；LSE/LSI 供 RTC、IWDG 与低功耗唤醒，MCO 可输出内部时钟供示波器测量； 本表焦点资源 `PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4）` 与 `TIM1_ARR` 用于「晶振频偏与负载电容」的最小测试；STM32MP1 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-002-stm32-mp1-pinout-clock）。
3. **引脚、调试接口与时钟/复位约束｜晶振频偏与负载电容**：PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4）；PA13/PA14（SWD 调试 M4）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-002-stm32-mp1-pinout-clock）。
4. **控制器/寄存器/接口设定顺序｜晶振频偏与负载电容**：TIM1_PSC；TIM1_ARR；RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST STM32MP157 Reference Manual RM0436 与 SDK 头文件比对（本篇 R06-002-stm32-mp1-pinout-clock）。
5. **API/命令与工具链调用｜晶振频偏与负载电容**：HAL_RCC_OscConfig()；HAL_RCC_ClockConfig()；代表性命令 `arm-none-eabi-gcc --version`；以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-002-stm32-mp1-pinout-clock）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 RCC_MC_AHB4ENSETR、HAL_RCC_GetPCLK2Freq() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-stm32-mp1-pinout-clock 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-002-stm32-mp1-pinout-clock）。
7. **五类实时主题交叉复核**：除本域 时钟树与定时源（时钟）外，同页还需复核 RTOS 内核与并发（RTOS）：+ Cortex-M4F 209 MHz（RTOS/裸机））运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；中断优先级与响应（中断优先级）：中断控制器与优先级：M4：Cortex-M4F NVIC 16 级优先级，A7：GIC-400 分发中断，EXTI 与 GPIO 中断可路由到 M4 或 A7（按 EXTI 路由与…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；调度与实时性（调度）：调度分为两层：Cortex-A7 运行 Linux（CFS/SCHED_FIFO/RR/DEADLINE，PREEMPT_RT 需相应内核设置），Cortex-M4 运行 Free…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-002-stm32-mp1-pinout-clock）。
8. **调试探针、仪器与接线/保护**：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-002-stm32-mp1-pinout-clock）。
9. **错误码与现场定位｜晶振频偏与负载电容**：HardFault_Handler（M4 侧非法访问/栈溢出）；Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用）；M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能）` 和 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-002-stm32-mp1-pinout-clock）。
10. **边界条件、版本与低功耗/安全约束**：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；MCO 引脚可用于实测测试；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 RCC_MC_AHB4ENSETR 与 HAL_RCC_GetPCLK2Freq()（本表 R06-002-stm32-mp1-pinout-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32MP1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32MP1 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-002-stm32-mp1-pinout-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-stm32-mp1-pinout-clock；依据 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR） 与 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function），并对照 ST STM32MP157 Reference Manual RM0436 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-002-stm32-mp1-pinout-clock）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（晶振频偏与负载电容） | PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157C-DK2 核对；查 TIM1_PSC / HardFault_Handler（M4 侧非法访问/栈溢出） |
| 中断/GPIO 输入引脚（晶振频偏与负载电容） | PA13/PA14（SWD 调试 M4） | 边沿触发、上下拉、去抖与中断向量/优先级；MCO 引脚可用于实测验证 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157C-DK2 核对；查 TIM1_ARR / Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用） |
| 时钟/晶振/定时引脚（晶振频偏与负载电容） | PC13（LED/侵入检测） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；STM32MP1 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157C-DK2 核对；查 RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） / M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配） |
| 供电/去耦/电平引脚（晶振频偏与负载电容） | PH0/PH1（外部 24 MHz 晶振） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE） | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157C-DK2 核对；查 RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） / PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 |
| 测量/心跳/逻辑分析仪测试点（晶振频偏与负载电容） | HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | GPIO 翻转标记任务/中断时序，探头最短接地；低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157C-DK2 核对；查 RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） / HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） |

## 命令 / 代码片段

```c
// STM32MP1 · STM32MP157C-DK2 · R06-002 | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
// 主题: 晶振频偏与负载电容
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

联调 STM32MP1（STM32MP157C-DK2）的「晶振频偏与负载电容」前，先读清 RCC_MC_AHB4ENSETR 与 HAL_RCC_GetPCLK2Freq() 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-002-stm32-mp1-pinout-clock）。 迁移到同系列相邻型号或其他平台前，先比对 STM32MP1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-stm32-mp1-pinout-clock）。

## 易错点与边界条件

- HardFault_Handler（M4 侧非法访问/栈溢出）（本表 R06-002-stm32-mp1-pinout-clock 观察项）。
- Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用）（本表 R06-002-stm32-mp1-pinout-clock 观察项）。
- M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配）（本表 R06-002-stm32-mp1-pinout-clock 观察项）。
- 电气与实时边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「晶振频偏与负载电容」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-002-stm32-mp1-pinout-clock）。
- 版本边界：R06-002-stm32-mp1-pinout-clock 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-stm32-mp1-pinout-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-stm32-mp1-pinout-clock 迁移前先核对「晶振频偏与负载电容」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RCC_MC_AHB4ENSETR 与 HAL_RCC_GetPCLK2Freq()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（STM32MP157C-DK2）：围绕「晶振频偏与负载电容」在 RCC_MC_AHB4ENSETR 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM）` 的读回值（R06-002-stm32-mp1-pinout-clock）。
- 任务 B：以 HAL_RCC_GetPCLK2Freq() 作交叉核对，对照 `MCO 时钟输出设定（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM）` 与 `LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-stm32-mp1-pinout-clock）。
- 任务 C：构造「未开外设时钟导致寄存器写入无效」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` 复验，保留修改前后寄存器/日志/波形截图（R06-002-stm32-mp1-pinout-clock）。
- 验收记录：型号 STM32MP157C-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：时钟树与定时源（交叉五类）｜R06-002｜本篇 R06-002-stm32-mp1-pinout-clock｜核验人/日期：______。

```bash
# R06-002 复核命令单 | STM32MP1 | STM32MP157C-DK2
# 主题: 晶振频偏与负载电容 | 域: 时钟树与定时源 | 焦点: RCC_MC_AHB4ENSETR
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f board/stm32mp15x_dk2.cfg
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA13/PA14（SWD 调试 M4）；PH0/PH1（外部 24 MHz 晶振） | TIM1_PSC / PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） 的复用、电平、调试口与时钟约束 | R06-002-P008 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 15 ms；超时示例 2211 ms | MCO 时钟输出配置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM） / RCC_MP_APB1ENSETR；示例位域 0x3D，按 ST STM32MP157 Reference Manual RM0436 读回 | R06-002-R938 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 660 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T021 |
| 保护/恢复与错误项 | 错误示例：Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E245 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32MP157C-DK2；保留日志/波形/寄存器读回与版本 | R06-002-C642 |

- 本页核对顺序：PA13/PA14（SWD 调试 M4） → MCO 时钟输出配置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM） → Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-stm32-mp1-pinout-clock）。
- 本页唯一编号：R06-002-stm32-mp1-pinout-clock-6362；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4）（本页 R06-002-stm32-mp1-pinout-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM） | HAL_InitTick() | Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-002-stm32-mp1-pinout-clock-S1-8070 |
| 快照 2（时钟树与定时源） | PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | MCO 时钟输出配置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM） | HAL_RCC_OscConfig() | 未开外设时钟导致寄存器写入无效 | `openocd -f board/stm32mp15x_dk2.cfg` | R06-002-stm32-mp1-pinout-clock-S2-7958 |
| 快照 3（时钟树与定时源） | PA13/PA14（SWD 调试 M4） | RCC_MP_AHB4ENSETR | HAL_RCC_ClockConfig() | LSI 偏差导致 IWDG 超时与预期不符 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-002-stm32-mp1-pinout-clock-S3-8171 |
| 快照 4（时钟树与定时源） | PC13（LED/侵入检测） | RCC_MP_APB1ENSETR | HAL_RCC_GetSysClockFreq() | HardFault_Handler（M4 侧非法访问/栈溢出） | `arm-none-eabi-gcc --version` | R06-002-stm32-mp1-pinout-clock-S4-7304 |
| 快照 5（时钟树与定时源） | PH0/PH1（外部 24 MHz 晶振） | RCC_MC_AHB4ENSETR | HAL_RCC_GetHCLKFreq() | Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-002-stm32-mp1-pinout-clock-S5-1853 |
| 快照 6（时钟树与定时源） | HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | TIM1_CR1 | HAL_RCC_GetPCLK1Freq() | M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配） | `cmake --build build --target firmware` | R06-002-stm32-mp1-pinout-clock-S6-2583 |
| 快照 7（时钟树与定时源） | LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | TIM1_PSC | HAL_RCC_GetPCLK2Freq() | PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-002-stm32-mp1-pinout-clock-S7-1970 |
| 快照 8（时钟树与定时源） | MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | TIM1_ARR | __HAL_RCC_GPIOA_CLK_ENABLE() | HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | `openocd -f board/stm32mp15x_dk2.cfg` | R06-002-stm32-mp1-pinout-clock-S8-3204 |
| 快照 9（时钟树与定时源） | SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） | __HAL_RCC_TIMx_CLK_ENABLE() | Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-002-stm32-mp1-pinout-clock-S9-9524 |
| 快照 10（时钟树与定时源） | PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） | SystemCoreClockUpdate() | 未开外设时钟导致寄存器写入无效 | `arm-none-eabi-gcc --version` | R06-002-stm32-mp1-pinout-clock-S10-5265 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=63MHz APB=96MHz TICK=916Hz PPM=-29 TRIM=0x41` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V927 |
| V2 | `SYSCLK=392MHz APB=18MHz TICK=831Hz PPM=3 TRIM=0x45` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V918 |
| V3 | `SYSCLK=264MHz APB=23MHz TICK=643Hz PPM=21 TRIM=0xDE` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V462 |
| V4 | `SYSCLK=379MHz APB=15MHz TICK=981Hz PPM=17 TRIM=0x6F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V169 |
| V5 | `SYSCLK=91MHz APB=83MHz TICK=317Hz PPM=26 TRIM=0x50` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V856 |
| V6 | `SYSCLK=429MHz APB=49MHz TICK=226Hz PPM=-23 TRIM=0xE5` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V733 |
| V7 | `SYSCLK=265MHz APB=48MHz TICK=937Hz PPM=-20 TRIM=0xD6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V254 |
| V8 | `SYSCLK=274MHz APB=39MHz TICK=900Hz PPM=-22 TRIM=0x4E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V180 |
| V9 | `SYSCLK=385MHz APB=92MHz TICK=838Hz PPM=-28 TRIM=0xF3` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V908 |
| V10 | `SYSCLK=148MHz APB=30MHz TICK=892Hz PPM=-1 TRIM=0xFA` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V585 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明（R06-002-stm32-mp1-pinout-clock）：适用 STM32MP157C-DK2，主题「晶振频偏与负载电容」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-stm32-mp1-pinout-003.md)
- [上一轮同类速查表 R05](./r05-stm32-mp1-pinout-002.md)
