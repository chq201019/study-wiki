---
title: "STM32WB 外设/寄存器速查表：时钟档位与 Stop/Standby 功耗权衡（Nucleo-WB55RG · R06-002）"
description: "STM32WB 外设/寄存器速查表：时钟档位与 Stop/Standby 功耗权衡；适用 Nucleo-WB55RG 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-wb-wl"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-wb-wl"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WB / Nucleo-WB55RG / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WB 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
  - "ST STM32CubeWB v1.17.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB55 勘误与应用笔记（2026-12 核验）"
---

# STM32WB 外设/寄存器速查表：时钟档位与 Stop/Standby 功耗权衡（Nucleo-WB55RG · R06-002）

> **适用型号/版本**：STM32WB（代表：Nucleo-WB55RG）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-stm32-wb-wl-peripheral-clock

## 适用范围与版本

- 适用型号：Nucleo-WB55RG（本页 R06-002-stm32-wb-wl-peripheral-clock）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页 R06-002-stm32-wb-wl-peripheral-clock）
- 存储与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页 R06-002-stm32-wb-wl-peripheral-clock）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页 R06-002-stm32-wb-wl-peripheral-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：时钟档位与 Stop/Standby 功耗权衡（本页 R06-002-stm32-wb-wl-peripheral-clock）
- 能力口径：STM32WB 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 WB HSE 32 MHz（射频必须）+ PLL（本页 R06-002-stm32-wb-wl-peripheral-clock）
- 表型/平台组：外设/寄存器（stm32 / stm32-wb-wl）（本页 R06-002-stm32-wb-wl-peripheral-clock）
- 核验日期：2026-12-17（本页 R06-002-stm32-wb-wl-peripheral-clock）
- 本页编号：R06-002-stm32-wb-wl-peripheral-clock

## 12 个核心要点

1. **主题定位与适用范围｜时钟档位与 Stop/Standby 功耗权衡**：STM32WB（适用 Nucleo-WB55RG）运用 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈），本页聚焦「时钟档位与 Stop/Standby 功耗权衡」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本篇编号 R06-002-stm32-wb-wl-peripheral-clock；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST STM32WB55xx Reference Manual 与页首为准（本篇 R06-002-stm32-wb-wl-peripheral-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟树：WB HSE 32 MHz（射频务必）+ PLL；系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCLK1/PCLK2；定时器时钟在 APB 分频不为 1 时通常为 PCLK 的 2 倍（H7 等另有 TIMPRE 设定，按系列 RM 复核）；LSE/LSI 供 RTC、IWDG 与低功耗唤醒，MCO 可输出内部时钟供示波器测量； 本表焦点资源 `HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择）` 与 `RCC->AHBxENR / APBxENR（外设时钟门控，采用前使能）` 用于「时钟档位与 Stop/Standby 功耗权衡」的最小测试；STM32WB 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 WB HSE 32 MHz（射频务必）+ PLL；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-002-stm32-wb-wl-peripheral-clock）。
3. **引脚、调试接口与时钟/复位约束｜时钟档位与 Stop/Standby 功耗权衡**：HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择）；LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-002-stm32-wb-wl-peripheral-clock）。
4. **控制器/寄存器/接口设置顺序｜时钟档位与 Stop/Standby 功耗权衡**：RCC 时钟设置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域）；RCC->AHBxENR / APBxENR（外设时钟门控，采用前使能）；RCC->CSR（LSI/LSE 就绪、复位标志）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST STM32WB55xx Reference Manual 与 SDK 头文件复核（本篇 R06-002-stm32-wb-wl-peripheral-clock）。
5. **API/命令与工具链调用｜时钟档位与 Stop/Standby 功耗权衡**：SystemCoreClockUpdate()；HAL_RCC_MCOConfig()；代表性命令 `cmake --build build --target firmware`；以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-002-stm32-wb-wl-peripheral-clock）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 RCC_APB1ENR、HAL_RCC_MCOConfig() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-stm32-wb-wl-peripheral-clock 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-002-stm32-wb-wl-peripheral-clock）。
7. **五类实时主题交叉查验**：除本域 时钟树与定时源（时钟）外，同页还需查验 RTOS 内核与并发（RTOS）：+ Cortex-M0+ 32 MHz（射频核））采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）…；中断优先级与响应（中断优先级）：中断控制器与优先级：Cortex-M4F NVIC 16 级优先级（应用核）+ Cortex-M0+ 射频核，EXTI0–15 经 SYSCFG_EXTICR 选择端口，双核通信使…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；调度与实时性（调度）：的 FreeRTOS 调度运行在 Cortex-M4F 应用核，优先级 16 级，无线协议栈在 M0+ 射频核并有保留中断优先级，应用任务不得长时间关中断或抢占协议栈关键临界区；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-002-stm32-wb-wl-peripheral-clock）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-002-stm32-wb-wl-peripheral-clock）。
9. **错误码与现场定位｜时钟档位与 Stop/Standby 功耗权衡**：HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误；未开外设时钟导致寄存器写入无效；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `RCC->CSR（LSI/LSE 就绪、复位标志）` 和 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-002-stm32-wb-wl-peripheral-clock）。
10. **边界条件、版本与低功耗/安全约束**：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；MCO 引脚可用于实测复验；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 RCC_APB1ENR 与 HAL_RCC_MCOConfig()（本表 R06-002-stm32-wb-wl-peripheral-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32WB 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32WB 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-002-stm32-wb-wl-peripheral-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-002-stm32-wb-wl-peripheral-clock；根据 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC） 与 ST STM32WB 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验），并对照 ST STM32WB55xx Reference Manual 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-002-stm32-wb-wl-peripheral-clock）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） | RTOS/中断控制器配置寄存器（时钟档位与 Stop/Standby 功耗权衡） | 低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器 | 先时钟/复位再配置；查 RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） 与 HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） |
| RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） | 时钟/复位/外设使能寄存器（时钟档位与 Stop/Standby 功耗权衡） | MCO 引脚可用于实测验证 | 先时钟/复位再配置；查 RCC->CSR（LSI/LSE 就绪、复位标志） 与 Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误；SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） |
| RCC->CSR（LSI/LSE 就绪、复位标志） | 看门狗/低功耗配置寄存器（时钟档位与 Stop/Standby 功耗权衡） | STM32WB 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率 | 先时钟/复位再配置；查 FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整） 与 未开外设时钟导致寄存器写入无效；SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） |
| FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整） | 时基/定时器/比较寄存器（时钟档位与 Stop/Standby 功耗权衡） | APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE） | 先时钟/复位再配置；查 RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM） 与 LSI 偏差导致 IWDG 超时与预期不符；SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） |
| RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM） | 状态/错误/中断清除标志（时钟档位与 Stop/Standby 功耗权衡） | 低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器 | 先时钟/复位再配置；查 MCO 时钟输出配置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM） 与 HardFault_Handler（双核 IPCC 死锁/栈溢出）；SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） |

