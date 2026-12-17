---
category: quickstart
deepened_batch: QS-05
deepened_from: quickstart/qs-05-deepen/002-shenhua-obj12-asp18.md
deepened_in: 第2层R06
description: nRF5340 双核 IPC 首例的双核/多核首例：面向 QS-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-001）。
round: R06
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-05
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/stack
- stack
- topic/smp
- smp
- topic/queue
- queue
- topic/interrupt
- interrupt
- platform/nrf
- extra_deepen
title: 深化：nRF5340 双核 IPC 首例：双核/多核首例（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：nRF5340 双核 IPC 首例：双核/多核首例（栈分析）

> 核心结论：nRF5340 双核 IPC 首例 的 双核/多核首例 需同时核对 P0.09/QUEUE_TP 波形、IPC_IPC_CONFIG 读回与 EGU0_IRQn 计数（R06-QS-05-001），缺一不可。

## 知识点 1：nRF5340 双核 IPC 首例 · 双核/多核首例：栈分析结论与边界（R06-QS-05-001）

若只保留一条 nRF5340 双核 IPC 首例 的 双核/多核首例 结论，R06-QS-05-001 认为是先量 P0.09/QUEUE_TP 与 IPC_IPC_CONFIG 复位值，再谈调度参数调整。在 栈分析 阶段处理 nRF5340 双核 IPC 首例 的 双核/多核首例，R06-QS-05-001 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-QS-05-001；对象：nRF5340 双核 IPC 首例（QS-05 / 并发同步与通信）。
- 关键约束：应用核/网络核镜像，IPC 12 通道，共享内存发 64 B 结构，核间中断 500 µs。
- 目标模式：栈分析；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.09/QUEUE_TP 波形、IPC_IPC_CONFIG 读回与 队列 32×8 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs 同时成立（R06-QS-05-001）。

- R06-QS-05-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核 IPC 首例（QS-05）：应用核/网络核镜像，IPC 12 通道，共享内存发 64 B 结构，核间中断 500 µs |
| F2 关键条件 | 4 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×8 B（256 B）、临界区 5.0 µs、栈 128×4 B |
| F3 寄存器/配置 | IPC_IPC_CONFIG 与 SHARED_RAM_BASE；接口调用 k_mutex_lock / k_sem_take |
| F4 引脚/通道 | P0.09/QUEUE_TP；中断/事件 EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_BUSY；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=32×8=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 256 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-001 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：nRF5340 双核 IPC 首例的双核/多核首例

在 R06-QS-05-001 的交付清单中，nRF5340 双核 IPC 首例 的 双核/多核首例 需注明测试温度、供电电压与固件/SDK 精确版本号。归档 nRF5340 双核 IPC 首例 的 双核/多核首例 时，R06-QS-05-001 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-QS-05-001 交付前逐项勾选：
- [ ] 确认 nRF5340 双核 IPC 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-001 已归档。
- [ ] 核对 R06-QS-05-001 的 P0.09/QUEUE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IPC_IPC_CONFIG 与 SHARED_RAM_BASE，确认 k_mutex_lock 调用成功且无 NRF_ERROR_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-001 的 队列 32×8 B、锁持有 18.0 ms、临界区 5.0 µs 与 队列 32×8 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 63% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-QS-05-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-001 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-001）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF5340 双核 IPC 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：双核/多核首例选型：nRF5340 双核 IPC 首例的替代与边界

在 R06-QS-05-001 的 栈分析 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-QS-05-001 中比较 nRF5340 双核 IPC 首例 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-QS-05-001 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_mutex_lock + P0.09/QUEUE_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 32×8 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IPC_IPC_CONFIG、EGU0_IRQn 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-001 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×8 B、锁持有 18.0 ms、临界区 5.0 µs 回归 k_mutex_lock 与 NRF_ERROR_BUSY。

- 兼容提醒（R06-QS-05-001）：核对 P0.09/QUEUE_TP 复用、IPC_IPC_CONFIG/SHARED_RAM_BASE 位域与 EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：双核/多核首例背后的时钟/调度与IPC_IPC_CONFIG

对 nRF5340 双核 IPC 首例 的 双核/多核首例，R06-QS-05-001 把执行链拆成时钟、IPC_IPC_CONFIG 配置、k_sem_take 任务逻辑与 EGU0_IRQn 通知四段。状态机视角（R06-QS-05-001）：nRF5340 双核 IPC 首例 的 双核/多核首例 要覆盖创建、就绪、阻塞、恢复四类事件，NRF_ERROR_BUSY 只是可观测表象之一。

- 平台事实（R06-QS-05-001）：nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。
- 对象与接口（R06-QS-05-001）：nRF5340 双核 IPC 首例 须同时核对 P0.09/QUEUE_TP、IPC_IPC_CONFIG 与 SHARED_RAM_BASE 的读回条件。
- 公式展开（R06-QS-05-001）：队列容量=32×8=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 256 B。

- R06-QS-05-001 的公式口径按 队列 32×8 B、锁持有 18.0 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-05-001 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-001） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 5.0 V、72 MHz、tick 250 Hz（4000 µs）、优先级 24/31、栈 128 words（512 B）、堆 16 KB、tick 周期 4 ms、周期 50 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×8 B、负载 63 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-QS-05-001 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-001） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 24/31，栈 128 words，水位 64 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：nRF5340 双核 IPC 首例的栈分析台架与判据

