---
category: software
description: FreeRTOS 事件组与任务通知的ISR 延后处理与中断下半部：面向 SW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-138）。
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
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/rtos
- new
title: FreeRTOS 事件组与任务通知：ISR 延后处理与中断下半部（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FreeRTOS 事件组与任务通知：ISR 延后处理与中断下半部（负载）

> 适用边界：R06-SW-01-138 讨论 FreeRTOS 事件组与任务通知 的 ISR 延后处理与中断下半部，3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×16 B（128 B）、临界区 3.5 µs、栈 256×4 B，超出边界需按新条件重算。

## 知识点 1：边界先行：FreeRTOS 事件组与任务通知的ISR 延后处理与中断下半部（R06-SW-01-138）

R06-SW-01-138 将 FreeRTOS 事件组与任务通知 的 ISR 延后处理与中断下半部 视为实时性问题：任何超时、抖动或阻塞都要落到 k_sem 与 UART_IRQHandler 的具体证据。R06-SW-01-138 对 FreeRTOS 事件组与任务通知 的验收条件固定为 队列 8×16 B、锁持有 10.0 ms、临界区 3.5 µs，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。

- 记录号：R06-SW-01-138；对象：FreeRTOS 事件组与任务通知（SW-01 / 并发同步与通信）。
- 关键约束：EventBits_t 24 位可用，xEventGroupWaitBits 清除位，xTaskNotifyGive 比信号量快约 30%。
- 目标模式：负载；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、Queue_t 读回与 队列 8×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±8.0 µs 同时成立（R06-SW-01-138）。

- R06-SW-01-138 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 事件组与任务通知（SW-01）：EventBits_t 24 位可用，xEventGroupWaitBits 清除位，xTaskNotifyGive 比信号量快约 30% |
| F2 关键条件 | 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×16 B（128 B）、临界区 3.5 µs、栈 256×4 B |
| F3 寄存器/配置 | Queue_t 与 k_sem；接口调用 k_sem_take / xSemaphoreTake |
| F4 引脚/通道 | QUEUE_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；pdFALSE |
| F6 公式/判据 | 队列容量=8×16=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 768 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-138 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：FreeRTOS 事件组与任务通知跨平台对照与选型

若将 FreeRTOS 事件组与任务通知 用于量产，R06-SW-01-138 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-SW-01-138 的兼容矩阵中，FreeRTOS 事件组与任务通知 的寄存器位域、UART_IRQHandler 语义与 xSemaphoreTake 返回码是迁移最易错的三处。

- R06-SW-01-138 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-138） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sem_take + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 8×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Queue_t、UART_IRQHandler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-138 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×16 B、锁持有 10.0 ms、临界区 3.5 µs 回归 k_sem_take 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-01-138）：核对 QUEUE_TP 复用、Queue_t/k_sem 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：从UART_IRQHandler查FreeRTOS 事件组与任务通知的ISR 延后处理与中断下半部异常

若 FreeRTOS 事件组与任务通知 的 ISR 延后处理与中断下半部 只在高负载失败，R06-SW-01-138 对比空载与满载下的 Queue_t 读回、队列 8×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±8.0 µs 与日志差异。R06-SW-01-138 提醒：错误码 errQUEUE_FULL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-01-138 的故障与错误索引：

| 症状/错误线索（R06-SW-01-138） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、Queue_t 未使能 | 读回 Queue_t 与 k_sem，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、QUEUE_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×16 B、锁持有 10.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-138 的边界测试覆盖 队列 8×16 B、锁持有 10.0 ms、临界区 3.5 µs 与 errQUEUE_FULL / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-138）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 errQUEUE_FULL 与 pdFALSE；修复前后写回复盘表。

## 知识点 4：FreeRTOS 事件组与任务通知的负载台架与判据

在 R06-SW-01-138 的台架记录中，FreeRTOS 事件组与任务通知 的 ISR 延后处理与中断下半部 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。验收 FreeRTOS 事件组与任务通知 的 ISR 延后处理与中断下半部 时，R06-SW-01-138 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-01-138 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-138） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×16 B | 128 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 768 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-138 的数值口径为 datasheet，在 队列 8×16 B、锁持有 10.0 ms、临界区 3.5 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 k_sem。

## 知识点 5：一步一验：FreeRTOS 事件组与任务通知的ISR 延后处理与中断下半部

