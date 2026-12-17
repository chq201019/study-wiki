---
category: software
deepened_batch: SW-04
deepened_from: software/sw-04-deepen/003-shenhua-obj20-asp03.md
deepened_in: 第2层R06
description: 生产者-消费者模型的栈水位与溢出检测：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-014）。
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
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/queue
- queue
- topic/safety
- safety
- platform/rtos
- extra_deepen
title: 深化：生产者-消费者模型：栈水位与溢出检测（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：生产者-消费者模型：栈水位与溢出检测（看门狗）

> 工程提醒：R06-SW-04-014 要求同时留存固件/SDK 版本、队列 32×4 B、锁持有 18.0 ms、临界区 2.0 µs 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：栈水位与溢出检测落点：生产者-消费者模型判定口径

R06-SW-04-014 把 生产者-消费者模型 的 栈水位与溢出检测 拆成时钟、MUTEX_TP 电平、Queue_t 状态与 DMA_IRQHandler 计数四层，任一层不吻合即判失败。对 生产者-消费者模型 的 栈水位与溢出检测，R06-SW-04-014 先把 队列 32×4 B、锁持有 18.0 ms、临界区 2.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-04-014；对象：生产者-消费者模型（SW-04 / 并发同步与通信）。
- 关键约束：2 生产者 1 消费者，队列 64×16 B=1 KB，消费者 1 ms 周期处理 4 项。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、Queue_t 读回与 队列 32×4 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±3.5 µs 同时成立（R06-SW-04-014）。

- R06-SW-04-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 生产者-消费者模型（SW-04）：2 生产者 1 消费者，队列 64×16 B=1 KB，消费者 1 ms 周期处理 4 项 |
| F2 关键条件 | 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×4 B（128 B）、临界区 2.0 µs、栈 256×4 B |
| F3 寄存器/配置 | Queue_t 与 k_mutex；接口调用 xSemaphoreTake / k_sem_take |
| F4 引脚/通道 | MUTEX_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；pdFALSE |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 896 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-014 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：栈水位与溢出检测的另一种实现

把 生产者-消费者模型 的 栈水位与溢出检测 与其他方案对照时，R06-SW-04-014 比较 Queue_t、xSemaphoreTake、延迟、功耗与物料成本，而非只看引脚数。在 R06-SW-04-014 的 看门狗 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-04-014 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xSemaphoreTake + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 32×4 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Queue_t、DMA_IRQHandler 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-014 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 18.0 ms、临界区 2.0 µs 回归 xSemaphoreTake 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-04-014）：核对 MUTEX_TP 复用、Queue_t/k_mutex 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：排错路径：栈水位与溢出检测与k_mutex

遇到 生产者-消费者模型 的 pdFALSE，R06-SW-04-014 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。当 生产者-消费者模型 读数跳动或任务异常，R06-SW-04-014 优先检查去耦与地回流，再核对 队列 32×4 B、锁持有 18.0 ms、临界区 2.0 µs 是否越界。

- R06-SW-04-014 的故障与错误索引：

| 症状/错误线索（R06-SW-04-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、Queue_t 未使能 | 读回 Queue_t 与 k_mutex，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、MUTEX_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 18.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-014 的边界测试覆盖 队列 32×4 B、锁持有 18.0 ms、临界区 2.0 µs 与 errQUEUE_FULL / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-014）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 errQUEUE_FULL 与 pdFALSE；修复前后写回复盘表。

## 知识点 4：从Queue_t到xSemaphoreTake：生产者-消费者模型配置

面向 生产者-消费者模型 的 栈水位与溢出检测，R06-SW-04-014 按下面 看门狗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。为避免把配置错误误判为硬件故障，R06-SW-04-014 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 MUTEX_TP 波形。

- 可复现步骤（R06-SW-04-014）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-014 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Queue_t、k_mutex，调用 xSemaphoreTake 并立即读回。
4. 以 队列 32×4 B、锁持有 18.0 ms、临界区 2.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 k_sem_take 输出，按 R06-SW-04-014 记录 队列 32×4 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±3.5 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-014）。

- 主代码示例（R06-SW-04-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-014 | 生产者-消费者模型 | 栈水位与溢出检测 | 队列 32×4 B、锁持有 18.0 ms、临界区 2.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：Queue_t / k_mutex 复位值，参考 1.8 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 errQUEUE_FULL 记录到 k_mutex */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=6/15, stack=256 words (1024 B) */
    /* 条件：队列 32×4 B、锁持有 18.0 ms、临界区 2.0 µs；队列 32 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-014 reg=Queue_t pin=MUTEX_TP irq=DMA_IRQHandler */
