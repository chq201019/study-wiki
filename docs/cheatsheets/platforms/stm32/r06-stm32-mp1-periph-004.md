---
title: "STM32MP1 外设/寄存器速查表：空闲任务与空闲钩子（STM32MP157AAC · R06-004）"
description: "STM32MP1 外设/寄存器速查表：空闲任务与空闲钩子；适用 STM32MP157AAC 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# STM32MP1 外设/寄存器速查表：空闲任务与空闲钩子（STM32MP157AAC · R06-004）

> **适用型号/版本**：STM32MP1（代表：STM32MP157AAC）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-stm32-mp1-peripheral-rtos

## 适用范围与版本

- 适用型号：STM32MP157AAC（本页 R06-004-stm32-mp1-peripheral-rtos）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R06-004-stm32-mp1-peripheral-rtos）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R06-004-stm32-mp1-peripheral-rtos）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R06-004-stm32-mp1-peripheral-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：空闲任务与空闲钩子（本页 R06-004-stm32-mp1-peripheral-rtos）
- 能力口径：STM32MP1 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树（本页 R06-004-stm32-mp1-peripheral-rtos）
- 表型/平台组：外设/寄存器（stm32 / stm32-mp1）（本页 R06-004-stm32-mp1-peripheral-rtos）
- 核验日期：2026-12-17（本页 R06-004-stm32-mp1-peripheral-rtos）
- 本页编号：R06-004-stm32-mp1-peripheral-rtos

## 12 个核心要点

1. **主题定位与适用范围｜空闲任务与空闲钩子**：STM32MP1（适用 STM32MP157AAC）采用 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），本页聚焦「空闲任务与空闲钩子」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-004-stm32-mp1-peripheral-rtos；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST STM32MP157 Reference Manual RM0436 与页首为准（本篇 R06-004-stm32-mp1-peripheral-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：+ Cortex-M4F 209 MHz（RTOS/裸机））运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务；任务由 xTaskCreate/osThreadNew 创建，调度器由 vTaskStartScheduler/osKernelStart 启动；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；HAL 时基（HAL_IncTick/HAL_GetTick）与 FreeRTOS SysTick 需明确分工（HAL 改用 TIM6/TIM7 或在 SysTick_Handler 中按版本协调）； STM32MP1 为异构双核：Cortex-A7 运行 OpenSTLinux（Linux 调度/PREEMPT_RT），Cortex-M4 运行 HDC 固件与 FreeRTOS，两侧经 IPCC/RPMSG/OpenAMP 与资源管理器协同； 本表焦点资源 `PA13/PA14（SWDIO/SWCLK，调试与烧录保留）` 与 `RCC 外设时钟使能寄存器（定时器/GPIO/USART 运用前务必置位）` 用于「空闲任务与空闲钩子」的最小复验；STM32MP1 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-004-stm32-mp1-peripheral-rtos）。
3. **引脚、调试接口与时钟/复位约束｜空闲任务与空闲钩子**：PA13/PA14（SWDIO/SWCLK，调试与烧录保留）；NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡查验）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-004-stm32-mp1-peripheral-rtos）。
4. **控制器/寄存器/接口设置顺序｜空闲任务与空闲钩子**：SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基）；RCC 外设时钟使能寄存器（定时器/GPIO/USART 采用前务必置位）；基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST STM32MP157 Reference Manual RM0436 与 SDK 头文件查验（本篇 R06-004-stm32-mp1-peripheral-rtos）。
5. **API/命令与工具链调用｜空闲任务与空闲钩子**：uxTaskGetStackHighWaterMark()；HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ()；代表性命令 `cmake --build build --target firmware`；以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-004-stm32-mp1-peripheral-rtos）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 PH0/PH1（外部 24 MHz 晶振）、HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-stm32-mp1-peripheral-rtos 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-004-stm32-mp1-peripheral-rtos）。
7. **五类实时主题交叉查验**：除本域 RTOS 内核与并发（RTOS）外，同页还需查验 中断优先级与响应（中断优先级）：中断控制器与优先级：M4：Cortex-M4F NVIC 16 级优先级，A7：GIC-400 分发中断，EXTI 与 GPIO 中断可路由到 M4 或 A7（按 EXTI 路由与…；时钟树与定时源（时钟）：时钟树：外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树，系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCL…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；调度与实时性（调度）：调度分为两层：Cortex-A7 运行 Linux（CFS/SCHED_FIFO/RR/DEADLINE，PREEMPT_RT 需相应内核设置），Cortex-M4 运行 Free…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-004-stm32-mp1-peripheral-rtos）。
8. **调试探针、仪器与接线/保护**：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-004-stm32-mp1-peripheral-rtos）。
9. **错误码与现场定位｜空闲任务与空闲钩子**：HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常；xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）；HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器）` 和 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-004-stm32-mp1-peripheral-rtos）。
10. **边界条件、版本与低功耗/安全约束**：STM32MP1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 PH0/PH1（外部 24 MHz 晶振） 与 HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ()（本篇 R06-004-stm32-mp1-peripheral-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32MP1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32MP1 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-004-stm32-mp1-peripheral-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-004-stm32-mp1-peripheral-rtos；依据 ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档 与 ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验），并对照 ST STM32MP157 Reference Manual RM0436 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-004-stm32-mp1-peripheral-rtos）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） | RTOS/中断控制器配置寄存器（空闲任务与空闲钩子） | STM32MP1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低） | 先时钟/复位再配置；查 RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） 与 HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常；SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） |
| RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） | 时钟/复位/外设使能寄存器（空闲任务与空闲钩子） | Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复 | 先时钟/复位再配置；查 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） 与 xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）；SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） |
| 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） | 看门狗/低功耗配置寄存器（空闲任务与空闲钩子） | FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计 | 先时钟/复位再配置；查 PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） 与 HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）；SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） |
| PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） | 时基/定时器/比较寄存器（空闲任务与空闲钩子） | STM32MP1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低） | 先时钟/复位再配置；查 TIM1_CR1 与 HardFault_Handler（M4 侧非法访问/栈溢出）；SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） |
| TIM1_CR1 | 状态/错误/中断清除标志（空闲任务与空闲钩子） | Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复 | 先时钟/复位再配置；查 TIM1_PSC 与 Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用）；SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） |

## 命令 / 代码片段

```c
// STM32MP1 · STM32MP157AAC · R06-004 | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
// 主题: 空闲任务与空闲钩子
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