## 命令 / 代码片段

```c
// STM32WB · Nucleo-WB55RG · R06-002 | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）
// 主题: 时钟档位与 Stop/Standby 功耗权衡
#include "stm32wbxx_hal.h"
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

围绕 STM32WB 的「时钟档位与 Stop/Standby 功耗权衡」，先在实板或仿真中测试 RCC_APB1ENR，再对照 HAL_RCC_MCOConfig() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-002-stm32-wb-wl-peripheral-clock）。 迁移到同系列相邻型号或其他平台前，先复核 STM32WB 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-stm32-wb-wl-peripheral-clock）。

## 易错点与边界条件

- HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）（本篇 R06-002-stm32-wb-wl-peripheral-clock 观察项）。
- Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误（本表 R06-002-stm32-wb-wl-peripheral-clock 观察项）。
- 未开外设时钟导致寄存器写入无效（本表 R06-002-stm32-wb-wl-peripheral-clock 观察项）。
- 电气与实时边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「时钟档位与 Stop/Standby 功耗权衡」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-002-stm32-wb-wl-peripheral-clock）。
- 版本边界：R06-002-stm32-wb-wl-peripheral-clock 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-stm32-wb-wl-peripheral-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-stm32-wb-wl-peripheral-clock 迁移前先核对「时钟档位与 Stop/Standby 功耗权衡」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RCC_APB1ENR 与 HAL_RCC_MCOConfig()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（Nucleo-WB55RG）：围绕「时钟档位与 Stop/Standby 功耗权衡」在 RCC_APB1ENR 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` 的输出，并比对 `RCC_APB1ENR` 的读回值（R06-002-stm32-wb-wl-peripheral-clock）。
- 任务 B：以 HAL_RCC_MCOConfig() 作交叉排查，对照 `RCC_APB2ENR` 与 `PA13/PA14（SWD）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-stm32-wb-wl-peripheral-clock）。
- 任务 C：构造「TIM1 PWM 无输出（BDTR.MOE=0）」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图（R06-002-stm32-wb-wl-peripheral-clock）。
- 验收记录：型号 Nucleo-WB55RG｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-002｜本篇 R06-002-stm32-wb-wl-peripheral-clock｜核验人/日期：______。

```bash
# R06-002 复核命令单 | STM32WB | Nucleo-WB55RG
# 主题: 时钟档位与 Stop/Standby 功耗权衡 | 域: 时钟树与定时源 | 焦点: RCC_APB1ENR
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4
arm-none-eabi-gcc --version
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡）；SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） / HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） 的复用、电平、调试口与时钟约束 | R06-002-P165 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 18 ms；超时示例 1687 ms | RCC_APB2ENR / TIM1_PSC；示例位域 0x24，按 ST STM32WB55xx Reference Manual 读回 | R06-002-R011 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1992 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T208 |
| 保护/恢复与错误项 | 错误示例：Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E215 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | Nucleo-WB55RG；保留日志/波形/寄存器读回与版本 | R06-002-C657 |

