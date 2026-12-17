---
title: "STM32MP1 错误码速查表：优先级调度与就绪队列（STM32MP157C-DK2 · R06-003）"
description: "STM32MP1 错误码速查表：优先级调度与就绪队列；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-mp1"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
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

# STM32MP1 错误码速查表：优先级调度与就绪队列（STM32MP157C-DK2 · R06-003）

> **适用型号/版本**：STM32MP1（代表：STM32MP157C-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-stm32-mp1-error-scheduling

## 适用范围与版本

- 适用型号：STM32MP157C-DK2（本页 R06-003-stm32-mp1-error-scheduling）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R06-003-stm32-mp1-error-scheduling）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R06-003-stm32-mp1-error-scheduling）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R06-003-stm32-mp1-error-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：优先级调度与就绪队列（本页 R06-003-stm32-mp1-error-scheduling）
- 能力口径：STM32MP1 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树（本页 R06-003-stm32-mp1-error-scheduling）
- 表型/平台组：错误码（stm32 / stm32-mp1）（本页 R06-003-stm32-mp1-error-scheduling）
- 核验日期：2026-12-17（本页 R06-003-stm32-mp1-error-scheduling）
- 本页编号：R06-003-stm32-mp1-error-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜优先级调度与就绪队列**：STM32MP1（适用 STM32MP157C-DK2）采用 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），本页聚焦「优先级调度与就绪队列」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本表编号 R06-003-stm32-mp1-error-scheduling；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST STM32MP157 Reference Manual RM0436 与页首为准（本表 R06-003-stm32-mp1-error-scheduling）。
2. **调度与实时性 实例与能力口径**：调度分为两层：Cortex-A7 运行 Linux（CFS/SCHED_FIFO/RR/DEADLINE，PREEMPT_RT 需相应内核设置），Cortex-M4 运行 FreeRTOS 实时任务；A7 与 M4 经 IPCC/RPMSG 通信，实时性需分别测量 Linux 侧 cyclictest 与 M4 侧任务抖动； 本篇焦点资源 `普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器）` 与 `ITM/TIM 或 SWO 设置（M3/M4/M7 的跟踪输出）` 用于「优先级调度与就绪队列」的最小复验；STM32MP1 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-003-stm32-mp1-error-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜优先级调度与就绪队列**：普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器）；SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-003-stm32-mp1-error-scheduling）。
4. **控制器/寄存器/接口设置顺序｜优先级调度与就绪队列**：DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用）；ITM/TIM 或 SWO 设置（M3/M4/M7 的跟踪输出）；RCC_MP_AHB4ENSETR；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST STM32MP157 Reference Manual RM0436 与 SDK 头文件复核（本篇 R06-003-stm32-mp1-error-scheduling）。
5. **API/命令与工具链调用｜优先级调度与就绪队列**：osDelay() / osThreadGetCount()；HAL_GPIO_WritePin()（任务心跳引脚）；代表性命令 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-003-stm32-mp1-error-scheduling）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器）、vTaskDelayUntil() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-stm32-mp1-error-scheduling 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-003-stm32-mp1-error-scheduling）。
7. **五类实时主题交叉比对**：除本域 调度与实时性（调度）外，同页还需比对 RTOS 内核与并发（RTOS）：+ Cortex-M4F 209 MHz（RTOS/裸机））运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；中断优先级与响应（中断优先级）：中断控制器与优先级：M4：Cortex-M4F NVIC 16 级优先级，A7：GIC-400 分发中断，EXTI 与 GPIO 中断可路由到 M4 或 A7（按 EXTI 路由与…；时钟树与定时源（时钟）：时钟树：外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树，系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCL…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-003-stm32-mp1-error-scheduling）。
8. **调试探针、仪器与接线/保护**：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-003-stm32-mp1-error-scheduling）。
9. **错误码与现场定位｜优先级调度与就绪队列**：高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）；栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault）；中断/嵌套过深导致任务栈溢出（无 FPU 型号仍需按字预算栈）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `RCC_MP_AHB4ENSETR` 和 `openocd -f board/stm32mp15x_dk2.cfg` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-003-stm32-mp1-error-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；M3/M4/M7 可用 DWT/SWO；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） 与 vTaskDelayUntil()（本篇 R06-003-stm32-mp1-error-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32MP1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32MP1 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-003-stm32-mp1-error-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-stm32-mp1-error-scheduling；根据 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR） 与 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function），并对照 ST STM32MP157 Reference Manual RM0436 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-003-stm32-mp1-error-scheduling）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） | 中断不进/优先级配置错误（优先级调度与就绪队列） | 查 DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） 与日志/复位原因；`STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | 先查时钟/引脚与中断使能；普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） |
| 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault） | 时钟/晶振/波特率或 tick 偏差（优先级调度与就绪队列） | 查 ITM/TIM 或 SWO 配置（M3/M4/M7 的跟踪输出） 与日志/复位原因；`openocd -f board/stm32mp15x_dk2.cfg` | 回读状态/时钟寄存器并重算分频；SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪 |
| 中断/嵌套过深导致任务栈溢出（无 FPU 型号仍需按字预算栈） | 栈溢出/HardFault/异常崩溃（优先级调度与就绪队列） | 查 RCC_MP_AHB4ENSETR 与日志/复位原因；`arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | 查栈水位/HardFault 寄存器；USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList） |
| HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死 | 看门狗复位/喂狗超时（优先级调度与就绪队列） | 查 RCC_MP_APB1ENSETR 与日志/复位原因；`arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay` | 查喂狗路径与复位标志；3V3 电源去耦（高主频/双核瞬态） |
| HardFault_Handler（M4 侧非法访问/栈溢出） | 任务饥饿/死锁/优先级反转/构建错误（优先级调度与就绪队列） | 查 FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE 与日志/复位原因；`arm-none-eabi-gcc --version` | 查阻塞/锁顺序与任务优先级；PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） |

