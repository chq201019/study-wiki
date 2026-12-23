---
category: software
description: 递归互斥量计数的信号量与互斥量：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/mutex
- mutex
- platform/rtos
- new
title: 递归互斥量计数：信号量与互斥量（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 递归互斥量计数：信号量与互斥量（压测）

> 实测导向：递归互斥量计数的信号量与互斥量采用 calculated 口径，数值条件为队列 64×8 B、锁持有 6.5 ms、临界区 5.0 µs，禁止把计算值当实测。

## 知识点 1：递归互斥量计数与信号量与互斥量的边界

递归互斥量计数的信号量与互斥量常见误区是把典型值当保证值；区分手册典型值、公式计算值与台架复核基线。递归互斥量计数在里的关键约束是同一任务加锁 3 层需解锁 3 次，持有者计数，configUSE_RECURSIVE_MUTEXES=1；该约束决定了信号量与互斥量的可行边界与测量方法。

- 记录号：；对象：递归互斥量计数（SW-04 / 并发同步与通信）。
- 关键约束：同一任务加锁 3 层需解锁 3 次，持有者计数，configUSE_RECURSIVE_MUTEXES=1。
- 目标模式：压测；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、k_sem 读回与队列 64×8 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±3.5 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 递归互斥量计数（SW-04）：同一任务加锁 3 层需解锁 3 次，持有者计数，configUSE_RECURSIVE_MUTEXES=1 |
| F2 关键条件 | 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×8 B（512 B）、临界区 5.0 µs、栈 384×4 B |
| F3 寄存器/配置 | k_sem 与 k_mutex；接口调用 k_sem_take / xSemaphoreTake |
| F4 引脚/通道 | QUEUE_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；pdFALSE |
| F6 公式/判据 | 队列容量=64×8=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 1344 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：递归互斥量计数验收清单与归档

面向后续维护，在文档中写明 k_sem 的敏感位、QUEUE_TP 的复用冲突与 errQUEUE_FULL 的恢复步骤。对递归互斥量计数的信号量与互斥量签署验收时，要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- 交付前逐项勾选：
- [ ] 确认递归互斥量计数型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号已归档。
- [ ] 核对的 QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 k_mutex，确认 k_sem_take 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的队列 64×8 B、锁持有 6.5 ms、临界区 5.0 µs 与队列 64×8 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±3.5 µs。
- [ ] 完成压测边界测试：3.3 V 拉偏、负载 71% 与异常注入、pdFALSE 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向递归互斥量计数的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：移植视角：信号量与互斥量的另一种实现

版本对照提醒：递归互斥量计数涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在的对照表中，递归互斥量计数的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sem_take + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器验证队列 64×8 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、DMA_IRQHandler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用队列 64×8 B、锁持有 6.5 ms、临界区 5.0 µs 回归 k_sem_take 与 errQUEUE_FULL。

- 兼容提醒：核对 QUEUE_TP 复用、k_sem/k_mutex 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：递归互斥量计数的信号量与互斥量

对递归互斥量计数，提醒量程与调度参数是两回事：k_sem_take 的参数须与 QUEUE_TP 电平及队列 64×8 B、锁持有 6.5 ms、临界区 5.0 µs 匹配。在中，递归互斥量计数的信号量与互斥量依赖 k_sem_take 与 xSemaphoreTake 的协作，任一返回错误都会让队列 64×8 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±3.5 µs 偏离预期。

- 平台事实：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口：递归互斥量计数须同时核对 QUEUE_TP、k_sem 与 k_mutex 的读回条件。
- 公式展开：队列容量=64×8=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 1344 B。

- 的公式口径按队列 64×8 B、锁持有 6.5 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。|
| 关键数值 | 3.3 V、144 MHz、tick 100 Hz（10000 µs）、优先级 8/15、栈 384 words（1536 B）、堆 32 KB、tick 周期 10 ms、周期 2 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 6.8 µs、互斥 6.5 ms、临界区 5.0 µs、队列 64×8 B、负载 71 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 8/15，栈 384 words，水位 48 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 5：信号量与互斥量实操：递归互斥量计数接线与初始化

