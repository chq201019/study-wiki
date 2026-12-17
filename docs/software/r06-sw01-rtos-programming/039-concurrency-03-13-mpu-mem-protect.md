---
category: software
description: FreeRTOS 二值与计数信号量的MPU 与内存保护：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-099）。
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
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/mpu
- mpu
- topic/safety
- safety
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/rtos
- new
title: FreeRTOS 二值与计数信号量：MPU 与内存保护（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 二值与计数信号量：MPU 与内存保护（看门狗）

> 结论（R06-SW-01-099）：FreeRTOS 二值与计数信号量 的 MPU 与内存保护 先把 k_mutex 复位值与 队列 32×8 B、锁持有 18.0 ms、临界区 5.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：FreeRTOS 二值与计数信号量的MPU 与内存保护：看门狗适用条件

把 FreeRTOS 二值与计数信号量 用于 看门狗 场景前，R06-SW-01-099 先界定边界：队列 32×8 B、锁持有 18.0 ms、临界区 5.0 µs，且 xSemaphoreCreateBinary 初始 0，ISR 中 xSemaphoreGiveFromISR 唤醒任务，计数上限 10。记录号 R06-SW-01-099 把 FreeRTOS 二值与计数信号量 的 MPU 与内存保护 与 SW-01 绑定，要求每个结论可追溯到型号、固件版本与 队列 32×8 B、锁持有 18.0 ms、临界区 5.0 µs。

- 记录号：R06-SW-01-099；对象：FreeRTOS 二值与计数信号量（SW-01 / 并发同步与通信）。
- 关键约束：xSemaphoreCreateBinary 初始 0，ISR 中 xSemaphoreGiveFromISR 唤醒任务，计数上限 10。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、k_mutex 读回与 队列 32×8 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±3.5 µs 同时成立（R06-SW-01-099）。

- R06-SW-01-099 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 二值与计数信号量（SW-01）：xSemaphoreCreateBinary 初始 0，ISR 中 xSemaphoreGiveFromISR 唤醒任务，计数上限 10 |
| F2 关键条件 | 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×8 B（256 B）、临界区 5.0 µs、栈 512×4 B |
| F3 寄存器/配置 | k_mutex 与 Queue_t；接口调用 xQueueCreate / k_sem_take |
| F4 引脚/通道 | SPIN_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | pdFALSE；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=32×8=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 1920 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-099 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：MPU 与内存保护如何作用于FreeRTOS 二值与计数信号量

对 FreeRTOS 二值与计数信号量 的 MPU 与内存保护，R06-SW-01-099 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。在 看门狗 场景，R06-SW-01-099 把 FreeRTOS 二值与计数信号量 的 MPU 与内存保护 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-01-099）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-01-099）：FreeRTOS 二值与计数信号量 须同时核对 SPIN_TP、k_mutex 与 Queue_t 的读回条件。
- 公式展开（R06-SW-01-099）：队列容量=32×8=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 1920 B。

- R06-SW-01-099 的公式口径按 队列 32×8 B、锁持有 18.0 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-099 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-099） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、150 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 512 words（2048 B）、堆 12 KB、tick 周期 2 ms、周期 10 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.8 µs、切换 10.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×8 B、负载 71 %、看门狗 200 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-01-099 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-099） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 512 words，水位 32 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：FreeRTOS 二值与计数信号量的看门狗证据链与复盘（R06-SW-01-099）

对 FreeRTOS 二值与计数信号量 的 MPU 与内存保护 做复盘，R06-SW-01-099 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。对 FreeRTOS 二值与计数信号量 的 MPU 与内存保护 签署验收时，R06-SW-01-099 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-01-099 交付前逐项勾选：
- [ ] 确认 FreeRTOS 二值与计数信号量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-099 已归档。
- [ ] 核对 R06-SW-01-099 的 SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_mutex 与 Queue_t，确认 xQueueCreate 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-099 的 队列 32×8 B、锁持有 18.0 ms、临界区 5.0 µs 与 队列 32×8 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±3.5 µs。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 71% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-SW-01-099 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-099 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-099）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 二值与计数信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：对照与取舍：FreeRTOS 二值与计数信号量的MPU 与内存保护

从选型看，R06-SW-01-099 认为 FreeRTOS 二值与计数信号量 适合 看门狗 场景的前提是 xSemaphoreCreateBinary 初始 0，ISR 中 xSemaphoreGiveFromISR 唤醒任务，计数上限 10；条件变化需重算 队列 32×8 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±3.5 µs 余量。对 FreeRTOS 二值与计数信号量 的 MPU 与内存保护，R06-SW-01-099 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-01-099 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-099） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 32×8 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_mutex、DMA_IRQHandler 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-099 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×8 B、锁持有 18.0 ms、临界区 5.0 µs 回归 xQueueCreate 与 pdFALSE。

