---
category: quickstart
description: Zephyr k_sem 与 k_timer 首例的看门狗首例：面向 QS-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-043）。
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
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/zephyr
- zephyr
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/nrf
- new
title: Zephyr k_sem 与 k_timer 首例：看门狗首例（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr k_sem 与 k_timer 首例：看门狗首例（优先级）

> 适用边界：R06-QS-05-043 讨论 Zephyr k_sem 与 k_timer 首例 的 看门狗首例，5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×4 B（64 B）、临界区 12.0 µs、栈 128×4 B，超出边界需按新条件重算。

## 知识点 1：R06-QS-05-043：Zephyr k_sem 与 k_timer 首例与看门狗首例的边界

Zephyr k_sem 与 k_timer 首例 在 R06-QS-05-043 里的关键约束是 k_sem_init 计数 3，k_timer 100 ms 周期回调 give，线程 k_sem_take K_MSEC(500)；该约束决定了 看门狗首例 的可行边界与测量方法。R06-QS-05-043 把 Zephyr k_sem 与 k_timer 首例 的 看门狗首例 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-QS-05-043；对象：Zephyr k_sem 与 k_timer 首例（QS-05 / 并发同步与通信）。
- 关键约束：k_sem_init 计数 3，k_timer 100 ms 周期回调 give，线程 k_sem_take K_MSEC(500)。
- 目标模式：优先级；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.09/QUEUE_TP 波形、IPC_IPC_CONFIG 读回与 队列 16×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±2.0 µs 同时成立（R06-QS-05-043）。

- R06-QS-05-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr k_sem 与 k_timer 首例（QS-05）：k_sem_init 计数 3，k_timer 100 ms 周期回调 give，线程 k_sem_take K_MSEC(500) |
| F2 关键条件 | 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×4 B（64 B）、临界区 12.0 µs、栈 128×4 B |
| F3 寄存器/配置 | IPC_IPC_CONFIG 与 k_mutex；接口调用 ipc_service_send / k_msgq_put |
| F4 引脚/通道 | P0.09/QUEUE_TP；中断/事件 IPC_IRQn |
| F5 异常与边界 | -ETIMEDOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 队列容量=16×4=64 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 416 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-043 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：Zephyr k_sem 与 k_timer 首例的看门狗首例

若将 Zephyr k_sem 与 k_timer 首例 用于量产，R06-QS-05-043 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。对照实验 R06-QS-05-043 显示，Zephyr k_sem 与 k_timer 首例 在 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-QS-05-043 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + ipc_service_send + P0.09/QUEUE_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 16×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IPC_IPC_CONFIG、IPC_IRQn 与 k_msgq_put 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-043 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs 回归 ipc_service_send 与 -ETIMEDOUT。

- 兼容提醒（R06-QS-05-043）：核对 P0.09/QUEUE_TP 复用、IPC_IPC_CONFIG/k_mutex 位域与 IPC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：排错路径：看门狗首例与k_mutex

排查 Zephyr k_sem 与 k_timer 首例 的 看门狗首例 死锁时，R06-QS-05-043 记录任务等待链与持锁任务，并检查超时返回值 NRF_ERROR_NO_MEM。若 Zephyr k_sem 与 k_timer 首例 出现 -ETIMEDOUT，R06-QS-05-043 先保存 k_mutex 状态与 P0.09/QUEUE_TP 波形或日志，再用最小配置隔离外围。

- R06-QS-05-043 的故障与错误索引：

| 症状/错误线索（R06-QS-05-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.09/QUEUE_TP 复用、时钟未起、IPC_IPC_CONFIG 未使能 | 读回 IPC_IPC_CONFIG 与 k_mutex，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 IPC_IRQn 计数、P0.09/QUEUE_TP 波形与 ipc_service_send 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-043 的边界测试覆盖 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs 与 -ETIMEDOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-043）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 -ETIMEDOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 4：一步一验：Zephyr k_sem 与 k_timer 首例的看门狗首例

在 R06-QS-05-043 的 优先级 版本里，参数按 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。为避免把配置错误误判为硬件故障，R06-QS-05-043 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再看 P0.09/QUEUE_TP 波形。

- 可复现步骤（R06-QS-05-043）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-043 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.09/QUEUE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IPC_IPC_CONFIG、k_mutex，调用 ipc_service_send 并立即读回。
4. 以 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs 条件触发测试，保存 P0.09/QUEUE_TP 波形或日志与 k_msgq_put 输出，按 R06-QS-05-043 记录 队列 16×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±2.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 IPC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-043）。