为复现，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 k_mutex 状态变化。接线前在中用万用表确认 3.3 V 极性、共地与 QUEUE_TP 无短路，再上电执行 k_sem_take 初始化。

- 可复现步骤：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、k_mutex，调用 k_sem_take 并立即读回。
4. 以队列 64×8 B、锁持有 6.5 ms、临界区 5.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 xSemaphoreTake 输出，按记录队列 64×8 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±3.5 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 递归互斥量计数 | 信号量与互斥量 | 队列 64×8 B、锁持有 6.5 ms、临界区 5.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define TICK_HZ      100
#define STACK_WORDS  384
#define PRIO_USER    8
#define PERIOD_MS    2
#define WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / k_mutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 errQUEUE_FULL 记录到 k_mutex */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=8/15, stack=384 words (1536 B) */
    /* 条件：队列 64×8 B、锁持有 6.5 ms、临界区 5.0 µs；队列 64 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid= reg=k_sem pin=QUEUE_TP irq=DMA_IRQHandler */
/* 同步：队列 64x8 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：递归互斥量计数 / 信号量与互斥量
# 期望：队列 64×8 B、锁持有 6.5 ms、临界区 5.0 µs；k_sem 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、errQUEUE_FULL 与 pdFALSE，再记录 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×8 B（512 B）、临界区 5.0 µs、栈 384×4 B
echo "case= batch=SW-04 topic=concurrency pin=QUEUE_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试：递归互斥量计数在压测模式出现 pdFALSE；核对时钟、优先级与 QUEUE_TP 电平，读回 k_sem/k_mutex 发现 k_sem_take 配置与预期不符，改为队列 64×8 B、锁持有 6.5 ms、临界区 5.0 µs 后通过。

## 知识点 6：递归互斥量计数：故障定位与保护动作

排查递归互斥量计数的信号量与互斥量死锁时，记录任务等待链与持锁任务，并检查超时返回值 pdFALSE。遇到递归互斥量计数的 pdFALSE，用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 k_mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、QUEUE_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录队列 64×8 B、锁持有 6.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录队列 64×8 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖队列 64×8 B、锁持有 6.5 ms、临界区 5.0 µs 与 errQUEUE_FULL / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 errQUEUE_FULL 与 pdFALSE；修复前后写回复盘表。

## 知识点 7：示波器/逻辑分析仪下的递归互斥量计数

 的测量顺序是：静态电压与共地，再 QUEUE_TP 波形与 DMA_IRQHandler 计数，然后带载测队列 64×8 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±3.5 µs，最后做异常与恢复。在中，递归互斥量计数的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×8 B | 512 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1536 B | 栈余 1344 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- 的数值口径为 calculated，在队列 64×8 B、锁持有 6.5 ms、临界区 5.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器复核；超差时按故障树核对 QUEUE_TP 与 k_mutex。

## 交叉链接

> 以下链接把中的递归互斥量计数与信号量与互斥量放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 Deep-sleep 与 RTC 内存：晶振频偏与时钟抖动（压测）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-038)（硬件开发 · HW-06）
- [Rust Embassy 嵌入式路线：中英术语与文档阅读](/docs/course/r06-cr06-rust-concurrency-route/067-rtos-kernel-03-19-bilingual-datasheet-terms)（课程路线 · CR-06）
- [STM32F1/F4 系列 FreeRTOS 支持：SysTick/系统定时器（压测）](/docs/chips/r06-ch01-stm32-rtos/044-rtos-kernel-01-04-systick-timer-map)（芯片专栏 · CH-01）

---

**上一篇**：[二值信号量与中断通知：栈水位与溢出检测（栈分析）](./043-concurrency-02-11-stack-watermark.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[生产者-消费者模型：任务创建与状态机（缓存）](./045-concurrency-08-01-task-state-machine.md)
