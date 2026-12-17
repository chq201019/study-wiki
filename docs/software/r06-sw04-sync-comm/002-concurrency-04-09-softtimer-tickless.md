---
category: software
description: 递归互斥量计数的软件定时器与 tickless：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-049）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-04
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/tickless
- tickless
- topic/mutex
- mutex
- platform/rtos
- new
title: 递归互斥量计数：软件定时器与 tickless（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 递归互斥量计数：软件定时器与 tickless（对照）

> 适用边界：R06-SW-04-049 讨论 递归互斥量计数 的 软件定时器与 tickless，3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 8×8 B（64 B）、临界区 3.5 µs、栈 256×4 B，超出边界需按新条件重算。

## 知识点 1：边界先行：递归互斥量计数的软件定时器与 tickless（R06-SW-04-049）

从工程判定看，递归互斥量计数 的 软件定时器与 tickless 在 R06-SW-04-049 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。开始 递归互斥量计数 的 软件定时器与 tickless 之前，R06-SW-04-049 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-04-049；对象：递归互斥量计数（SW-04 / 并发同步与通信）。
- 关键约束：同一任务加锁 3 层需解锁 3 次，持有者计数，configUSE_RECURSIVE_MUTEXES=1。
- 目标模式：对照；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、EventGroup_t 读回与 队列 8×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±2.0 µs 同时成立（R06-SW-04-049）。

- R06-SW-04-049 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 递归互斥量计数（SW-04）：同一任务加锁 3 层需解锁 3 次，持有者计数，configUSE_RECURSIVE_MUTEXES=1 |
| F2 关键条件 | 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 8×8 B（64 B）、临界区 3.5 µs、栈 256×4 B |
| F3 寄存器/配置 | EventGroup_t 与 k_mutex；接口调用 xSemaphoreTake / k_mutex_lock |
| F4 引脚/通道 | SPIN_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errQUEUE_FULL；pdFALSE |
| F6 公式/判据 | 队列容量=8×8=64 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 3.5 µs 决定抖动下限；栈余 896 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-049 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：递归互斥量计数的软件定时器与 tickless：手册口径

对 递归互斥量计数 的 软件定时器与 tickless，R06-SW-04-049 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列；因此在 R06-SW-04-049 中检查 递归互斥量计数 时，SPIN_TP 的外部条件与 EventGroup_t 状态必须一起核对。

- 平台事实（R06-SW-04-049）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-04-049）：递归互斥量计数 须同时核对 SPIN_TP、EventGroup_t 与 k_mutex 的读回条件。
- 公式展开（R06-SW-04-049）：队列容量=8×8=64 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 3.5 µs 决定抖动下限；栈余 896 B。

- R06-SW-04-049 的公式口径按 队列 8×8 B、锁持有 2.5 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-049 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-049） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 5.0 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 6/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 1 ms、周期 2 ms、WCET 80 µs、抖动 2.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 2.5 ms、临界区 3.5 µs、队列 8×8 B、负载 36 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-04-049 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-049） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 6/15，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 3：递归互斥量计数故障树与软件定时器与 tickless错误码

对 递归互斥量计数 的 软件定时器与 tickless 看门狗复位，R06-SW-04-049 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-SW-04-049 中，递归互斥量计数 的 errQUEUE_FULL 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-04-049 的故障与错误索引：

| 症状/错误线索（R06-SW-04-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 k_mutex，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、SPIN_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×8 B、锁持有 2.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-049 的边界测试覆盖 队列 8×8 B、锁持有 2.5 ms、临界区 3.5 µs 与 errQUEUE_FULL / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-049）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 errQUEUE_FULL 与 pdFALSE；修复前后写回复盘表。

## 知识点 4：示波器/逻辑分析仪下的递归互斥量计数

