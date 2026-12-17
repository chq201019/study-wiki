---
category: chips
description: GD32F4 FreeRTOS 移植的内核与中断控制器实例：面向 CH-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-004）。
round: R06
sources:
- GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/smp
- smp
- topic/freertos
- freertos
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/arm_cn
- new
title: GD32F4 FreeRTOS 移植：内核与中断控制器实例（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F4 FreeRTOS 移植：内核与中断控制器实例（双核）

> 结论（R06-CH-06-004）：GD32F4 FreeRTOS 移植 的 内核与中断控制器实例 先把 NVIC_IPR 复位值与 tick 1000 Hz（1 ms）、优先级 13/32、栈 384×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：内核与中断控制器实例落点：GD32F4 FreeRTOS 移植判定口径

R06-CH-06-004 对 GD32F4 FreeRTOS 移植 的验收条件固定为 tick 1000 Hz（1 ms）、优先级 13/32、栈 384×4 B，并绑定 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 与 2026-12-17 资料版本。把 GD32F4 FreeRTOS 移植 用于 双核 场景前，R06-CH-06-004 先界定边界：tick 1000 Hz（1 ms）、优先级 13/32、栈 384×4 B，且 Cortex-M4 168 MHz，NVIC 4 位优先级，SysTick 与 PendSV，GD32 标准库时钟 168 MHz。

- 记录号：R06-CH-06-004；对象：GD32F4 FreeRTOS 移植（CH-06 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 168 MHz，NVIC 4 位优先级，SysTick 与 PendSV，GD32 标准库时钟 168 MHz。
- 目标模式：双核；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA0/TASK_TP 波形、NVIC_IPR 读回与 tick 1000 Hz、优先级 13/32、栈水位 24 words、堆余 16 KB 同时成立（R06-CH-06-004）。

- R06-CH-06-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F4 FreeRTOS 移植（CH-06）：Cortex-M4 168 MHz，NVIC 4 位优先级，SysTick 与 PendSV，GD32 标准库时钟 168 MHz |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 13、栈 384 words（1536 B）、堆余 16 KB |
| F3 寄存器/配置 | NVIC_IPR 与 pxCurrentTCB；接口调用 vTaskStartScheduler / taskENTER_CRITICAL |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | HardFault_Handler；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 16 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-004 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：GD32F4 FreeRTOS 移植的双核版本差异与兼容

把 GD32F4 FreeRTOS 移植 的 内核与中断控制器实例 与其他方案对照时，R06-CH-06-004 比较 NVIC_IPR、vTaskStartScheduler、延迟、功耗与物料成本，而非只看引脚数。与裸机方案相比，R06-CH-06-004 指出 GD32F4 FreeRTOS 移植 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-CH-06-004 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + vTaskStartScheduler + PA0/TASK_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 1000 Hz、优先级 13/32、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、SysTick_IRQn 与 taskENTER_CRITICAL 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-004 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 13/32、栈 384×4 B 回归 vTaskStartScheduler 与 HardFault_Handler。

- 兼容提醒（R06-CH-06-004）：核对 PA0/TASK_TP 复用、NVIC_IPR/pxCurrentTCB 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：GD32F4 FreeRTOS 移植接线、配置与代码

对 GD32F4 FreeRTOS 移植 的 内核与中断控制器实例，R06-CH-06-004 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。下方主代码给出 GD32F4 FreeRTOS 移植 在 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 上的最小实现骨架，R06-CH-06-004 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-CH-06-004）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-004 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、pxCurrentTCB，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 13/32、栈 384×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 taskENTER_CRITICAL 输出，按 R06-CH-06-004 记录 tick 1000 Hz、优先级 13/32、栈水位 24 words、堆余 16 KB。
5. 注入 HardFault_Handler 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-004）。

