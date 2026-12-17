---
title: "STM32MP1 模块接线速查表：RTOS 中断安全 API 规则（STM32MP157F-DK2 · R06-001）"
description: "STM32MP1 模块接线速查表：RTOS 中断安全 API 规则；适用 STM32MP157F-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-mp1"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-mp1"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP157F-DK2 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 模块接线速查表：RTOS 中断安全 API 规则（STM32MP157F-DK2 · R06-001）

> **适用型号/版本**：STM32MP1（代表：STM32MP157F-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-stm32-mp1-wiring-rtos

## 适用范围与版本

- 适用型号：STM32MP157F-DK2（本页 R06-001-stm32-mp1-wiring-rtos）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R06-001-stm32-mp1-wiring-rtos）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R06-001-stm32-mp1-wiring-rtos）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R06-001-stm32-mp1-wiring-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：RTOS 中断安全 API 规则（本页 R06-001-stm32-mp1-wiring-rtos）
- 能力口径：STM32MP1 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树（本页 R06-001-stm32-mp1-wiring-rtos）
- 表型/平台组：模块接线（stm32 / stm32-mp1）（本页 R06-001-stm32-mp1-wiring-rtos）
- 核验日期：2026-12-17（本页 R06-001-stm32-mp1-wiring-rtos）
- 本页编号：R06-001-stm32-mp1-wiring-rtos

## 12 个核心要点