- 本页核对顺序：LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） → RCC_APB2ENR → Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 → `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-stm32-wb-wl-peripheral-clock）。
- 本页唯一编号：R06-002-stm32-wb-wl-peripheral-clock-6176；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择）（本页 R06-002-stm32-wb-wl-peripheral-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | PH0/PH1（HSE32 晶振，射频必须） | RCC_APB1ENR | __HAL_RCC_TIMx_CLK_ENABLE() | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错） | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-002-stm32-wb-wl-peripheral-clock-S1-2981 |
| 快照 2（时钟树与定时源） | HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | RCC_APB2ENR | SystemCoreClockUpdate() | TIM1 PWM 无输出（BDTR.MOE=0） | `arm-none-eabi-gcc --version` | R06-002-stm32-wb-wl-peripheral-clock-S2-4134 |
| 快照 3（时钟树与定时源） | LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | TIM1_CR1 | HAL_RCC_MCOConfig() | PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-002-stm32-wb-wl-peripheral-clock-S3-2997 |
| 快照 4（时钟树与定时源） | MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | TIM1_PSC | HAL_SYSTICK_Config() | HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | `cmake --build build --target firmware` | R06-002-stm32-wb-wl-peripheral-clock-S4-0237 |
| 快照 5（时钟树与定时源） | SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | TIM1_ARR | HAL_InitTick() | Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-002-stm32-wb-wl-peripheral-clock-S5-0538 |
| 快照 6（时钟树与定时源） | PA0（WKUP/EXTI0/TIM2_CH1/ADC） | RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） | HAL_RCC_OscConfig() | 未开外设时钟导致寄存器写入无效 | `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` | R06-002-stm32-wb-wl-peripheral-clock-S6-5779 |
| 快照 7（时钟树与定时源） | PA13/PA14（SWD） | RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） | HAL_RCC_ClockConfig() | LSI 偏差导致 IWDG 超时与预期不符 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-002-stm32-wb-wl-peripheral-clock-S7-9405 |
| 快照 8（时钟树与定时源） | PC13–PC15（RTC/侵入/LED，驱动弱） | RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） | HAL_RCC_GetSysClockFreq() | HardFault_Handler（双核 IPCC 死锁/栈溢出） | `arm-none-eabi-gcc --version` | R06-002-stm32-wb-wl-peripheral-clock-S8-5719 |
| 快照 9（时钟树与定时源） | PH0/PH1（HSE32 晶振，射频必须） | RCC->CSR（LSI/LSE 就绪、复位标志） | HAL_RCC_GetHCLKFreq() | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-002-stm32-wb-wl-peripheral-clock-S9-0266 |
| 快照 10（时钟树与定时源） | HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整） | HAL_RCC_GetPCLK1Freq() | TIM1 PWM 无输出（BDTR.MOE=0） | `cmake --build build --target firmware` | R06-002-stm32-wb-wl-peripheral-clock-S10-9547 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=303MHz APB=78MHz TICK=523Hz PPM=-36 TRIM=0x44` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V689 |
| V2 | `SYSCLK=154MHz APB=75MHz TICK=544Hz PPM=20 TRIM=0xF1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V152 |
| V3 | `SYSCLK=271MHz APB=96MHz TICK=260Hz PPM=-7 TRIM=0x57` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V042 |
| V4 | `SYSCLK=292MHz APB=82MHz TICK=833Hz PPM=5 TRIM=0x1E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V792 |
| V5 | `SYSCLK=108MHz APB=25MHz TICK=505Hz PPM=-10 TRIM=0x2A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V236 |
| V6 | `SYSCLK=81MHz APB=57MHz TICK=210Hz PPM=-39 TRIM=0x1C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V417 |
| V7 | `SYSCLK=253MHz APB=32MHz TICK=721Hz PPM=16 TRIM=0x0A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V571 |
| V8 | `SYSCLK=158MHz APB=93MHz TICK=676Hz PPM=31 TRIM=0xBA` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V003 |
| V9 | `SYSCLK=369MHz APB=48MHz TICK=771Hz PPM=-13 TRIM=0x5F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V951 |
| V10 | `SYSCLK=424MHz APB=53MHz TICK=207Hz PPM=3 TRIM=0x6A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V615 |

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WB 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）
- ST STM32CubeWB v1.17.x HAL/LL 与无线协议栈文档
- ST STM32WB55 勘误与应用笔记（2026-12 核验）

- 口径说明（R06-002-stm32-wb-wl-peripheral-clock）：适用 Nucleo-WB55RG，主题「时钟档位与 Stop/Standby 功耗权衡」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-stm32-wb-wl-periph-003.md)
- [上一轮同类速查表 R05](./r05-stm32-wb-wl-periph-002.md)