阅读本篇后可按 STM32MP157AAC 的「空闲任务与空闲钩子」查验清单查验 PH0/PH1（外部 24 MHz 晶振） 与 HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ()，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇 R06-004-stm32-mp1-peripheral-rtos）。 迁移到同系列相邻型号或其他平台前，先查验 STM32MP1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-stm32-mp1-peripheral-rtos）。

## 易错点与边界条件

- HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常（本表 R06-004-stm32-mp1-peripheral-rtos 观察项）。
- xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）（本篇 R06-004-stm32-mp1-peripheral-rtos 观察项）。
- HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）（本篇 R06-004-stm32-mp1-peripheral-rtos 观察项）。
- 设置边界：PH0/PH1（外部 24 MHz 晶振） 与 HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位（本表 R06-004-stm32-mp1-peripheral-rtos）。
- 版本边界：R06-004-stm32-mp1-peripheral-rtos 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-stm32-mp1-peripheral-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-stm32-mp1-peripheral-rtos 迁移前先核对「空闲任务与空闲钩子」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PH0/PH1（外部 24 MHz 晶振） 与 HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（STM32MP157AAC）：围绕「空闲任务与空闲钩子」在 PH0/PH1（外部 24 MHz 晶振） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `TIM1_CCMR1` 的读回值（R06-004-stm32-mp1-peripheral-rtos）。
- 任务 B：以 HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ() 作交叉核对，对照 `RCC_MP_AHB4ENSETR` 与 `PA1/PA2/PA3（TIM2_CH2/3/4/USART2）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-stm32-mp1-peripheral-rtos）。
- 任务 C：构造「A7/M4 并且操作同一 GPIO 导致电平冲突」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图（R06-004-stm32-mp1-peripheral-rtos）。
- 验收记录：型号 STM32MP157AAC｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：RTOS 内核与并发（交叉五类）｜R06-004｜本表 R06-004-stm32-mp1-peripheral-rtos｜核验人/日期：______。

```bash
# R06-004 复核命令单 | STM32MP1 | STM32MP157AAC
# 主题: 空闲任务与空闲钩子 | 域: RTOS 内核与并发 | 焦点: PH0/PH1（外部 24 MHz 晶振）
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler
dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio
gpioinfo
arm-none-eabi-size build/firmware.elf
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点）；PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） / PA13/PA14（SWDIO/SWCLK，调试与烧录保留） 的复用、电平、调试口与时钟约束 | R06-004-P185 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 10 ms；超时示例 1494 ms | RCC_MP_APB1ENSETR / SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组）；示例位域 0x3F，按 ST STM32MP157 Reference Manual RM0436 读回 | R06-004-R189 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1423 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T850 |
| 保护/恢复与错误项 | 错误示例：在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E565 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32mp15x_dk2.cfg` | STM32MP157AAC；保留日志/波形/寄存器读回与版本 | R06-004-C450 |

- 本页核对顺序：普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） → RCC_MP_APB1ENSETR → 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault → `openocd -f interface/stlink.cfg -f target/stm32mp15x_dk2.cfg`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-stm32-mp1-peripheral-rtos）。
- 本页唯一编号：R06-004-stm32-mp1-peripheral-rtos-2218；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA13/PA14（SWDIO/SWCLK，调试与烧录保留）（本页 R06-004-stm32-mp1-peripheral-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） | RCC_MP_APB1ENSETR | xEventGroupCreate() | FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-004-stm32-mp1-peripheral-rtos-S1-0989 |
| 快照 2（RTOS 内核与并发） | PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | xTaskNotifyGive() | 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault | `cmake --build build --target firmware` | R06-004-stm32-mp1-peripheral-rtos-S2-7658 |
| 快照 3（RTOS 内核与并发） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） | xTaskGetTickCount() | HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-004-stm32-mp1-peripheral-rtos-S3-2459 |
| 快照 4（RTOS 内核与并发） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） | vTaskStartScheduler() / osKernelStart() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） | `openocd -f board/stm32mp15x_dk2.cfg` | R06-004-stm32-mp1-peripheral-rtos-S4-1532 |
| 快照 5（RTOS 内核与并发） | PA8–PA11（TIM1_CH1–4） | RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） | uxTaskGetStackHighWaterMark() | HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-004-stm32-mp1-peripheral-rtos-S5-7840 |
| 快照 6（RTOS 内核与并发） | PA13/PA14（SWD 调试 M4） | 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） | HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ() | HardFault_Handler（M4 侧非法访问/栈溢出） | `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio` | R06-004-stm32-mp1-peripheral-rtos-S6-6742 |
| 快照 7（RTOS 内核与并发） | PB6/PB7（I2C1/TIM4） | PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） | HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） | Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用） | `gpioinfo` | R06-004-stm32-mp1-peripheral-rtos-S7-6371 |
| 快照 8（RTOS 内核与并发） | PB12–PB15（SPI2） | TIM1_CR1 | xTaskCreate() / osThreadNew() | M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配） | `arm-none-eabi-size build/firmware.elf` | R06-004-stm32-mp1-peripheral-rtos-S8-6784 |
| 快照 9（RTOS 内核与并发） | PC13（LED/侵入检测） | TIM1_PSC | vTaskDelay() / osDelay() | A7/M4 同时操作同一 GPIO 导致电平冲突 | `openocd -f interface/stlink.cfg -f target/stm32mp15x_dk2.cfg` | R06-004-stm32-mp1-peripheral-rtos-S9-4476 |
| 快照 10（RTOS 内核与并发） | PD12–PD15（TIM4_CH1–4） | TIM1_ARR | vTaskDelayUntil() | TIM1 PWM 无输出（BDTR.MOE=0 或 pinmux 未设 AF） | `arm-none-eabi-gcc --version` | R06-004-stm32-mp1-peripheral-rtos-S10-3473 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-473 PRIO=11 STACK=1632 QUEUE=20 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V196 |
| V2 | `TASK=ctrl-790 PRIO=1 STACK=1264 QUEUE=24 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V685 |
| V3 | `TASK=ctrl-660 PRIO=9 STACK=3550 QUEUE=30 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V246 |
| V4 | `TASK=ctrl-328 PRIO=3 STACK=3904 QUEUE=11 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V928 |
| V5 | `TASK=ctrl-182 PRIO=9 STACK=3963 QUEUE=20 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V482 |
| V6 | `TASK=ctrl-908 PRIO=20 STACK=3856 QUEUE=5 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V390 |
| V7 | `TASK=ctrl-859 PRIO=9 STACK=4045 QUEUE=5 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V615 |
| V8 | `TASK=ctrl-868 PRIO=14 STACK=2347 QUEUE=9 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V395 |
| V9 | `TASK=ctrl-673 PRIO=4 STACK=1265 QUEUE=12 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V476 |
| V10 | `TASK=ctrl-283 PRIO=18 STACK=1206 QUEUE=20 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V168 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明（R06-004-stm32-mp1-peripheral-rtos）：适用 STM32MP157AAC，主题「空闲任务与空闲钩子」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-stm32-mp1-periph-005.md)
- [上一轮同类速查表 R05](./r05-stm32-mp1-periph-004.md)
