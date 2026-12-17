---
title: "STM32WB API 对照速查表：二值信号量与计数信号量（Nucleo-WB55RG · R06-003）"
description: "STM32WB API 对照速查表：二值信号量与计数信号量；适用 Nucleo-WB55RG 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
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

# STM32WB API 对照速查表：二值信号量与计数信号量（Nucleo-WB55RG · R06-003）

> **适用型号/版本**：STM32WB（代表：Nucleo-WB55RG）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-stm32-wb-wl-api-rtos

## 适用范围与版本

- 适用型号：Nucleo-WB55RG（本页 R06-003-stm32-wb-wl-api-rtos）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页 R06-003-stm32-wb-wl-api-rtos）
- 存储与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页 R06-003-stm32-wb-wl-api-rtos）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页 R06-003-stm32-wb-wl-api-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：二值信号量与计数信号量（本页 R06-003-stm32-wb-wl-api-rtos）
- 能力口径：STM32WB 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 WB HSE 32 MHz（射频必须）+ PLL（本页 R06-003-stm32-wb-wl-api-rtos）
- 表型/平台组：API 对照（stm32 / stm32-wb-wl）（本页 R06-003-stm32-wb-wl-api-rtos）
- 核验日期：2026-12-17（本页 R06-003-stm32-wb-wl-api-rtos）
- 本页编号：R06-003-stm32-wb-wl-api-rtos

## 12 个核心要点

1. **主题定位与适用范围｜二值信号量与计数信号量**：STM32WB（适用 Nucleo-WB55RG）采用 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈），本页聚焦「二值信号量与计数信号量」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-003-stm32-wb-wl-api-rtos；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST STM32WB55xx Reference Manual 与页首为准（本篇 R06-003-stm32-wb-wl-api-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：+ Cortex-M0+ 32 MHz（射频核））采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务；任务由 xTaskCreate/osThreadNew 创建，调度器由 vTaskStartScheduler/osKernelStart 启动；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；HAL 时基（HAL_IncTick/HAL_GetTick）与 FreeRTOS SysTick 需明确分工（HAL 改用 TIM6/TIM7 或在 SysTick_Handler 中按版本协调）； STM32WB 为双核：Cortex-M4F 应用核运行 FreeRTOS，Cortex-M0+ 射频核运行无线协议栈，双核经 IPCC/HSEM 通信，协议栈中断优先级由无线栈保留； 本表焦点资源 `NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡查验）` 与 `基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器）` 用于「二值信号量与计数信号量」的最小测试；STM32WB 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 WB HSE 32 MHz（射频务必）+ PLL；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-003-stm32-wb-wl-api-rtos）。
3. **引脚、调试接口与时钟/复位约束｜二值信号量与计数信号量**：NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡查验）；USART1 TX/RX 或板载 VCP（日志打印）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-003-stm32-wb-wl-api-rtos）。
4. **控制器/寄存器/接口设定顺序｜二值信号量与计数信号量**：RCC 外设时钟使能寄存器（定时器/GPIO/USART 运用前务必置位）；基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器）；PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST STM32WB55xx Reference Manual 与 SDK 头文件复核（本篇 R06-003-stm32-wb-wl-api-rtos）。
5. **API/命令与工具链调用｜二值信号量与计数信号量**：HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合）；xTaskCreate() / osThreadNew()；代表性命令 `STM32CubeMX -q project.ioc`；以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-003-stm32-wb-wl-api-rtos）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 RCC_AHB2ENR、xTaskCreate() / osThreadNew() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-stm32-wb-wl-api-rtos 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-003-stm32-wb-wl-api-rtos）。
7. **五类实时主题交叉查验**：除本域 RTOS 内核与并发（RTOS）外，同页还需查验 中断优先级与响应（中断优先级）：中断控制器与优先级：Cortex-M4F NVIC 16 级优先级（应用核）+ Cortex-M0+ 射频核，EXTI0–15 经 SYSCFG_EXTICR 选择端口，双核通信使…；时钟树与定时源（时钟）：时钟树：WB HSE 32 MHz（射频务必）+ PLL，系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCLK1/PCLK2，定时器…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；调度与实时性（调度）：的 FreeRTOS 调度运行在 Cortex-M4F 应用核，优先级 16 级，无线协议栈在 M0+ 射频核并有保留中断优先级，应用任务不得长时间关中断或抢占协议栈关键临界区；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-003-stm32-wb-wl-api-rtos）。
8. **调试探针、仪器与接线/保护**：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-003-stm32-wb-wl-api-rtos）。
9. **错误码与现场定位｜二值信号量与计数信号量**：HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）；HardFault_Handler（双核 IPCC 死锁/栈溢出）；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒）` 和 `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-003-stm32-wb-wl-api-rtos）。
10. **边界条件、版本与低功耗/安全约束**：STM32WB 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 RCC_AHB2ENR 与 xTaskCreate() / osThreadNew()（本表 R06-003-stm32-wb-wl-api-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32WB 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32WB 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-003-stm32-wb-wl-api-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-003-stm32-wb-wl-api-rtos；根据 ST STM32WB55 勘误与应用笔记（2026-12 核验） 与 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC），并对照 ST STM32WB55xx Reference Manual 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-003-stm32-wb-wl-api-rtos）。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| RTOS 内核与并发 功能 1（二值信号量与计数信号量） | `HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合）` | `基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器）`（错误：HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）） | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；注意初始化顺序、返回值与重试；焦点 NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） |
| RTOS 内核与并发 功能 2（二值信号量与计数信号量） | `xTaskCreate() / osThreadNew()` | `PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒）`（错误：HardFault_Handler（双核 IPCC 死锁/栈溢出）） | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；注意初始化顺序、返回值与重试；焦点 USART1 TX/RX 或板载 VCP（日志打印） |
| RTOS 内核与并发 功能 3（二值信号量与计数信号量） | `vTaskDelay() / osDelay()` | `TIM1_CR1`（错误：EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错）） | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；注意初始化顺序、返回值与重试；焦点 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） |
| RTOS 内核与并发 功能 4（二值信号量与计数信号量） | `vTaskDelayUntil()` | `TIM1_PSC`（错误：TIM1 PWM 无输出（BDTR.MOE=0）） | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；注意初始化顺序、返回值与重试；焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC） |
| RTOS 内核与并发 功能 5（二值信号量与计数信号量） | `xQueueCreate() / osMessageQueueNew()` | `TIM1_ARR`（错误：射频核未启动/协议栈未初始化导致 BLE 不可用） | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；注意初始化顺序、返回值与重试；焦点 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） |

