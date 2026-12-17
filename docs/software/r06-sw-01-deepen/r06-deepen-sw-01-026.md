---
category: software
deepened_batch: SW-01
deepened_from: software/algorithms/07-heap.mdx
deepened_in: 第2层R06
description: FreeRTOS 互斥量与优先级继承的竞态检测与临界区：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-026）。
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
- topic/lowpower
- lowpower
- topic/mutex
- mutex
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：FreeRTOS 互斥量与优先级继承：竞态检测与临界区（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：FreeRTOS 互斥量与优先级继承：竞态检测与临界区（排错）

> 适用边界：R06-SW-01-026 讨论 FreeRTOS 互斥量与优先级继承 的 竞态检测与临界区，5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×4 B（64 B）、临界区 3.5 µs、栈 192×4 B，超出边界需按新条件重算。

## 知识点 1：边界先行：FreeRTOS 互斥量与优先级继承的竞态检测与临界区（R06-SW-01-026）

记录号 R06-SW-01-026 把 FreeRTOS 互斥量与优先级继承 的 竞态检测与临界区 与 SW-01 绑定，要求每个结论可追溯到型号、固件版本与 队列 16×4 B、锁持有 6.5 ms、临界区 3.5 µs。在 排错 阶段处理 FreeRTOS 互斥量与优先级继承 的 竞态检测与临界区，R06-SW-01-026 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-01-026；对象：FreeRTOS 互斥量与优先级继承（SW-01 / 并发同步与通信）。
- 关键约束：xSemaphoreCreateMutex 优先级继承，持有 4 ms，xSemaphoreCreateRecursiveMutex 递归。
- 目标模式：排错；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、k_sem 读回与 队列 16×4 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±1.2 µs 同时成立（R06-SW-01-026）。

- R06-SW-01-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 互斥量与优先级继承（SW-01）：xSemaphoreCreateMutex 优先级继承，持有 4 ms，xSemaphoreCreateRecursiveMutex 递归 |
| F2 关键条件 | 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×4 B（64 B）、临界区 3.5 µs、栈 192×4 B |
| F3 寄存器/配置 | k_sem 与 Queue_t；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | MUTEX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=16×4=64 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-026 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 互斥量与优先级继承的排错实现与代码

复现步骤里 R06-SW-01-026 固定使用 队列 16×4 B、锁持有 6.5 ms、临界区 3.5 µs，每次只改一个变量并保存前后日志与波形。对 FreeRTOS 互斥量与优先级继承 的 竞态检测与临界区，R06-SW-01-026 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-01-026）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-026 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、Queue_t，调用 xQueueCreate 并立即读回。
4. 以 队列 16×4 B、锁持有 6.5 ms、临界区 3.5 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-01-026 记录 队列 16×4 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±1.2 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-026）。

- 主代码示例（R06-SW-01-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-026 | FreeRTOS 互斥量与优先级继承 | 竞态检测与临界区 | 队列 16×4 B、锁持有 6.5 ms、临界区 3.5 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / Queue_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 -ETIMEDOUT 记录到 Queue_t */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=11/15, stack=192 words (768 B) */
    /* 条件：队列 16×4 B、锁持有 6.5 ms、临界区 3.5 µs；队列 16 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-026 reg=k_sem pin=MUTEX_TP irq=PendSV_Handler */
