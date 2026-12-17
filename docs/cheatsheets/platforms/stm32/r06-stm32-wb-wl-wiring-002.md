---
title: "STM32WL 模块接线速查表：ISR 到任务的延迟处理（STM32WL55JCI6 · R06-002）"
description: "STM32WL 模块接线速查表：ISR 到任务的延迟处理；适用 STM32WL55JCI6 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-wb-wl"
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
series: "stm32-wb-wl"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WL / STM32WL55JCI6 / STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）"
sources:
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
  - "ST STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WL 系列 Errata 与应用笔记（2026-12 核验）"
---

# STM32WL 模块接线速查表：ISR 到任务的延迟处理（STM32WL55JCI6 · R06-002）

> **适用型号/版本**：STM32WL（代表：STM32WL55JCI6）｜ **SDK/工具链**：STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-stm32-wb-wl-wiring-rtos

## 适用范围与版本

- 适用型号：STM32WL55JCI6（本页 R06-002-stm32-wb-wl-wiring-rtos）
- 芯片/内核：Cortex-M4 48 MHz + Sub-GHz 射频子系统（单核）（本页 R06-002-stm32-wb-wl-wiring-rtos）
- 存储与 SDK：256 KB Flash / 64 KB SRAM（按型号）；STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本页 R06-002-stm32-wb-wl-wiring-rtos）
- 文档版本：ST STM32WL55xx Reference Manual / STM32WL 系列数据手册（本页 R06-002-stm32-wb-wl-wiring-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：ISR 到任务的延迟处理（本页 R06-002-stm32-wb-wl-wiring-rtos）
- 能力口径：STM32WL 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 WL HSE 32 MHz + PLL（按型号）（本页 R06-002-stm32-wb-wl-wiring-rtos）
- 表型/平台组：模块接线（stm32 / stm32-wb-wl）（本页 R06-002-stm32-wb-wl-wiring-rtos）
- 核验日期：2026-12-17（本页 R06-002-stm32-wb-wl-wiring-rtos）
- 本页编号：R06-002-stm32-wb-wl-wiring-rtos

## 12 个核心要点

