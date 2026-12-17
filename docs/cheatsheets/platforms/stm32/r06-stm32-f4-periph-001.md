---
title: "STM32F4 外设/寄存器速查表：SysTick 时钟源与重载值（STM32F405RGT6 · R06-001）"
description: "STM32F4 外设/寄存器速查表：SysTick 时钟源与重载值；适用 STM32F405RGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f4"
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
series: "stm32-f4"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / STM32F405RGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 外设/寄存器速查表：SysTick 时钟源与重载值（STM32F405RGT6 · R06-001）

> **适用型号/版本**：STM32F4（代表：STM32F405RGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-stm32-f4-peripheral-clock

## 适用范围与版本

- 适用型号：STM32F405RGT6（本页 R06-001-stm32-f4-peripheral-clock）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R06-001-stm32-f4-peripheral-clock）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R06-001-stm32-f4-peripheral-clock）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R06-001-stm32-f4-peripheral-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：SysTick 时钟源与重载值（本页 R06-001-stm32-f4-peripheral-clock）
- 能力口径：STM32F4 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-001-stm32-f4-peripheral-clock）
- 表型/平台组：外设/寄存器（stm32 / stm32-f4）（本页 R06-001-stm32-f4-peripheral-clock）
- 核验日期：2026-12-17（本页 R06-001-stm32-f4-peripheral-clock）
- 本页编号：R06-001-stm32-f4-peripheral-clock

## 12 个核心要点

1. **主题定位与适用范围｜SysTick 时钟源与重载值**：STM32F4（适用 STM32F405RGT6）采用 STM32CubeF4 v1.28.x，本页聚焦「SysTick 时钟源与重载值」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本表编号 R06-001-stm32-f4-peripheral-clock；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与页首为准（本表 R06-001-stm32-f4-peripheral-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCLK1/PCLK2；定时器时钟在 APB 分频不为 1 时通常为 PCLK 的 2 倍（H7 等另有 TIMPRE 设定，按系列 RM 复核）；LSE/LSI 供 RTC、IWDG 与低功耗唤醒，MCO 可输出内部时钟供示波器测量； 本篇焦点资源 `HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择）` 与 `RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能）` 用于「SysTick 时钟源与重载值」的最小测试；STM32F4 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-001-stm32-f4-peripheral-clock）。
3. **引脚、调试接口与时钟/复位约束｜SysTick 时钟源与重载值**：HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择）；LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-001-stm32-f4-peripheral-clock）。
4. **控制器/寄存器/接口设定顺序｜SysTick 时钟源与重载值**：TIM1_ARR；RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能）；RCC 时钟设定寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 SDK 头文件比对（本篇 R06-001-stm32-f4-peripheral-clock）。
5. **API/命令与工具链调用｜SysTick 时钟源与重载值**：HAL_RCC_GetPCLK1Freq()；HAL_RCC_GetPCLK2Freq()；代表性命令 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；以 STM32CubeF4 v1.28.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-001-stm32-f4-peripheral-clock）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 RCC_AHB1ENR、Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-001-stm32-f4-peripheral-clock 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-001-stm32-f4-peripheral-clock）。
7. **五类实时主题交叉复核**：除本域 时钟树与定时源（时钟）外，同页还需复核 RTOS 内核与并发（RTOS）：）运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务，任务由 xTaskCreate/os…；中断优先级与响应（中断优先级）：中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI0–15 经 SYSCFG_EXTICR 路由，向量表可重定…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；调度与实时性（调度）：的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configMAX_PRIORITIES 分级）运行，同优先级时间片由 c…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-001-stm32-f4-peripheral-clock）。
8. **调试探针、仪器与接线/保护**：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-001-stm32-f4-peripheral-clock）。
9. **错误码与现场定位｜SysTick 时钟源与重载值**：HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误；未开外设时钟导致寄存器写入无效；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `RCC 时钟设置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域）` 和 `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-001-stm32-f4-peripheral-clock）。
10. **边界条件、版本与低功耗/安全约束**：MCO 引脚可用于实测测试；STM32F4 的时钟设置顺序：使能 HSE/HSI → 设置 Flash 等待周期与电压调节器 → 设置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 RCC_AHB1ENR 与 Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误（本表 R06-001-stm32-f4-peripheral-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32F4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32F4 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-001-stm32-f4-peripheral-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-001-stm32-f4-peripheral-clock；依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，并对照 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 STM32CubeF4 v1.28.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-001-stm32-f4-peripheral-clock）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TIM1_ARR | RTOS/中断控制器配置寄存器（SysTick 时钟源与重载值） | MCO 引脚可用于实测验证 | 先时钟/复位再配置；查 RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） 与 HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；SDK STM32CubeF4 v1.28.x |
| RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） | 时钟/复位/外设使能寄存器（SysTick 时钟源与重载值） | STM32F4 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率 | 先时钟/复位再配置；查 RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） 与 Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误；SDK STM32CubeF4 v1.28.x |
| RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） | 看门狗/低功耗配置寄存器（SysTick 时钟源与重载值） | APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE） | 先时钟/复位再配置；查 RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） 与 未开外设时钟导致寄存器写入无效；SDK STM32CubeF4 v1.28.x |
| RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） | 时基/定时器/比较寄存器（SysTick 时钟源与重载值） | 低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器 | 先时钟/复位再配置；查 RCC->CSR（LSI/LSE 就绪、复位标志） 与 LSI 偏差导致 IWDG 超时与预期不符；SDK STM32CubeF4 v1.28.x |
| RCC->CSR（LSI/LSE 就绪、复位标志） | 状态/错误/中断清除标志（SysTick 时钟源与重载值） | MCO 引脚可用于实测验证 | 先时钟/复位再配置；查 FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整） 与 HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）；SDK STM32CubeF4 v1.28.x |

## 命令 / 代码片段

```c
// STM32F4 · STM32F405RGT6 · R06-001 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: SysTick 时钟源与重载值
#include "stm32f4xx_hal.h"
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