## 命令 / 代码片段

```c
// STM32MP1 · STM32MP157C-DK2 · R06-003 | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
// 主题: 优先级调度与就绪队列
#include "stm32mp1xx_hal.h"
static void periodic_task(void *arg) {
    (void)arg;
    TickType_t last = xTaskGetTickCount();
    for (;;) {
        HAL_GPIO_TogglePin(GPIOA, GPIO_PIN_5);
        vTaskDelayUntil(&last, pdMS_TO_TICKS(10));
        (void)uxTaskGetStackHighWaterMark(NULL);
    }
}
void r06_sched_start(void) {
    xTaskCreate(periodic_task, "period", 256, NULL, 5, NULL);
}
```

## 使用与核验建议

本篇面向 STM32MP1（STM32MP157C-DK2）的「优先级调度与就绪队列」场景，先锁定焦点接口 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） 与 vTaskDelayUntil()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本篇 R06-003-stm32-mp1-error-scheduling）。 迁移到同系列相邻型号或其他平台前，先查验 STM32MP1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-stm32-mp1-error-scheduling）。

## 易错点与边界条件

- 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）（本篇 R06-003-stm32-mp1-error-scheduling 观察项）。
- 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault）（本篇 R06-003-stm32-mp1-error-scheduling 观察项）。
- 中断/嵌套过深导致任务栈溢出（无 FPU 型号仍需按字预算栈）（本表 R06-003-stm32-mp1-error-scheduling 观察项）。
- 电气与实时边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「优先级调度与就绪队列」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-003-stm32-mp1-error-scheduling）。
- 版本边界：R06-003-stm32-mp1-error-scheduling 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-stm32-mp1-error-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-stm32-mp1-error-scheduling 迁移前先核对「优先级调度与就绪队列」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） 与 vTaskDelayUntil()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（STM32MP157C-DK2）：围绕「优先级调度与就绪队列」在 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并复核 `DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用）` 的读回值（R06-003-stm32-mp1-error-scheduling）。
- 任务 B：以 vTaskDelayUntil() 作交叉排查，对照 `ITM/TIM 或 SWO 设定（M3/M4/M7 的跟踪输出）` 与 `PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-stm32-mp1-error-scheduling）。
- 任务 C：构造「M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-003-stm32-mp1-error-scheduling）。
- 验收记录：型号 STM32MP157C-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：调度与实时性（交叉五类）｜R06-003｜本篇 R06-003-stm32-mp1-error-scheduling｜核验人/日期：______。

```bash
# R06-003 复核命令单 | STM32MP1 | STM32MP157C-DK2
# 主题: 优先级调度与就绪队列 | 域: 调度与实时性 | 焦点: 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f board/stm32mp15x_dk2.cfg
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪；3V3 电源去耦（高主频/双核瞬态） | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） / 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） 的复用、电平、调试口与时钟约束 | R06-003-P413 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 3 ms；超时示例 1592 ms | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） / RCC_MP_AHB4ENSETR；示例位域 0x36，按 ST STM32MP157 Reference Manual RM0436 读回 | R06-003-R752 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2509 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T846 |
| 保护/恢复与错误项 | 错误示例：栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E270 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32MP157C-DK2；保留日志/波形/寄存器读回与版本 | R06-003-C563 |