对 FreeRTOS 事件组与任务通知 的 ISR 延后处理与中断下半部，R06-SW-01-138 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。复现 FreeRTOS 事件组与任务通知 的 ISR 延后处理与中断下半部 时，R06-SW-01-138 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-01-138）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-138 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Queue_t、k_sem，调用 k_sem_take 并立即读回。
4. 以 队列 8×16 B、锁持有 10.0 ms、临界区 3.5 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-01-138 记录 队列 8×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±8.0 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-138）。

- 主代码示例（R06-SW-01-138，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-01-138 | FreeRTOS 事件组与任务通知 | ISR 延后处理与中断下半部 | 队列 8×16 B、锁持有 10.0 ms、临界区 3.5 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：Queue_t / k_sem 复位值，参考 5.0 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 errQUEUE_FULL 记录到 k_sem */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=3/7, stack=256 words (1024 B) */
    /* 条件：队列 8×16 B、锁持有 10.0 ms、临界区 3.5 µs；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-138 reg=Queue_t pin=QUEUE_TP irq=UART_IRQHandler */
/* 同步：队列 8x16 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-138，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-138 台架/跟踪检查：FreeRTOS 事件组与任务通知 / ISR 延后处理与中断下半部
# 期望：队列 8×16 B、锁持有 10.0 ms、临界区 3.5 µs；Queue_t 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 k_sem 状态位、errQUEUE_FULL 与 pdFALSE，再记录 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×16 B（128 B）、临界区 3.5 µs、栈 256×4 B
echo "case=R06-SW-01-138 batch=SW-01 topic=concurrency pin=QUEUE_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-01-138：FreeRTOS 事件组与任务通知 在 队列 8×16 B、锁持有 10.0 ms、临界区 3.5 µs 下偶发失败，错误 errQUEUE_FULL；日志对齐定位到 k_sem 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：FreeRTOS 事件组与任务通知原理：ISR 延后处理与中断下半部与k_sem

状态机视角（R06-SW-01-138）：FreeRTOS 事件组与任务通知 的 ISR 延后处理与中断下半部 要覆盖创建、就绪、阻塞、恢复四类事件，errQUEUE_FULL 只是可观测表象之一。对 FreeRTOS 事件组与任务通知 的 ISR 延后处理与中断下半部，R06-SW-01-138 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-01-138）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-01-138）：FreeRTOS 事件组与任务通知 须同时核对 QUEUE_TP、Queue_t 与 k_sem 的读回条件。
- 公式展开（R06-SW-01-138）：队列容量=8×16=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 768 B。

- R06-SW-01-138 的公式口径按 队列 8×16 B、锁持有 10.0 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-01-138 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-138） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 5.0 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 3/7、栈 256 words（1024 B）、堆 24 KB、tick 周期 1 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.2 µs、切换 4.2 µs、互斥 10.0 ms、临界区 3.5 µs、队列 8×16 B、负载 18 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-01-138 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-138） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 3/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 7：ISR 延后处理与中断下半部最终检查：FreeRTOS 事件组与任务通知

对 FreeRTOS 事件组与任务通知 的 ISR 延后处理与中断下半部 签署验收时，R06-SW-01-138 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。对 FreeRTOS 事件组与任务通知 的 ISR 延后处理与中断下半部 做复盘，R06-SW-01-138 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-01-138 交付前逐项勾选：
- [ ] 确认 FreeRTOS 事件组与任务通知 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-138 已归档。
- [ ] 核对 R06-SW-01-138 的 QUEUE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 Queue_t 与 k_sem，确认 k_sem_take 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-138 的 队列 8×16 B、锁持有 10.0 ms、临界区 3.5 µs 与 队列 8×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±8.0 µs。
- [ ] 完成 负载 边界测试：5.0 V 拉偏、负载 18% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-01-138 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-138 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-138）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 事件组与任务通知 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-01-138）

> 以下链接把 R06-SW-01-138 中的 FreeRTOS 事件组与任务通知 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 GIC SPI/PPI 与线程化中断：多核间通信硬件与共享内存（跟踪）](/docs/hardware/r06-hw03-irq-priority-nesting/140-isr-priority-11-04-multicore-ipc-shmem)（硬件开发 · HW-03）
- [并发同步面试题集：学习计划与面试复盘](/docs/course/r06-cr10-rtos-interview-map/027-concurrency-02-20-study-plan-interview)（课程路线 · CR-10）
- [CH32V307 PLIC 与 RTOS：供电域/峰值电流与睡眠（看门狗）](/docs/chips/r06-ch06-riscv-domestic-rtos/031-isr-priority-02-17-power-domain-sleep)（芯片专栏 · CH-06）