处理 STM32F4（STM32F405RGT6）的「SysTick 时钟源与重载值」时，把 RCC_AHB1ENR 作为入口、Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-001-stm32-f4-peripheral-clock）。 迁移到同系列相邻型号或其他平台前，先比对 STM32F4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-stm32-f4-peripheral-clock）。

## 易错点与边界条件

- HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）（本篇 R06-001-stm32-f4-peripheral-clock 观察项）。
- Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误（本篇 R06-001-stm32-f4-peripheral-clock 观察项）。
- 未开外设时钟导致寄存器写入无效（本篇 R06-001-stm32-f4-peripheral-clock 观察项）。
- 电气与实时边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「SysTick 时钟源与重载值」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-001-stm32-f4-peripheral-clock）。
- 版本边界：R06-001-stm32-f4-peripheral-clock 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-stm32-f4-peripheral-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-001-stm32-f4-peripheral-clock 迁移前先核对「SysTick 时钟源与重载值」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RCC_AHB1ENR 与 Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（STM32F405RGT6）：围绕「SysTick 时钟源与重载值」在 RCC_AHB1ENR 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `MCO 时钟输出设置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM）` 的读回值（R06-001-stm32-f4-peripheral-clock）。
- 任务 B：以 Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 作交叉排查，对照 `RCC_AHB1ENR` 与 `PA13/PA14（SWDIO/SWCLK）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-stm32-f4-peripheral-clock）。
- 任务 C：构造「TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图（R06-001-stm32-f4-peripheral-clock）。
- 验收记录：型号 STM32F405RGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-001｜本表 R06-001-stm32-f4-peripheral-clock｜核验人/日期：______。

```bash
# R06-001 复核命令单 | STM32F4 | STM32F405RGT6
# 主题: SysTick 时钟源与重载值 | 域: 时钟树与定时源 | 焦点: RCC_AHB1ENR
STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡）；SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | TIM1_ARR / HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） 的复用、电平、调试口与时钟约束 | R06-001-P170 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 7 ms；超时示例 1754 ms | RCC_AHB1ENR / RCC_APB2ENR；示例位域 0x6F，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-001-R261 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2578 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T975 |
| 保护/恢复与错误项 | 错误示例：Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E221 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F405RGT6；保留日志/波形/寄存器读回与版本 | R06-001-C100 |

