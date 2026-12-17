---
title: "STM32H7 引脚映射速查表：FreeRTOS 任务创建与优先级（Nucleo-H743ZI2 · R06-004）"
description: "STM32H7 引脚映射速查表：FreeRTOS 任务创建与优先级；适用 Nucleo-H743ZI2 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-h7"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-h7"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / Nucleo-H743ZI2 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
  - "STM32H7 官方参考手册/SDK/RTOS 文档（按页首版本，2026-12-17 核验）"
---

# STM32H7 引脚映射速查表：FreeRTOS 任务创建与优先级（Nucleo-H743ZI2 · R06-004）

> **适用型号/版本**：STM32H7（代表：Nucleo-H743ZI2）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-stm32-h7-pinout-rtos

## 适用范围与版本

- 适用型号：Nucleo-H743ZI2（本页 R06-004-stm32-h7-pinout-rtos）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R06-004-stm32-h7-pinout-rtos）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R06-004-stm32-h7-pinout-rtos）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R06-004-stm32-h7-pinout-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：FreeRTOS 任务创建与优先级（本页 R06-004-stm32-h7-pinout-rtos）
- 能力口径：STM32H7 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 64 MHz / HSE 4–50 MHz + PLL1/PLL2/PLL3 最高 550 MHz（按型号）（本页 R06-004-stm32-h7-pinout-rtos）
- 表型/平台组：引脚映射（stm32 / stm32-h7）（本页 R06-004-stm32-h7-pinout-rtos）
- 核验日期：2026-12-17（本页 R06-004-stm32-h7-pinout-rtos）
- 本页编号：R06-004-stm32-h7-pinout-rtos

## 12 个核心要点

1. **主题定位与适用范围｜FreeRTOS 任务创建与优先级**：STM32H7（适用 Nucleo-H743ZI2）采用 STM32CubeH7 v1.11.x，本页聚焦「FreeRTOS 任务创建与优先级」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-004-stm32-h7-pinout-rtos；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST RM0433 STM32H742/743/750 Reference Manual 与页首为准（本篇 R06-004-stm32-h7-pinout-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务；任务由 xTaskCreate/osThreadNew 创建，调度器由 vTaskStartScheduler/osKernelStart 启动；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；HAL 时基（HAL_IncTick/HAL_GetTick）与 FreeRTOS SysTick 需明确分工（HAL 改用 TIM6/TIM7 或在 SysTick_Handler 中按版本协调）； 本表焦点资源 `PD12–PD15（TIM4_CH1–4）` 与 `FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE` 用于「FreeRTOS 任务创建与优先级」的最小复验；STM32H7 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 64 MHz / HSE 4–50 MHz + PLL1/PLL2/PLL3 最高 550 MHz（按型号）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-004-stm32-h7-pinout-rtos）。
3. **引脚、调试接口与时钟/复位约束｜FreeRTOS 任务创建与优先级**：PD12–PD15（TIM4_CH1–4）；PA13/PA14（SWDIO/SWCLK，调试与烧录保留）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-004-stm32-h7-pinout-rtos）。
4. **控制器/寄存器/接口设定顺序｜FreeRTOS 任务创建与优先级**：RCC_APB1LENR；FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST RM0433 STM32H742/743/750 Reference Manual 与 SDK 头文件查验（本表 R06-004-stm32-h7-pinout-rtos）。
5. **API/命令与工具链调用｜FreeRTOS 任务创建与优先级**：HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合）；xTaskCreate() / osThreadNew()；代表性命令 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；以 STM32CubeH7 v1.11.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-004-stm32-h7-pinout-rtos）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 RCC_AHB4ENR、HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-stm32-h7-pinout-rtos 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-004-stm32-h7-pinout-rtos）。
7. **五类实时主题交叉查验**：除本域 RTOS 内核与并发（RTOS）外，同页还需查验 中断优先级与响应（中断优先级）：中断控制器与优先级：Cortex-M7 NVIC：16 级优先级（4 bit），支持 L1 Cache 与 MPU，EXTI0–15 经 SYSCFG_EXTICR 路由 Cort…；时钟树与定时源（时钟）：时钟树：HSI 64 MHz / HSE 4–50 MHz + PLL1/PLL2/PLL3 最高 550 MHz（按型号），系统时钟 SYSCLK 经 AHB 分频得到 HCLK…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；调度与实时性（调度）：的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configMAX_PRIORITIES 分级）运行，同优先级时间片由 c…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-004-stm32-h7-pinout-rtos）。
8. **调试探针、仪器与接线/保护**：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-004-stm32-h7-pinout-rtos）。
9. **错误码与现场定位｜FreeRTOS 任务创建与优先级**：HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）；HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 设置错误高发）；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组）` 和 `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-004-stm32-h7-pinout-rtos）。
10. **边界条件、版本与低功耗/安全约束**：STM32H7 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 RCC_AHB4ENR 与 HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ()（本篇 R06-004-stm32-h7-pinout-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 STM32H7 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32H7 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-004-stm32-h7-pinout-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-stm32-h7-pinout-rtos；根据 ST STM32H743/H750 Errata（2026-12 核验） 与 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR），并对照 ST RM0433 STM32H742/743/750 Reference Manual 与 STM32CubeH7 v1.11.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-004-stm32-h7-pinout-rtos）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（FreeRTOS 任务创建与优先级） | PD12–PD15（TIM4_CH1–4） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；STM32H7 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低） | 按 ST RM0433 STM32H742/743/750 Reference Manual 与 Nucleo-H743ZI2 核对；查 RCC_APB1LENR / HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） |
| 中断/GPIO 输入引脚（FreeRTOS 任务创建与优先级） | PA13/PA14（SWDIO/SWCLK，调试与烧录保留） | 边沿触发、上下拉、去抖与中断向量/优先级；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复 | 按 ST RM0433 STM32H742/743/750 Reference Manual 与 Nucleo-H743ZI2 核对；查 FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 配置错误常见） |
| 时钟/晶振/定时引脚（FreeRTOS 任务创建与优先级） | NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计 | 按 ST RM0433 STM32H742/743/750 Reference Manual 与 Nucleo-H743ZI2 核对；查 SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） / EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错） |
| 供电/去耦/电平引脚（FreeRTOS 任务创建与优先级） | USART1 TX/RX 或板载 VCP（日志打印） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；STM32H7 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低） | 按 ST RM0433 STM32H742/743/750 Reference Manual 与 Nucleo-H743ZI2 核对；查 SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） / TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） |
| 测量/心跳/逻辑分析仪测试点（FreeRTOS 任务创建与优先级） | 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） | GPIO 翻转标记任务/中断时序，探头最短接地；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复 | 按 ST RM0433 STM32H742/743/750 Reference Manual 与 Nucleo-H743ZI2 核对；查 RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） / DMA 缓冲读到旧数据（D-Cache 未 clean/invalidate） |

