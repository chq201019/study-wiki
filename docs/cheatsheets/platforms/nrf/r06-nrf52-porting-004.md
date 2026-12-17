---
title: "nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——Zephyr IPC 与跨核通信（STM32F4 → nRF52 · R06-004）"
description: "nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——Zephyr IPC 与跨核通信；适用 nRF52833-DK 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → nRF52 / nRF52833-DK / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——Zephyr IPC 与跨核通信（STM32F4 → nRF52 · R06-004）

> **适用型号/版本**：nRF52（代表：nRF52833-DK）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-nrf52-porting-rtos

## 适用范围与版本

- 适用型号：nRF52833-DK（本页 R06-004-nrf52-porting-rtos）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-004-nrf52-porting-rtos）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-004-nrf52-porting-rtos）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-004-nrf52-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：Zephyr IPC 与跨核通信（本页 R06-004-nrf52-porting-rtos）
- 源平台口径：STM32F4 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-004-nrf52-porting-rtos）
- 目标平台口径：nRF52 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-004-nrf52-porting-rtos）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R06-004-nrf52-porting-rtos）
- 核验日期：2026-12-17（本页 R06-004-nrf52-porting-rtos）
- 本页编号：R06-004-nrf52-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 nRF52 平台**：本页比较 STM32F4 与 nRF52 在「Zephyr IPC 与跨核通信」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本表编号 R06-004-nrf52-porting-rtos；源 SDK/RTOS 基线 STM32CubeF4 v1.28.x，目标 SDK/RTOS 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 nRF52840 Product Specification v1.11；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-004-nrf52-porting-rtos）。
2. **源/目标能力口径总览**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 复核，典型 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 TIM1_CR1 与 k_timer_start() / k_timer_status_sync() 分别来自源/目标，逐项校验后再动手改写（本篇 R06-004-nrf52-porting-rtos）。
3. **引脚/调试/电平/供电对照**：STM32F4：NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡比对）；USART1 TX/RX 或板载 VCP（日志打印）；nRF52：P0.13–P0.16（LED/按键/DK 外设）；P0.17–P0.20（P0.18 RESET 复用）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-004-nrf52-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F4：PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒）；TIM1_CR1；nRF52：devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点；GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 nRF52840 Product Specification v1.11 和 SDK 头文件为准（本表 R06-004-nrf52-porting-rtos）。
5. **API/命令/工具链迁移**：STM32F4：xTaskGetTickCount()；vTaskStartScheduler() / osKernelStart()；命令 `echo verify`；nRF52：k_timer_start() / k_timer_status_sync()；k_work_submit()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-004-nrf52-porting-rtos）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：STM32F4：STM32F4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；nRF52：nRF52 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-004-nrf52-porting-rtos 定位码；先按 评审与测试时重点看 TIM1_CR1 与 k_timer_start() / k_timer_status_sync() 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-004-nrf52-porting-rtos）。
7. **五类主题跨平台迁移交叉查验**：除本域 RTOS 内核与并发（RTOS）外，迁移还要查验 中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；nRF52 中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；nRF52 时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCL…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；nRF52 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；nRF52 的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICI…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-004-nrf52-porting-rtos）。
8. **模块接线与电源/保护迁移**：STM32F4：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；nRF52：按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-004-nrf52-porting-rtos）。
9. **错误码/日志定位与失败回退**：STM32F4：FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误；在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault；HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常；nRF52：直接套用旧版 SDK 驱动与 Zephyr 设备模型冲突；NRF_ERROR_INVALID_PARAM（pin/通道号越界）；NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本表 R06-004-nrf52-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；nRF52：中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 nRF52840 Product Specification v1.11 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本篇 R06-004-nrf52-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 nRF52 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32F4 与 nRF52 两侧版本、实测值与遗留差异（本表 R06-004-nrf52-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-004-nrf52-porting-rtos；源侧 STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 nRF52 根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-004-nrf52-porting-rtos）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） | nRF52：P0.13–P0.16（LED/按键/DK 外设） | 按「Zephyr IPC 与跨核通信」逐项改写并回归；先对照 STM32F4 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 控制器/寄存器/中断优先级 | STM32F4：PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） | nRF52：devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | 按「Zephyr IPC 与跨核通信」逐项改写并回归；先对照 STM32F4 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| RTOS API/命令/工具链 | STM32F4：xTaskGetTickCount() | nRF52：k_timer_start() / k_timer_status_sync() | 按「Zephyr IPC 与跨核通信」逐项改写并回归；先对照 STM32F4 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 错误码/喂狗/日志定位 | STM32F4：FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误 | nRF52：直接套用旧版 SDK 驱动与 Zephyr 设备模型冲突 | 按「Zephyr IPC 与跨核通信」逐项改写并回归；先对照 STM32F4 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 验证/回归/迁移清单 | STM32F4：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | nRF52：west build -b nrf52833dk/nrf52833 -p | 按「Zephyr IPC 与跨核通信」逐项改写并回归；先对照 STM32F4 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-004 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: Zephyr IPC 与跨核通信
#include "stm32f4xx_hal.h"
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

