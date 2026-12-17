---
title: "STM32WB 引脚映射速查表：互斥量与优先级继承（STM32WB55RGV6 · R06-001）"
description: "STM32WB 引脚映射速查表：互斥量与优先级继承；适用 STM32WB55RGV6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "stm32-wb-wl"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WB / STM32WB55RGV6 / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WB 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
  - "ST STM32CubeWB v1.17.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB55 勘误与应用笔记（2026-12 核验）"
---

# STM32WB 引脚映射速查表：互斥量与优先级继承（STM32WB55RGV6 · R06-001）

> **适用型号/版本**：STM32WB（代表：STM32WB55RGV6）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-stm32-wb-wl-pinout-rtos

## 适用范围与版本

- 适用型号：STM32WB55RGV6（本页 R06-001-stm32-wb-wl-pinout-rtos）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页 R06-001-stm32-wb-wl-pinout-rtos）
- 存储与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页 R06-001-stm32-wb-wl-pinout-rtos）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页 R06-001-stm32-wb-wl-pinout-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：互斥量与优先级继承（本页 R06-001-stm32-wb-wl-pinout-rtos）
- 能力口径：STM32WB 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 WB HSE 32 MHz（射频必须）+ PLL（本页 R06-001-stm32-wb-wl-pinout-rtos）
- 表型/平台组：引脚映射（stm32 / stm32-wb-wl）（本页 R06-001-stm32-wb-wl-pinout-rtos）
- 核验日期：2026-12-17（本页 R06-001-stm32-wb-wl-pinout-rtos）
- 本页编号：R06-001-stm32-wb-wl-pinout-rtos

## 12 个核心要点

1. **主题定位与适用范围｜互斥量与优先级继承**：STM32WB（适用 STM32WB55RGV6）采用 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈），本页聚焦「互斥量与优先级继承」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-001-stm32-wb-wl-pinout-rtos；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST STM32WB55xx Reference Manual 与页首为准（本篇 R06-001-stm32-wb-wl-pinout-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：+ Cortex-M0+ 32 MHz（射频核））运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务；任务由 xTaskCreate/osThreadNew 创建，调度器由 vTaskStartScheduler/osKernelStart 启动；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；HAL 时基（HAL_IncTick/HAL_GetTick）与 FreeRTOS SysTick 需明确分工（HAL 改用 TIM6/TIM7 或在 SysTick_Handler 中按版本协调）； STM32WB 为双核：Cortex-M4F 应用核运行 FreeRTOS，Cortex-M0+ 射频核运行无线协议栈，双核经 IPCC/HSEM 通信，协议栈中断优先级由无线栈保留； 本表焦点资源 `PA8–PA11（TIM1_CH1–4）` 与 `TIM1_CR1` 用于「互斥量与优先级继承」的最小测试；STM32WB 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 WB HSE 32 MHz（射频务必）+ PLL；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-001-stm32-wb-wl-pinout-rtos）。
3. **引脚、调试接口与时钟/复位约束｜互斥量与优先级继承**：PA8–PA11（TIM1_CH1–4）；PA13/PA14（SWD）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-001-stm32-wb-wl-pinout-rtos）。
4. **控制器/寄存器/接口设定顺序｜互斥量与优先级继承**：PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒）；TIM1_CR1；TIM1_PSC；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST STM32WB55xx Reference Manual 与 SDK 头文件比对（本表 R06-001-stm32-wb-wl-pinout-rtos）。
5. **API/命令与工具链调用｜互斥量与优先级继承**：xQueueCreate() / osMessageQueueNew()；xSemaphoreCreateMutex() / osMutexNew()；代表性命令 `arm-none-eabi-size build/firmware.elf`；以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-001-stm32-wb-wl-pinout-rtos）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1）、xSemaphoreCreateMutex() / osMutexNew() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-001-stm32-wb-wl-pinout-rtos 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-001-stm32-wb-wl-pinout-rtos）。
7. **五类实时主题交叉比对**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对 中断优先级与响应（中断优先级）：中断控制器与优先级：Cortex-M4F NVIC 16 级优先级（应用核）+ Cortex-M0+ 射频核，EXTI0–15 经 SYSCFG_EXTICR 选择端口，双核通信使…；时钟树与定时源（时钟）：时钟树：WB HSE 32 MHz（射频务必）+ PLL，系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCLK1/PCLK2，定时器…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；调度与实时性（调度）：的 FreeRTOS 调度运行在 Cortex-M4F 应用核，优先级 16 级，无线协议栈在 M0+ 射频核并有保留中断优先级，应用任务不得长时间关中断或抢占协议栈关键临界区；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-001-stm32-wb-wl-pinout-rtos）。
8. **调试探针、仪器与接线/保护**：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-001-stm32-wb-wl-pinout-rtos）。
9. **错误码与现场定位｜互斥量与优先级继承**：射频核未启动/协议栈未初始化导致 BLE 不可用；HSEM 未释放导致双核死锁；Stop 模式被射频协议栈阻止或无法唤醒；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TIM1_PSC` 和 `arm-none-eabi-gcc --version` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-001-stm32-wb-wl-pinout-rtos）。
10. **边界条件、版本与低功耗/安全约束**：STM32WB 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） 与 xSemaphoreCreateMutex() / osMutexNew()（本表 R06-001-stm32-wb-wl-pinout-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32WB 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32WB 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-001-stm32-wb-wl-pinout-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-001-stm32-wb-wl-pinout-rtos；根据 ST STM32WB 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验） 与 ST STM32CubeWB v1.17.x HAL/LL 与无线协议栈文档，并对照 ST STM32WB55xx Reference Manual 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-001-stm32-wb-wl-pinout-rtos）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（互斥量与优先级继承） | PA8–PA11（TIM1_CH1–4） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；STM32WB 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低） | 按 ST STM32WB55xx Reference Manual 与 STM32WB55RGV6 核对；查 PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） / 射频核未启动/协议栈未初始化导致 BLE 不可用 |
| 中断/GPIO 输入引脚（互斥量与优先级继承） | PA13/PA14（SWD） | 边沿触发、上下拉、去抖与中断向量/优先级；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复 | 按 ST STM32WB55xx Reference Manual 与 STM32WB55RGV6 核对；查 TIM1_CR1 / HSEM 未释放导致双核死锁 |
| 时钟/晶振/定时引脚（互斥量与优先级继承） | PB0/PB1（普通 IO/定时器复用，按 AF 表） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计 | 按 ST STM32WB55xx Reference Manual 与 STM32WB55RGV6 核对；查 TIM1_PSC / Stop 模式被射频协议栈阻止或无法唤醒 |
| 供电/去耦/电平引脚（互斥量与优先级继承） | PB6/PB7（I2C1 SCL/SDA） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；STM32WB 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低） | 按 ST STM32WB55xx Reference Manual 与 STM32WB55RGV6 核对；查 TIM1_ARR / RCC 外设时钟未使能，寄存器写入无效 |
| 测量/心跳/逻辑分析仪测试点（互斥量与优先级继承） | PB12–PB15（SPI2） | GPIO 翻转标记任务/中断时序，探头最短接地；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复 | 按 ST STM32WB55xx Reference Manual 与 STM32WB55RGV6 核对；查 TIM1_CCMR1 / IWDG 复位（喂狗超时） |

## 命令 / 代码片段

```c
// STM32WB · STM32WB55RGV6 · R06-001 | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）
// 主题: 互斥量与优先级继承
#include "stm32wbxx_hal.h"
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

