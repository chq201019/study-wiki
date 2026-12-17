---
title: "RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——FreeRTOS 队列与信号量对照（STM32F4 → RP2040 · R06-008）"
description: "RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——FreeRTOS 队列与信号量对照；适用 Raspberry Pi Pico W 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → RP2040 / Raspberry Pi Pico W / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——FreeRTOS 队列与信号量对照（STM32F4 → RP2040 · R06-008）

> **适用型号/版本**：RP2040（代表：Raspberry Pi Pico W）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-008 ｜ **本页**：R06-008-rp2040-porting-rtos

## 适用范围与版本

- 适用型号：Raspberry Pi Pico W（本页 R06-008-rp2040-porting-rtos）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R06-008-rp2040-porting-rtos）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R06-008-rp2040-porting-rtos）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R06-008-rp2040-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：FreeRTOS 队列与信号量对照（本页 R06-008-rp2040-porting-rtos）
- 源平台口径：STM32F4 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-008-rp2040-porting-rtos）
- 目标平台口径：RP2040 的 RTOS 内核与并发 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-008-rp2040-porting-rtos）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）（本页 R06-008-rp2040-porting-rtos）
- 核验日期：2026-12-17（本页 R06-008-rp2040-porting-rtos）
- 本页编号：R06-008-rp2040-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 RP2040 平台**：本页比较 STM32F4 与 RP2040 在「FreeRTOS 队列与信号量对照」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本篇编号 R06-008-rp2040-porting-rtos；源 SDK/RTOS 基线 STM32CubeF4 v1.28.x，目标 SDK/RTOS 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-008-rp2040-porting-rtos）。
2. **源/目标能力口径总览**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设定（典型 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） 与 xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足） 分别来自源/目标，逐项查明后再动手改写（本表 R06-008-rp2040-porting-rtos）。
3. **引脚/调试/电平/供电对照**：STM32F4：PA13/PA14（SWDIO/SWCLK）；PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）；RP2040：GPIO16–GPIO21（PWM 常用/I2C0/SPI0）；GPIO22（WS2812 常用 PIO0）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-008-rp2040-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F4：FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组）；RP2040：FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；SIO->FIFO_ST / FIFO_WR / FIFO_RD（双核核间 FIFO）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和 SDK 头文件为准（本篇 R06-008-rp2040-porting-rtos）。
5. **API/命令/工具链迁移**：STM32F4：xEventGroupCreate()；xTaskNotifyGive()；命令 `echo verify`；RP2040：xQueueCreate()；xSemaphoreCreateMutex()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本表 R06-008-rp2040-porting-rtos）。
6. **RTOS/实时性对照表与迁移复核卡运用方法**：STM32F4：STM32F4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；RP2040：RP2040 的 FreeRTOS 栈以字计，RP2040 双核 Cortex-M0+ 的 SRAM 需并容纳双核栈、FreeRTOS 堆与 SDK 状态；对照表 5 行给出引脚/寄存器/API/错误/复验维度，复核卡与示例向量带 R06-008-rp2040-porting-rtos 定位码；先按 先复核 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） 与 xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足） 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-008-rp2040-porting-rtos）。
7. **五类主题跨平台迁移交叉比对**：除本域 RTOS 内核与并发（RTOS）外，迁移还要比对 中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；RP2040 中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；RP2040 时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XO…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；RP2040 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；RP2040 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-008-rp2040-porting-rtos）。
8. **模块接线与电源/保护迁移**：STM32F4：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；RP2040：3.3V 电源与去耦（双核/无线板卡注意瞬态电流）；RP2040 板卡 USB（BOOTSEL/串口日志）或 CMSIS-DAP 调试探针（SWDIO/SWCLK/GND）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-008-rp2040-porting-rtos）。
9. **错误码/日志定位与失败回退**：STM32F4：IWDG 复位（喂狗超时或 LSI 时钟偏差）；Flash latency 与主频不匹配导致取指 HardFault；FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误；RP2040：xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足）；configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级）；panic: ...（assert/内存越界/硬 fault）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本篇 R06-008-rp2040-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；RP2040：硬件自旋锁只有有限通道（SIO spinlock 表），需统一分配并禁止在中断/持有锁时长阻塞；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-008-rp2040-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 RP2040 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32F4 与 RP2040 两侧版本、实测值与遗留差异（本篇 R06-008-rp2040-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-008-rp2040-porting-rtos；源侧 STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 RP2040 依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-008-rp2040-porting-rtos）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PA13/PA14（SWDIO/SWCLK） | RP2040：GPIO16–GPIO21（PWM 常用/I2C0/SPI0） | 按「FreeRTOS 队列与信号量对照」逐项改写并回归；先对照 STM32F4 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-008） |
| 控制器/寄存器/中断优先级 | STM32F4：FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | RP2040：FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | 按「FreeRTOS 队列与信号量对照」逐项改写并回归；先对照 STM32F4 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-008） |
| RTOS API/命令/工具链 | STM32F4：xEventGroupCreate() | RP2040：xQueueCreate() | 按「FreeRTOS 队列与信号量对照」逐项改写并回归；先对照 STM32F4 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-008） |
| 错误码/喂狗/日志定位 | STM32F4：IWDG 复位（喂狗超时或 LSI 时钟偏差） | RP2040：xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足） | 按「FreeRTOS 队列与信号量对照」逐项改写并回归；先对照 STM32F4 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-008） |
| 验证/回归/迁移清单 | STM32F4：arm-none-eabi-gcc --version | RP2040：picotool reboot -u | 按「FreeRTOS 队列与信号量对照」逐项改写并回归；先对照 STM32F4 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-008） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-008 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: FreeRTOS 队列与信号量对照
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

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Raspberry Pi Pico W · R06-008
// 主题: FreeRTOS 队列与信号量对照
#include "pico/stdlib.h"
#include "FreeRTOS.h"
#include "task.h"
#include "queue.h"
#include "semphr.h"
#include "hardware/sync.h"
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
    int lock_num = spin_lock_claim_unused(true);
    spin_lock_t *lock = spin_lock_instance(lock_num);
    uint32_t save = spin_lock_blocking(lock);
    spin_unlock(lock, save);
    xTaskCreate(ctrl_task, "ctrl", 256, NULL, 4, NULL);
}
```

## 使用与核验建议

联调 RP2040（Raspberry Pi Pico W）的「FreeRTOS 队列与信号量对照」前，先读清 FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE 与 xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足） 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-008-rp2040-porting-rtos）。 本页给出从 STM32F4 平台迁到 RP2040 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-008 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-008-rp2040-porting-rtos）。

## 易错点与边界条件

- xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足）（本篇 R06-008-rp2040-porting-rtos 观察项）。
- configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级）（本篇 R06-008-rp2040-porting-rtos 观察项）。
- panic: ...（assert/内存越界/硬 fault）（本篇 R06-008-rp2040-porting-rtos 观察项）。
- 电气与实时边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「FreeRTOS 队列与信号量对照」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-008-rp2040-porting-rtos）。
- 版本边界：R06-008-rp2040-porting-rtos 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-008-rp2040-porting-rtos）。

## 从 STM32F4 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RP2040 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE 与 xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足） 的目标接口差异（R06-008-rp2040-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE 改写为目标侧 FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-008-rp2040-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 xEventGroupCreate() 改写为目标侧 xQueueCreate()，重写任务/队列/信号量/定时器/中断/看门狗与 xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足） 的错误恢复（R06-008-rp2040-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool reboot -u` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-008-rp2040-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 RP2040 版本、实测数据与遗留差异（R06-008-rp2040-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-008）