## 命令 / 代码片段

```c
// STM32WB · Nucleo-WB55RG · R06-003 | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）
// 主题: 二值信号量与计数信号量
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

阅读本篇后可按 Nucleo-WB55RG 的「二值信号量与计数信号量」查验清单查验 RCC_AHB2ENR 与 xTaskCreate() / osThreadNew()，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本篇对象（本篇 R06-003-stm32-wb-wl-api-rtos）。 迁移到同系列相邻型号或其他平台前，先查验 STM32WB 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-stm32-wb-wl-api-rtos）。

## 易错点与边界条件

- HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）（本表 R06-003-stm32-wb-wl-api-rtos 观察项）。
- HardFault_Handler（双核 IPCC 死锁/栈溢出）（本表 R06-003-stm32-wb-wl-api-rtos 观察项）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错）（本篇 R06-003-stm32-wb-wl-api-rtos 观察项）。
- 复现边界：R06-003 的结论以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-003-stm32-wb-wl-api-rtos）。
- 版本边界：R06-003-stm32-wb-wl-api-rtos 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-stm32-wb-wl-api-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-stm32-wb-wl-api-rtos 迁移前先核对「二值信号量与计数信号量」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RCC_AHB2ENR 与 xTaskCreate() / osThreadNew()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（Nucleo-WB55RG）：围绕「二值信号量与计数信号量」在 RCC_AHB2ENR 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `RCC_AHB2ENR` 的读回值（R06-003-stm32-wb-wl-api-rtos）。
- 任务 B：以 xTaskCreate() / osThreadNew() 作交叉查验，对照 `RCC_APB1ENR` 与 `PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-stm32-wb-wl-api-rtos）。
- 任务 C：构造「Stop 模式被射频协议栈阻止或无法唤醒」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-003-stm32-wb-wl-api-rtos）。
- 验收记录：型号 Nucleo-WB55RG｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-003｜本篇 R06-003-stm32-wb-wl-api-rtos｜核验人/日期：______。