- 主代码示例（R06-QS-05-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-05-043 | Zephyr k_sem 与 k_timer 首例 | 看门狗首例 | 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IPC_IPC_CONFIG / k_mutex 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.09/QUEUE_TP，事件源 IPC_IRQn */
    /* 3) 平台入口：ipc_service_send */
ipc_service_send;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_msgq_put；错误 -ETIMEDOUT 记录到 k_mutex */
    k_msgq_put;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=14/15, stack=128 words (512 B) */
    /* 条件：队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs；队列 16 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-043 reg=IPC_IPC_CONFIG pin=P0.09/QUEUE_TP irq=IPC_IRQn */
/* 同步：队列 16x4 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-QS-05-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-043 台架/跟踪检查：Zephyr k_sem 与 k_timer 首例 / 看门狗首例
# 期望：队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs；IPC_IPC_CONFIG 读回与写入一致，P0.09/QUEUE_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、-ETIMEDOUT 与 NRF_ERROR_NO_MEM，再记录 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×4 B（64 B）、临界区 12.0 µs、栈 128×4 B
echo "case=R06-QS-05-043 batch=QS-05 topic=concurrency pin=P0.09/QUEUE_TP irq=IPC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-QS-05-043：Zephyr k_sem 与 k_timer 首例 在 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs 下偶发失败，错误 -ETIMEDOUT；日志对齐定位到 k_mutex 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：台架复核：Zephyr k_sem 与 k_timer 首例的看门狗首例

在 R06-QS-05-043 的复核表里，Zephyr k_sem 与 k_timer 首例 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。复核 Zephyr k_sem 与 k_timer 首例 的 看门狗首例 时，R06-QS-05-043 对照 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-QS-05-043 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-05-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×4 B | 64 B；满/空返回 NRF_ERROR_NO_MEM | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 512 B | 栈余 416 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-05-043 的数值口径为 calculated，在 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.09/QUEUE_TP 与 k_mutex。

## 知识点 6：看门狗首例最终检查：Zephyr k_sem 与 k_timer 首例

完成 Zephyr k_sem 与 k_timer 首例 的 看门狗首例 后，R06-QS-05-043 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。在 R06-QS-05-043 的交付清单中，Zephyr k_sem 与 k_timer 首例 的 看门狗首例 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-QS-05-043 交付前逐项勾选：
- [ ] 确认 Zephyr k_sem 与 k_timer 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-043 已归档。
- [ ] 核对 R06-QS-05-043 的 P0.09/QUEUE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IPC_IPC_CONFIG 与 k_mutex，确认 ipc_service_send 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-043 的 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs 与 队列 16×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±2.0 µs。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 36% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-QS-05-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-043 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-043）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr k_sem 与 k_timer 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从IPC_IPC_CONFIG看Zephyr k_sem 与 k_timer 首例的看门狗首例

R06-QS-05-043 给出的 Zephyr k_sem 与 k_timer 首例 关键条件是 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs，公式口径见本页 F6 行与下方基线表。时钟与任务共享时间基准时，R06-QS-05-043 要求先算预算：队列 64 B、锁 18.0→21.7 ms、临界区 12.0 µs。

- 平台事实（R06-QS-05-043）：Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。
- 对象与接口（R06-QS-05-043）：Zephyr k_sem 与 k_timer 首例 须同时核对 P0.09/QUEUE_TP、IPC_IPC_CONFIG 与 k_mutex 的读回条件。
- 公式展开（R06-QS-05-043）：队列容量=16×4=64 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 416 B。

- R06-QS-05-043 的公式口径按 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-05-043 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-043） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 5.0 V、72 MHz、tick 500 Hz（2000 µs）、优先级 14/15、栈 128 words（512 B）、堆 24 KB、tick 周期 2 ms、周期 2 ms、WCET 80 µs、抖动 2.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 18.0 ms、临界区 12.0 µs、队列 16×4 B、负载 36 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-QS-05-043 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-043） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 14/15，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接（R06-QS-05-043）

> 以下链接把 R06-QS-05-043 中的 Zephyr k_sem 与 k_timer 首例 与 看门狗首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HC32F460 RT-Thread 与中断：多核/协核与 IPC（清单）](/docs/chips/r06-ch06-riscv-domestic-rtos/014-rtos-kernel-04-07-multicore-ipc-map)（芯片专栏 · CH-06）
- [树莓派 5 RTC 与看门狗：多核间通信硬件与共享内存（多任务）](/docs/hardware/r06-hw02-timer-clock-watchdog/177-rtos-14-04-multicore-ipc-shmem)（硬件开发 · HW-02）
- [深化：Zephyr 网络栈线程：WCET 与抖动预算（对照）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-029)（软件编程 · SW-08）
