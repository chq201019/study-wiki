---
category: software
description: 竞态与临界区的实时性测试与验收：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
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
- platform/rtos
- new
title: 竞态与临界区：实时性测试与验收（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 竞态与临界区：实时性测试与验收（压测）

> 结论先行：面向 **竞态与临界区** 的 **实时性测试与验收**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核上用队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：竞态与临界区与实时性测试与验收的边界

面向竞态与临界区的实时性测试与验收，不用“应该能跑”判断，而要求 QUEUE_TP 波形、k_sem 读回与日志三类证据。从工程判定看，竞态与临界区的实时性测试与验收在中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：；对象：竞态与临界区（SW-04 / 并发同步与通信）。
- 关键约束：读改写非原子丢失更新，关中断 5 µs 或 LDREX/STREX 原子，perf 统计。
- 目标模式：压测；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、k_sem 读回与队列 64×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 竞态与临界区（SW-04）：读改写非原子丢失更新，关中断 5 µs 或 LDREX/STREX 原子，perf 统计 |
| F2 关键条件 | 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×16 B（1024 B）、临界区 8.0 µs、栈 192×4 B |
| F3 寄存器/配置 | k_sem 与 k_mutex；接口调用 k_sem_take / k_mutex_lock |
| F4 引脚/通道 | QUEUE_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | pdFALSE；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=64×16=1024 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 672 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从DMA_IRQHandler查竞态与临界区的实时性测试与验收异常

排查竞态与临界区的实时性测试与验收时，先核对 pdFALSE 与 errQUEUE_FULL 的出现条件，不直接换芯片或模块。在中，竞态与临界区的实时性测试与验收若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 k_mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、QUEUE_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录队列 64×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 与 pdFALSE / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 pdFALSE 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 3：对照与取舍：竞态与临界区的实时性测试与验收

在的 API 对照中，竞态与临界区的 k_sem_take 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。版本对照提醒：竞态与临界区涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sem_take + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器验证队列 64×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、DMA_IRQHandler 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 回归 k_sem_take 与 pdFALSE。

- 兼容提醒：核对 QUEUE_TP 复用、k_sem/k_mutex 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：竞态与临界区的压测台架与判据

 的测量顺序是：静态电压与共地，再 QUEUE_TP 波形与 DMA_IRQHandler 计数，然后带载测队列 64×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs，最后做异常与恢复。验收竞态与临界区的实时性测试与验收时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×16 B | 1024 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 768 B | 栈余 672 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- 的数值口径为 calculated，在队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器复核；超差时按故障树核对 QUEUE_TP 与 k_mutex。

## 知识点 5：实时性测试与验收背后的时钟/调度与k_sem

若把竞态与临界区的实时性测试与验收写成初始化序列，的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。对竞态与临界区，提醒量程与调度参数是两回事：k_sem_take 的参数须与 QUEUE_TP 电平及队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 匹配。

- 平台事实：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口：竞态与临界区须同时核对 QUEUE_TP、k_sem 与 k_mutex 的读回条件。
- 公式展开：队列容量=64×16=1024 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 672 B。

- 的公式口径按队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。|
| 关键数值 | 3.3 V、80 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 192 words（768 B）、堆 24 KB、tick 周期 10 ms、周期 10 ms、WCET 180 µs、抖动 5.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 1.2 ms、临界区 8.0 µs、队列 64×16 B、负载 63 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 2/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 6：竞态与临界区放行清单与维护要点

在的 sign-off 清单里，任何未解释的 errQUEUE_FULL 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收记录需包含失败用例与恢复时间：竞态与临界区在过载/断电/错配置下能否自恢复是稳定性关键。

- 交付前逐项勾选：
- [ ] 确认竞态与临界区型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号已归档。
- [ ] 核对的 QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 k_mutex，确认 k_sem_take 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 与队列 64×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs。
- [ ] 完成压测边界测试：3.3 V 拉偏、负载 63% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向竞态与临界区的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：竞态与临界区接线、配置与代码

面向竞态与临界区的实时性测试与验收，按下面压测步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在的压测版本里，参数按队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、k_mutex，调用 k_sem_take 并立即读回。
4. 以队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 k_mutex_lock 输出，按记录队列 64×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs。
5. 注入 pdFALSE 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 竞态与临界区 | 实时性测试与验收 | 队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define TICK_HZ      100
#define STACK_WORDS  192
#define PRIO_USER    2
#define PERIOD_MS    10
#define WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / k_mutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_mutex_lock；错误 pdFALSE 记录到 k_mutex */
    k_mutex_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs；队列 64 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid= reg=k_sem pin=QUEUE_TP irq=DMA_IRQHandler */
/* 同步：队列 64x16 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：竞态与临界区 / 实时性测试与验收
# 期望：队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs；k_sem 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、pdFALSE 与 errQUEUE_FULL，再记录 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×16 B（1024 B）、临界区 8.0 µs、栈 192×4 B
echo "case= batch=SW-04 topic=concurrency pin=QUEUE_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例：压测验证中竞态与临界区触发“pdFALSE”；现场先量 3.3 V 与 QUEUE_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器观察 DMA_IRQHandler 与日志，读回 k_sem 发现配置位未生效，修正后恢复队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs。

## 交叉链接

> 以下链接把中的竞态与临界区与实时性测试与验收放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 DMA 描述符与中断并发：总线锁与共享外设隔离（双核）](/docs/hardware/r06-hw-05-deepen/r06-deepen-hw-05-012)（硬件开发 · HW-05）
- [RCU 与无锁读路线：低功耗与 tickless 实验（验收）](/docs/course/r06-cr07-linux-rt-kernel-route/074-concurrency-03-11-tickless-power-lab)（课程路线 · CR-07）
- [STM32 开发生态](/docs/chips/stm32/ecosystem)（芯片专栏 · CH-01）

---

**上一篇**：[无锁 SPSC 环形队列：栈水位与溢出检测（看门狗）](./016-concurrency-15-11-stack-watermark.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[二值信号量与中断通知：WCET 与抖动预算（跟踪）](./018-concurrency-02-17-wcet-jitter-budget.md)