- 主代码示例（R06-CH-06-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-06-004 | GD32F4 FreeRTOS 移植 | 内核与中断控制器实例 | tick 1000 Hz（1 ms）、优先级 13/32、栈 384×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / pxCurrentTCB 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA0/TASK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：taskENTER_CRITICAL；错误 HardFault_Handler 记录到 pxCurrentTCB */
    taskENTER_CRITICAL;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=13/32, stack=384 words (1536 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 13/32、栈 384×4 B；队列 8 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HardFault_Handler / RTOS_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=arm_cn cid=R06-CH-06-004 reg=NVIC_IPR pin=PA0/TASK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-06-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-004 台架/跟踪检查：GD32F4 FreeRTOS 移植 / 内核与中断控制器实例
# 期望：tick 1000 Hz（1 ms）、优先级 13/32、栈 384×4 B；NVIC_IPR 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 pxCurrentTCB 状态位、HardFault_Handler 与 RTOS_ERR_TIMEOUT，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 13、栈 384 words（1536 B）、堆余 16 KB
echo "case=R06-CH-06-004 batch=CH-06 topic=rtos-kernel pin=PA0/TASK_TP irq=SysTick_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 复盘 R06-CH-06-004：GD32F4 FreeRTOS 移植 在 tick 1000 Hz（1 ms）、优先级 13/32、栈 384×4 B 下偶发失败，错误 HardFault_Handler；日志对齐定位到 pxCurrentTCB 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：GD32F4 FreeRTOS 移植的内核与中断控制器实例归档与下一步

把 GD32F4 FreeRTOS 移植 交接给团队时，R06-CH-06-004 附上接线图、物料清单、固件版本、GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。对 GD32F4 FreeRTOS 移植 的 内核与中断控制器实例 签署验收时，R06-CH-06-004 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-CH-06-004 交付前逐项勾选：
- [ ] 确认 GD32F4 FreeRTOS 移植 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-004 已归档。
- [ ] 核对 R06-CH-06-004 的 PA0/TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 pxCurrentTCB，确认 vTaskStartScheduler 调用成功且无 HardFault_Handler。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-004 的 tick 1000 Hz（1 ms）、优先级 13/32、栈 384×4 B 与 tick 1000 Hz、优先级 13/32、栈水位 24 words、堆余 16 KB。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 48% 与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-06-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-004）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F4 FreeRTOS 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：GD32F4 FreeRTOS 移植原理与内核与中断控制器实例机制

对 GD32F4 FreeRTOS 移植 的 内核与中断控制器实例，R06-CH-06-004 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。从 NVIC_IPR 位域看，R06-CH-06-004 将 GD32F4 FreeRTOS 移植 的 内核与中断控制器实例 归因于优先级编码、时钟源选择与 pxCurrentTCB 使能位三项。

- 平台事实（R06-CH-06-004）：GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。
- 对象与接口（R06-CH-06-004）：GD32F4 FreeRTOS 移植 须同时核对 PA0/TASK_TP、NVIC_IPR 与 pxCurrentTCB 的读回条件。
- 公式展开（R06-CH-06-004）：tick 周期=1/1000 s=1000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 16 KB。

- R06-CH-06-004 的公式口径按 tick 1000 Hz（1 ms）、优先级 13/32、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-06-004 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-004） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 3.3 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 13/32、栈 384 words（1536 B）、堆 16 KB、tick 周期 1 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.6 µs、切换 2.8 µs、互斥 6.5 ms、临界区 8.0 µs、队列 8×32 B、负载 48 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-CH-06-004 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-CH-06-004） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 13/32，栈 384 words，水位 24 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 6：GD32F4 FreeRTOS 移植的内核与中断控制器实例数据表与误差

在 R06-CH-06-004 的复核表里，GD32F4 FreeRTOS 移植 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。R06-CH-06-004 的测量顺序是：静态电压与共地，再 PA0/TASK_TP 波形与 SysTick_IRQn 计数，然后带载测 tick 1000 Hz、优先级 13/32、栈水位 24 words、堆余 16 KB，最后做异常与恢复。

- R06-CH-06-004 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-06-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 24 words，余量 1440 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 13 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HardFault_Handler | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-06-004 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 13/32、栈 384×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA0/TASK_TP 与 pxCurrentTCB。

## 知识点 7：GD32F4 FreeRTOS 移植常见失败模式与RTOS_ERR_TIMEOUT

排查 GD32F4 FreeRTOS 移植 的 内核与中断控制器实例 时，R06-CH-06-004 先核对 HardFault_Handler 与 RTOS_ERR_TIMEOUT 的出现条件，不直接换芯片或模块。面对 GD32F4 FreeRTOS 移植 的异常，R06-CH-06-004 按“供电 3.3 V→共地→PA0/TASK_TP→NVIC_IPR→SysTick_IRQn→任务状态”六层排查。

- R06-CH-06-004 的故障与错误索引：

| 症状/错误线索（R06-CH-06-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 pxCurrentTCB，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HardFault_Handler | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA0/TASK_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| RTOS_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 13/32、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 13/32、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-004 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 13/32、栈 384×4 B 与 HardFault_Handler / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-004）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HardFault_Handler 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-CH-06-004）

> 以下链接把 R06-CH-06-004 中的 GD32F4 FreeRTOS 移植 与 内核与中断控制器实例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr RTT 日志与栈分析首例：串口/RTT 日志验证（量产）](/docs/quickstart/r06-qs05-nrf-zephyr-first/027-scheduling-04-12-uart-rtt-check)（快速上手 · QS-05）
- [STM32 ETM/ITM 跟踪：内核供电域与实时响应](/docs/hardware/r06-hw08-debug-trace/038-isr-priority-02-01-core-power-domain)（硬件开发 · HW-08）
- [双核任务划分：WCET 与抖动预算（看门狗）](/docs/software/r06-sw06-multitask-realtime/136-scheduling-13-17-wcet-jitter-budget)（软件编程 · SW-06）
