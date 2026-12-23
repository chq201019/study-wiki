---
title: "STM32MP1 外设/寄存器速查表：事件驱动任务拆分（STM32MP135F-DK）"
description: "STM32MP1 外设/寄存器速查表：事件驱动任务拆分；适用 STM32MP135F-DK 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-mp1"
  - "topic/scheduling"
  - "scheduling"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-mp1"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP135F-DK / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 外设/寄存器速查表：事件驱动任务拆分（STM32MP135F-DK）

> **适用型号/版本**：STM32MP1（代表：STM32MP135F-DK）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：STM32MP135F-DK（本页）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦调度与实时性：事件驱动任务拆分（本页）
- 能力口径：STM32MP1 的调度与实时性口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树（本页）
- 表型/平台组：外设/寄存器（stm32 / stm32-mp1）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. **主题定位与适用范围｜事件驱动任务拆分**：STM32MP1（适用 STM32MP135F-DK）采用 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），本页聚焦「事件驱动任务拆分」（调度与实时性，核心关键词调度），核验日期 2026-12-17，本篇编号；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST STM32MP157 Reference Manual RM0436 与页首为准（本篇）。
2. **调度与实时性实例与能力口径**：调度分为两层：Cortex-A7 运行 Linux（CFS/SCHED_FIFO/RR/DEADLINE，PREEMPT_RT 需相应内核设定），Cortex-M4 运行 FreeRTOS 实时任务；A7 与 M4 经 IPCC/RPMSG 通信，实时性需分别测量 Linux 侧 cyclictest 与 M4 侧任务抖动；本篇焦点资源 `PC13（LED/侵入检测）` 与 `SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时）` 用于「事件驱动任务拆分」的最小测试；STM32MP1 的调度与实时性口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇）。
3. **引脚、调试接口与时钟/复位约束｜事件驱动任务拆分**：PC13（LED/侵入检测）；普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇）。
4. **控制器/寄存器/接口设定顺序｜事件驱动任务拆分**：configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW；SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时）；DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST STM32MP157 Reference Manual RM0436 与 SDK 头文件比对（本篇）。
5. **API/命令与工具链调用｜事件驱动任务拆分**：vTaskPrioritySet；osDelay / osThreadGetCount；代表性命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 ITM/TIM 或 SWO 设置（M3/M4/M7 的跟踪输出）、vTaskGetRunTimeStats 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇）。
7. **五类实时主题交叉复核**：除本域调度与实时性（调度）外，同页还需复核 RTOS 内核与并发（RTOS）：+ Cortex-M4F 209 MHz（RTOS/裸机））运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；中断优先级与响应（中断优先级）：中断控制器与优先级：M4：Cortex-M4F NVIC 16 级优先级，A7：GIC-400 分发中断，EXTI 与 GPIO 中断可路由到 M4 或 A7（按 EXTI 路由与…；时钟树与定时源（时钟）：时钟树：外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树，系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCL…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇）。
9. **错误码与现场定位｜事件驱动任务拆分**：vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期；高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）；栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用）` 和 `cmake --build build --target firmware` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇）。
10. **边界条件、版本与低功耗/安全约束**：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；M3/M4/M7 可用 DWT/SWO；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 ITM/TIM 或 SWO 设置（M3/M4/M7 的跟踪输出） 与 vTaskGetRunTimeStats（本篇）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32MP1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32MP1 与目标平台的调度与实时性能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号；依据 ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验） 与 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR），并对照 ST STM32MP157 Reference Manual RM0436 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | RTOS/中断控制器配置寄存器（事件驱动任务拆分） | M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量 | 先时钟/复位再配置；查 SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） 与 vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期；SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） |
| SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） | 时钟/复位/外设使能寄存器（事件驱动任务拆分） | M3/M4/M7 可用 DWT/SWO | 先时钟/复位再配置；查 DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） 与高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）；SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） |
| DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） | 看门狗/低功耗配置寄存器（事件驱动任务拆分） | 实时控制任务采用固定周期 vTaskDelayUntil、避免动态分配与阻塞等待，长耗时工作拆分或下调优先级 | 先时钟/复位再配置；查 ITM/TIM 或 SWO 配置（M3/M4/M7 的跟踪输出） 与栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault）；SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） |
| ITM/TIM 或 SWO 配置（M3/M4/M7 的跟踪输出） | 时基/定时器/比较寄存器（事件驱动任务拆分） | STM32MP1 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟 | 先时钟/复位再配置；查 RCC_MP_AHB4ENSETR 与中断/嵌套过深导致任务栈溢出（无 FPU 型号仍需按字预算栈）；SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） |
| RCC_MP_AHB4ENSETR | 状态/错误/中断清除标志（事件驱动任务拆分） | M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量 | 先时钟/复位再配置；查 RCC_MP_APB1ENSETR 与 HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死；SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） |

## 命令 / 代码片段

```c
// STM32MP1 · STM32MP135F-DK ·  | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
// 主题: 事件驱动任务拆分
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

围绕 STM32MP1 的「事件驱动任务拆分」，先在实板或仿真中复验 ITM/TIM 或 SWO 设置（M3/M4/M7 的跟踪输出），再对照 vTaskGetRunTimeStats 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表）。迁移到同系列相邻型号或其他平台前，先复核 STM32MP1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号）。