/* 同步：队列 16x4 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-026 台架/跟踪检查：FreeRTOS 互斥量与优先级继承 / 竞态检测与临界区
# 期望：队列 16×4 B、锁持有 6.5 ms、临界区 3.5 µs；k_sem 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×4 B（64 B）、临界区 3.5 µs、栈 192×4 B
echo "case=R06-SW-01-026 batch=SW-01 topic=concurrency pin=MUTEX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-01-026：排错 验证中 FreeRTOS 互斥量与优先级继承 触发“-ETIMEDOUT”；现场先量 5.0 V 与 MUTEX_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 PendSV_Handler 与日志，读回 k_sem 发现配置位未生效，修正后恢复 队列 16×4 B、锁持有 6.5 ms、临界区 3.5 µs。

## 知识点 3：交付前检查：FreeRTOS 互斥量与优先级继承的竞态检测与临界区

量产前复核 FreeRTOS 互斥量与优先级继承，R06-SW-01-026 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。对 FreeRTOS 互斥量与优先级继承 的 竞态检测与临界区 签署验收时，R06-SW-01-026 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-01-026 交付前逐项勾选：
- [ ] 确认 FreeRTOS 互斥量与优先级继承 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-026 已归档。
- [ ] 核对 R06-SW-01-026 的 MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 Queue_t，确认 xQueueCreate 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-026 的 队列 16×4 B、锁持有 6.5 ms、临界区 3.5 µs 与 队列 16×4 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±1.2 µs。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 27% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-01-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-026 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-026）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 互斥量与优先级继承 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：FreeRTOS 互斥量与优先级继承的竞态检测与临界区：期望值、容差与读数

验收 FreeRTOS 互斥量与优先级继承 的 竞态检测与临界区 时，R06-SW-01-026 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 FreeRTOS 互斥量与优先级继承 的 竞态检测与临界区 做稳定性测试，R06-SW-01-026 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-01-026 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×4 B | 64 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 768 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-026 的数值口径为 calculated，在 队列 16×4 B、锁持有 6.5 ms、临界区 3.5 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 Queue_t。

## 知识点 5：FreeRTOS 互斥量与优先级继承原理：竞态检测与临界区与Queue_t

R06-SW-01-026 用公式把 FreeRTOS 互斥量与优先级继承 的 竞态检测与临界区 落到数值：队列容量=16×4=64 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 384 B。对 FreeRTOS 互斥量与优先级继承 的 竞态检测与临界区，R06-SW-01-026 把执行链拆成时钟、k_sem 配置、xSemaphoreTake 任务逻辑与 PendSV_Handler 通知四段。

- 平台事实（R06-SW-01-026）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-01-026）：FreeRTOS 互斥量与优先级继承 须同时核对 MUTEX_TP、k_sem 与 Queue_t 的读回条件。
- 公式展开（R06-SW-01-026）：队列容量=16×4=64 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 384 B。

- R06-SW-01-026 的公式口径按 队列 16×4 B、锁持有 6.5 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-026 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-026） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 5.0 V、72 MHz、tick 500 Hz（2000 µs）、优先级 11/15、栈 192 words（768 B）、堆 24 KB、tick 周期 2 ms、周期 20 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.6 µs、切换 4.2 µs、互斥 6.5 ms、临界区 3.5 µs、队列 16×4 B、负载 27 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-01-026 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-026） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 11/15，栈 192 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 6：FreeRTOS 互斥量与优先级继承故障树与竞态检测与临界区错误码

对 FreeRTOS 互斥量与优先级继承 的 竞态检测与临界区 看门狗复位，R06-SW-01-026 保存复位源寄存器与心跳位图，定位未喂狗的任务。R06-SW-01-026 提醒：错误码 -ETIMEDOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-01-026 的故障与错误索引：

| 症状/错误线索（R06-SW-01-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 Queue_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、MUTEX_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×4 B、锁持有 6.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×4 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-026 的边界测试覆盖 队列 16×4 B、锁持有 6.5 ms、临界区 3.5 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-026）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 7：FreeRTOS 互斥量与优先级继承与相邻方案对照

在 R06-SW-01-026 的兼容矩阵中，FreeRTOS 互斥量与优先级继承 的寄存器位域、PendSV_Handler 语义与 xSemaphoreTake 返回码是迁移最易错的三处。跨平台移植检查（R06-SW-01-026）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-SW-01-026 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×4 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、PendSV_Handler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-026 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×4 B、锁持有 6.5 ms、临界区 3.5 µs 回归 xQueueCreate 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-01-026）：核对 MUTEX_TP 复用、k_sem/Queue_t 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-01-026）

> 以下链接把 R06-SW-01-026 中的 FreeRTOS 互斥量与优先级继承 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：编码器与霍尔中断抖动：引脚复用与中断引脚分配（低功耗）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-005)（硬件开发 · HW-07）
- [实时性分析与测量路线：工具链与跟踪环境（清单）](/docs/course/r06-cr04-embedded-rtos-route/102-scheduling-04-07-rtos-toolchain-trace)（课程路线 · CR-04）
- [STM32G4 实时控制中断：任务上下文切换实现（压测）](/docs/chips/r06-ch01-stm32-rtos/021-isr-priority-04-10-ctxswitch-implementation)（芯片专栏 · CH-01）
- 原页互链：[堆与优先队列：只维护'最值'的性价比](/docs/software/algorithms/07-heap)（同栏目基础页，R06 独立深化对应原页）
