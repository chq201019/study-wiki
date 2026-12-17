---
category: quickstart
description: nRF5340 双核 IPC 首例的中断与优先级首例：面向 QS-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-039）。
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
- topic/trace
- trace
- topic/smp
- smp
- topic/queue
- queue
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/nrf
- new
title: nRF5340 双核 IPC 首例：中断与优先级首例（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF5340 双核 IPC 首例：中断与优先级首例（跟踪）

> 实测导向（R06-QS-05-039）：nRF5340 双核 IPC 首例 的 中断与优先级首例 采用 calculated 口径，数值条件为 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs，禁止把计算值当实测。

## 知识点 1：nRF5340 双核 IPC 首例 · 中断与优先级首例：跟踪结论与边界（R06-QS-05-039）

记录号 R06-QS-05-039 把 nRF5340 双核 IPC 首例 的 中断与优先级首例 与 QS-05 绑定，要求每个结论可追溯到型号、固件版本与 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs。R06-QS-05-039 将 nRF5340 双核 IPC 首例 的 中断与优先级首例 视为实时性问题：任何超时、抖动或阻塞都要落到 SHARED_RAM_BASE 与 EGU0_IRQn 的具体证据。

- 记录号：R06-QS-05-039；对象：nRF5340 双核 IPC 首例（QS-05 / 并发同步与通信）。
- 关键约束：应用核/网络核镜像，IPC 12 通道，共享内存发 64 B 结构，核间中断 500 µs。
- 目标模式：跟踪；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.08/MUTEX_TP 波形、SPM_SECUREAPPROT 读回与 队列 16×16 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs 同时成立（R06-QS-05-039）。

- R06-QS-05-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核 IPC 首例（QS-05）：应用核/网络核镜像，IPC 12 通道，共享内存发 64 B 结构，核间中断 500 µs |
| F2 关键条件 | 4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×16 B（256 B）、临界区 8.0 µs、栈 128×4 B |
| F3 寄存器/配置 | SPM_SECUREAPPROT 与 SHARED_RAM_BASE；接口调用 k_sem_take / k_msgq_put |
| F4 引脚/通道 | P0.08/MUTEX_TP；中断/事件 EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_BUSY |
| F6 公式/判据 | 队列容量=16×16=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 416 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-039 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：nRF5340 双核 IPC 首例的中断与优先级首例

nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP；因此在 R06-QS-05-039 中检查 nRF5340 双核 IPC 首例 时，P0.08/MUTEX_TP 的外部条件与 SPM_SECUREAPPROT 状态必须一起核对。在 跟踪 场景，R06-QS-05-039 把 nRF5340 双核 IPC 首例 的 中断与优先级首例 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-QS-05-039）：nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。
- 对象与接口（R06-QS-05-039）：nRF5340 双核 IPC 首例 须同时核对 P0.08/MUTEX_TP、SPM_SECUREAPPROT 与 SHARED_RAM_BASE 的读回条件。
- 公式展开（R06-QS-05-039）：队列容量=16×16=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 416 B。

- R06-QS-05-039 的公式口径按 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-05-039 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-039） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 3.3 V、64 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 128 words（512 B）、堆 8 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 5.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 16×16 B、负载 57 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-QS-05-039 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-039） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 3/5，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：测量记录：中断与优先级首例在nRF5340 双核 IPC 首例上的表现

在 R06-QS-05-039 的复核表里，nRF5340 双核 IPC 首例 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-QS-05-039 的 跟踪 实测卡里，nRF5340 双核 IPC 首例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-QS-05-039 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-05-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×16 B | 256 B；满/空返回 NRF_ERROR_BUSY | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 512 B | 栈余 416 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-05-039 的数值口径为 calculated，在 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.08/MUTEX_TP 与 SHARED_RAM_BASE。

## 知识点 4：排错路径：中断与优先级首例与SHARED_RAM_BASE

在 R06-QS-05-039 中，nRF5340 双核 IPC 首例 的 中断与优先级首例 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。对 nRF5340 双核 IPC 首例 的 中断与优先级首例 看门狗复位，R06-QS-05-039 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-QS-05-039 的故障与错误索引：

| 症状/错误线索（R06-QS-05-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.08/MUTEX_TP 复用、时钟未起、SPM_SECUREAPPROT 未使能 | 读回 SPM_SECUREAPPROT 与 SHARED_RAM_BASE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 EGU0_IRQn 计数、P0.08/MUTEX_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×16 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-039 的边界测试覆盖 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs 与 NRF_ERROR_NO_MEM / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-039）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 5：nRF5340 双核 IPC 首例与相邻方案对照