- 本页核对顺序：SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪 → DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） → 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault） → `cmake --build build --target firmware`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-stm32-mp1-error-scheduling）。
- 本页唯一编号：R06-003-stm32-mp1-error-scheduling-3086；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器）（本页 R06-003-stm32-mp1-error-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | PC13（LED/侵入检测） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | vTaskPrioritySet() | Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用） | `arm-none-eabi-gcc --version` | R06-003-stm32-mp1-error-scheduling-S1-5961 |
| 快照 2（调度与实时性） | 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） | SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） | osDelay() / osThreadGetCount() | M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-mp1-error-scheduling-S2-3581 |
| 快照 3（调度与实时性） | SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪 | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） | HAL_GPIO_WritePin()（任务心跳引脚） | vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 | `cmake --build build --target firmware` | R06-003-stm32-mp1-error-scheduling-S3-5595 |
| 快照 4（调度与实时性） | USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList） | ITM/TIM 或 SWO 配置（M3/M4/M7 的跟踪输出） | DWT->CYCCNT（周期计数，按内核支持） | 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-003-stm32-mp1-error-scheduling-S4-0484 |
| 快照 5（调度与实时性） | 3V3 电源去耦（高主频/双核瞬态） | RCC_MP_AHB4ENSETR | HAL_SuspendTick() / HAL_ResumeTick() | 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault） | `openocd -f board/stm32mp15x_dk2.cfg` | R06-003-stm32-mp1-error-scheduling-S5-8237 |
| 快照 6（调度与实时性） | PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | RCC_MP_APB1ENSETR | vTaskDelay() | 中断/嵌套过深导致任务栈溢出（无 FPU 型号仍需按字预算栈） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-003-stm32-mp1-error-scheduling-S6-4181 |
| 快照 7（调度与实时性） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE | vTaskDelayUntil() | HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay` | R06-003-stm32-mp1-error-scheduling-S7-0136 |
| 快照 8（调度与实时性） | PA13/PA14（SWD 调试 M4） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | xTaskGetTickCount() | HardFault_Handler（M4 侧非法访问/栈溢出） | `arm-none-eabi-gcc --version` | R06-003-stm32-mp1-error-scheduling-S8-5719 |
| 快照 9（调度与实时性） | PC13（LED/侵入检测） | SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） | uxTaskGetStackHighWaterMark() | Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-mp1-error-scheduling-S9-1712 |
| 快照 10（调度与实时性） | 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） | vTaskGetRunTimeStats() | M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配） | `cmake --build build --target firmware` | R06-003-stm32-mp1-error-scheduling-S10-8183 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=10ms JITTER=93us LOAD=42% SWITCH=8us DL=0xDF` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V837 |
| V2 | `PERIOD=43ms JITTER=148us LOAD=12% SWITCH=13us DL=0xC3` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V256 |
| V3 | `PERIOD=48ms JITTER=38us LOAD=47% SWITCH=2us DL=0xC8` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V795 |
| V4 | `PERIOD=38ms JITTER=3us LOAD=36% SWITCH=18us DL=0xCE` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V395 |
| V5 | `PERIOD=3ms JITTER=162us LOAD=82% SWITCH=26us DL=0xD3` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V188 |
| V6 | `PERIOD=12ms JITTER=158us LOAD=60% SWITCH=16us DL=0xFA` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V799 |
| V7 | `PERIOD=8ms JITTER=46us LOAD=50% SWITCH=16us DL=0x6A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V524 |
| V8 | `PERIOD=46ms JITTER=16us LOAD=50% SWITCH=22us DL=0x47` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V439 |
| V9 | `PERIOD=16ms JITTER=146us LOAD=86% SWITCH=8us DL=0x67` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V220 |
| V10 | `PERIOD=46ms JITTER=72us LOAD=72% SWITCH=4us DL=0x8B` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V989 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明（R06-003-stm32-mp1-error-scheduling）：适用 STM32MP157C-DK2，主题「优先级调度与就绪队列」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-stm32-mp1-error-001.md)
- [上一轮同类速查表 R05](./r05-stm32-mp1-error-003.md)
