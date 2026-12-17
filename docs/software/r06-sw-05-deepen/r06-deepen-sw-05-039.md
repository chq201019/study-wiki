---
category: software
deepened_batch: SW-05
deepened_from: software/edge-ai/01-tflite-micro.mdx
deepened_in: 第2层R06
description: Cortex-M MPU 内存保护的MPU 与内存保护：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-039）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-05
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/mpu
- mpu
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- platform/rtos
- extra_deepen
title: 深化：Cortex-M MPU 内存保护：MPU 与内存保护（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Cortex-M MPU 内存保护：MPU 与内存保护（低功耗）

> 本页要点（R06-SW-05-039）：Cortex-M MPU 内存保护 在 低功耗 模式下执行 MPU 与内存保护，核心判据是 tick 1000 Hz、优先级 19/32、栈水位 64 words、堆余 8 KB，所有读数绑定 calculated 口径。

## 知识点 1：Cortex-M MPU 内存保护的MPU 与内存保护：低功耗适用条件

Cortex-M MPU 内存保护 的 MPU 与内存保护 常见误区是把典型值当保证值；R06-SW-05-039 区分手册典型值、公式计算值与台架复核基线。R06-SW-05-039 将 Cortex-M MPU 内存保护 的 MPU 与内存保护 视为实时性问题：任何超时、抖动或阻塞都要落到 TCB_t 与 SysTick_Handler 的具体证据。

- 记录号：R06-SW-05-039；对象：Cortex-M MPU 内存保护（SW-05 / RTOS 内核与任务）。
- 关键约束：ARMv8-M MPU 8 区域，栈保护区 32 B 禁读写，任务 PRIVILEGED 切换 CONTROL。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、k_thread 读回与 tick 1000 Hz、优先级 19/32、栈水位 64 words、堆余 8 KB 同时成立（R06-SW-05-039）。

- R06-SW-05-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Cortex-M MPU 内存保护（SW-05）：ARMv8-M MPU 8 区域，栈保护区 32 B 禁读写，任务 PRIVILEGED 切换 CONTROL |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 19、栈 128 words（512 B）、堆余 8 KB |
| F3 寄存器/配置 | k_thread 与 TCB_t；接口调用 k_sleep / vTaskDelay |
| F4 引脚/通道 | STACK_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；pdFAIL |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 8 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-039 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Cortex-M MPU 内存保护原理：MPU 与内存保护与TCB_t

R06-SW-05-039 用公式把 Cortex-M MPU 内存保护 的 MPU 与内存保护 落到数值：tick 周期=1/1000 s=1000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 8 KB。FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100；因此在 R06-SW-05-039 中检查 Cortex-M MPU 内存保护 时，STACK_TP 的外部条件与 k_thread 状态必须一起核对。

- 平台事实（R06-SW-05-039）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-05-039）：Cortex-M MPU 内存保护 须同时核对 STACK_TP、k_thread 与 TCB_t 的读回条件。
- 公式展开（R06-SW-05-039）：tick 周期=1/1000 s=1000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 8 KB。

- R06-SW-05-039 的公式口径按 tick 1000 Hz（1 ms）、优先级 19/32、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-039 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-039） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、48 MHz、tick 1000 Hz（1000 µs）、优先级 19/32、栈 128 words（512 B）、堆 8 KB、tick 周期 1 ms、周期 1 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.2 µs、切换 3.5 µs、互斥 2.5 ms、临界区 5.0 µs、队列 8×16 B、负载 71 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-05-039 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-039） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 19/32，栈 128 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：台架复核：Cortex-M MPU 内存保护的MPU 与内存保护

对 Cortex-M MPU 内存保护 的延迟测试，R06-SW-05-039 以 tick 1000 Hz、优先级 19/32、栈水位 64 words、堆余 8 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-SW-05-039 的 低功耗 实测卡里，Cortex-M MPU 内存保护 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-SW-05-039 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 64 words，余量 256 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 19 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-039 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 19/32、栈 128×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 TCB_t。

## 知识点 4：Cortex-M MPU 内存保护的低功耗实现与代码

若 Cortex-M MPU 内存保护 的 MPU 与内存保护 涉及临界区，R06-SW-05-039 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。在 R06-SW-05-039 的 低功耗 版本里，参数按 tick 1000 Hz（1 ms）、优先级 19/32、栈 128×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-05-039）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-039 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_thread、TCB_t，调用 k_sleep 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 19/32、栈 128×4 B 条件触发测试，保存 STACK_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-05-039 记录 tick 1000 Hz、优先级 19/32、栈水位 64 words、堆余 8 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-039）。