## 易错点与边界条件

- vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期（本篇观察项）。
- 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）（本表观察项）。
- 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault）（本篇观察项）。
- 复现边界：的结论以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表）。
- 版本边界：以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页迁移前先核对「事件驱动任务拆分」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ITM/TIM 或 SWO 配置（M3/M4/M7 的跟踪输出） 与 vTaskGetRunTimeStats），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## RTOS/中断/时钟实作任务单

- 任务 A（STM32MP135F-DK）：围绕「事件驱动任务拆分」在 ITM/TIM 或 SWO 设置（M3/M4/M7 的跟踪输出） 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW` 的读回值。
- 任务 B：以 vTaskGetRunTimeStats 作交叉查验，对照 `SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时）` 与 `PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4）` 查验时钟/电平/中断优先级/看门狗状态标志，记录实测数据与日志。
- 任务 C：构造「Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32MP135F-DK｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：调度与实时性（交叉五类）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | STM32MP1 | STM32MP135F-DK
# 主题: 事件驱动任务拆分 | 域: 调度与实时性 | 焦点: ITM/TIM 或 SWO 配置（M3/M4/M7 的跟踪输出）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify  done'
```

## 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器）；USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW / PC13（LED/侵入检测） 的复用、电平、调试口与时钟约束 | |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 5 ms；超时示例 336 ms | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW / DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用）；示例位域 0x1F，按 ST STM32MP157 Reference Manual RM0436 读回 | |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 658 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | |
| 保护/恢复与错误项 | 错误示例：高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32MP135F-DK；保留日志/波形/寄存器读回与版本 | |

- 本页核对顺序：普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） → configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW → 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） → `arm-none-eabi-gcc --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页）。
- 本页唯一与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PC13（LED/侵入检测）（本页）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | PA13/PA14（SWD 调试 M4） | RCC_MP_APB1ENSETR | eTaskGetState | HardFault_Handler（M4 侧非法访问/栈溢出） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | |
| 快照 2（调度与实时性） | PC13（LED/侵入检测） | FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE | vTaskPrioritySet | Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay` | |
| 快照 3（调度与实时性） | 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | osDelay / osThreadGetCount | M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配） | `arm-none-eabi-gcc --version` | |
| 快照 4（调度与实时性） | SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪 | SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） | HAL_GPIO_WritePin（任务心跳引脚） | vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | |
| 快照 5（调度与实时性） | USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList） | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） | DWT->CYCCNT（周期计数，按内核支持） | 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） | `cmake --build build --target firmware` | |
| 快照 6（调度与实时性） | 3V3 电源去耦（高主频/双核瞬态） | ITM/TIM 或 SWO 配置（M3/M4/M7 的跟踪输出） | HAL_SuspendTick / HAL_ResumeTick | 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | |
| 快照 7（调度与实时性） | PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | RCC_MP_AHB4ENSETR | vTaskDelay | 中断/嵌套过深导致任务栈溢出（无 FPU 型号仍需按字预算栈） | `openocd -f board/stm32mp15x_dk2.cfg` | |
| 快照 8（调度与实时性） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | RCC_MP_APB1ENSETR | vTaskDelayUntil | HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | |
| 快照 9（调度与实时性） | PA13/PA14（SWD 调试 M4） | FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE | xTaskGetTickCount | HardFault_Handler（M4 侧非法访问/栈溢出） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay` | |
| 快照 10（调度与实时性） | PC13（LED/侵入检测） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | uxTaskGetStackHighWaterMark | Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用） | `arm-none-eabi-gcc --version` | |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=30ms JITTER=195us LOAD=90% SWITCH=12us DL=0xBA` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | |
| V2 | `PERIOD=45ms JITTER=136us LOAD=76% SWITCH=16us DL=0xC0` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | |
| V3 | `PERIOD=36ms JITTER=22us LOAD=80% SWITCH=30us DL=0xF0` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | |
| V4 | `PERIOD=22ms JITTER=6us LOAD=94% SWITCH=9us DL=0xDD` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | |
| V5 | `PERIOD=6ms JITTER=190us LOAD=43% SWITCH=28us DL=0xD1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | |
| V6 | `PERIOD=40ms JITTER=159us LOAD=32% SWITCH=27us DL=0xA7` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | |
| V7 | `PERIOD=9ms JITTER=88us LOAD=31% SWITCH=29us DL=0x96` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | |
| V8 | `PERIOD=38ms JITTER=117us LOAD=33% SWITCH=16us DL=0xD9` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | |
| V9 | `PERIOD=17ms JITTER=109us LOAD=20% SWITCH=3us DL=0x1A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | |
| V10 | `PERIOD=9ms JITTER=6us LOAD=37% SWITCH=22us DL=0xF6` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明：适用 STM32MP135F-DK，主题「事件驱动任务拆分」，域调度与实时性与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r06-stm32-mp1-periph-004.md)
- [上一轮同类速查表](./r05-stm32-mp1-periph-003.md)

---

**上一篇**：[STM32MP1 外设/寄存器速查表：外部看门狗监控芯片（STM32MP157F-DK2 · R](./r06-stm32-mp1-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32MP1 外设/寄存器速查表：空闲任务与空闲钩子（STM32MP157AAC](./r06-stm32-mp1-periph-004.md)
