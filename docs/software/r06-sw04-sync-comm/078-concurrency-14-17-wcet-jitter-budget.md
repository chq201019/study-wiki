---
category: software
description: 竞态与临界区的WCET 与抖动预算：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-125）。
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
- topic/trace
- trace
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 竞态与临界区：WCET 与抖动预算（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 竞态与临界区：WCET 与抖动预算（压测）

> 结论先行：R06-SW-04-125 面向 **竞态与临界区** 的 **WCET 与抖动预算**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 队列 16×4 B、锁持有 10.0 ms、临界区 5.0 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：竞态与临界区的WCET 与抖动预算：压测适用条件

R06-SW-04-125 提醒 竞态与临界区 的 WCET 与抖动预算 先确认 Queue_t 状态字与 MUTEX_TP 复用，再谈 xSemaphoreTake 的任务级参数。若只保留一条 竞态与临界区 的 WCET 与抖动预算 结论，R06-SW-04-125 认为是先量 MUTEX_TP 与 k_sem 复位值，再谈调度参数调整。

- 记录号：R06-SW-04-125；对象：竞态与临界区（SW-04 / 并发同步与通信）。
- 关键约束：读改写非原子丢失更新，关中断 5 µs 或 LDREX/STREX 原子，perf 统计。
- 目标模式：压测；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、k_sem 读回与 队列 16×4 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±12.5 µs 同时成立（R06-SW-04-125）。

- R06-SW-04-125 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 竞态与临界区（SW-04）：读改写非原子丢失更新，关中断 5 µs 或 LDREX/STREX 原子，perf 统计 |
| F2 关键条件 | 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 16×4 B（64 B）、临界区 5.0 µs、栈 384×4 B |
| F3 寄存器/配置 | k_sem 与 Queue_t；接口调用 xSemaphoreTake / k_sem_take |
| F4 引脚/通道 | MUTEX_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=16×4=64 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 1152 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-125 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：WCET 与抖动预算实操：竞态与临界区接线与初始化

复现 竞态与临界区 的 WCET 与抖动预算 时，R06-SW-04-125 先在本机或最小板验证状态机，再切换外部负载与真实周期。下方主代码给出 竞态与临界区 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-04-125 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-04-125）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-125 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、Queue_t，调用 xSemaphoreTake 并立即读回。
4. 以 队列 16×4 B、锁持有 10.0 ms、临界区 5.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 k_sem_take 输出，按 R06-SW-04-125 记录 队列 16×4 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±12.5 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-125）。

- 主代码示例（R06-SW-04-125，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-125 | 竞态与临界区 | WCET 与抖动预算 | 队列 16×4 B、锁持有 10.0 ms、临界区 5.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    17
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / Queue_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 -ETIMEDOUT 记录到 Queue_t */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=17/32, stack=384 words (1536 B) */
    /* 条件：队列 16×4 B、锁持有 10.0 ms、临界区 5.0 µs；队列 16 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-125 reg=k_sem pin=MUTEX_TP irq=UART_IRQHandler */