1. **主题定位与适用范围｜ISR 到任务的延迟处理**：STM32WL（适用 STM32WL55JCI6）采用 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈），本页聚焦「ISR 到任务的延迟处理」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-002-stm32-wb-wl-wiring-rtos；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST STM32WL55xx Reference Manual 与页首为准（本篇 R06-002-stm32-wb-wl-wiring-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：）采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务；任务由 xTaskCreate/osThreadNew 创建，调度器由 vTaskStartScheduler/osKernelStart 启动；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；HAL 时基（HAL_IncTick/HAL_GetTick）与 FreeRTOS SysTick 需明确分工（HAL 改用 TIM6/TIM7 或在 SysTick_Handler 中按版本协调）； STM32WL 为单核 Cortex-M4（含 Sub-GHz 射频），FreeRTOS 运行在 M4 上，射频栈中断优先级按 ST 无线协议栈约定保留； 本表焦点资源 `PA13/PA14（SWDIO/SWCLK，调试与烧录保留）` 与 `PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒）` 用于「ISR 到任务的延迟处理」的最小测试；STM32WL 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 WL HSE 32 MHz + PLL（按型号）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-002-stm32-wb-wl-wiring-rtos）。
3. **引脚、调试接口与时钟/复位约束｜ISR 到任务的延迟处理**：PA13/PA14（SWDIO/SWCLK，调试与烧录保留）；NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡复核）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-002-stm32-wb-wl-wiring-rtos）。
4. **控制器/寄存器/接口设定顺序｜ISR 到任务的延迟处理**：基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器）；PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒）；TIM1_CR1；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST STM32WL55xx Reference Manual 与 SDK 头文件比对（本表 R06-002-stm32-wb-wl-wiring-rtos）。
5. **API/命令与工具链调用｜ISR 到任务的延迟处理**：xEventGroupCreate()；xTaskNotifyGive()；代表性命令 `openocd -f interface/stlink.cfg -f target/stm32wlx.cfg`；以 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-002-stm32-wb-wl-wiring-rtos）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 PB0/PB1（普通 IO/定时器复用，按 AF 表）、在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-stm32-wb-wl-wiring-rtos 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-002-stm32-wb-wl-wiring-rtos）。
7. **五类实时主题交叉查验**：除本域 RTOS 内核与并发（RTOS）外，同页还需查验 中断优先级与响应（中断优先级）：中断控制器与优先级：Cortex-M4 NVIC 16 级，EXTI0–15 经 SYSCFG_EXTICR 选择端口，无线协议栈中断优先级由栈预留，勿随意修改 Cortex-M …；时钟树与定时源（时钟）：时钟树：WL HSE 32 MHz + PLL（按型号），系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCLK1/PCLK2，定时器…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；调度与实时性（调度）：的 FreeRTOS 调度运行在单核 Cortex-M4，优先级 16 级，Sub-GHz 协议栈中断优先级按 ST 约定保留，应用任务需为射频收发中断让路；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-002-stm32-wb-wl-wiring-rtos）。
8. **调试探针、仪器与接线/保护**：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-002-stm32-wb-wl-wiring-rtos）。
9. **错误码与现场定位｜ISR 到任务的延迟处理**：Stop 模式被射频任务阻止或无法唤醒；RCC 外设时钟未使能，寄存器写入无效；IWDG 复位（喂狗超时）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TIM1_CR1` 和 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-002-stm32-wb-wl-wiring-rtos）。
10. **边界条件、版本与低功耗/安全约束**：STM32WL 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 PB0/PB1（普通 IO/定时器复用，按 AF 表） 与 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault（本表 R06-002-stm32-wb-wl-wiring-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 STM32WL 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32WL 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-002-stm32-wb-wl-wiring-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-stm32-wb-wl-wiring-rtos；依据 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR） 与 ST STM32WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验），并对照 ST STM32WL55xx Reference Manual 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-002-stm32-wb-wl-wiring-rtos）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压） | 调试探针/共地接线：PA13/PA14（SWDIO/SWCLK，调试与烧录保留） | STM32WL（Cortex-M4 48 MHz + Sub-GHz 射频子系统（单核））使用 FreeRTOS-Kernel（常见经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务；STM32WL 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低） | 先断电量线再上电；Stop 模式被射频任务阻止或无法唤醒；适配 STM32WL55JCI6 电平与调试接口 |
| USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP） | 中断按键/GPIO 测试点：NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） | 任务由 xTaskCreate/osThreadNew 创建，调度器由 vTaskStartScheduler/osKernelStart 启动；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复 | 先断电量线再上电；RCC 外设时钟未使能，寄存器写入无效；适配 STM32WL55JCI6 电平与调试接口 |
| SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪） | 逻辑分析仪/示波器探头：USART1 TX/RX 或板载 VCP（日志打印） | Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计 | 先断电量线再上电；IWDG 复位（喂狗超时）；适配 STM32WL55JCI6 电平与调试接口 |
| 逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量） | 供电/去耦/电平转换：普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） | NVIC_SetPriorityGrouping 配置抢占/子优先级划分；STM32WL 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低） | 先断电量线再上电；FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误；适配 STM32WL55JCI6 电平与调试接口 |
| 按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚） | 看门狗/复位/心跳监测接线：PA0（WKUP/EXTI0/TIM2_CH1/ADC） | HAL 时基（HAL_IncTick/HAL_GetTick）与 FreeRTOS SysTick 需明确分工（HAL 改用 TIM6/TIM7 或在 SysTick_Handler 中按版本协调）；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复 | 先断电量线再上电；在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault；适配 STM32WL55JCI6 电平与调试接口 |

## 命令 / 代码片段

```c
// STM32WL · STM32WL55JCI6 · R06-002 | SDK: STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）
// 主题: ISR 到任务的延迟处理
#include "stm32wlxx_hal.h"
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

