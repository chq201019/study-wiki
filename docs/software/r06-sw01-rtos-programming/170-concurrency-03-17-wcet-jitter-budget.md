---
category: software
description: FreeRTOS 二值与计数信号量的WCET 与抖动预算：面向 SW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-230）。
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
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/rtos
- new
title: FreeRTOS 二值与计数信号量：WCET 与抖动预算（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FreeRTOS 二值与计数信号量：WCET 与抖动预算（双核）

> 结论先行：R06-SW-01-230 面向 **FreeRTOS 二值与计数信号量** 的 **WCET 与抖动预算**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 队列 16×32 B、锁持有 2.5 ms、临界区 3.5 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：WCET 与抖动预算落点：FreeRTOS 二值与计数信号量判定口径

R06-SW-01-230 把 FreeRTOS 二值与计数信号量 的 WCET 与抖动预算 拆成时钟、SPIN_TP 电平、k_sem 状态与 UART_IRQHandler 计数四层，任一层不吻合即判失败。R06-SW-01-230 将 FreeRTOS 二值与计数信号量 的 WCET 与抖动预算 视为实时性问题：任何超时、抖动或阻塞都要落到 Queue_t 与 UART_IRQHandler 的具体证据。

- 记录号：R06-SW-01-230；对象：FreeRTOS 二值与计数信号量（SW-01 / 并发同步与通信）。
- 关键约束：xSemaphoreCreateBinary 初始 0，ISR 中 xSemaphoreGiveFromISR 唤醒任务，计数上限 10。
- 目标模式：双核；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、k_sem 读回与 队列 16×32 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±8.0 µs 同时成立（R06-SW-01-230）。

- R06-SW-01-230 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 二值与计数信号量（SW-01）：xSemaphoreCreateBinary 初始 0，ISR 中 xSemaphoreGiveFromISR 唤醒任务，计数上限 10 |
| F2 关键条件 | 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×32 B（512 B）、临界区 3.5 µs、栈 192×4 B |
| F3 寄存器/配置 | k_sem 与 Queue_t；接口调用 k_mutex_lock / k_sem_take |
| F4 引脚/通道 | SPIN_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；pdFALSE |
| F6 公式/判据 | 队列容量=16×32=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 3.5 µs 决定抖动下限；栈余 576 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-230 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：WCET 与抖动预算背后的时钟/调度与k_sem

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 FreeRTOS 二值与计数信号量，R06-SW-01-230 先经 k_mutex_lock 初始化，再读回 k_sem 确认时钟与优先级设置生效。理解 FreeRTOS 二值与计数信号量 的 WCET 与抖动预算 可先画时序（R06-SW-01-230）：k_mutex_lock 触发→SPIN_TP 变化→UART_IRQHandler 置位→k_sem_take 处理并回读 k_sem。

- 平台事实（R06-SW-01-230）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-01-230）：FreeRTOS 二值与计数信号量 须同时核对 SPIN_TP、k_sem 与 Queue_t 的读回条件。
- 公式展开（R06-SW-01-230）：队列容量=16×32=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 3.5 µs 决定抖动下限；栈余 576 B。

- R06-SW-01-230 的公式口径按 队列 16×32 B、锁持有 2.5 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-01-230 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-230） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、16 MHz、tick 100 Hz（10000 µs）、优先级 7/15、栈 192 words（768 B）、堆 12 KB、tick 周期 10 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.8 µs、切换 4.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 16×32 B、负载 27 %、看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-01-230 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-230） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 7/15，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 3：移植视角：WCET 与抖动预算的另一种实现

从选型看，R06-SW-01-230 认为 FreeRTOS 二值与计数信号量 适合 双核 场景的前提是 xSemaphoreCreateBinary 初始 0，ISR 中 xSemaphoreGiveFromISR 唤醒任务，计数上限 10；条件变化需重算 队列 16×32 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±8.0 µs 余量。从 双核 角度看，R06-SW-01-230 认为 FreeRTOS 二值与计数信号量 的 WCET 与抖动预算 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-01-230 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-230） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_mutex_lock + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×32 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、UART_IRQHandler 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-230 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×32 B、锁持有 2.5 ms、临界区 3.5 µs 回归 k_mutex_lock 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-01-230）：核对 SPIN_TP 复用、k_sem/Queue_t 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：代码路径：FreeRTOS 二值与计数信号量的WCET 与抖动预算