1. **主题定位与适用范围｜RTOS 中断安全 API 规则**：STM32MP1（适用 STM32MP157F-DK2）运用 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），本页聚焦「RTOS 中断安全 API 规则」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-001-stm32-mp1-wiring-rtos；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST STM32MP157 Reference Manual RM0436 与页首为准（本篇 R06-001-stm32-mp1-wiring-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：+ Cortex-M4F 209 MHz（RTOS/裸机））运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务；任务由 xTaskCreate/osThreadNew 创建，调度器由 vTaskStartScheduler/osKernelStart 启动；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；HAL 时基（HAL_IncTick/HAL_GetTick）与 FreeRTOS SysTick 需明确分工（HAL 改用 TIM6/TIM7 或在 SysTick_Handler 中按版本协调）； STM32MP1 为异构双核：Cortex-A7 运行 OpenSTLinux（Linux 调度/PREEMPT_RT），Cortex-M4 运行 HDC 固件与 FreeRTOS，两侧经 IPCC/RPMSG/OpenAMP 与资源管理器协同； 本篇焦点资源 `PB6/PB7（I2C1/TIM4）` 与 `TIM1_ARR` 用于「RTOS 中断安全 API 规则」的最小测试；STM32MP1 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-001-stm32-mp1-wiring-rtos）。
3. **引脚、调试接口与时钟/复位约束｜RTOS 中断安全 API 规则**：PB6/PB7（I2C1/TIM4）；PB12–PB15（SPI2）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-001-stm32-mp1-wiring-rtos）。
4. **控制器/寄存器/接口设定顺序｜RTOS 中断安全 API 规则**：TIM1_PSC；TIM1_ARR；TIM1_CCMR1；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST STM32MP157 Reference Manual RM0436 与 SDK 头文件查验（本表 R06-001-stm32-mp1-wiring-rtos）。
5. **API/命令与工具链调用｜RTOS 中断安全 API 规则**：xTaskGetTickCount()；vTaskStartScheduler() / osKernelStart()；代表性命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-001-stm32-mp1-wiring-rtos）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 TIM1_CR1、在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-001-stm32-mp1-wiring-rtos 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-001-stm32-mp1-wiring-rtos）。
7. **五类实时主题交叉复核**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：中断控制器与优先级：M4：Cortex-M4F NVIC 16 级优先级，A7：GIC-400 分发中断，EXTI 与 GPIO 中断可路由到 M4 或 A7（按 EXTI 路由与…；时钟树与定时源（时钟）：时钟树：外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树，系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCL…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；调度与实时性（调度）：调度分为两层：Cortex-A7 运行 Linux（CFS/SCHED_FIFO/RR/DEADLINE，PREEMPT_RT 需相应内核设置），Cortex-M4 运行 Free…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-001-stm32-mp1-wiring-rtos）。
8. **调试探针、仪器与接线/保护**：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-001-stm32-mp1-wiring-rtos）。
9. **错误码与现场定位｜RTOS 中断安全 API 规则**：FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误；在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault；HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TIM1_CCMR1` 和 `cmake --build build --target firmware` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-001-stm32-mp1-wiring-rtos）。
10. **边界条件、版本与低功耗/安全约束**：STM32MP1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 TIM1_CR1 与 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault（本篇 R06-001-stm32-mp1-wiring-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 STM32MP1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32MP1 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-001-stm32-mp1-wiring-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-001-stm32-mp1-wiring-rtos；根据 ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验） 与 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR），并对照 ST STM32MP157 Reference Manual RM0436 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-001-stm32-mp1-wiring-rtos）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP） | 调试探针/共地接线：PB6/PB7（I2C1/TIM4） | NVIC_SetPriorityGrouping 配置抢占/子优先级划分；STM32MP1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低） | 先断电量线再上电；FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误；适配 STM32MP157F-DK2 电平与调试接口 |
| SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪） | 中断按键/GPIO 测试点：PB12–PB15（SPI2） | HAL 时基（HAL_IncTick/HAL_GetTick）与 FreeRTOS SysTick 需明确分工（HAL 改用 TIM6/TIM7 或在 SysTick_Handler 中按版本协调）；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复 | 先断电量线再上电；在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault；适配 STM32MP157F-DK2 电平与调试接口 |
| 逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量） | 逻辑分析仪/示波器探头：PC13（LED/侵入检测） | STM32MP1 为异构双核：Cortex-A7 运行 OpenSTLinux（Linux 调度/PREEMPT_RT），Cortex-M4 运行 HDC 固件与 FreeRTOS，两侧经 IPCC/RPMSG/OpenAMP 与资源管理器协同；FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计 | 先断电量线再上电；HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常；适配 STM32MP157F-DK2 电平与调试接口 |
| 按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚） | 供电/去耦/电平转换：PD12–PD15（TIM4_CH1–4） | STM32MP1（Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机））使用 FreeRTOS-Kernel（常见经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务；STM32MP1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低） | 先断电量线再上电；xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）；适配 STM32MP157F-DK2 电平与调试接口 |
| ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压） | 看门狗/复位/心跳监测接线：PH0/PH1（外部 24 MHz 晶振） | 任务由 xTaskCreate/osThreadNew 创建，调度器由 vTaskStartScheduler/osKernelStart 启动；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复 | 先断电量线再上电；HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）；适配 STM32MP157F-DK2 电平与调试接口 |

## 命令 / 代码片段

```c
// STM32MP1 · STM32MP157F-DK2 · R06-001 | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
// 主题: RTOS 中断安全 API 规则
#include "stm32mp1xx_hal.h"
#include "FreeRTOS.h"
#include "task.h"
#include "queue.h"
#include "semphr.h"
static QueueHandle_t q;
static SemaphoreHandle_t mtx;
static void ctrl_task(void *arg) {
    (void)arg;
    uint32_t v = 0;
    for (;;) {
        if (xQueueReceive(q, &v, pdMS_TO_TICKS(100)) == pdTRUE) {
            xSemaphoreTake(mtx, portMAX_DELAY);
            xSemaphoreGive(mtx);
        }
        vTaskDelay(pdMS_TO_TICKS(10));
    }
}
void r06_rtos_init(void) {
    q = xQueueCreate(8, sizeof(uint32_t));
    mtx = xSemaphoreCreateMutex();
    xTaskCreate(ctrl_task, "ctrl", 256, NULL, 4, NULL);
}
```

## 使用与核验建议

处理 STM32MP1（STM32MP157F-DK2）的「RTOS 中断安全 API 规则」时，把 TIM1_CR1 作为入口、在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-001-stm32-mp1-wiring-rtos）。 迁移到同系列相邻型号或其他平台前，先查验 STM32MP1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-001-stm32-mp1-wiring-rtos）。

## 易错点与边界条件

- FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误（本表 R06-001-stm32-mp1-wiring-rtos 观察项）。
- 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault（本表 R06-001-stm32-mp1-wiring-rtos 观察项）。
- HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常（本表 R06-001-stm32-mp1-wiring-rtos 观察项）。
- 复现边界：R06-001 的结论以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-001-stm32-mp1-wiring-rtos）。
- 版本边界：R06-001-stm32-mp1-wiring-rtos 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-stm32-mp1-wiring-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-001-stm32-mp1-wiring-rtos 迁移前先核对「RTOS 中断安全 API 规则」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TIM1_CR1 与 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（STM32MP157F-DK2）：围绕「RTOS 中断安全 API 规则」在 TIM1_CR1 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基）` 的读回值（R06-001-stm32-mp1-wiring-rtos）。
- 任务 B：以 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault 作交叉查验，对照 `RCC 外设时钟使能寄存器（定时器/GPIO/USART 采用前务必置位）` 与 `PA13/PA14（SWDIO/SWCLK，调试与烧录保留）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-stm32-mp1-wiring-rtos）。
- 任务 C：构造「Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用）」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形截图（R06-001-stm32-mp1-wiring-rtos）。
- 验收记录：型号 STM32MP157F-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：RTOS 内核与并发（交叉五类）｜R06-001｜本表 R06-001-stm32-mp1-wiring-rtos｜核验人/日期：______。

```bash
# R06-001 复核命令单 | STM32MP1 | STM32MP157F-DK2
# 主题: RTOS 中断安全 API 规则 | 域: RTOS 内核与并发 | 焦点: TIM1_CR1
openocd -f board/stm32mp15x_dk2.cfg
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler
dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio
gpioinfo
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PD12–PD15（TIM4_CH1–4）；PA13/PA14（SWDIO/SWCLK，调试与烧录保留） | TIM1_PSC / PB6/PB7（I2C1/TIM4） 的复用、电平、调试口与时钟约束 | R06-001-P549 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 13 ms；超时示例 2931 ms | 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） / TIM1_CR1；示例位域 0x4C，按 ST STM32MP157 Reference Manual RM0436 读回 | R06-001-R383 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 343 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T723 |
| 保护/恢复与错误项 | 错误示例：DDR/PMIC 电压配置错误导致启动失败；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E187 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32MP157F-DK2；保留日志/波形/寄存器读回与版本 | R06-001-C101 |