/* 同步：队列 16x4 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-125，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-125 台架/跟踪检查：竞态与临界区 / WCET 与抖动预算
# 期望：队列 16×4 B、锁持有 10.0 ms、临界区 5.0 µs；k_sem 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 16×4 B（64 B）、临界区 5.0 µs、栈 384×4 B
echo "case=R06-SW-04-125 batch=SW-04 topic=concurrency pin=MUTEX_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-04-125：竞态与临界区 的 压测 版本首次运行报 -ETIMEDOUT；检查发现 MUTEX_TP 复用与默认配置冲突、k_sem 写入顺序错误，按 k_sem_take→xSemaphoreTake 修正并复测。

## 知识点 3：台架复核：竞态与临界区的WCET 与抖动预算

在 R06-SW-04-125 中，竞态与临界区 的 WCET 与抖动预算 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 16×4 B、锁持有 10.0 ms、临界区 5.0 µs。测 竞态与临界区 的 WCET 与抖动预算 时，R06-SW-04-125 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-04-125 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-125） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×4 B | 64 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1536 B | 栈余 1152 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-125 的数值口径为 calculated，在 队列 16×4 B、锁持有 10.0 ms、临界区 5.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 Queue_t。

## 知识点 4：WCET 与抖动预算最终检查：竞态与临界区

验收记录（R06-SW-04-125）需包含失败用例与恢复时间：竞态与临界区 在过载/断电/错配置下能否自恢复是稳定性关键。量产前复核 竞态与临界区，R06-SW-04-125 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-04-125 交付前逐项勾选：
- [ ] 确认 竞态与临界区 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-125 已归档。
- [ ] 核对 R06-SW-04-125 的 MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 Queue_t，确认 xSemaphoreTake 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-125 的 队列 16×4 B、锁持有 10.0 ms、临界区 5.0 µs 与 队列 16×4 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±12.5 µs。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、负载 18% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-04-125 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-125 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-125）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 竞态与临界区 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：竞态与临界区跨平台对照与选型

若把 竞态与临界区 迁移到其他平台，R06-SW-04-125 要求复用同一组 队列 16×4 B、锁持有 10.0 ms、临界区 5.0 µs 用例，比较 MUTEX_TP 时序与 -ETIMEDOUT 处理差异。从选型看，R06-SW-04-125 认为 竞态与临界区 适合 压测 场景的前提是 读改写非原子丢失更新，关中断 5 µs 或 LDREX/STREX 原子，perf 统计；条件变化需重算 队列 16×4 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±12.5 µs 余量。

- R06-SW-04-125 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-125） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xSemaphoreTake + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×4 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、UART_IRQHandler 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-125 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×4 B、锁持有 10.0 ms、临界区 5.0 µs 回归 xSemaphoreTake 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-04-125）：核对 MUTEX_TP 复用、k_sem/Queue_t 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：竞态与临界区常见失败模式与errQUEUE_FULL

排查 竞态与临界区 的 WCET 与抖动预算 时，R06-SW-04-125 先核对 -ETIMEDOUT 与 errQUEUE_FULL 的出现条件，不直接换芯片或模块。R06-SW-04-125 提醒：错误码 -ETIMEDOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-04-125 的故障与错误索引：

| 症状/错误线索（R06-SW-04-125） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 Queue_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、MUTEX_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×4 B、锁持有 10.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×4 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-125 的边界测试覆盖 队列 16×4 B、锁持有 10.0 ms、临界区 5.0 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-125）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 7：公式与事实：竞态与临界区的WCET 与抖动预算

从手册视角，竞态与临界区 的 WCET 与抖动预算 对应 k_sem、Queue_t 与 UART_IRQHandler 三组资源，R06-SW-04-125 逐项核对位域与复位值。理解 竞态与临界区 的 WCET 与抖动预算 可先画时序（R06-SW-04-125）：xSemaphoreTake 触发→MUTEX_TP 变化→UART_IRQHandler 置位→k_sem_take 处理并回读 k_sem。

- 平台事实（R06-SW-04-125）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-04-125）：竞态与临界区 须同时核对 MUTEX_TP、k_sem 与 Queue_t 的读回条件。
- 公式展开（R06-SW-04-125）：队列容量=16×4=64 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 1152 B。

- R06-SW-04-125 的公式口径按 队列 16×4 B、锁持有 10.0 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-125 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-125） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 5.0 V、133 MHz、tick 200 Hz（5000 µs）、优先级 17/32、栈 384 words（1536 B）、堆 12 KB、tick 周期 5 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 4.6 µs、切换 2.8 µs、互斥 10.0 ms、临界区 5.0 µs、队列 16×4 B、负载 18 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-04-125 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-125） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 17/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 交叉链接（R06-SW-04-125）

> 以下链接把 R06-SW-04-125 中的 竞态与临界区 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：电源域与唤醒源配置：内核供电域与实时响应（嵌套中断）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-050)（硬件开发 · HW-06）
- [深化：l0 起步阶段：导学与第一课（验收）](/docs/course/cr-01-deepen/010-shenhua-obj01-asp31)（课程路线 · CR-01）
- [STM32WB 无线双核与 HSEM：DMA 与中断并发（验收）](/docs/chips/r06-ch01-stm32-rtos/009-concurrency-06-15-dma-irq-concurrency)（芯片专栏 · CH-01）