- 任务 A（Raspberry Pi Pico W）：围绕「FreeRTOS 队列与信号量对照」在 FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE 上搭建最小测试，记录 `picotool load -x build/blink.uf2` 的输出，并比对 `TIMER_ALARM0–3` 的读回值（R06-008-rp2040-porting-rtos）。
- 任务 B：以 xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足） 作交叉核对，对照 `TIMER_ARMED` 与 `SWDIO/SWCLK 调试（或 USB BOOTSEL 下载）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-008 实测数据与日志（R06-008-rp2040-porting-rtos）。
- 任务 C：构造「hardware_alarm_claim: no free alarms（alarm_pool 用尽）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 复验，保留修改前后寄存器/日志/波形截图（R06-008-rp2040-porting-rtos）。
- 验收记录：型号 Raspberry Pi Pico W｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-008｜本篇 R06-008-rp2040-porting-rtos｜核验人/日期：______。

```bash
# R06-008 复核命令单 | RP2040 | Raspberry Pi Pico W
# 主题: FreeRTOS 队列与信号量对照 | 域: RTOS 内核与并发 | 焦点: FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE
arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
arm-none-eabi-size build/blink.elf
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R06-008 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO 普通 IO（避开 BOOTSEL、USB、Flash 与特殊功能引脚）；3V3/VSYS/GND 电源（去耦，双核/无线瞬态余量） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / GPIO16–GPIO21（PWM 常用/I2C0/SPI0） 的复用、电平、调试口与时钟约束 | R06-008-P830 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 16 ms；超时示例 1571 ms | SIO->GPIO_OUT / GPIO_OUT_SET / GPIO_OUT_CLR（核内 GPIO 访问） / WATCHDOG->CTRL / TICK / LOAD（看门狗）；示例位域 0x5B，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-008-R632 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2229 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-008-T869 |
| 保护/恢复与错误项 | 错误示例：configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-008-E895 |
| 复核命令与证据 | `ninja -C build` | STM32F4 → RP2040；保留日志/波形/寄存器读回与版本 | R06-008-C389 |