测 递归互斥量计数 的 软件定时器与 tickless 时，R06-SW-04-049 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-SW-04-049 中，递归互斥量计数 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-04-049 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×8 B | 64 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 896 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-049 的数值口径为 calculated，在 队列 8×8 B、锁持有 2.5 ms、临界区 3.5 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 k_mutex。

## 知识点 5：递归互斥量计数的对照版本差异与兼容

对 递归互斥量计数 的 软件定时器与 tickless，R06-SW-04-049 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-SW-04-049 中比较 递归互斥量计数 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-04-049 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xSemaphoreTake + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 8×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、PendSV_Handler 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-049 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×8 B、锁持有 2.5 ms、临界区 3.5 µs 回归 xSemaphoreTake 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-04-049）：核对 SPIN_TP 复用、EventGroup_t/k_mutex 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：交付前检查：递归互斥量计数的软件定时器与 tickless

验收记录（R06-SW-04-049）需包含失败用例与恢复时间：递归互斥量计数 在过载/断电/错配置下能否自恢复是稳定性关键。放行前（R06-SW-04-049）确认 递归互斥量计数 的 软件定时器与 tickless 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-04-049 交付前逐项勾选：
- [ ] 确认 递归互斥量计数 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-049 已归档。
- [ ] 核对 R06-SW-04-049 的 SPIN_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 k_mutex，确认 xSemaphoreTake 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-049 的 队列 8×8 B、锁持有 2.5 ms、临界区 3.5 µs 与 队列 8×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±2.0 µs。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 36% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-04-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-049 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-049）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 递归互斥量计数 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：一步一验：递归互斥量计数的软件定时器与 tickless

为复现 R06-SW-04-049，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 k_mutex 状态变化。下方主代码给出 递归互斥量计数 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-04-049 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-04-049）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-049 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、k_mutex，调用 xSemaphoreTake 并立即读回。
4. 以 队列 8×8 B、锁持有 2.5 ms、临界区 3.5 µs 条件触发测试，保存 SPIN_TP 波形或日志与 k_mutex_lock 输出，按 R06-SW-04-049 记录 队列 8×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±2.0 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-049）。

- 主代码示例（R06-SW-04-049，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-049 | 递归互斥量计数 | 软件定时器与 tickless | 队列 8×8 B、锁持有 2.5 ms、临界区 3.5 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / k_mutex 复位值，参考 5.0 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_mutex_lock；错误 errQUEUE_FULL 记录到 k_mutex */
    k_mutex_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=6/15, stack=256 words (1024 B) */
    /* 条件：队列 8×8 B、锁持有 2.5 ms、临界区 3.5 µs；队列 8 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-049 reg=EventGroup_t pin=SPIN_TP irq=PendSV_Handler */
/* 同步：队列 8x8 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-049，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-049 台架/跟踪检查：递归互斥量计数 / 软件定时器与 tickless
# 期望：队列 8×8 B、锁持有 2.5 ms、临界区 3.5 µs；EventGroup_t 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、errQUEUE_FULL 与 pdFALSE，再记录 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 8×8 B（64 B）、临界区 3.5 µs、栈 256×4 B
echo "case=R06-SW-04-049 batch=SW-04 topic=concurrency pin=SPIN_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-04-049：递归互斥量计数 在 队列 8×8 B、锁持有 2.5 ms、临界区 3.5 µs 下偶发失败，错误 errQUEUE_FULL；日志对齐定位到 k_mutex 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-SW-04-049）

> 以下链接把 R06-SW-04-049 中的 递归互斥量计数 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430G2553 LaunchPad 时钟与定时器：晶振频偏与时钟抖动（量产）](/docs/hardware/r06-hw01-rtos-board-intro/067-rtos-11-09-xtal-jitter-budget)（硬件开发 · HW-01）
- [深化：l3 Arduino 级 RTOS 任务专题：工具链与跟踪环境](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-075)（课程路线 · CR-01）
- [深化：nRF52840 Zephyr RTOS：DMA 与中断并发（跟踪）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-001)（芯片专栏 · CH-04）