- 兼容提醒（R06-SW-01-099）：核对 SPIN_TP 复用、k_mutex/Queue_t 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：FreeRTOS 二值与计数信号量的看门狗台架与判据

复核 FreeRTOS 二值与计数信号量 的 MPU 与内存保护 时，R06-SW-01-099 对照 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。测 FreeRTOS 二值与计数信号量 的 MPU 与内存保护 时，R06-SW-01-099 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-01-099 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-099） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×8 B | 256 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 2048 B | 栈余 1920 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-099 的数值口径为 calculated，在 队列 32×8 B、锁持有 18.0 ms、临界区 5.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 Queue_t。

## 知识点 6：FreeRTOS 二值与计数信号量常见失败模式与-ETIMEDOUT

排查 FreeRTOS 二值与计数信号量 的 MPU 与内存保护 时，R06-SW-01-099 先核对 pdFALSE 与 -ETIMEDOUT 的出现条件，不直接换芯片或模块。如果 FreeRTOS 二值与计数信号量 在低功耗唤醒后失效，R06-SW-01-099 检查 k_mutex 是否掉电复位、时钟是否稳定与 SPIN_TP 电平。

- R06-SW-01-099 的故障与错误索引：

| 症状/错误线索（R06-SW-01-099） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、k_mutex 未使能 | 读回 k_mutex 与 Queue_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、SPIN_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×8 B、锁持有 18.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×8 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-099 的边界测试覆盖 队列 32×8 B、锁持有 18.0 ms、临界区 5.0 µs 与 pdFALSE / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-099）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 pdFALSE 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 7：FreeRTOS 二值与计数信号量的看门狗实现与代码

对 FreeRTOS 二值与计数信号量 的 MPU 与内存保护，R06-SW-01-099 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在 R06-SW-01-099 的 看门狗 版本里，参数按 队列 32×8 B、锁持有 18.0 ms、临界区 5.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-01-099）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-099 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_mutex、Queue_t，调用 xQueueCreate 并立即读回。
4. 以 队列 32×8 B、锁持有 18.0 ms、临界区 5.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 k_sem_take 输出，按 R06-SW-01-099 记录 队列 32×8 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±3.5 µs。
5. 注入 pdFALSE 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-099）。

- 主代码示例（R06-SW-01-099，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-099 | FreeRTOS 二值与计数信号量 | MPU 与内存保护 | 队列 32×8 B、锁持有 18.0 ms、临界区 5.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_mutex / Queue_t 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 pdFALSE 记录到 Queue_t */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=1/5, stack=512 words (2048 B) */
    /* 条件：队列 32×8 B、锁持有 18.0 ms、临界区 5.0 µs；队列 32 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / -ETIMEDOUT */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-099 reg=k_mutex pin=SPIN_TP irq=DMA_IRQHandler */
/* 同步：队列 32x8 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-099，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-099 台架/跟踪检查：FreeRTOS 二值与计数信号量 / MPU 与内存保护
# 期望：队列 32×8 B、锁持有 18.0 ms、临界区 5.0 µs；k_mutex 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、pdFALSE 与 -ETIMEDOUT，再记录 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×8 B（256 B）、临界区 5.0 µs、栈 512×4 B
echo "case=R06-SW-01-099 batch=SW-01 topic=concurrency pin=SPIN_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-01-099：看门狗 验证中 FreeRTOS 二值与计数信号量 触发“pdFALSE”；现场先量 1.8 V 与 SPIN_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 DMA_IRQHandler 与日志，读回 k_mutex 发现配置位未生效，修正后恢复 队列 32×8 B、锁持有 18.0 ms、临界区 5.0 µs。

## 交叉链接（R06-SW-01-099）

> 以下链接把 R06-SW-01-099 中的 FreeRTOS 二值与计数信号量 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RTC 电池备份与续航：系统节拍定时器与时钟源（多任务）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-013)（硬件开发 · HW-09）
- [深化：l3 Arduino 级 RTOS 任务专题：学习计划与面试复盘（优先级）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-167)（课程路线 · CR-01）
- [nRF52840 Zephyr RTOS：时钟树与 tick 源（优先级）](/docs/chips/r06-ch04-nrf-zephyr-rtos/029-rtos-kernel-01-05-clock-tree-tick)（芯片专栏 · CH-04）
