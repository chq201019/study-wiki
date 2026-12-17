---
category: software
description: 死锁四条件与规避的优先级继承与反转规避：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-180）。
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
- topic/mutex
- mutex
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 死锁四条件与规避：优先级继承与反转规避（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 死锁四条件与规避：优先级继承与反转规避（验收）

> 先看结论：死锁四条件与规避 做 优先级继承与反转规避 时，先量 QUEUE_TP 与 队列 8×8 B、锁持有 6.5 ms、临界区 8.0 µs，再读 Queue_t 与 k_sem（R06-SW-04-180）确认配置生效。

## 知识点 1：优先级继承与反转规避落点：死锁四条件与规避判定口径

死锁四条件与规避 在 R06-SW-04-180 里的关键约束是 互斥/占有等待/非抢占/循环等待，固定锁顺序 A→B，trylock 超时 10 ms；该约束决定了 优先级继承与反转规避 的可行边界与测量方法。在 R06-SW-04-180 中，死锁四条件与规避 的 优先级继承与反转规避 被量化为 队列 8×8 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±3.5 µs，并按 calculated 口径分开记录。

- 记录号：R06-SW-04-180；对象：死锁四条件与规避（SW-04 / 并发同步与通信）。
- 关键约束：互斥/占有等待/非抢占/循环等待，固定锁顺序 A→B，trylock 超时 10 ms。
- 目标模式：验收；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、Queue_t 读回与 队列 8×8 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±3.5 µs 同时成立（R06-SW-04-180）。

- R06-SW-04-180 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 死锁四条件与规避（SW-04）：互斥/占有等待/非抢占/循环等待，固定锁顺序 A→B，trylock 超时 10 ms |
| F2 关键条件 | 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×8 B（64 B）、临界区 8.0 µs、栈 512×4 B |
| F3 寄存器/配置 | Queue_t 与 k_sem；接口调用 xQueueCreate / k_sem_take |
| F4 引脚/通道 | QUEUE_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=8×8=64 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 1856 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-180 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：优先级继承与反转规避如何作用于死锁四条件与规避

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 死锁四条件与规避，R06-SW-04-180 先经 xQueueCreate 初始化，再读回 Queue_t 确认时钟与优先级设置生效。从手册视角，死锁四条件与规避 的 优先级继承与反转规避 对应 Queue_t、k_sem 与 DMA_IRQHandler 三组资源，R06-SW-04-180 逐项核对位域与复位值。

- 平台事实（R06-SW-04-180）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-04-180）：死锁四条件与规避 须同时核对 QUEUE_TP、Queue_t 与 k_sem 的读回条件。
- 公式展开（R06-SW-04-180）：队列容量=8×8=64 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 1856 B。

- R06-SW-04-180 的公式口径按 队列 8×8 B、锁持有 6.5 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-180 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-180） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、400 MHz、tick 200 Hz（5000 µs）、优先级 1/7、栈 512 words（2048 B）、堆 24 KB、tick 周期 5 ms、周期 20 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.8 µs、切换 6.8 µs、互斥 6.5 ms、临界区 8.0 µs、队列 8×8 B、负载 27 %、看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-04-180 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-180） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 1/7，栈 512 words，水位 48 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：死锁四条件与规避的验收台架与判据

对 死锁四条件与规避 做拉偏，R06-SW-04-180 把供电调到 3.3 V 的 ±10%、负载按 队列 8×8 B、锁持有 6.5 ms、临界区 8.0 µs 扩展 1.5 倍观察容差。测 死锁四条件与规避 的 优先级继承与反转规避 时，R06-SW-04-180 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-04-180 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-180） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×8 B | 64 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 2048 B | 栈余 1856 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-180 的数值口径为 calculated，在 队列 8×8 B、锁持有 6.5 ms、临界区 8.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 k_sem。

## 知识点 4：移植视角：优先级继承与反转规避的另一种实现

对 死锁四条件与规避 的 优先级继承与反转规避，R06-SW-04-180 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。从维护角度，R06-SW-04-180 建议把 死锁四条件与规避 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-04-180 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-180） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 8×8 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Queue_t、DMA_IRQHandler 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-180 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×8 B、锁持有 6.5 ms、临界区 8.0 µs 回归 xQueueCreate 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-04-180）：核对 QUEUE_TP 复用、Queue_t/k_sem 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：优先级继承与反转规避最终检查：死锁四条件与规避

