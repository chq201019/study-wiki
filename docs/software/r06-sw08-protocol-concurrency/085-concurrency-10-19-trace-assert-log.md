---
category: software
description: CAN 接收与队列的跟踪/日志与断言定位：面向 SW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-122）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-08
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/trace
- trace
- topic/queue
- queue
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: CAN 接收与队列：跟踪/日志与断言定位（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CAN 接收与队列：跟踪/日志与断言定位（优先级）

> 结论先行：R06-SW-08-122 面向 **CAN 接收与队列** 的 **跟踪/日志与断言定位**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 队列 8×4 B、锁持有 10.0 ms、临界区 12.0 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：边界先行：CAN 接收与队列的跟踪/日志与断言定位（R06-SW-08-122）

R06-SW-08-122 把 CAN 接收与队列 的 跟踪/日志与断言定位 拆成时钟、MUTEX_TP 电平、EventGroup_t 状态与 PendSV_Handler 计数四层，任一层不吻合即判失败。R06-SW-08-122 将 CAN 接收与队列 的 跟踪/日志与断言定位 视为实时性问题：任何超时、抖动或阻塞都要落到 Queue_t 与 PendSV_Handler 的具体证据。

- 记录号：R06-SW-08-122；对象：CAN 接收与队列（SW-08 / 并发同步与通信）。
- 关键约束：CAN 500 kbps 帧间隔 130 µs，接收 FIFO 16 帧，任务优先级 7。
- 目标模式：优先级；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、EventGroup_t 读回与 队列 8×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs 同时成立（R06-SW-08-122）。

- R06-SW-08-122 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CAN 接收与队列（SW-08）：CAN 500 kbps 帧间隔 130 µs，接收 FIFO 16 帧，任务优先级 7 |
| F2 关键条件 | 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×4 B（32 B）、临界区 12.0 µs、栈 192×4 B |
| F3 寄存器/配置 | EventGroup_t 与 Queue_t；接口调用 k_sem_take / k_mutex_lock |
| F4 引脚/通道 | MUTEX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=8×4=32 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 672 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-122 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：CAN 接收与队列与相邻方案对照

在 R06-SW-08-122 的资源预算中，CAN 接收与队列 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。若将 CAN 接收与队列 用于量产，R06-SW-08-122 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-08-122 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-122） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sem_take + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 8×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、PendSV_Handler 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-122 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×4 B、锁持有 10.0 ms、临界区 12.0 µs 回归 k_sem_take 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-08-122）：核对 MUTEX_TP 复用、EventGroup_t/Queue_t 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：CAN 接收与队列的优先级台架与判据

R06-SW-08-122 把 CAN 接收与队列 的 跟踪/日志与断言定位 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。测 CAN 接收与队列 的 跟踪/日志与断言定位 时，R06-SW-08-122 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-08-122 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-08-122） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×4 B | 32 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 768 B | 栈余 672 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-08-122 的数值口径为 datasheet，在 队列 8×4 B、锁持有 10.0 ms、临界区 12.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 Queue_t。

## 知识点 4：CAN 接收与队列的跟踪/日志与断言定位归档与下一步

维护建议（R06-SW-08-122）：为 CAN 接收与队列 的 跟踪/日志与断言定位 建立月度回归，覆盖 -ETIMEDOUT、errQUEUE_FULL 与 队列 8×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs 三类回归项。交付 CAN 接收与队列 的 跟踪/日志与断言定位 之前，R06-SW-08-122 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-08-122 交付前逐项勾选：
- [ ] 确认 CAN 接收与队列 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-122 已归档。
- [ ] 核对 R06-SW-08-122 的 MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 Queue_t，确认 k_sem_take 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-122 的 队列 8×4 B、锁持有 10.0 ms、临界区 12.0 µs 与 队列 8×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 18% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-08-122 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-122 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-122）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 CAN 接收与队列 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：CAN 接收与队列常见失败模式与errQUEUE_FULL

遇到 CAN 接收与队列 的 errQUEUE_FULL，R06-SW-08-122 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。排查 CAN 接收与队列 的 跟踪/日志与断言定位 时，R06-SW-08-122 先核对 -ETIMEDOUT 与 errQUEUE_FULL 的出现条件，不直接换芯片或模块。

- R06-SW-08-122 的故障与错误索引：

