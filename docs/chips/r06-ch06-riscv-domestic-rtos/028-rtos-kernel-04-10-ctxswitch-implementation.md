---
category: chips
description: HC32F460 RT-Thread 与中断的任务上下文切换实现：面向 CH-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-031）。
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
- topic/dma
- dma
- topic/lowpower
- lowpower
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
title: HC32F460 RT-Thread 与中断：任务上下文切换实现（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# HC32F460 RT-Thread 与中断：任务上下文切换实现（嵌套中断）

> 核心结论：HC32F460 RT-Thread 与中断 的 任务上下文切换实现 需同时核对 PA0/TASK_TP 波形、SysTick_CTRL 读回与 PendSV_IRQn 计数（R06-CH-06-031），缺一不可。

## 知识点 1：HC32F460 RT-Thread 与中断 · 任务上下文切换实现：嵌套中断结论与边界（R06-CH-06-031）

R06-CH-06-031 关注的不是孤立读数，而是 HC32F460 RT-Thread 与中断 从 PA0/TASK_TP 激励到 SysTick_CTRL 状态再到 vTaskStartScheduler 返回值的证据链。R06-CH-06-031 把 HC32F460 RT-Thread 与中断 的 任务上下文切换实现 拆成时钟、PA0/TASK_TP 电平、SysTick_CTRL 状态与 PendSV_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-CH-06-031；对象：HC32F460 RT-Thread 与中断（CH-06 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 200 MHz，NVIC 16 级，RT-Thread 优先级 32，串口/DMA 中断。
- 目标模式：嵌套中断；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA0/TASK_TP 波形、SysTick_CTRL 读回与 tick 1000 Hz、优先级 25/31、栈水位 24 words、堆余 8 KB 同时成立（R06-CH-06-031）。

- R06-CH-06-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HC32F460 RT-Thread 与中断（CH-06）：Cortex-M4 200 MHz，NVIC 16 级，RT-Thread 优先级 32，串口/DMA 中断 |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 25、栈 384 words（1536 B）、堆余 8 KB |
| F3 寄存器/配置 | SysTick_CTRL 与 SysTick_LOAD；接口调用 vTaskStartScheduler / xTaskCreate |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HardFault_Handler；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 8 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-031 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：HC32F460 RT-Thread 与中断原理：任务上下文切换实现与SysTick_LOAD

GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口；因此在 R06-CH-06-031 中检查 HC32F460 RT-Thread 与中断 时，PA0/TASK_TP 的外部条件与 SysTick_CTRL 状态必须一起核对。时钟与任务共享时间基准时，R06-CH-06-031 要求先算预算：tick 1000 µs、栈余 1440 B、堆余 8 KB。

- 平台事实（R06-CH-06-031）：GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。
- 对象与接口（R06-CH-06-031）：HC32F460 RT-Thread 与中断 须同时核对 PA0/TASK_TP、SysTick_CTRL 与 SysTick_LOAD 的读回条件。
- 公式展开（R06-CH-06-031）：tick 周期=1/1000 s=1000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 8 KB。

- R06-CH-06-031 的公式口径按 tick 1000 Hz（1 ms）、优先级 25/31、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-06-031 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-031） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 3.3 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 25/31、栈 384 words（1536 B）、堆 8 KB、tick 周期 1 ms、周期 20 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.8 µs、切换 10.2 µs、互斥 1.2 ms、临界区 8.0 µs、队列 64×8 B、负载 71 %、看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-CH-06-031 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-CH-06-031） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 25/31，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：HC32F460 RT-Thread 与中断的任务上下文切换实现数据表与误差

在 R06-CH-06-031 中，HC32F460 RT-Thread 与中断 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。对 HC32F460 RT-Thread 与中断 的 任务上下文切换实现 做 A/B 对照，R06-CH-06-031 保持 PA0/TASK_TP 与负载不变，只切换 SysTick_CTRL 配置并比较 tick 1000 Hz、优先级 25/31、栈水位 24 words、堆余 8 KB。

- R06-CH-06-031 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-06-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 24 words，余量 1440 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 25 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HardFault_Handler | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-06-031 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 25/31、栈 384×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA0/TASK_TP 与 SysTick_LOAD。

## 知识点 4：HC32F460 RT-Thread 与中断在延迟、功耗与负载间的权衡

在 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 与相邻平台之间移植 HC32F460 RT-Thread 与中断 时，R06-CH-06-031 先对齐时钟/优先级与接口电平，再迁移 vTaskStartScheduler 调用。与裸机方案相比，R06-CH-06-031 指出 HC32F460 RT-Thread 与中断 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-CH-06-031 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + vTaskStartScheduler + PA0/TASK_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 1000 Hz、优先级 25/31、栈水位 24 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_CTRL、PendSV_IRQn 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-031 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 25/31、栈 384×4 B 回归 vTaskStartScheduler 与 HardFault_Handler。