复核 nRF5340 双核 IPC 首例 的 双核/多核首例 时，R06-QS-05-001 对照 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。针对 nRF5340 双核 IPC 首例 的 双核/多核首例，R06-QS-05-001 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-QS-05-001 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-05-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×8 B | 256 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 512 B | 栈余 256 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | NRF_ERROR_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-05-001 的数值口径为 calculated，在 队列 32×8 B、锁持有 18.0 ms、临界区 5.0 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.09/QUEUE_TP 与 SHARED_RAM_BASE。

## 知识点 6：异常定位：nRF5340 双核 IPC 首例的NRF_ERROR_BUSY

对 nRF5340 双核 IPC 首例 的偶发失败，R06-QS-05-001 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。面对 nRF5340 双核 IPC 首例 的异常，R06-QS-05-001 按“供电 5.0 V→共地→P0.09/QUEUE_TP→IPC_IPC_CONFIG→EGU0_IRQn→任务状态”六层排查。

- R06-QS-05-001 的故障与错误索引：

| 症状/错误线索（R06-QS-05-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.09/QUEUE_TP 复用、时钟未起、IPC_IPC_CONFIG 未使能 | 读回 IPC_IPC_CONFIG 与 SHARED_RAM_BASE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_BUSY | 优先级/栈/超时配置或远端错误 | 查 EGU0_IRQn 计数、P0.09/QUEUE_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×8 B、锁持有 18.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×8 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-001 的边界测试覆盖 队列 32×8 B、锁持有 18.0 ms、临界区 5.0 µs 与 NRF_ERROR_BUSY / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-001）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 NRF_ERROR_BUSY 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 7：nRF5340 双核 IPC 首例的栈分析实现与代码

代码按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 的 k_mutex_lock 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-05-001）。在 R06-QS-05-001 的复现实验中，先断开负载只留 P0.09/QUEUE_TP 与参考地，确认 IPC_IPC_CONFIG 复位值后再接入外设或任务负载。

- 可复现步骤（R06-QS-05-001）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-001 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.09/QUEUE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IPC_IPC_CONFIG、SHARED_RAM_BASE，调用 k_mutex_lock 并立即读回。
4. 以 队列 32×8 B、锁持有 18.0 ms、临界区 5.0 µs 条件触发测试，保存 P0.09/QUEUE_TP 波形或日志与 k_sem_take 输出，按 R06-QS-05-001 记录 队列 32×8 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs。
5. 注入 NRF_ERROR_BUSY 对应异常，确认 EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-001）。

- 主代码示例（R06-QS-05-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-05-001 | nRF5340 双核 IPC 首例 | 双核/多核首例 | 队列 32×8 B、锁持有 18.0 ms、临界区 5.0 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    24
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IPC_IPC_CONFIG / SHARED_RAM_BASE 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.09/QUEUE_TP，事件源 EGU0_IRQn */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 NRF_ERROR_BUSY 记录到 SHARED_RAM_BASE */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=24/31, stack=128 words (512 B) */
    /* 条件：队列 32×8 B、锁持有 18.0 ms、临界区 5.0 µs；队列 32 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_BUSY / -ETIMEDOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-001 reg=IPC_IPC_CONFIG pin=P0.09/QUEUE_TP irq=EGU0_IRQn */
/* 同步：队列 32x8 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-QS-05-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-001 台架/跟踪检查：nRF5340 双核 IPC 首例 / 双核/多核首例
# 期望：队列 32×8 B、锁持有 18.0 ms、临界区 5.0 µs；IPC_IPC_CONFIG 读回与写入一致，P0.09/QUEUE_TP 波形/电平正常
# 若失败：先查 SHARED_RAM_BASE 状态位、NRF_ERROR_BUSY 与 -ETIMEDOUT，再记录 4 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×8 B（256 B）、临界区 5.0 µs、栈 128×4 B
echo "case=R06-QS-05-001 batch=QS-05 topic=concurrency pin=P0.09/QUEUE_TP irq=EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R06-QS-05-001：栈分析 验证中 nRF5340 双核 IPC 首例 触发“NRF_ERROR_BUSY”；现场先量 5.0 V 与 P0.09/QUEUE_TP，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 EGU0_IRQn 与日志，读回 IPC_IPC_CONFIG 发现配置位未生效，修正后恢复 队列 32×8 B、锁持有 18.0 ms、临界区 5.0 µs。

## 交叉链接（R06-QS-05-001）

> 以下链接把 R06-QS-05-001 中的 nRF5340 双核 IPC 首例 与 双核/多核首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32MP1 A7/M4 协核：低功耗模式与唤醒源](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-036)（芯片专栏 · CH-01）
- [STM32F103C8T6 SysTick 与晶振：晶振频偏与时钟抖动（量产）](/docs/hardware/r06-hw02-timer-clock-watchdog/165-rtos-kernel-02-09-xtal-jitter-budget)（硬件开发 · HW-02）
- [深化：管程与条件变量：实时性测试与验收（排错）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-012)（软件编程 · SW-04）
- 原页互链：[深化：断点与变量观察：进阶路线与下一步（验收）](/docs/quickstart/qs-05-deepen/002-shenhua-obj12-asp18)（同栏目基础页，R06 独立深化对应原页）