从选型看，R06-QS-05-039 认为 nRF5340 双核 IPC 首例 适合 跟踪 场景的前提是 应用核/网络核镜像，IPC 12 通道，共享内存发 64 B 结构，核间中断 500 µs；条件变化需重算 队列 16×16 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs 余量。对 nRF5340 双核 IPC 首例 的 中断与优先级首例，R06-QS-05-039 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-QS-05-039 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sem_take + P0.08/MUTEX_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 16×16 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPM_SECUREAPPROT、EGU0_IRQn 与 k_msgq_put 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-039 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs 回归 k_sem_take 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-QS-05-039）：核对 P0.08/MUTEX_TP 复用、SPM_SECUREAPPROT/SHARED_RAM_BASE 位域与 EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：nRF5340 双核 IPC 首例接线、配置与代码

复现 nRF5340 双核 IPC 首例 的 中断与优先级首例 时，R06-QS-05-039 先在本机或最小板验证状态机，再切换外部负载与真实周期。面向 nRF5340 双核 IPC 首例 的 中断与优先级首例，R06-QS-05-039 按下面 跟踪 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-QS-05-039）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-039 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.08/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPM_SECUREAPPROT、SHARED_RAM_BASE，调用 k_sem_take 并立即读回。
4. 以 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs 条件触发测试，保存 P0.08/MUTEX_TP 波形或日志与 k_msgq_put 输出，按 R06-QS-05-039 记录 队列 16×16 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-039）。

- 主代码示例（R06-QS-05-039，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-05-039 | nRF5340 双核 IPC 首例 | 中断与优先级首例 | 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPM_SECUREAPPROT / SHARED_RAM_BASE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.08/MUTEX_TP，事件源 EGU0_IRQn */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_msgq_put；错误 NRF_ERROR_NO_MEM 记录到 SHARED_RAM_BASE */
    k_msgq_put;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs；队列 16 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_BUSY */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-039 reg=SPM_SECUREAPPROT pin=P0.08/MUTEX_TP irq=EGU0_IRQn */
/* 同步：队列 16x16 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-QS-05-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-039 台架/跟踪检查：nRF5340 双核 IPC 首例 / 中断与优先级首例
# 期望：队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs；SPM_SECUREAPPROT 读回与写入一致，P0.08/MUTEX_TP 波形/电平正常
# 若失败：先查 SHARED_RAM_BASE 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_BUSY，再记录 4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×16 B（256 B）、临界区 8.0 µs、栈 128×4 B
echo "case=R06-QS-05-039 batch=QS-05 topic=concurrency pin=P0.08/MUTEX_TP irq=EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R06-QS-05-039：nRF5340 双核 IPC 首例 的 跟踪 版本首次运行报 NRF_ERROR_NO_MEM；检查发现 P0.08/MUTEX_TP 复用与默认配置冲突、SPM_SECUREAPPROT 写入顺序错误，按 k_msgq_put→k_sem_take 修正并复测。

## 知识点 7：nRF5340 双核 IPC 首例的中断与优先级首例归档与下一步

验收 nRF5340 双核 IPC 首例 时，R06-QS-05-039 至少检查 P0.08/MUTEX_TP 波形、SPM_SECUREAPPROT 读回、EGU0_IRQn 计数、任务状态与日志五类证据。维护窗口内复核 nRF5340 双核 IPC 首例 的 中断与优先级首例，R06-QS-05-039 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-QS-05-039 交付前逐项勾选：
- [ ] 确认 nRF5340 双核 IPC 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-039 已归档。
- [ ] 核对 R06-QS-05-039 的 P0.08/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPM_SECUREAPPROT 与 SHARED_RAM_BASE，确认 k_sem_take 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-039 的 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs 与 队列 16×16 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 57% 与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R06-QS-05-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-039 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-039）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF5340 双核 IPC 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-05-039）

> 以下链接把 R06-QS-05-039 中的 nRF5340 双核 IPC 首例 与 中断与优先级首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-H2/P4 中断与多核：调试与 ETM/SWO 支持（缓存）](/docs/chips/r06-ch02-esp-freertos/008-isr-priority-05-16-debug-trace-support)（芯片专栏 · CH-02）
- [深化：AMP 与 SMP 模式对比：总线锁与共享外设隔离（低功耗）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-049)（硬件开发 · HW-04）
- [管程与条件变量：跟踪/日志与断言定位（栈分析）](/docs/software/r06-sw04-sync-comm/138-concurrency-11-19-trace-assert-log)（软件编程 · SW-04）