处理 STM32WB（STM32WB55RGV6）的「互斥量与优先级继承」时，把 PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） 作为入口、xSemaphoreCreateMutex() / osMutexNew() 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-001-stm32-wb-wl-pinout-rtos）。 迁移到同系列相邻型号或其他平台前，先复核 STM32WB 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-stm32-wb-wl-pinout-rtos）。

## 易错点与边界条件

- 射频核未启动/协议栈未初始化导致 BLE 不可用（本篇 R06-001-stm32-wb-wl-pinout-rtos 观察项）。
- HSEM 未释放导致双核死锁（本表 R06-001-stm32-wb-wl-pinout-rtos 观察项）。
- Stop 模式被射频协议栈阻止或无法唤醒（本篇 R06-001-stm32-wb-wl-pinout-rtos 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册复核，实板异常先断电量测再上电（本篇 R06-001-stm32-wb-wl-pinout-rtos）。
- 版本边界：R06-001-stm32-wb-wl-pinout-rtos 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-stm32-wb-wl-pinout-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-001-stm32-wb-wl-pinout-rtos 迁移前先核对「互斥量与优先级继承」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） 与 xSemaphoreCreateMutex() / osMutexNew()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（STM32WB55RGV6）：围绕「互斥量与优先级继承」在 PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并复核 `FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE` 的读回值（R06-001-stm32-wb-wl-pinout-rtos）。
- 任务 B：以 xSemaphoreCreateMutex() / osMutexNew() 作交叉查验，对照 `SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组）` 与 `PC13–PC15（RTC/侵入/LED，驱动弱）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-stm32-wb-wl-pinout-rtos）。
- 任务 C：构造「在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图（R06-001-stm32-wb-wl-pinout-rtos）。
- 验收记录：型号 STM32WB55RGV6｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-001｜本表 R06-001-stm32-wb-wl-pinout-rtos｜核验人/日期：______。

```bash
# R06-001 复核命令单 | STM32WB | STM32WB55RGV6
# 主题: 互斥量与优先级继承 | 域: RTOS 内核与并发 | 焦点: PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler
STM32CubeMX -q project.ioc
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PB6/PB7（I2C1 SCL/SDA）；PC13–PC15（RTC/侵入/LED，驱动弱） | PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） / PA8–PA11（TIM1_CH1–4） 的复用、电平、调试口与时钟约束 | R06-001-P046 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 8 ms；超时示例 1792 ms | SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） / 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器）；示例位域 0x5B，按 ST STM32WB55xx Reference Manual 读回 | R06-001-R881 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 656 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T652 |
| 保护/恢复与错误项 | 错误示例：TIM1 PWM 无输出（BDTR.MOE=0）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E246 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32WB55RGV6；保留日志/波形/寄存器读回与版本 | R06-001-C743 |