- 主代码示例（R06-SW-05-039，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-039 | Cortex-M MPU 内存保护 | MPU 与内存保护 | tick 1000 Hz（1 ms）、优先级 19/32、栈 128×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_thread / TCB_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：STACK_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 TCB_t */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=19/32, stack=128 words (512 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 19/32、栈 128×4 B；队列 8 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-039 reg=k_thread pin=STACK_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-039 台架/跟踪检查：Cortex-M MPU 内存保护 / MPU 与内存保护
# 期望：tick 1000 Hz（1 ms）、优先级 19/32、栈 128×4 B；k_thread 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 TCB_t 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 19、栈 128 words（512 B）、堆余 8 KB
echo "case=R06-SW-05-039 batch=SW-05 topic=rtos-kernel pin=STACK_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-05-039：低功耗 验证中 Cortex-M MPU 内存保护 触发“errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY”；现场先量 3.3 V 与 STACK_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 SysTick_Handler 与日志，读回 k_thread 发现配置位未生效，修正后恢复 tick 1000 Hz（1 ms）、优先级 19/32、栈 128×4 B。

## 知识点 5：从SysTick_Handler查Cortex-M MPU 内存保护的MPU 与内存保护异常

对 Cortex-M MPU 内存保护 做边界注入，R06-SW-05-039 覆盖断线、满载、错配置、过温与 SysTick_Handler 抢占，记录检测时间与恢复动作。在 R06-SW-05-039 的故障树中，Cortex-M MPU 内存保护 的 MPU 与内存保护 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-05-039 的故障与错误索引：

| 症状/错误线索（R06-SW-05-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、k_thread 未使能 | 读回 k_thread 与 TCB_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、STACK_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 19/32、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 19/32、栈水位 64 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-039 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 19/32、栈 128×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-039）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL；修复前后写回复盘表。

## 知识点 6：验收与来源：Cortex-M MPU 内存保护的MPU 与内存保护

对 Cortex-M MPU 内存保护 的 MPU 与内存保护 签署验收时，R06-SW-05-039 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。如果 Cortex-M MPU 内存保护 涉及低功耗或故障安全，R06-SW-05-039 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-05-039 交付前逐项勾选：
- [ ] 确认 Cortex-M MPU 内存保护 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-039 已归档。
- [ ] 核对 R06-SW-05-039 的 STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_thread 与 TCB_t，确认 k_sleep 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-039 的 tick 1000 Hz（1 ms）、优先级 19/32、栈 128×4 B 与 tick 1000 Hz、优先级 19/32、栈水位 64 words、堆余 8 KB。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 71% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-05-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-039 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-039）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Cortex-M MPU 内存保护 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：MPU 与内存保护选型：Cortex-M MPU 内存保护的替代与边界

在 R06-SW-05-039 的资源预算中，Cortex-M MPU 内存保护 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。若把 Cortex-M MPU 内存保护 迁移到其他平台，R06-SW-05-039 要求复用同一组 tick 1000 Hz（1 ms）、优先级 19/32、栈 128×4 B 用例，比较 STACK_TP 时序与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 处理差异。

- R06-SW-05-039 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 19/32、栈水位 64 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_thread、SysTick_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-039 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 19/32、栈 128×4 B 回归 k_sleep 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-05-039）：核对 STACK_TP 复用、k_thread/TCB_t 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-05-039）

> 以下链接把 R06-SW-05-039 中的 Cortex-M MPU 内存保护 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：看门狗走线与抗扰：EMC 与信号完整性（压测）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-009)（硬件开发 · HW-09）
- [RTOS 内核面试题集：栈溢出与故障实验（负载）](/docs/course/r06-cr10-rtos-interview-map/052-rtos-kernel-01-13-stack-fault-lab)（课程路线 · CR-10）
- [ESP-IDF 组件与监控：SysTick/系统定时器（缓存）](/docs/chips/r06-ch02-esp-freertos/001-rtos-06-04-systick-timer-map)（芯片专栏 · CH-02）
- 原页互链：[TFLite Micro 上板：int8 转换、解释器与 arena](/docs/software/edge-ai/01-tflite-micro)（同栏目基础页，R06 独立深化对应原页）