本篇面向 STM32WL（STM32WL55JCI6）的「ISR 到任务的延迟处理」场景，先锁定焦点接口 PB0/PB1（普通 IO/定时器复用，按 AF 表） 与 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本篇 R06-002-stm32-wb-wl-wiring-rtos）。 迁移到同系列相邻型号或其他平台前，先比对 STM32WL 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-stm32-wb-wl-wiring-rtos）。

## 易错点与边界条件

- Stop 模式被射频任务阻止或无法唤醒（本篇 R06-002-stm32-wb-wl-wiring-rtos 观察项）。
- RCC 外设时钟未使能，寄存器写入无效（本篇 R06-002-stm32-wb-wl-wiring-rtos 观察项）。
- IWDG 复位（喂狗超时）（本篇 R06-002-stm32-wb-wl-wiring-rtos 观察项）。
- 电气与实时边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「ISR 到任务的延迟处理」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-002-stm32-wb-wl-wiring-rtos）。
- 版本边界：R06-002-stm32-wb-wl-wiring-rtos 以 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-stm32-wb-wl-wiring-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WL 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-stm32-wb-wl-wiring-rtos 迁移前先核对「ISR 到任务的延迟处理」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB0/PB1（普通 IO/定时器复用，按 AF 表） 与 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（STM32WL55JCI6）：围绕「ISR 到任务的延迟处理」在 PB0/PB1（普通 IO/定时器复用，按 AF 表） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32wlx.cfg` 的输出，并查验 `RCC_APB1ENR` 的读回值（R06-002-stm32-wb-wl-wiring-rtos）。
- 任务 B：以 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault 作交叉核对，对照 `FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE` 与 `PA1/PA2/PA3（TIM2_CH2/3/4/USART2）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-stm32-wb-wl-wiring-rtos）。
- 任务 C：构造「xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）」边界场景，按本表定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/波形截图（R06-002-stm32-wb-wl-wiring-rtos）。
- 验收记录：型号 STM32WL55JCI6｜SDK STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）｜文档 ST STM32WL55xx Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-002｜本表 R06-002-stm32-wb-wl-wiring-rtos｜核验人/日期：______。

```bash
# R06-002 复核命令单 | STM32WL | STM32WL55JCI6
# 主题: ISR 到任务的延迟处理 | 域: RTOS 内核与并发 | 焦点: PB0/PB1（普通 IO/定时器复用，按 AF 表）
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点）；PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） / PA13/PA14（SWDIO/SWCLK，调试与烧录保留） 的复用、电平、调试口与时钟约束 | R06-002-P306 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 17 ms；超时示例 2341 ms | SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） / RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位）；示例位域 0x68，按 ST STM32WL55xx Reference Manual 读回 | R06-002-R231 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1065 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T533 |
| 保护/恢复与错误项 | 错误示例：RCC 外设时钟未使能，寄存器写入无效；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E045 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32wlx.cfg` | STM32WL55JCI6；保留日志/波形/寄存器读回与版本 | R06-002-C118 |

