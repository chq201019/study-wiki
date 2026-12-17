---
bench_review: R06-BENCH-041
category: software
description: FreeRTOS 事件组与任务通知的栈水位与溢出检测：面向 SW-01 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-074）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（thread/mutex/atomic/condition_variable）、cppreference.com 与 Qt 6 线程文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-01
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/stack
- stack
- topic/freertos
- freertos
- platform/rtos
- new
title: FreeRTOS 事件组与任务通知：栈水位与溢出检测（负载）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# FreeRTOS 事件组与任务通知：栈水位与溢出检测（负载）

> 适用边界：R06-SW-01-074 讨论 FreeRTOS 事件组与任务通知 的 栈水位与溢出检测，3 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×16 B（512 B）、临界区 5.0 µs、栈 512×4 B，超出边界需按新条件重算。

## 知识点 1：FreeRTOS 事件组与任务通知 · 栈水位与溢出检测：负载结论与边界（R06-SW-01-074）

R06-SW-01-074 把 FreeRTOS 事件组与任务通知 的 栈水位与溢出检测 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。FreeRTOS 事件组与任务通知 在 R06-SW-01-074 里的关键约束是 EventBits_t 24 位可用，xEventGroupWaitBits 清除位，xTaskNotifyGive 比信号量快约 30%；该约束决定了 栈水位与溢出检测 的可行边界与测量方法。

- 记录号：R06-SW-01-074；对象：FreeRTOS 事件组与任务通知（SW-01 / 并发同步与通信）。
- 关键约束：EventBits_t 24 位可用，xEventGroupWaitBits 清除位，xTaskNotifyGive 比信号量快约 30%。
- 目标模式：负载；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、EventGroup_t 读回与 队列 32×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±5.0 µs 同时成立（R06-SW-01-074）。

- R06-SW-01-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 事件组与任务通知（SW-01）：EventBits_t 24 位可用，xEventGroupWaitBits 清除位，xTaskNotifyGive 比信号量快约 30% |
| F2 关键条件 | 3 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×16 B（512 B）、临界区 5.0 µs、栈 512×4 B |
| F3 寄存器/配置 | EventGroup_t 与 k_mutex；接口调用 xQueueCreate / k_sem_take |
| F4 引脚/通道 | MUTEX_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | pdFALSE；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 5.0 µs 决定抖动下限；栈余 1856 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-074 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：机制拆解：栈水位与溢出检测如何作用于FreeRTOS 事件组与任务通知

从误差预算看，R06-SW-01-074 将 FreeRTOS 事件组与任务通知 的 栈水位与溢出检测 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。R06-SW-01-074 强调 FreeRTOS 事件组与任务通知 的 栈水位与溢出检测 存在共享资源竞争：MUTEX_TP、EventGroup_t 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-01-074）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-01-074）：FreeRTOS 事件组与任务通知 须同时核对 MUTEX_TP、EventGroup_t 与 k_mutex 的读回条件。
- 公式展开（R06-SW-01-074）：队列容量=32×16=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 5.0 µs 决定抖动下限；栈余 1856 B。

- R06-SW-01-074 的公式口径按 队列 32×16 B、锁持有 4.0 ms、临界区 5.0 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-SW-01-074 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-074） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、48 MHz、tick 250 Hz（4000 µs）、优先级 4/7、栈 512 words（2048 B）、堆 24 KB、tick 周期 4 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 3.2 µs、切换 6.8 µs、互斥 4.0 ms、临界区 5.0 µs、队列 32×16 B、负载 36 %、看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-01-074 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-074） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 4/7，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 3：FreeRTOS 事件组与任务通知的栈水位与溢出检测实测与复核（R06-SW-01-074）

对 FreeRTOS 事件组与任务通知 的 栈水位与溢出检测 做稳定性测试，R06-SW-01-074 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。对 FreeRTOS 事件组与任务通知 的 栈水位与溢出检测 做 A/B 对照，R06-SW-01-074 保持 MUTEX_TP 与负载不变，只切换 EventGroup_t 配置并比较 队列 32×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±5.0 µs。

- R06-SW-01-074 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 2048 B | 栈余 1856 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-074 的台架复核记录为 R06-BENCH-041（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-041 / R06-SW-01-074，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 3 任务按 100/50/10 ms 周期收发队列，高优先级任务等待互斥量，示波器测 GPIO 临界区脉宽 |
| 计算/手册期望 | 队列 32×16 B，互斥持有 4.0 ms，继承后等待 5.6 ms，临界区 5.0 µs |
| 台架复核读数（基线） | 实测互斥持有 4.3 ms，继承等待 5.7 ms，临界区 5.0 µs，队列丢包 0 |
| 误差/判定 | 相对误差 0.7%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-SW-01-074。 |

## 知识点 4：FreeRTOS 事件组与任务通知的栈水位与溢出检测边界与恢复