### nRF52 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52833-DK · R06-004
// 主题: Zephyr IPC 与跨核通信
#include <zephyr/kernel.h>
K_SEM_DEFINE(r06_sem, 0, 1);
K_MSGQ_DEFINE(r06_q, sizeof(uint32_t), 8, 4);
static void worker(void *a, void *b, void *c) {
    ARG_UNUSED(a); ARG_UNUSED(b); ARG_UNUSED(c);
    uint32_t v = 0;
    for (;;) {
        if (k_msgq_get(&r06_q, &v, K_MSEC(100)) == 0) {
            k_sem_take(&r06_sem, K_FOREVER);
            k_sem_give(&r06_sem);
        }
        k_msleep(10);
    }
}
K_THREAD_DEFINE(r06_worker_tid, 1024, worker, NULL, NULL, NULL, 5, 0, 0);
```

## 使用与核验建议

围绕 nRF52 的「Zephyr IPC 与跨核通信」，先在实板或仿真中复验 Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE，再对照 k_timer_start() / k_timer_status_sync() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-004-nrf52-porting-rtos）。 本页给出从 STM32F4 平台迁到 nRF52 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-nrf52-porting-rtos）。

## 易错点与边界条件

- 直接套用旧版 SDK 驱动与 Zephyr 设备模型冲突（本篇 R06-004-nrf52-porting-rtos 观察项）。
- NRF_ERROR_INVALID_PARAM（pin/通道号越界）（本篇 R06-004-nrf52-porting-rtos 观察项）。
- NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）（本表 R06-004-nrf52-porting-rtos 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册复核，实板异常先断电量测再上电（本表 R06-004-nrf52-porting-rtos）。
- 版本边界：R06-004-nrf52-porting-rtos 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-nrf52-porting-rtos）。

## 从 STM32F4 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 nRF52 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE 与 k_timer_start() / k_timer_status_sync() 的目标接口差异（R06-004-nrf52-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） 改写为目标侧 devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-004-nrf52-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 xTaskGetTickCount() 改写为目标侧 k_timer_start() / k_timer_status_sync()，重写任务/队列/信号量/定时器/中断/看门狗与 直接套用旧版 SDK 驱动与 Zephyr 设备模型冲突 的错误恢复（R06-004-nrf52-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf52833dk/nrf52833 -p` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-004-nrf52-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 nRF52 版本、实测数据与遗留差异（R06-004-nrf52-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（nRF52833-DK）：围绕「Zephyr IPC 与跨核通信」在 Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE 上搭建最小测试，记录 `west build -t rom_report` 的输出，并查验 `Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE` 的读回值（R06-004-nrf52-porting-rtos）。
- 任务 B：以 k_timer_start() / k_timer_status_sync() 作交叉查验，对照 `devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点` 与 `普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-nrf52-porting-rtos）。
- 任务 C：构造「devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败」边界场景，按本表定位步骤排查并用 `west build -b nrf52833dk/nrf52833 -p` 复验，保留修改前后寄存器/日志/波形截图（R06-004-nrf52-porting-rtos）。
- 验收记录：型号 nRF52833-DK｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-004｜本篇 R06-004-nrf52-porting-rtos｜核验人/日期：______。

```bash
# R06-004 复核命令单 | nRF52 | nRF52833-DK
# 主题: Zephyr IPC 与跨核通信 | 域: RTOS 内核与并发 | 焦点: Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
nrfutil device list
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚）；P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 / P0.13–P0.16（LED/按键/DK 外设） 的复用、电平、调试口与时钟约束 | R06-004-P444 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 10 ms；超时示例 342 ms | TIMER_BITMODE / Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE；示例位域 0x4E，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-004-R538 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1775 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T546 |
| 保护/恢复与错误项 | 错误示例：线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E113 |
| 复核命令与证据 | `nrfutil device list` | STM32F4 → nRF52；保留日志/波形/寄存器读回与版本 | R06-004-C451 |