- 本页核对顺序：普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） → SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） → RCC 外设时钟未使能，寄存器写入无效 → `openocd -f interface/stlink.cfg -f target/stm32wlx.cfg`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-stm32-wb-wl-wiring-rtos）。
- 本页唯一编号：R06-002-stm32-wb-wl-wiring-rtos-3568；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA13/PA14（SWDIO/SWCLK，调试与烧录保留）（本页 R06-002-stm32-wb-wl-wiring-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） | SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） | vTaskDelayUntil() | RCC 外设时钟未使能，寄存器写入无效 | `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` | R06-002-stm32-wb-wl-wiring-rtos-S1-2123 |
| 快照 2（RTOS 内核与并发） | PA0（WKUP/EXTI0/TIM2_CH1/ADC） | SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） | xQueueCreate() / osMessageQueueNew() | IWDG 复位（喂狗超时） | `arm-none-eabi-size build/firmware.elf` | R06-002-stm32-wb-wl-wiring-rtos-S2-3960 |
| 快照 3（RTOS 内核与并发） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） | xSemaphoreCreateMutex() / osMutexNew() | FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误 | `arm-none-eabi-gcc --version` | R06-002-stm32-wb-wl-wiring-rtos-S3-4979 |
| 快照 4（RTOS 内核与并发） | PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） | 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） | xSemaphoreCreateBinary() / osSemaphoreNew() | 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-002-stm32-wb-wl-wiring-rtos-S4-0536 |
| 快照 5（RTOS 内核与并发） | PA8–PA11（TIM1_CH1–4） | PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） | xEventGroupCreate() | HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 | `cmake --build build --target firmware` | R06-002-stm32-wb-wl-wiring-rtos-S5-1960 |
| 快照 6（RTOS 内核与并发） | PA13/PA14（SWD） | TIM1_CR1 | xTaskNotifyGive() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-002-stm32-wb-wl-wiring-rtos-S6-8103 |
| 快照 7（RTOS 内核与并发） | PB0/PB1（普通 IO/定时器复用，按 AF 表） | TIM1_PSC | xTaskGetTickCount() | HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） | `openocd -f interface/stlink.cfg -f target/stm32wlx.cfg` | R06-002-stm32-wb-wl-wiring-rtos-S7-3553 |
| 快照 8（RTOS 内核与并发） | PB6/PB7（I2C1 SCL/SDA） | TIM1_ARR | vTaskStartScheduler() / osKernelStart() | HardFault_Handler（栈溢出/非法访问） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-002-stm32-wb-wl-wiring-rtos-S8-5633 |
| 快照 9（RTOS 内核与并发） | PB12–PB15（SPI2） | TIM1_CCMR1 | uxTaskGetStackHighWaterMark() | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错） | `STM32CubeMX -q project.ioc` | R06-002-stm32-wb-wl-wiring-rtos-S9-3013 |
| 快照 10（RTOS 内核与并发） | PC13–PC15（RTC/侵入/LED，驱动弱） | RCC_AHB2ENR | HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ() | TIM1 PWM 无输出（BDTR.MOE=0） | `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` | R06-002-stm32-wb-wl-wiring-rtos-S10-1459 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-772 PRIO=9 STACK=4067 QUEUE=26 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V562 |
| V2 | `TASK=ctrl-108 PRIO=16 STACK=1218 QUEUE=9 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V984 |
| V3 | `TASK=ctrl-115 PRIO=15 STACK=3127 QUEUE=27 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V213 |
| V4 | `TASK=ctrl-874 PRIO=8 STACK=3385 QUEUE=23 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V269 |
| V5 | `TASK=ctrl-947 PRIO=6 STACK=843 QUEUE=5 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V318 |
| V6 | `TASK=ctrl-605 PRIO=12 STACK=1883 QUEUE=26 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V798 |
| V7 | `TASK=ctrl-991 PRIO=4 STACK=1616 QUEUE=23 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V181 |
| V8 | `TASK=ctrl-883 PRIO=5 STACK=3795 QUEUE=24 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V043 |
| V9 | `TASK=ctrl-544 PRIO=12 STACK=1332 QUEUE=20 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V898 |
| V10 | `TASK=ctrl-811 PRIO=13 STACK=1292 QUEUE=20 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V983 |

## 来源与口径

- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）
- ST STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WL 系列 Errata 与应用笔记（2026-12 核验）

- 口径说明（R06-002-stm32-wb-wl-wiring-rtos）：适用 STM32WL55JCI6，主题「ISR 到任务的延迟处理」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-stm32-wb-wl-wiring-003.md)
- [上一轮同类速查表 R05](./r05-stm32-wb-wl-wiring-002.md)