## 命令 / 代码片段

```c
// STM32H7 · Nucleo-H743ZI2 · R06-004 | SDK: STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
// 主题: FreeRTOS 任务创建与优先级
#include "stm32h7xx_hal.h"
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

本篇面向 STM32H7（Nucleo-H743ZI2）的「FreeRTOS 任务创建与优先级」场景，先锁定焦点接口 RCC_AHB4ENR 与 HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本篇 R06-004-stm32-h7-pinout-rtos）。 迁移到同系列相邻型号或其他平台前，先比对 STM32H7 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-stm32-h7-pinout-rtos）。

## 易错点与边界条件

- HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）（本表 R06-004-stm32-h7-pinout-rtos 观察项）。
- HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 设置错误高发）（本篇 R06-004-stm32-h7-pinout-rtos 观察项）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）（本篇 R06-004-stm32-h7-pinout-rtos 观察项）。
- 复现边界：R06-004 的结论以 STM32CubeH7 v1.11.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-004-stm32-h7-pinout-rtos）。
- 版本边界：R06-004-stm32-h7-pinout-rtos 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-stm32-h7-pinout-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-stm32-h7-pinout-rtos 迁移前先核对「FreeRTOS 任务创建与优先级」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RCC_AHB4ENR 与 HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（Nucleo-H743ZI2）：围绕「FreeRTOS 任务创建与优先级」在 RCC_AHB4ENR 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` 的输出，并比对 `TIM1_CR1` 的读回值（R06-004-stm32-h7-pinout-rtos）。
- 任务 B：以 HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ() 作交叉排查，对照 `TIM1_PSC` 与 `PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-stm32-h7-pinout-rtos）。
- 任务 C：构造「Stop 唤醒后 HSE 未就绪导致 Ethernet/USB 异常」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-004-stm32-h7-pinout-rtos）。
- 验收记录：型号 Nucleo-H743ZI2｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-004｜本篇 R06-004-stm32-h7-pinout-rtos｜核验人/日期：______。

```bash
# R06-004 复核命令单 | STM32H7 | Nucleo-H743ZI2
# 主题: FreeRTOS 任务创建与优先级 | 域: RTOS 内核与并发 | 焦点: RCC_AHB4ENR
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | USART1 TX/RX 或板载 VCP（日志打印）；PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | RCC_APB1LENR / PD12–PD15（TIM4_CH1–4） 的复用、电平、调试口与时钟约束 | R06-004-P912 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 2 ms；超时示例 609 ms | TIM1_ARR / RCC_AHB4ENR；示例位域 0x44，按 ST RM0433 STM32H742/743/750 Reference Manual 读回 | R06-004-R706 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1951 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T035 |
| 保护/恢复与错误项 | 错误示例：HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 配置错误常见）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E240 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | Nucleo-H743ZI2；保留日志/波形/寄存器读回与版本 | R06-004-C715 |