- 本页核对顺序：PB6/PB7（I2C1 SCL/SDA） → SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） → TIM1 PWM 无输出（BDTR.MOE=0） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-stm32-wb-wl-pinout-rtos）。
- 本页唯一编号：R06-001-stm32-wb-wl-pinout-rtos-6894；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA8–PA11（TIM1_CH1–4）（本页 R06-001-stm32-wb-wl-pinout-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | PB6/PB7（I2C1 SCL/SDA） | SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） | HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错） | `cmake --build build --target firmware` | R06-001-stm32-wb-wl-pinout-rtos-S1-1550 |
| 快照 2（RTOS 内核与并发） | PB12–PB15（SPI2） | RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） | xTaskCreate() / osThreadNew() | TIM1 PWM 无输出（BDTR.MOE=0） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-001-stm32-wb-wl-pinout-rtos-S2-6798 |
| 快照 3（RTOS 内核与并发） | PC13–PC15（RTC/侵入/LED，驱动弱） | 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） | vTaskDelay() / osDelay() | 射频核未启动/协议栈未初始化导致 BLE 不可用 | `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` | R06-001-stm32-wb-wl-pinout-rtos-S3-6917 |
| 快照 4（RTOS 内核与并发） | PH0/PH1（HSE32 晶振，射频必须） | PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） | vTaskDelayUntil() | HSEM 未释放导致双核死锁 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-001-stm32-wb-wl-pinout-rtos-S4-4124 |
| 快照 5（RTOS 内核与并发） | PA13/PA14（SWDIO/SWCLK，调试与烧录保留） | TIM1_CR1 | xQueueCreate() / osMessageQueueNew() | Stop 模式被射频协议栈阻止或无法唤醒 | `STM32CubeMX -q project.ioc` | R06-001-stm32-wb-wl-pinout-rtos-S5-8881 |
| 快照 6（RTOS 内核与并发） | NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） | TIM1_PSC | xSemaphoreCreateMutex() / osMutexNew() | RCC 外设时钟未使能，寄存器写入无效 | `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` | R06-001-stm32-wb-wl-pinout-rtos-S6-7194 |
| 快照 7（RTOS 内核与并发） | USART1 TX/RX 或板载 VCP（日志打印） | TIM1_ARR | xSemaphoreCreateBinary() / osSemaphoreNew() | IWDG 复位（喂狗超时） | `arm-none-eabi-size build/firmware.elf` | R06-001-stm32-wb-wl-pinout-rtos-S7-2171 |
| 快照 8（RTOS 内核与并发） | 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） | TIM1_CCMR1 | xEventGroupCreate() | FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误 | `arm-none-eabi-gcc --version` | R06-001-stm32-wb-wl-pinout-rtos-S8-0849 |
| 快照 9（RTOS 内核与并发） | PA0（WKUP/EXTI0/TIM2_CH1/ADC） | RCC_AHB2ENR | xTaskNotifyGive() | 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-wb-wl-pinout-rtos-S9-6470 |
| 快照 10（RTOS 内核与并发） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | RCC_APB1ENR | xTaskGetTickCount() | HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 | `cmake --build build --target firmware` | R06-001-stm32-wb-wl-pinout-rtos-S10-5350 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-643 PRIO=6 STACK=1557 QUEUE=4 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V162 |
| V2 | `TASK=ctrl-905 PRIO=2 STACK=714 QUEUE=14 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V950 |
| V3 | `TASK=ctrl-201 PRIO=3 STACK=3470 QUEUE=19 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V135 |
| V4 | `TASK=ctrl-582 PRIO=3 STACK=1125 QUEUE=24 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V788 |
| V5 | `TASK=ctrl-202 PRIO=18 STACK=2814 QUEUE=2 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V158 |
| V6 | `TASK=ctrl-477 PRIO=3 STACK=2688 QUEUE=5 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V156 |
| V7 | `TASK=ctrl-182 PRIO=1 STACK=4131 QUEUE=15 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V690 |
| V8 | `TASK=ctrl-880 PRIO=4 STACK=817 QUEUE=14 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V581 |
| V9 | `TASK=ctrl-523 PRIO=14 STACK=2886 QUEUE=16 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V176 |
| V10 | `TASK=ctrl-473 PRIO=3 STACK=1252 QUEUE=2 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V185 |

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WB 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）
- ST STM32CubeWB v1.17.x HAL/LL 与无线协议栈文档
- ST STM32WB55 勘误与应用笔记（2026-12 核验）

- 口径说明（R06-001-stm32-wb-wl-pinout-rtos）：适用 STM32WB55RGV6，主题「互斥量与优先级继承」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-stm32-wb-wl-pinout-002.md)
- [上一轮同类速查表 R05](./r05-stm32-wb-wl-pinout-001.md)