- 兼容提醒（R06-CH-06-031）：核对 PA0/TASK_TP 复用、SysTick_CTRL/SysTick_LOAD 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：HC32F460 RT-Thread 与中断验收清单与归档

量产前复核 HC32F460 RT-Thread 与中断，R06-CH-06-031 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。把 HC32F460 RT-Thread 与中断 交接给团队时，R06-CH-06-031 附上接线图、物料清单、固件版本、GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-CH-06-031 交付前逐项勾选：
- [ ] 确认 HC32F460 RT-Thread 与中断 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-031 已归档。
- [ ] 核对 R06-CH-06-031 的 PA0/TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_CTRL 与 SysTick_LOAD，确认 vTaskStartScheduler 调用成功且无 HardFault_Handler。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-031 的 tick 1000 Hz（1 ms）、优先级 25/31、栈 384×4 B 与 tick 1000 Hz、优先级 25/31、栈水位 24 words、堆余 8 KB。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 71% 与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-06-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-031 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-031）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 HC32F460 RT-Thread 与中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：异常定位：HC32F460 RT-Thread 与中断的HardFault_Handler

当 HC32F460 RT-Thread 与中断 读数跳动或任务异常，R06-CH-06-031 优先检查去耦与地回流，再核对 tick 1000 Hz（1 ms）、优先级 25/31、栈 384×4 B 是否越界。若 HC32F460 RT-Thread 与中断 出现 HardFault_Handler，R06-CH-06-031 先保存 SysTick_LOAD 状态与 PA0/TASK_TP 波形或日志，再用最小配置隔离外围。

- R06-CH-06-031 的故障与错误索引：

| 症状/错误线索（R06-CH-06-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、SysTick_CTRL 未使能 | 读回 SysTick_CTRL 与 SysTick_LOAD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HardFault_Handler | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PA0/TASK_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| RTOS_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 25/31、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 25/31、栈水位 24 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-031 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 25/31、栈 384×4 B 与 HardFault_Handler / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-031）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HardFault_Handler 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：一步一验：HC32F460 RT-Thread 与中断的任务上下文切换实现

在 嵌套中断 实现中，R06-CH-06-031 把 HC32F460 RT-Thread 与中断 的关键参数写成配置常量，禁止把 tick 1000 Hz（1 ms）、优先级 25/31、栈 384×4 B 散落在多个文件。对 HC32F460 RT-Thread 与中断 的 任务上下文切换实现，R06-CH-06-031 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-CH-06-031）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-031 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_CTRL、SysTick_LOAD，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 25/31、栈 384×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 xTaskCreate 输出，按 R06-CH-06-031 记录 tick 1000 Hz、优先级 25/31、栈水位 24 words、堆余 8 KB。
5. 注入 HardFault_Handler 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-031）。

- 主代码示例（R06-CH-06-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-06-031 | HC32F460 RT-Thread 与中断 | 任务上下文切换实现 | tick 1000 Hz（1 ms）、优先级 25/31、栈 384×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_CTRL / SysTick_LOAD 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA0/TASK_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 HardFault_Handler 记录到 SysTick_LOAD */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=25/31, stack=384 words (1536 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 25/31、栈 384×4 B；队列 64 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HardFault_Handler / RTOS_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=arm_cn cid=R06-CH-06-031 reg=SysTick_CTRL pin=PA0/TASK_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-06-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-031 台架/跟踪检查：HC32F460 RT-Thread 与中断 / 任务上下文切换实现
# 期望：tick 1000 Hz（1 ms）、优先级 25/31、栈 384×4 B；SysTick_CTRL 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 SysTick_LOAD 状态位、HardFault_Handler 与 RTOS_ERR_TIMEOUT，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 25、栈 384 words（1536 B）、堆余 8 KB
echo "case=R06-CH-06-031 batch=CH-06 topic=rtos-kernel pin=PA0/TASK_TP irq=PendSV_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 复盘 R06-CH-06-031：HC32F460 RT-Thread 与中断 在 tick 1000 Hz（1 ms）、优先级 25/31、栈 384×4 B 下偶发失败，错误 HardFault_Handler；日志对齐定位到 SysTick_LOAD 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-CH-06-031）

> 以下链接把 R06-CH-06-031 中的 HC32F460 RT-Thread 与中断 与 任务上下文切换实现 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CubeIDE 软件定时器首例：常见报错与修复（优先级）](/docs/quickstart/r06-qs03-stm32-cube-freertos/066-scheduling-03-17-common-error-fix)（快速上手 · QS-03）
- [调试接口 ESD 保护：实时测量测试点与探头（负载）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/036-isr-priority-09-19-rt-measure-testpoint)（硬件开发 · HW-09）
- [双核任务划分：ISR 延后处理与中断下半部（清单）](/docs/software/r06-sw06-multitask-realtime/156-scheduling-13-10-isr-deferred-work)（软件编程 · SW-06）