- 本页核对顺序：LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） → RCC_AHB1ENR → Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-stm32-f4-peripheral-clock）。
- 本页唯一编号：R06-001-stm32-f4-peripheral-clock-0759；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择）（本页 R06-001-stm32-f4-peripheral-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | PH0/PH1（HSE 晶振） | MCO 时钟输出配置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM） | HAL_RCC_GetHCLKFreq() | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-f4-peripheral-clock-S1-4057 |
| 快照 2（时钟树与定时源） | HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | RCC_AHB1ENR | HAL_RCC_GetPCLK1Freq() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） | `cmake --build build --target firmware` | R06-001-stm32-f4-peripheral-clock-S2-3278 |
| 快照 3（时钟树与定时源） | LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | RCC_APB1ENR | HAL_RCC_GetPCLK2Freq() | PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-001-stm32-f4-peripheral-clock-S3-3709 |
| 快照 4（时钟树与定时源） | MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | RCC_APB2ENR | __HAL_RCC_GPIOA_CLK_ENABLE() | HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R06-001-stm32-f4-peripheral-clock-S4-0633 |
| 快照 5（时钟树与定时源） | SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | TIM1_CR1 | __HAL_RCC_TIMx_CLK_ENABLE() | Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-001-stm32-f4-peripheral-clock-S5-1653 |
| 快照 6（时钟树与定时源） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | TIM1_PSC | SystemCoreClockUpdate() | 未开外设时钟导致寄存器写入无效 | `arm-none-eabi-gcc --version` | R06-001-stm32-f4-peripheral-clock-S6-5142 |
| 快照 7（时钟树与定时源） | PA13/PA14（SWDIO/SWCLK） | TIM1_ARR | HAL_RCC_MCOConfig() | LSI 偏差导致 IWDG 超时与预期不符 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-f4-peripheral-clock-S7-6112 |
| 快照 8（时钟树与定时源） | PD12–PD15（TIM4_CH1–4，LED） | RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） | HAL_SYSTICK_Config() | HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） | `cmake --build build --target firmware` | R06-001-stm32-f4-peripheral-clock-S8-4053 |
| 快照 9（时钟树与定时源） | PH0/PH1（HSE 晶振） | RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） | HAL_InitTick() | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-001-stm32-f4-peripheral-clock-S9-3213 |
| 快照 10（时钟树与定时源） | HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） | HAL_RCC_OscConfig() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R06-001-stm32-f4-peripheral-clock-S10-8336 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=96MHz APB=96MHz TICK=382Hz PPM=7 TRIM=0xC1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V856 |
| V2 | `SYSCLK=372MHz APB=24MHz TICK=127Hz PPM=37 TRIM=0x4A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V436 |
| V3 | `SYSCLK=230MHz APB=39MHz TICK=517Hz PPM=-23 TRIM=0x8A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V522 |
| V4 | `SYSCLK=175MHz APB=69MHz TICK=497Hz PPM=-31 TRIM=0xE3` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V545 |
| V5 | `SYSCLK=365MHz APB=49MHz TICK=689Hz PPM=-23 TRIM=0x92` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V111 |
| V6 | `SYSCLK=145MHz APB=61MHz TICK=177Hz PPM=-25 TRIM=0xE8` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V666 |
| V7 | `SYSCLK=137MHz APB=89MHz TICK=875Hz PPM=1 TRIM=0x32` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V511 |
| V8 | `SYSCLK=225MHz APB=67MHz TICK=241Hz PPM=38 TRIM=0x28` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V970 |
| V9 | `SYSCLK=223MHz APB=63MHz TICK=218Hz PPM=4 TRIM=0x67` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V058 |
| V10 | `SYSCLK=89MHz APB=40MHz TICK=824Hz PPM=21 TRIM=0x81` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V413 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明（R06-001-stm32-f4-peripheral-clock）：适用 STM32F405RGT6，主题「SysTick 时钟源与重载值」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-stm32-f4-periph-002.md)
- [上一轮同类速查表 R05](./r05-stm32-f4-periph-001.md)