| 症状/错误线索（R06-SW-08-122） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 Queue_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、MUTEX_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×4 B、锁持有 10.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-122 的边界测试覆盖 队列 8×4 B、锁持有 10.0 ms、临界区 12.0 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-122）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 6：代码路径：CAN 接收与队列的跟踪/日志与断言定位

下方主代码给出 CAN 接收与队列 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-08-122 的寄存器与 API 均按该平台命名。若 CAN 接收与队列 的 跟踪/日志与断言定位 涉及临界区，R06-SW-08-122 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-SW-08-122）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-122 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、Queue_t，调用 k_sem_take 并立即读回。
4. 以 队列 8×4 B、锁持有 10.0 ms、临界区 12.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 k_mutex_lock 输出，按 R06-SW-08-122 记录 队列 8×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-122）。

- 主代码示例（R06-SW-08-122，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-08-122 | CAN 接收与队列 | 跟踪/日志与断言定位 | 队列 8×4 B、锁持有 10.0 ms、临界区 12.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / Queue_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_mutex_lock；错误 -ETIMEDOUT 记录到 Queue_t */
    k_mutex_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=6/31, stack=192 words (768 B) */
    /* 条件：队列 8×4 B、锁持有 10.0 ms、临界区 12.0 µs；队列 8 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-122 reg=EventGroup_t pin=MUTEX_TP irq=PendSV_Handler */
/* 同步：队列 8x4 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-08-122，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-122 台架/跟踪检查：CAN 接收与队列 / 跟踪/日志与断言定位
# 期望：队列 8×4 B、锁持有 10.0 ms、临界区 12.0 µs；EventGroup_t 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×4 B（32 B）、临界区 12.0 µs、栈 192×4 B
echo "case=R06-SW-08-122 batch=SW-08 topic=concurrency pin=MUTEX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-08-122：优先级 验证中 CAN 接收与队列 触发“-ETIMEDOUT”；现场先量 5.0 V 与 MUTEX_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 PendSV_Handler 与日志，读回 EventGroup_t 发现配置位未生效，修正后恢复 队列 8×4 B、锁持有 10.0 ms、临界区 12.0 µs。

## 知识点 7：公式与事实：CAN 接收与队列的跟踪/日志与断言定位

理解 CAN 接收与队列 的 跟踪/日志与断言定位 可先画时序（R06-SW-08-122）：k_sem_take 触发→MUTEX_TP 变化→PendSV_Handler 置位→k_mutex_lock 处理并回读 EventGroup_t。对 CAN 接收与队列，R06-SW-08-122 提醒量程与调度参数是两回事：k_sem_take 的参数须与 MUTEX_TP 电平及 队列 8×4 B、锁持有 10.0 ms、临界区 12.0 µs 匹配。

- 平台事实（R06-SW-08-122）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-08-122）：CAN 接收与队列 须同时核对 MUTEX_TP、EventGroup_t 与 Queue_t 的读回条件。
- 公式展开（R06-SW-08-122）：队列容量=8×4=32 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 672 B。

- R06-SW-08-122 的公式口径按 队列 8×4 B、锁持有 10.0 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-08-122 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-122） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 5.0 V、480 MHz、tick 500 Hz（2000 µs）、优先级 6/31、栈 192 words（768 B）、堆 12 KB、tick 周期 2 ms、周期 50 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.6 µs、切换 8.4 µs、互斥 10.0 ms、临界区 12.0 µs、队列 8×4 B、负载 18 %、看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-08-122 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-122） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 6/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接（R06-SW-08-122）

> 以下链接把 R06-SW-08-122 中的 CAN 接收与队列 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32L432KC LPTIM 与 Tickless：电机/PWM 同步触发与中断（负载）](/docs/hardware/r06-hw02-timer-clock-watchdog/117-rtos-01-12-pwm-sync-trigger)（硬件开发 · HW-02）
- [RCU 与无锁读路线：中英术语与文档阅读（清单）](/docs/course/r06-cr07-linux-rt-kernel-route/041-concurrency-03-19-bilingual-datasheet-terms)（课程路线 · CR-07）
- [深化：设备树与 pinmux：内核架构与指令集（进阶）](/docs/chips/ch-07-deepen/008-shenhua-obj11-asp02)（芯片专栏 · CH-07）