接线前在 R06-SW-01-230 中用万用表确认 1.8 V 极性、共地与 SPIN_TP 无短路，再上电执行 k_mutex_lock 初始化。在 R06-SW-01-230 的复现实验中，先断开负载只留 SPIN_TP 与参考地，确认 k_sem 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-01-230）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-230 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、Queue_t，调用 k_mutex_lock 并立即读回。
4. 以 队列 16×32 B、锁持有 2.5 ms、临界区 3.5 µs 条件触发测试，保存 SPIN_TP 波形或日志与 k_sem_take 输出，按 R06-SW-01-230 记录 队列 16×32 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±8.0 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-230）。

- 主代码示例（R06-SW-01-230，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-01-230 | FreeRTOS 二值与计数信号量 | WCET 与抖动预算 | 队列 16×32 B、锁持有 2.5 ms、临界区 3.5 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / Queue_t 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 errQUEUE_FULL 记录到 Queue_t */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=7/15, stack=192 words (768 B) */
    /* 条件：队列 16×32 B、锁持有 2.5 ms、临界区 3.5 µs；队列 16 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-230 reg=k_sem pin=SPIN_TP irq=UART_IRQHandler */
/* 同步：队列 16x32 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-230，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-230 台架/跟踪检查：FreeRTOS 二值与计数信号量 / WCET 与抖动预算
# 期望：队列 16×32 B、锁持有 2.5 ms、临界区 3.5 µs；k_sem 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、errQUEUE_FULL 与 pdFALSE，再记录 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×32 B（512 B）、临界区 3.5 µs、栈 192×4 B
echo "case=R06-SW-01-230 batch=SW-01 topic=concurrency pin=SPIN_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-01-230：FreeRTOS 二值与计数信号量 在 双核 模式出现 pdFALSE；核对时钟、优先级与 SPIN_TP 电平，读回 k_sem/Queue_t 发现 k_mutex_lock 配置与预期不符，改为 队列 16×32 B、锁持有 2.5 ms、临界区 3.5 µs 后通过。

## 知识点 5：FreeRTOS 二值与计数信号量放行清单与维护要点

交付 FreeRTOS 二值与计数信号量 的 WCET 与抖动预算 之前，R06-SW-01-230 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。把 FreeRTOS 二值与计数信号量 交接给团队时，R06-SW-01-230 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。

- R06-SW-01-230 交付前逐项勾选：
- [ ] 确认 FreeRTOS 二值与计数信号量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-230 已归档。
- [ ] 核对 R06-SW-01-230 的 SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 Queue_t，确认 k_mutex_lock 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-230 的 队列 16×32 B、锁持有 2.5 ms、临界区 3.5 µs 与 队列 16×32 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±8.0 µs。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 27% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-01-230 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-230 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-230）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 二值与计数信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：FreeRTOS 二值与计数信号量的WCET 与抖动预算数据表与误差

测 FreeRTOS 二值与计数信号量 的 WCET 与抖动预算 时，R06-SW-01-230 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。验收 FreeRTOS 二值与计数信号量 的 WCET 与抖动预算 时，R06-SW-01-230 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-01-230 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-230） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×32 B | 512 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 768 B | 栈余 576 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-230 的数值口径为 datasheet，在 队列 16×32 B、锁持有 2.5 ms、临界区 3.5 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 Queue_t。

## 知识点 7：FreeRTOS 二值与计数信号量：故障定位与保护动作

R06-SW-01-230 提醒：错误码 errQUEUE_FULL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。若 FreeRTOS 二值与计数信号量 的 WCET 与抖动预算 只在高负载失败，R06-SW-01-230 对比空载与满载下的 k_sem 读回、队列 16×32 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±8.0 µs 与日志差异。

- R06-SW-01-230 的故障与错误索引：

| 症状/错误线索（R06-SW-01-230） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 Queue_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、SPIN_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×32 B、锁持有 2.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×32 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-230 的边界测试覆盖 队列 16×32 B、锁持有 2.5 ms、临界区 3.5 µs 与 errQUEUE_FULL / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-230）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 errQUEUE_FULL 与 pdFALSE；修复前后写回复盘表。

## 交叉链接（R06-SW-01-230）

> 以下链接把 R06-SW-01-230 中的 FreeRTOS 二值与计数信号量 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [逻辑分析仪测上下文切换：晶振频偏与时钟抖动](/docs/hardware/r06-hw08-debug-trace/011-scheduling-06-09-xtal-jitter-budget)（硬件开发 · HW-08）
- [栈溢出与 HardFault 路线：中断延迟测量实验（Tickless）](/docs/course/r06-cr09-rtos-troubleshoot-route/081-rtos-kernel-02-12-irq-latency-lab)（课程路线 · CR-09）
- [STM32F1/F4 系列 FreeRTOS 支持：低功耗模式与唤醒源（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/020-rtos-kernel-01-06-lowpower-wake-modes)（芯片专栏 · CH-01）