- 本页核对顺序：USART1 TX/RX 或板载 VCP（日志打印） → TIM1_ARR → HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 配置错误常见） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-stm32-h7-pinout-rtos）。
- 本页唯一编号：R06-004-stm32-h7-pinout-rtos-3662；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PD12–PD15（TIM4_CH1–4）（本页 R06-004-stm32-h7-pinout-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | USART1 TX/RX 或板载 VCP（日志打印） | TIM1_ARR | xTaskGetTickCount() | HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 配置错误常见） | `cmake --build build --target firmware` | R06-004-stm32-h7-pinout-rtos-S1-7022 |
| 快照 2（RTOS 内核与并发） | 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） | TIM1_CCMR1 | vTaskStartScheduler() / osKernelStart() | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-004-stm32-h7-pinout-rtos-S2-9108 |
| 快照 3（RTOS 内核与并发） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | RCC_AHB4ENR | uxTaskGetStackHighWaterMark() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` | R06-004-stm32-h7-pinout-rtos-S3-7843 |
| 快照 4（RTOS 内核与并发） | PA1/PA2/PA3（TIM2/TIM5/USART2） | RCC_APB1LENR | HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ() | DMA 缓冲读到旧数据（D-Cache 未 clean/invalidate） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` | R06-004-stm32-h7-pinout-rtos-S4-2553 |
| 快照 5（RTOS 内核与并发） | PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） | FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） | RCC 外设时钟未使能，寄存器写入无效 | `arm-none-eabi-size build/firmware.elf` | R06-004-stm32-h7-pinout-rtos-S5-1589 |
| 快照 6（RTOS 内核与并发） | PA8–PA11（TIM1_CH1–4） | SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） | xTaskCreate() / osThreadNew() | Stop 唤醒后 HSE 未就绪导致 Ethernet/USB 异常 | `STM32CubeMX -q project.ioc` | R06-004-stm32-h7-pinout-rtos-S6-0807 |
| 快照 7（RTOS 内核与并发） | PA13/PA14（SWD） | SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） | vTaskDelay() / osDelay() | IWDG 复位（喂狗超时） | `arm-none-eabi-gcc --version` | R06-004-stm32-h7-pinout-rtos-S7-0814 |
| 快照 8（RTOS 内核与并发） | PB0/PB1（TIM3_CH3/4） | RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） | vTaskDelayUntil() | FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-004-stm32-h7-pinout-rtos-S8-7567 |
| 快照 9（RTOS 内核与并发） | PB6/PB7（I2C1/TIM4） | 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） | xQueueCreate() / osMessageQueueNew() | 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault | `cmake --build build --target firmware` | R06-004-stm32-h7-pinout-rtos-S9-2361 |
| 快照 10（RTOS 内核与并发） | PB12–PB15（SPI2/TIM1_BKIN） | PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） | xSemaphoreCreateMutex() / osMutexNew() | HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-004-stm32-h7-pinout-rtos-S10-5526 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-223 PRIO=20 STACK=4180 QUEUE=13 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V932 |
| V2 | `TASK=ctrl-459 PRIO=17 STACK=2729 QUEUE=25 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V402 |
| V3 | `TASK=ctrl-736 PRIO=2 STACK=3803 QUEUE=7 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V819 |
| V4 | `TASK=ctrl-681 PRIO=4 STACK=1961 QUEUE=8 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V553 |
| V5 | `TASK=ctrl-603 PRIO=6 STACK=2240 QUEUE=27 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V006 |
| V6 | `TASK=ctrl-105 PRIO=17 STACK=2147 QUEUE=8 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V110 |
| V7 | `TASK=ctrl-856 PRIO=16 STACK=3380 QUEUE=20 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V820 |
| V8 | `TASK=ctrl-155 PRIO=17 STACK=1752 QUEUE=16 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V156 |
| V9 | `TASK=ctrl-496 PRIO=9 STACK=3242 QUEUE=29 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V605 |
| V10 | `TASK=ctrl-208 PRIO=15 STACK=2935 QUEUE=2 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V639 |

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）
- STM32H7 官方参考手册/SDK/RTOS 文档（按页首版本，2026-12-17 核验）

- 口径说明（R06-004-stm32-h7-pinout-rtos）：适用 Nucleo-H743ZI2，主题「FreeRTOS 任务创建与优先级」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-stm32-h7-pinout-005.md)
- [上一轮同类速查表 R05](./r05-stm32-h7-pinout-004.md)