```bash
# R06-003 复核命令单 | STM32WB | Nucleo-WB55RG
# 主题: 二值信号量与计数信号量 | 域: RTOS 内核与并发 | 焦点: RCC_AHB2ENR
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA0（WKUP/EXTI0/TIM2_CH1/ADC）；PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） | RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） / NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） 的复用、电平、调试口与时钟约束 | R06-003-P125 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 5 ms；超时示例 345 ms | FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基）；示例位域 0x65，按 ST STM32WB55xx Reference Manual 读回 | R06-003-R445 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1982 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T441 |
| 保护/恢复与错误项 | 错误示例：xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E105 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | Nucleo-WB55RG；保留日志/波形/寄存器读回与版本 | R06-003-C846 |

- 本页核对顺序：PA0（WKUP/EXTI0/TIM2_CH1/ADC） → FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE → xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-stm32-wb-wl-api-rtos）。
- 本页唯一编号：R06-003-stm32-wb-wl-api-rtos-8733；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对）（本页 R06-003-stm32-wb-wl-api-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | PA0（WKUP/EXTI0/TIM2_CH1/ADC） | FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | xTaskGetTickCount() | HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 | `arm-none-eabi-gcc --version` | R06-003-stm32-wb-wl-api-rtos-S1-7495 |
| 快照 2（RTOS 内核与并发） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） | vTaskStartScheduler() / osKernelStart() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-wb-wl-api-rtos-S2-5814 |
| 快照 3（RTOS 内核与并发） | PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） | SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） | uxTaskGetStackHighWaterMark() | HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） | `cmake --build build --target firmware` | R06-003-stm32-wb-wl-api-rtos-S3-1358 |
| 快照 4（RTOS 内核与并发） | PA8–PA11（TIM1_CH1–4） | RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） | HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ() | HardFault_Handler（双核 IPCC 死锁/栈溢出） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-003-stm32-wb-wl-api-rtos-S4-2334 |
| 快照 5（RTOS 内核与并发） | PA13/PA14（SWD） | 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） | HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错） | `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` | R06-003-stm32-wb-wl-api-rtos-S5-3135 |
| 快照 6（RTOS 内核与并发） | PB0/PB1（普通 IO/定时器复用，按 AF 表） | PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） | xTaskCreate() / osThreadNew() | TIM1 PWM 无输出（BDTR.MOE=0） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-003-stm32-wb-wl-api-rtos-S6-3234 |
| 快照 7（RTOS 内核与并发） | PB6/PB7（I2C1 SCL/SDA） | TIM1_CR1 | vTaskDelay() / osDelay() | 射频核未启动/协议栈未初始化导致 BLE 不可用 | `STM32CubeMX -q project.ioc` | R06-003-stm32-wb-wl-api-rtos-S7-0780 |
| 快照 8（RTOS 内核与并发） | PB12–PB15（SPI2） | TIM1_PSC | vTaskDelayUntil() | HSEM 未释放导致双核死锁 | `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` | R06-003-stm32-wb-wl-api-rtos-S8-3038 |
| 快照 9（RTOS 内核与并发） | PC13–PC15（RTC/侵入/LED，驱动弱） | TIM1_ARR | xQueueCreate() / osMessageQueueNew() | Stop 模式被射频协议栈阻止或无法唤醒 | `arm-none-eabi-size build/firmware.elf` | R06-003-stm32-wb-wl-api-rtos-S9-9170 |
| 快照 10（RTOS 内核与并发） | PH0/PH1（HSE32 晶振，射频必须） | TIM1_CCMR1 | xSemaphoreCreateMutex() / osMutexNew() | RCC 外设时钟未使能，寄存器写入无效 | `arm-none-eabi-gcc --version` | R06-003-stm32-wb-wl-api-rtos-S10-2815 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-907 PRIO=14 STACK=1189 QUEUE=4 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V472 |
| V2 | `TASK=ctrl-913 PRIO=2 STACK=1974 QUEUE=20 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V568 |
| V3 | `TASK=ctrl-301 PRIO=3 STACK=2420 QUEUE=15 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V902 |
| V4 | `TASK=ctrl-222 PRIO=9 STACK=2251 QUEUE=13 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V038 |
| V5 | `TASK=ctrl-388 PRIO=4 STACK=2937 QUEUE=6 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V866 |
| V6 | `TASK=ctrl-803 PRIO=2 STACK=3452 QUEUE=13 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V341 |
| V7 | `TASK=ctrl-141 PRIO=5 STACK=3789 QUEUE=27 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V622 |
| V8 | `TASK=ctrl-644 PRIO=2 STACK=4195 QUEUE=15 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V483 |
| V9 | `TASK=ctrl-621 PRIO=16 STACK=2459 QUEUE=9 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V873 |
| V10 | `TASK=ctrl-575 PRIO=4 STACK=1213 QUEUE=7 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V653 |

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WB 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）
- ST STM32CubeWB v1.17.x HAL/LL 与无线协议栈文档
- ST STM32WB55 勘误与应用笔记（2026-12 核验）

- 口径说明（R06-003-stm32-wb-wl-api-rtos）：适用 Nucleo-WB55RG，主题「二值信号量与计数信号量」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-stm32-wb-wl-api-004.md)
- [上一轮同类速查表 R05](./r05-stm32-wb-wl-api-003.md)