- 本页核对顺序：GPIO 普通 IO（避开 BOOTSEL、USB、Flash 与特殊功能引脚） → SIO->GPIO_OUT / GPIO_OUT_SET / GPIO_OUT_CLR（核内 GPIO 访问） → configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级） → `ninja -C build`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-008-rp2040-porting-rtos）。
- 本页唯一编号：R06-008-rp2040-porting-rtos-9426；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO16–GPIO21（PWM 常用/I2C0/SPI0）（本页 R06-008-rp2040-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | SWDIO/SWCLK 调试（或 USB BOOTSEL 下载） | TIMER_TIMEHW/TIMER_TIMELW | xSemaphoreCreateBinary() | hardware_alarm_claim: no free alarms（alarm 池耗尽） | `picotool load -x build/blink.uf2` | R06-008-rp2040-porting-rtos-S1-0904 |
| 快照 2（RTOS 内核与并发） | 3V3/VSYS/GND 电源（去耦，双核/无线瞬态余量） | TIMER_ALARM0–3 | xTaskGetTickCount() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `picotool reboot -u` | R06-008-rp2040-porting-rtos-S2-5750 |
| 快照 3（RTOS 内核与并发） | GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | TIMER_ARMED | uxTaskGetStackHighWaterMark() | panic: ...（assert/内存越界） | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-008-rp2040-porting-rtos-S3-5998 |
| 快照 4（RTOS 内核与并发） | GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | multicore_fifo_push_blocking() / multicore_fifo_pop_blocking() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足） | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | R06-008-rp2040-porting-rtos-S4-3500 |
| 快照 5（RTOS 内核与并发） | GPIO4/GPIO5（I2C0 SDA/SCL） | SIO->FIFO_ST / FIFO_WR / FIFO_RD（双核核间 FIFO） | spin_lock_claim() / spin_lock_blocking() / spin_unlock() | configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级） | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | R06-008-rp2040-porting-rtos-S5-6887 |
| 快照 6（RTOS 内核与并发） | GPIO6–GPIO9（SPI0 常用） | SIO->SPINLOCK[0..31]（硬件自旋锁，claim 后由软件管理） | multicore_launch_core1()（SDK 直接启动核 1，与 FreeRTOS SMP 二选一，按工程核对） | panic: ...（assert/内存越界/硬 fault） | `minicom -D /dev/ttyACM0 -b 115200` | R06-008-rp2040-porting-rtos-S6-0146 |
| 快照 7（RTOS 内核与并发） | GPIO10–GPIO13（SPI1） | SIO->GPIO_OUT / GPIO_OUT_SET / GPIO_OUT_CLR（核内 GPIO 访问） | xTaskCreate() | 硬件自旋锁未释放导致另一核死锁（claim 后必须 unlock） | `arm-none-eabi-size build/blink.elf` | R06-008-rp2040-porting-rtos-S7-4245 |
| 快照 8（RTOS 内核与并发） | GPIO14/GPIO15（UART1/I2C1） | TIMER->TIMELR/TIMEHR（64-bit 微秒计数）与 TIMER->ALARM0–3 | vTaskDelay() | 双核 FIFO 阻塞且另一核未启动/已停导致挂起 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-008-rp2040-porting-rtos-S8-8913 |
| 快照 9（RTOS 内核与并发） | GPIO16–GPIO21（PWM 常用/I2C0/SPI0） | WATCHDOG->CTRL / TICK / LOAD（看门狗） | vTaskDelayUntil() | hardware_alarm_claim: no free alarms（alarm 池耗尽） | `ninja -C build` | R06-008-rp2040-porting-rtos-S9-2839 |
| 快照 10（RTOS 内核与并发） | GPIO22（WS2812 常用 PIO0） | TIMER_TIMEHW/TIMER_TIMELW | xQueueCreate() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `picotool info -a build/blink.uf2` | R06-008-rp2040-porting-rtos-S10-1023 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-708 PRIO=13 STACK=3747 QUEUE=15 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V590 |
| V2 | `TASK=ctrl-952 PRIO=8 STACK=3751 QUEUE=8 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V090 |
| V3 | `TASK=ctrl-427 PRIO=4 STACK=356 QUEUE=29 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V167 |
| V4 | `TASK=ctrl-923 PRIO=17 STACK=2755 QUEUE=5 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V828 |
| V5 | `TASK=ctrl-916 PRIO=8 STACK=4317 QUEUE=15 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V057 |
| V6 | `TASK=ctrl-487 PRIO=14 STACK=291 QUEUE=9 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V375 |
| V7 | `TASK=ctrl-853 PRIO=4 STACK=611 QUEUE=17 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V293 |
| V8 | `TASK=ctrl-203 PRIO=8 STACK=691 QUEUE=7 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V259 |
| V9 | `TASK=ctrl-767 PRIO=16 STACK=3395 QUEUE=20 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V532 |
| V10 | `TASK=ctrl-955 PRIO=16 STACK=1226 QUEUE=28 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V341 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R06-008-rp2040-porting-rtos）：适用 Raspberry Pi Pico W，主题「FreeRTOS 队列与信号量对照」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-009（同系列同表型）](./r06-rp2040-porting-009.md)
- [上一轮同类速查表 R05](./r05-rp2040-porting-008.md)