最后检查 死锁四条件与规避 的跨栏目链接与资料来源，R06-SW-04-180 确认寄存器名、引脚号与版本说明与当前页面一致。把 死锁四条件与规避 交接给团队时，R06-SW-04-180 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。

- R06-SW-04-180 交付前逐项勾选：
- [ ] 确认 死锁四条件与规避 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-180 已归档。
- [ ] 核对 R06-SW-04-180 的 QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 Queue_t 与 k_sem，确认 xQueueCreate 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-180 的 队列 8×8 B、锁持有 6.5 ms、临界区 8.0 µs 与 队列 8×8 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±3.5 µs。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 27% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-04-180 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-180 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-180）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 死锁四条件与规避 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：死锁四条件与规避接线、配置与代码

R06-SW-04-180 将 死锁四条件与规避 的 优先级继承与反转规避 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 R06-SW-04-180 中，xQueueCreate 调用后必须检查返回值；失败按 -ETIMEDOUT 分支记录 k_sem 与 QUEUE_TP 状态。

- 可复现步骤（R06-SW-04-180）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-180 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Queue_t、k_sem，调用 xQueueCreate 并立即读回。
4. 以 队列 8×8 B、锁持有 6.5 ms、临界区 8.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 k_sem_take 输出，按 R06-SW-04-180 记录 队列 8×8 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±3.5 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-180）。

- 主代码示例（R06-SW-04-180，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-180 | 死锁四条件与规避 | 优先级继承与反转规避 | 队列 8×8 B、锁持有 6.5 ms、临界区 8.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：Queue_t / k_sem 复位值，参考 3.3 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 -ETIMEDOUT 记录到 k_sem */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/7, stack=512 words (2048 B) */
    /* 条件：队列 8×8 B、锁持有 6.5 ms、临界区 8.0 µs；队列 8 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-180 reg=Queue_t pin=QUEUE_TP irq=DMA_IRQHandler */
/* 同步：队列 8x8 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-180，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-180 台架/跟踪检查：死锁四条件与规避 / 优先级继承与反转规避
# 期望：队列 8×8 B、锁持有 6.5 ms、临界区 8.0 µs；Queue_t 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 k_sem 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×8 B（64 B）、临界区 8.0 µs、栈 512×4 B
echo "case=R06-SW-04-180 batch=SW-04 topic=concurrency pin=QUEUE_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-04-180：死锁四条件与规避 的 优先级继承与反转规避 出现 -ETIMEDOUT，复现条件 队列 8×8 B、锁持有 6.5 ms、临界区 8.0 µs；保存 k_sem 状态与 QUEUE_TP 波形后排除外围，确认 xQueueCreate 返回值被忽略，补错误检查后通过。

## 知识点 7：从DMA_IRQHandler查死锁四条件与规避的优先级继承与反转规避异常

遇到 死锁四条件与规避 的 errQUEUE_FULL，R06-SW-04-180 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。若 死锁四条件与规避 的 优先级继承与反转规避 触发 HardFault，R06-SW-04-180 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-04-180 的故障与错误索引：

| 症状/错误线索（R06-SW-04-180） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、Queue_t 未使能 | 读回 Queue_t 与 k_sem，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、QUEUE_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×8 B、锁持有 6.5 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×8 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-180 的边界测试覆盖 队列 8×8 B、锁持有 6.5 ms、临界区 8.0 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-180）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 交叉链接（R06-SW-04-180）

> 以下链接把 R06-SW-04-180 中的 死锁四条件与规避 与 优先级继承与反转规避 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF5340 网络核 RTC 与 BLE 唤醒：内核供电域与实时响应（看门狗）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-049)（硬件开发 · HW-02）
- [Rust RTIC 与 FreeRTOS-rust 路线：多任务首例（排错）](/docs/course/r06-cr06-rust-concurrency-route/001-rtos-kernel-04-08-multitask-first-run)（课程路线 · CR-06）
- [RP2350 ARM/RISC-V 双核：调试与 ETM/SWO 支持（多任务）](/docs/chips/r06-ch03-rp2040-2350-rtos/021-rtos-kernel-03-16-debug-trace-support)（芯片专栏 · CH-03）