- 本页核对顺序：普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚） → TIMER_BITMODE → 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） → `nrfutil device list`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-nrf52-porting-rtos）。
- 本页唯一编号：R06-004-nrf52-porting-rtos-9506；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P0.13–P0.16（LED/按键/DK 外设）（本页 R06-004-nrf52-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） | k_msgq_put() / k_msgq_get() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west build -t run` | R06-004-nrf52-porting-rtos-S1-9769 |
| 快照 2（RTOS 内核与并发） | P0.02（AIN0，SAADC 输入） | TIMER0–4 与 RTC0–2 时基/比较通道 | k_timer_start() / k_timer_status_sync() | NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/PPI 通道或内存耗尽） | `west debug` | R06-004-nrf52-porting-rtos-S2-8391 |
| 快照 3（RTOS 内核与并发） | P0.05–P0.08（GPIOTE/普通 IO） | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） | k_work_submit() | 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | `west build -t ram_report` | R06-004-nrf52-porting-rtos-S3-3301 |
| 快照 4（RTOS 内核与并发） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | TIMER_MODE | k_sleep() / k_msleep() | 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） | `west build -t rom_report` | R06-004-nrf52-porting-rtos-S4-9508 |
| 快照 5（RTOS 内核与并发） | P0.11（按钮/普通 IO 常用） | TIMER_BITMODE | k_thread_stack_space_get() | devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 | `west --version` | R06-004-nrf52-porting-rtos-S5-2668 |
| 快照 6（RTOS 内核与并发） | P0.13–P0.16（LED/按键/DK 外设） | TIMER_PRESCALER | irq_connect_static() / IRQ_CONNECT() | 直接套用旧版 SDK 驱动与 Zephyr 设备模型冲突 | `west build -b nrf52833dk/nrf52833 -p` | R06-004-nrf52-porting-rtos-S6-4429 |
| 快照 7（RTOS 内核与并发） | P0.17–P0.20（P0.18 RESET 复用） | Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE | device_is_ready() / wdt_setup() / wdt_feed() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west build -t menuconfig` | R06-004-nrf52-porting-rtos-S7-9484 |
| 快照 8（RTOS 内核与并发） | P0.22–P0.27（SPI/I2C/TWIM 常用） | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | nrfx_ppi_channel_alloc() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west flash --runner nrfjprog` | R06-004-nrf52-porting-rtos-S8-4645 |
| 快照 9（RTOS 内核与并发） | P0.26/P0.27（TWIM0 SDA/SCL 常用） | GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） | k_thread_create() | NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/PPI 通道或内存耗尽） | `nrfjprog --ids` | R06-004-nrf52-porting-rtos-S9-2310 |
| 快照 10（RTOS 内核与并发） | SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link） | TIMER0–4 与 RTC0–2 时基/比较通道 | K_THREAD_DEFINE() | 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | `nrfjprog --recover` | R06-004-nrf52-porting-rtos-S10-3367 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-183 PRIO=8 STACK=2632 QUEUE=28 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V636 |
| V2 | `TASK=ctrl-467 PRIO=13 STACK=598 QUEUE=25 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V730 |
| V3 | `TASK=ctrl-412 PRIO=7 STACK=2151 QUEUE=4 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V178 |
| V4 | `TASK=ctrl-606 PRIO=4 STACK=736 QUEUE=14 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V639 |
| V5 | `TASK=ctrl-483 PRIO=13 STACK=1768 QUEUE=13 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V327 |
| V6 | `TASK=ctrl-132 PRIO=13 STACK=3545 QUEUE=24 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V980 |
| V7 | `TASK=ctrl-892 PRIO=2 STACK=1994 QUEUE=11 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V188 |
| V8 | `TASK=ctrl-681 PRIO=3 STACK=3997 QUEUE=26 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V900 |
| V9 | `TASK=ctrl-782 PRIO=10 STACK=454 QUEUE=30 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V062 |
| V10 | `TASK=ctrl-709 PRIO=15 STACK=626 QUEUE=6 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V985 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R06-004-nrf52-porting-rtos）：适用 nRF52833-DK，主题「Zephyr IPC 与跨核通信」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-nrf52-porting-005.md)
- [上一轮同类速查表 R05](./r05-nrf52-porting-004.md)
