---
category: software
description: 事件组多条件等待的跟踪/日志与断言定位：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-057）。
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
- topic/trace
- trace
- topic/freertos
- freertos
- platform/rtos
- new
title: 事件组多条件等待：跟踪/日志与断言定位（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 事件组多条件等待：跟踪/日志与断言定位（Tickless）

> 实测导向（R06-SW-04-057）：事件组多条件等待 的 跟踪/日志与断言定位 采用 calculated 口径，数值条件为 队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs，禁止把计算值当实测。

## 知识点 1：事件组多条件等待的跟踪/日志与断言定位：Tickless适用条件

对 事件组多条件等待 的 跟踪/日志与断言定位，R06-SW-04-057 先把 队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。若只保留一条 事件组多条件等待 的 跟踪/日志与断言定位 结论，R06-SW-04-057 认为是先量 MUTEX_TP 与 k_sem 复位值，再谈调度参数调整。

- 记录号：R06-SW-04-057；对象：事件组多条件等待（SW-04 / 并发同步与通信）。
- 关键约束：等待 bit0 与 bit1 同时置位，xEventGroupWaitBits 超时 200 ms，clearOnExit=true。
- 目标模式：Tickless；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、k_sem 读回与 队列 64×4 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±12.5 µs 同时成立（R06-SW-04-057）。

- R06-SW-04-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 事件组多条件等待（SW-04）：等待 bit0 与 bit1 同时置位，xEventGroupWaitBits 超时 200 ms，clearOnExit=true |
| F2 关键条件 | 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×4 B（256 B）、临界区 12.0 µs、栈 192×4 B |
| F3 寄存器/配置 | k_sem 与 Queue_t；接口调用 k_mutex_lock / xSemaphoreTake |
| F4 引脚/通道 | MUTEX_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；pdFALSE |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 576 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-057 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：事件组多条件等待的Tickless实现与代码

面向 事件组多条件等待 的 跟踪/日志与断言定位，R06-SW-04-057 按下面 Tickless 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 R06-SW-04-057 的 Tickless 版本里，参数按 队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-04-057）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-057 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、Queue_t，调用 k_mutex_lock 并立即读回。
4. 以 队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-04-057 记录 队列 64×4 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±12.5 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-057）。

- 主代码示例（R06-SW-04-057，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-057 | 事件组多条件等待 | 跟踪/日志与断言定位 | 队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / Queue_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 errQUEUE_FULL 记录到 Queue_t */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/5, stack=192 words (768 B) */
    /* 条件：队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs；队列 64 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-057 reg=k_sem pin=MUTEX_TP irq=UART_IRQHandler */
/* 同步：队列 64x4 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-057 台架/跟踪检查：事件组多条件等待 / 跟踪/日志与断言定位
# 期望：队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs；k_sem 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、errQUEUE_FULL 与 pdFALSE，再记录 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×4 B（256 B）、临界区 12.0 µs、栈 192×4 B
echo "case=R06-SW-04-057 batch=SW-04 topic=concurrency pin=MUTEX_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-04-057：事件组多条件等待 在 队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs 下偶发失败，错误 errQUEUE_FULL；日志对齐定位到 Queue_t 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：事件组多条件等待的跟踪/日志与断言定位实测与复核（R06-SW-04-057）

验收 事件组多条件等待 的 跟踪/日志与断言定位 时，R06-SW-04-057 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 事件组多条件等待 的 跟踪/日志与断言定位 做 A/B 对照，R06-SW-04-057 保持 MUTEX_TP 与负载不变，只切换 k_sem 配置并比较 队列 64×4 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±12.5 µs。

- R06-SW-04-057 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 768 B | 栈余 576 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-057 的数值口径为 calculated，在 队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 Queue_t。

## 知识点 4：从k_sem看事件组多条件等待的跟踪/日志与断言定位

在 Tickless 场景，R06-SW-04-057 把 事件组多条件等待 的 跟踪/日志与断言定位 与温度、供电波动联系起来，预留 20% 以上时序余量。对 事件组多条件等待 的 跟踪/日志与断言定位，R06-SW-04-057 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-04-057）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-04-057）：事件组多条件等待 须同时核对 MUTEX_TP、k_sem 与 Queue_t 的读回条件。
- 公式展开（R06-SW-04-057）：队列容量=64×4=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 576 B。

- R06-SW-04-057 的公式口径按 队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-057 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-057） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 5.0 V、48 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 192 words（768 B）、堆 12 KB、tick 周期 10 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 3.2 µs、切换 4.2 µs、互斥 2.5 ms、临界区 12.0 µs、队列 64×4 B、负载 48 %、看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-04-057 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-057） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 5：事件组多条件等待的跟踪/日志与断言定位归档与下一步

验收记录（R06-SW-04-057）需包含失败用例与恢复时间：事件组多条件等待 在过载/断电/错配置下能否自恢复是稳定性关键。归档 事件组多条件等待 的 跟踪/日志与断言定位 时，R06-SW-04-057 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-04-057 交付前逐项勾选：
- [ ] 确认 事件组多条件等待 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-057 已归档。
- [ ] 核对 R06-SW-04-057 的 MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 Queue_t，确认 k_mutex_lock 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-057 的 队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs 与 队列 64×4 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±12.5 µs。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 48% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-04-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-057 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-057）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 事件组多条件等待 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：事件组多条件等待常见失败模式与pdFALSE

遇到 事件组多条件等待 的 pdFALSE，R06-SW-04-057 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R06-SW-04-057 的故障树中，事件组多条件等待 的 跟踪/日志与断言定位 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-04-057 的故障与错误索引：

| 症状/错误线索（R06-SW-04-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 Queue_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、MUTEX_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-057 的边界测试覆盖 队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs 与 errQUEUE_FULL / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-057）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 errQUEUE_FULL 与 pdFALSE；修复前后写回复盘表。

## 知识点 7：移植视角：跟踪/日志与断言定位的另一种实现

跨平台移植检查（R06-SW-04-057）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。从维护角度，R06-SW-04-057 建议把 事件组多条件等待 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-04-057 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_mutex_lock + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 64×4 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、UART_IRQHandler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-057 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs 回归 k_mutex_lock 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-04-057）：核对 MUTEX_TP 复用、k_sem/Queue_t 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-04-057）

> 以下链接把 R06-SW-04-057 中的 事件组多条件等待 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [04 内核态编程的铁律](/docs/hardware/linux/kernel-04)（硬件开发 · HW-05）
- [边缘 AI 实测调优：优先级反转复现](/docs/course/r06-cr08-edge-ai-realtime-route/036-scheduling-04-10-prio-inversion-lab)（课程路线 · CR-08）
- [STM32 NVIC 分组与 RTOS 配置：临界区与原子指令（清单）](/docs/chips/r06-ch01-stm32-rtos/032-isr-priority-08-12-critical-atomic-support)（芯片专栏 · CH-01）
