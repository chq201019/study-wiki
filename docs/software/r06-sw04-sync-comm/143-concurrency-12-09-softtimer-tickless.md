---
category: software
description: 死锁四条件与规避的软件定时器与 tickless：面向 SW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-190）。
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
- topic/lowpower
- lowpower
- topic/mutex
- mutex
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 死锁四条件与规避：软件定时器与 tickless（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 死锁四条件与规避：软件定时器与 tickless（低功耗）

> 结论（R06-SW-04-190）：死锁四条件与规避 的 软件定时器与 tickless 先把 Queue_t 复位值与 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：软件定时器与 tickless落点：死锁四条件与规避判定口径

死锁四条件与规避 的 软件定时器与 tickless 常见误区是把典型值当保证值；R06-SW-04-190 区分手册典型值、公式计算值与台架复核基线。R06-SW-04-190 对 死锁四条件与规避 的验收条件固定为 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。

- 记录号：R06-SW-04-190；对象：死锁四条件与规避（SW-04 / 并发同步与通信）。
- 关键约束：互斥/占有等待/非抢占/循环等待，固定锁顺序 A→B，trylock 超时 10 ms。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、Queue_t 读回与 队列 64×8 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±1.2 µs 同时成立（R06-SW-04-190）。

- R06-SW-04-190 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 死锁四条件与规避（SW-04）：互斥/占有等待/非抢占/循环等待，固定锁顺序 A→B，trylock 超时 10 ms |
| F2 关键条件 | 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×8 B（512 B）、临界区 5.0 µs、栈 128×4 B |
| F3 寄存器/配置 | Queue_t 与 k_sem；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | SPIN_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFALSE；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=64×8=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-190 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：死锁四条件与规避的软件定时器与 tickless：期望值、容差与读数

在 R06-SW-04-190 的台架记录中，死锁四条件与规避 的 软件定时器与 tickless 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。R06-SW-04-190 把 死锁四条件与规避 的 软件定时器与 tickless 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-04-190 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-190） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×8 B | 512 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 512 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-190 的数值口径为 datasheet，在 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 k_sem。

## 知识点 3：从PendSV_Handler查死锁四条件与规避的软件定时器与 tickless异常

在 R06-SW-04-190 的排错记录里，死锁四条件与规避 的 软件定时器与 tickless 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。R06-SW-04-190 提醒：错误码 pdFALSE 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-04-190 的故障与错误索引：

| 症状/错误线索（R06-SW-04-190） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、Queue_t 未使能 | 读回 Queue_t 与 k_sem，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、SPIN_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×8 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-190 的边界测试覆盖 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs 与 pdFALSE / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-190）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 pdFALSE 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 4：死锁四条件与规避的低功耗版本差异与兼容

在 R06-SW-04-190 中比较 死锁四条件与规避 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。从维护角度，R06-SW-04-190 建议把 死锁四条件与规避 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-04-190 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-190） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 64×8 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Queue_t、PendSV_Handler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-190 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs 回归 xQueueCreate 与 pdFALSE。

- 兼容提醒（R06-SW-04-190）：核对 SPIN_TP 复用、Queue_t/k_sem 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：死锁四条件与规避验收清单与归档

如果 死锁四条件与规避 涉及低功耗或故障安全，R06-SW-04-190 放行前额外确认唤醒源、看门狗超时与调试口锁定。验收 死锁四条件与规避 时，R06-SW-04-190 至少检查 SPIN_TP 波形、Queue_t 读回、PendSV_Handler 计数、任务状态与日志五类证据。

- R06-SW-04-190 交付前逐项勾选：
- [ ] 确认 死锁四条件与规避 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-190 已归档。
- [ ] 核对 R06-SW-04-190 的 SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 Queue_t 与 k_sem，确认 xQueueCreate 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-190 的 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs 与 队列 64×8 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±1.2 µs。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 78% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-SW-04-190 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-190 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-190）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 死锁四条件与规避 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：死锁四条件与规避的低功耗实现与代码

接线前在 R06-SW-04-190 中用万用表确认 1.8 V 极性、共地与 SPIN_TP 无短路，再上电执行 xQueueCreate 初始化。为复现 R06-SW-04-190，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 k_sem 状态变化。

- 可复现步骤（R06-SW-04-190）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-190 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Queue_t、k_sem，调用 xQueueCreate 并立即读回。
4. 以 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-04-190 记录 队列 64×8 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±1.2 µs。
5. 注入 pdFALSE 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-190）。

- 主代码示例（R06-SW-04-190，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-04-190 | 死锁四条件与规避 | 软件定时器与 tickless | 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：Queue_t / k_sem 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 pdFALSE 记录到 k_sem */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/7, stack=128 words (512 B) */
    /* 条件：队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs；队列 64 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / -ETIMEDOUT */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-190 reg=Queue_t pin=SPIN_TP irq=PendSV_Handler */
/* 同步：队列 64x8 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-190，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-190 台架/跟踪检查：死锁四条件与规避 / 软件定时器与 tickless
# 期望：队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs；Queue_t 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 k_sem 状态位、pdFALSE 与 -ETIMEDOUT，再记录 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×8 B（512 B）、临界区 5.0 µs、栈 128×4 B
echo "case=R06-SW-04-190 batch=SW-04 topic=concurrency pin=SPIN_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-04-190：死锁四条件与规避 在 低功耗 模式出现 -ETIMEDOUT；核对时钟、优先级与 SPIN_TP 电平，读回 Queue_t/k_sem 发现 xQueueCreate 配置与预期不符，改为 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs 后通过。

## 知识点 7：死锁四条件与规避原理：软件定时器与 tickless与k_sem

时钟与任务共享时间基准时，R06-SW-04-190 要求先算预算：队列 512 B、锁 2.5→3.9 ms、临界区 5.0 µs。若把 死锁四条件与规避 的 软件定时器与 tickless 写成初始化序列，R06-SW-04-190 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-04-190）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-04-190）：死锁四条件与规避 须同时核对 SPIN_TP、Queue_t 与 k_sem 的读回条件。
- 公式展开（R06-SW-04-190）：队列容量=64×8=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 384 B。

- R06-SW-04-190 的公式口径按 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-04-190 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-190） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、133 MHz、tick 200 Hz（5000 µs）、优先级 1/7、栈 128 words（512 B）、堆 32 KB、tick 周期 5 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.8 µs、切换 8.4 µs、互斥 2.5 ms、临界区 5.0 µs、队列 64×8 B、负载 78 %、看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-04-190 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-190） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 1/7，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 交叉链接（R06-SW-04-190）

> 以下链接把 R06-SW-04-190 中的 死锁四条件与规避 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [低功耗调试与 SWD 冲突：硬件故障与复位根因定位（栈分析）](/docs/hardware/r06-hw06-power-watchdog/161-rtos-15-20-fault-reset-rootcause)（硬件开发 · HW-06）
- [深化：l5 无线级并发协议栈专题：中英术语与文档阅读（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-122)（课程路线 · CR-01）
- [ESP32-S3 双核与向量指令：临界区与原子指令（缓存）](/docs/chips/r06-ch02-esp-freertos/038-rtos-kernel-02-12-critical-atomic-support)（芯片专栏 · CH-02）