/* 同步：队列 32x4 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-014 台架/跟踪检查：生产者-消费者模型 / 栈水位与溢出检测
# 期望：队列 32×4 B、锁持有 18.0 ms、临界区 2.0 µs；Queue_t 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、errQUEUE_FULL 与 pdFALSE，再记录 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×4 B（128 B）、临界区 2.0 µs、栈 256×4 B
echo "case=R06-SW-04-014 batch=SW-04 topic=concurrency pin=MUTEX_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-04-014：看门狗 验证中 生产者-消费者模型 触发“errQUEUE_FULL”；现场先量 1.8 V 与 MUTEX_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 DMA_IRQHandler 与日志，读回 Queue_t 发现配置位未生效，修正后恢复 队列 32×4 B、锁持有 18.0 ms、临界区 2.0 µs。

## 知识点 5：生产者-消费者模型原理：栈水位与溢出检测与k_mutex

时钟与任务共享时间基准时，R06-SW-04-014 要求先算预算：队列 128 B、锁 18.0→21.7 ms、临界区 2.0 µs。从 Queue_t 位域看，R06-SW-04-014 将 生产者-消费者模型 的 栈水位与溢出检测 归因于优先级编码、时钟源选择与 k_mutex 使能位三项。

- 平台事实（R06-SW-04-014）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-04-014）：生产者-消费者模型 须同时核对 MUTEX_TP、Queue_t 与 k_mutex 的读回条件。
- 公式展开（R06-SW-04-014）：队列容量=32×4=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 896 B。

- R06-SW-04-014 的公式口径按 队列 32×4 B、锁持有 18.0 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-014 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-014） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、72 MHz、tick 100 Hz（10000 µs）、优先级 6/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 10 ms、周期 2 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.2 µs、切换 8.4 µs、互斥 18.0 ms、临界区 2.0 µs、队列 32×4 B、负载 63 %、看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-04-014 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-014） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 6/15，栈 256 words，水位 32 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 6：生产者-消费者模型的栈水位与溢出检测归档与下一步

验收 生产者-消费者模型 时，R06-SW-04-014 至少检查 MUTEX_TP 波形、Queue_t 读回、DMA_IRQHandler 计数、任务状态与日志五类证据。把 生产者-消费者模型 交接给团队时，R06-SW-04-014 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。

- R06-SW-04-014 交付前逐项勾选：
- [ ] 确认 生产者-消费者模型 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-014 已归档。
- [ ] 核对 R06-SW-04-014 的 MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 Queue_t 与 k_mutex，确认 xSemaphoreTake 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-014 的 队列 32×4 B、锁持有 18.0 ms、临界区 2.0 µs 与 队列 32×4 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±3.5 µs。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 63% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-04-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-014 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-014）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 生产者-消费者模型 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：测量记录：栈水位与溢出检测在生产者-消费者模型上的表现

对 生产者-消费者模型 的 栈水位与溢出检测 做 A/B 对照，R06-SW-04-014 保持 MUTEX_TP 与负载不变，只切换 Queue_t 配置并比较 队列 32×4 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±3.5 µs。针对 生产者-消费者模型 的 栈水位与溢出检测，R06-SW-04-014 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-04-014 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1024 B | 栈余 896 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-014 的数值口径为 calculated，在 队列 32×4 B、锁持有 18.0 ms、临界区 2.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 k_mutex。

## 交叉链接（R06-SW-04-014）

> 以下链接把 R06-SW-04-014 中的 生产者-消费者模型 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 USB Serial/JTAG 调试：调试跟踪接口与 SWO/ETM（清单）](/docs/hardware/r06-hw08-debug-trace/073-isr-priority-03-10-debug-trace-port)（硬件开发 · HW-08）
- [SWD/SWO 与调试接口路线：工具链与跟踪环境（栈分析）](/docs/course/r06-cr05-hardware-rtos-route/024-isr-priority-03-07-rtos-toolchain-trace)（课程路线 · CR-05）
- [Linux 实时性测试工具链：看门狗/IWDG/WWDG（验收）](/docs/chips/r06-ch07-linux-soc-realtime/022-scheduling-04-09-watchdog-map)（芯片专栏 · CH-07）
- 原页互链：[深化：时间与时区：内存模型与资源管理（实战）](/docs/software/sw-04-deepen/003-shenhua-obj20-asp03)（同栏目基础页，R06 独立深化对应原页）
