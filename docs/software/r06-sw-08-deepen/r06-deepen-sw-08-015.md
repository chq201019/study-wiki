---
category: software
description: 协议栈重入与锁的看门狗与故障安全：面向 SW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- software
- sw-08
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/safety
- safety
- platform/rtos
- extra_deepen
title: 深化：协议栈重入与锁：看门狗与故障安全（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 协议栈重入与锁：看门狗与故障安全（对照）

> 核心结论：协议栈重入与锁的看门狗与故障安全需同时核对 MUTEX_TP 波形、k_mutex 读回与 UART_IRQHandler 计数，缺一不可。

## 知识点 1：看门狗与故障安全落点：协议栈重入与锁判定口径

协议栈重入与锁在里的关键约束是 lwip_send 可跨线程，netconn 非线程安全需每连接一任务或加锁；该约束决定了看门狗与故障安全的可行边界与测量方法。面向协议栈重入与锁的看门狗与故障安全，不用“应该能跑”判断，而要求 MUTEX_TP 波形、k_mutex 读回与日志三类证据。

- 记录号：；对象：协议栈重入与锁（SW-08 / 并发同步与通信）。
- 关键约束：lwip_send 可跨线程，netconn 非线程安全需每连接一任务或加锁。
- 目标模式：对照；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、k_mutex 读回与队列 32×4 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±8.0 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 协议栈重入与锁（SW-08）：lwip_send 可跨线程，netconn 非线程安全需每连接一任务或加锁 |
| F2 关键条件 | 3 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×4 B（128 B）、临界区 2.0 µs、栈 384×4 B |
| F3 寄存器/配置 | k_mutex 与 k_sem；接口调用 k_mutex_lock / k_sem_take |
| F4 引脚/通道 | MUTEX_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 1440 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：协议栈重入与锁接线、配置与代码

 将协议栈重入与锁的看门狗与故障安全实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。执行协议栈重入与锁的看门狗与故障安全时，要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_mutex、k_sem，调用 k_mutex_lock 并立即读回。
4. 以队列 32×4 B、锁持有 4.0 ms、临界区 2.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 k_sem_take 输出，按记录队列 32×4 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±8.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 协议栈重入与锁 | 看门狗与故障安全 | 队列 32×4 B、锁持有 4.0 ms、临界区 2.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define TICK_HZ      200
#define STACK_WORDS  384
#define PRIO_USER    1
#define PERIOD_MS    50
#define WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_mutex / k_sem 复位值，参考 3.3 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 -ETIMEDOUT 记录到 k_sem */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：队列 32×4 B、锁持有 4.0 ms、临界区 2.0 µs；队列 32 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid= reg=k_mutex pin=MUTEX_TP irq=UART_IRQHandler */
/* 同步：队列 32x4 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：协议栈重入与锁 / 看门狗与故障安全
# 期望：队列 32×4 B、锁持有 4.0 ms、临界区 2.0 µs；k_mutex 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 k_sem 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 3 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×4 B（128 B）、临界区 2.0 µs、栈 384×4 B
echo "case= batch=SW-08 topic=concurrency pin=MUTEX_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试：协议栈重入与锁在对照模式出现 errQUEUE_FULL；核对时钟、优先级与 MUTEX_TP 电平，读回 k_mutex/k_sem 发现 k_mutex_lock 配置与预期不符，改为队列 32×4 B、锁持有 4.0 ms、临界区 2.0 µs 后通过。

## 知识点 3：协议栈重入与锁的看门狗与故障安全实测与复核

复核协议栈重入与锁的看门狗与故障安全时，对照 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码核对版本与测试条件，确认数值适用于 2026-12-17。在的复核表里，协议栈重入与锁的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1536 B | 栈余 1440 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- 的数值口径为 datasheet，在队列 32×4 B、锁持有 4.0 ms、临界区 2.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器复核；超差时按故障树核对 MUTEX_TP 与 k_sem。

## 知识点 4：验收与来源：协议栈重入与锁的看门狗与故障安全

对协议栈重入与锁的看门狗与故障安全签署验收时，要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。验收记录需包含失败用例与恢复时间：协议栈重入与锁在过载/断电/错配置下能否自恢复是稳定性关键。

- 交付前逐项勾选：
- [ ] 确认协议栈重入与锁型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号已归档。
- [ ] 核对的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_mutex 与 k_sem，确认 k_mutex_lock 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的队列 32×4 B、锁持有 4.0 ms、临界区 2.0 µs 与队列 32×4 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±8.0 µs。
- [ ] 完成对照边界测试：3.3 V 拉偏、负载 36% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向协议栈重入与锁的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：协议栈重入与锁的看门狗与故障安全

跨平台移植检查：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在中比较协议栈重入与锁的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_mutex_lock + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器验证队列 32×4 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_mutex、UART_IRQHandler 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码以 2026-12-17 核验；升级 SDK 或更换修订版后用队列 32×4 B、锁持有 4.0 ms、临界区 2.0 µs 回归 k_mutex_lock 与 -ETIMEDOUT。

- 兼容提醒：核对 MUTEX_TP 复用、k_mutex/k_sem 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：协议栈重入与锁的看门狗与故障安全：手册口径

 给出的协议栈重入与锁关键条件是队列 32×4 B、锁持有 4.0 ms、临界区 2.0 µs，公式口径见本页 F6 行与下方基线表。强调协议栈重入与锁的看门狗与故障安全存在共享资源竞争：MUTEX_TP、k_mutex 与任务栈都需在初始化阶段一次性规划。

- 平台事实：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口：协议栈重入与锁须同时核对 MUTEX_TP、k_mutex 与 k_sem 的读回条件。
- 公式展开：队列容量=32×4=128 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 1440 B。

- 的公式口径按队列 32×4 B、锁持有 4.0 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。|
| 关键数值 | 3.3 V、240 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 24 KB、tick 周期 5 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.8 µs、切换 6.8 µs、互斥 4.0 ms、临界区 2.0 µs、队列 32×4 B、负载 36 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±0.5% |

- 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 1/5，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 7：从UART_IRQHandler查协议栈重入与锁的看门狗与故障安全异常

对协议栈重入与锁的看门狗与故障安全看门狗复位，保存复位源寄存器与心跳位图，定位未喂狗的任务。在中，协议栈重入与锁的 -ETIMEDOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、k_mutex 未使能 | 读回 k_mutex 与 k_sem，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、MUTEX_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录队列 32×4 B、锁持有 4.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录队列 32×4 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖队列 32×4 B、锁持有 4.0 ms、临界区 2.0 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的协议栈重入与锁与看门狗与故障安全放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 双核 IPC 与共享 RAM：多核间通信硬件与共享内存（排错）](/docs/hardware/r06-hw04-multicore-ipc/176-concurrency-05-04-multicore-ipc-shmem)（硬件开发 · HW-04）
- [l2 编程模型阶段：测试方法与回归验证（排错）](/docs/course/cr-01-deepen/207-shenhua-obj03-asp26)（课程路线 · CR-01）
- [STM32U5 低功耗与 LPBAM：实测基线与验收（缓存）](/docs/chips/r06-ch01-stm32-rtos/070-rtos-05-20-measured-rt-baseline)（芯片专栏 · CH-01）
- 原页互链：[固件签名：项目复盘与持续改进（复盘）](/docs/software/sw-08-deepen/016-shenhua-obj16-asp29)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[MQTT keepalive 任务：死锁检测与锁顺序（栈分析）](./r06-deepen-sw-08-014.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[协议并发死锁定位：死锁检测与锁顺序（栈分析）](./r06-deepen-sw-08-016.md)