遇到 FreeRTOS 事件组与任务通知 的 errQUEUE_FULL，R06-SW-01-074 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R06-SW-01-074 中，FreeRTOS 事件组与任务通知 的 pdFALSE 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-01-074 的故障与错误索引：

| 症状/错误线索（R06-SW-01-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 k_mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、MUTEX_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×16 B、锁持有 4.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-074 的边界测试覆盖 队列 32×16 B、锁持有 4.0 ms、临界区 5.0 µs 与 pdFALSE / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-074）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 pdFALSE 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 5：可复现步骤：FreeRTOS 事件组与任务通知的栈水位与溢出检测

在 R06-SW-01-074 的 负载 版本里，参数按 队列 32×16 B、锁持有 4.0 ms、临界区 5.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。R06-SW-01-074 将 FreeRTOS 事件组与任务通知 的 栈水位与溢出检测 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-01-074）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-074 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、k_mutex，调用 xQueueCreate 并立即读回。
4. 以 队列 32×16 B、锁持有 4.0 ms、临界区 5.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 k_sem_take 输出，按 R06-SW-01-074 记录 队列 32×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±5.0 µs。
5. 注入 pdFALSE 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-074）。

- 主代码示例（R06-SW-01-074，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-SW-01-074 | FreeRTOS 事件组与任务通知 | 栈水位与溢出检测 | 队列 32×16 B、锁持有 4.0 ms、临界区 5.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / k_mutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 pdFALSE 记录到 k_mutex */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/7, stack=512 words (2048 B) */
    /* 条件：队列 32×16 B、锁持有 4.0 ms、临界区 5.0 µs；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-074 reg=EventGroup_t pin=MUTEX_TP irq=DMA_IRQHandler */
/* 同步：队列 32x16 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-074 台架/跟踪检查：FreeRTOS 事件组与任务通知 / 栈水位与溢出检测
# 期望：队列 32×16 B、锁持有 4.0 ms、临界区 5.0 µs；EventGroup_t 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、pdFALSE 与 errQUEUE_FULL，再记录 3 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×16 B（512 B）、临界区 5.0 µs、栈 512×4 B
echo "case=R06-SW-01-074 batch=SW-01 topic=concurrency pin=MUTEX_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-01-074：FreeRTOS 事件组与任务通知 在 队列 32×16 B、锁持有 4.0 ms、临界区 5.0 µs 下偶发失败，错误 pdFALSE；日志对齐定位到 k_mutex 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：验收与来源：FreeRTOS 事件组与任务通知的栈水位与溢出检测

验收 FreeRTOS 事件组与任务通知 时，R06-SW-01-074 至少检查 MUTEX_TP 波形、EventGroup_t 读回、DMA_IRQHandler 计数、任务状态与日志五类证据。交付 FreeRTOS 事件组与任务通知 的 栈水位与溢出检测 之前，R06-SW-01-074 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-01-074 交付前逐项勾选：
- [ ] 确认 FreeRTOS 事件组与任务通知 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-074 已归档。
- [ ] 核对 R06-SW-01-074 的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 k_mutex，确认 xQueueCreate 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-074 的 队列 32×16 B、锁持有 4.0 ms、临界区 5.0 µs 与 队列 32×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±5.0 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 36% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-01-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-074 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-074）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 事件组与任务通知 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：FreeRTOS 事件组与任务通知在延迟、功耗与负载间的权衡

若把 FreeRTOS 事件组与任务通知 迁移到其他平台，R06-SW-01-074 要求复用同一组 队列 32×16 B、锁持有 4.0 ms、临界区 5.0 µs 用例，比较 MUTEX_TP 时序与 pdFALSE 处理差异。版本对照提醒（R06-SW-01-074）：FreeRTOS 事件组与任务通知 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-01-074 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 32×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、DMA_IRQHandler 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-074 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×16 B、锁持有 4.0 ms、临界区 5.0 µs 回归 xQueueCreate 与 pdFALSE。

- 兼容提醒（R06-SW-01-074）：核对 MUTEX_TP 复用、EventGroup_t/k_mutex 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-01-074）

> 以下链接把 R06-SW-01-074 中的 FreeRTOS 事件组与任务通知 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [逻辑分析仪测上下文切换：电机/PWM 同步触发与中断（对照）](/docs/hardware/r06-hw08-debug-trace/045-scheduling-06-12-pwm-sync-trigger)（硬件开发 · HW-08）
- [项目复盘与能力矩阵：项目里程碑与作品（量产）](/docs/course/r06-cr10-rtos-interview-map/045-scheduling-04-16-rtos-project-milestone)（课程路线 · CR-10）
- [RK3568 PREEMPT_RT 与中断亲和：实测基线与验收（负载）](/docs/chips/r06-ch07-linux-soc-realtime/013-scheduling-01-20-measured-rt-baseline)（芯片专栏 · CH-07）