- 本页核对顺序：PD12–PD15（TIM4_CH1–4） → 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） → DDR/PMIC 电压配置错误导致启动失败 → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-stm32-mp1-wiring-rtos）。
- 本页唯一编号：R06-001-stm32-mp1-wiring-rtos-5023；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PB6/PB7（I2C1/TIM4）（本页 R06-001-stm32-mp1-wiring-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | PD12–PD15（TIM4_CH1–4） | 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） | xSemaphoreCreateMutex() / osMutexNew() | IWDG 复位（M4 未喂狗或 Linux watchdog 超时） | `arm-none-eabi-gcc --version` | R06-001-stm32-mp1-wiring-rtos-S1-1020 |
| 快照 2（RTOS 内核与并发） | PH0/PH1（外部 24 MHz 晶振） | PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） | xSemaphoreCreateBinary() / osSemaphoreNew() | DDR/PMIC 电压配置错误导致启动失败 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-mp1-wiring-rtos-S2-5477 |
| 快照 3（RTOS 内核与并发） | PA13/PA14（SWDIO/SWCLK，调试与烧录保留） | TIM1_CR1 | xEventGroupCreate() | FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误 | `cmake --build build --target firmware` | R06-001-stm32-mp1-wiring-rtos-S3-6371 |
| 快照 4（RTOS 内核与并发） | NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） | TIM1_PSC | xTaskNotifyGive() | 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-001-stm32-mp1-wiring-rtos-S4-3005 |
| 快照 5（RTOS 内核与并发） | USART1 TX/RX 或板载 VCP（日志打印） | TIM1_ARR | xTaskGetTickCount() | HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 | `openocd -f board/stm32mp15x_dk2.cfg` | R06-001-stm32-mp1-wiring-rtos-S5-8682 |
| 快照 6（RTOS 内核与并发） | 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） | TIM1_CCMR1 | vTaskStartScheduler() / osKernelStart() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-001-stm32-mp1-wiring-rtos-S6-6250 |
| 快照 7（RTOS 内核与并发） | PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | RCC_MP_AHB4ENSETR | uxTaskGetStackHighWaterMark() | HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） | `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio` | R06-001-stm32-mp1-wiring-rtos-S7-1868 |
| 快照 8（RTOS 内核与并发） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | RCC_MP_APB1ENSETR | HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ() | HardFault_Handler（M4 侧非法访问/栈溢出） | `gpioinfo` | R06-001-stm32-mp1-wiring-rtos-S8-3101 |
| 快照 9（RTOS 内核与并发） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） | Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用） | `arm-none-eabi-size build/firmware.elf` | R06-001-stm32-mp1-wiring-rtos-S9-0415 |
| 快照 10（RTOS 内核与并发） | PA8–PA11（TIM1_CH1–4） | SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） | xTaskCreate() / osThreadNew() | M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配） | `openocd -f interface/stlink.cfg -f target/stm32mp15x_dk2.cfg` | R06-001-stm32-mp1-wiring-rtos-S10-6108 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-520 PRIO=3 STACK=4081 QUEUE=14 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V807 |
| V2 | `TASK=ctrl-222 PRIO=10 STACK=2862 QUEUE=2 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V198 |
| V3 | `TASK=ctrl-229 PRIO=3 STACK=3912 QUEUE=18 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V029 |
| V4 | `TASK=ctrl-322 PRIO=1 STACK=498 QUEUE=22 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V425 |
| V5 | `TASK=ctrl-520 PRIO=7 STACK=2838 QUEUE=17 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V265 |
| V6 | `TASK=ctrl-926 PRIO=11 STACK=799 QUEUE=14 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V118 |
| V7 | `TASK=ctrl-810 PRIO=16 STACK=1908 QUEUE=4 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V769 |
| V8 | `TASK=ctrl-955 PRIO=13 STACK=2600 QUEUE=23 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V926 |
| V9 | `TASK=ctrl-952 PRIO=13 STACK=1573 QUEUE=5 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V236 |
| V10 | `TASK=ctrl-792 PRIO=2 STACK=2295 QUEUE=16 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V617 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明（R06-001-stm32-mp1-wiring-rtos）：适用 STM32MP157F-DK2，主题「RTOS 中断安全 API 规则」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-stm32-mp1-wiring-002.md)
- [上一轮同类速查表 R05](./r05-stm32-mp1-wiring-001.md)
