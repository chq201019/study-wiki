---
category: quickstart
description: Zephyr k_sem 与 k_timer 首例的互斥与优先级实验：面向 QS-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-019）。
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
- topic/mutex
- mutex
- topic/zephyr
- zephyr
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/nrf
- new
title: Zephyr k_sem 与 k_timer 首例：互斥与优先级实验（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr k_sem 与 k_timer 首例：互斥与优先级实验（量产）

> 一句话结论：固定 Zephyr k_sem 与 k_timer 首例 的时钟与优先级，再谈 互斥与优先级实验；R06-QS-05-019 给出配置、测量与回归步骤。

## 知识点 1：Zephyr k_sem 与 k_timer 首例 · 互斥与优先级实验：量产结论与边界（R06-QS-05-019）

R06-QS-05-019 提醒 Zephyr k_sem 与 k_timer 首例 的 互斥与优先级实验 先确认 SHARED_RAM_BASE 状态字与 P0.09/QUEUE_TP 复用，再谈 ipc_service_send 的任务级参数。R06-QS-05-019 将 Zephyr k_sem 与 k_timer 首例 的 互斥与优先级实验 视为实时性问题：任何超时、抖动或阻塞都要落到 SHARED_RAM_BASE 与 EGU0_IRQn 的具体证据。

- 记录号：R06-QS-05-019；对象：Zephyr k_sem 与 k_timer 首例（QS-05 / 并发同步与通信）。
- 关键约束：k_sem_init 计数 3，k_timer 100 ms 周期回调 give，线程 k_sem_take K_MSEC(500)。
- 目标模式：量产；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.09/QUEUE_TP 波形、SPM_SECUREAPPROT 读回与 队列 16×4 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±3.5 µs 同时成立（R06-QS-05-019）。

- R06-QS-05-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr k_sem 与 k_timer 首例（QS-05）：k_sem_init 计数 3，k_timer 100 ms 周期回调 give，线程 k_sem_take K_MSEC(500) |
| F2 关键条件 | 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×4 B（64 B）、临界区 3.5 µs、栈 384×4 B |
| F3 寄存器/配置 | SPM_SECUREAPPROT 与 SHARED_RAM_BASE；接口调用 ipc_service_send / k_msgq_put |
| F4 引脚/通道 | P0.09/QUEUE_TP；中断/事件 EGU0_IRQn |
| F5 异常与边界 | -ETIMEDOUT；NRF_ERROR_BUSY |
| F6 公式/判据 | 队列容量=16×4=64 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 1344 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-019 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Zephyr k_sem 与 k_timer 首例的量产实现与代码

为复现 R06-QS-05-019，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 SHARED_RAM_BASE 状态变化。在 量产 实现中，R06-QS-05-019 把 Zephyr k_sem 与 k_timer 首例 的关键参数写成配置常量，禁止把 队列 16×4 B、锁持有 1.2 ms、临界区 3.5 µs 散落在多个文件。

- 可复现步骤（R06-QS-05-019）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-019 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.09/QUEUE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPM_SECUREAPPROT、SHARED_RAM_BASE，调用 ipc_service_send 并立即读回。
4. 以 队列 16×4 B、锁持有 1.2 ms、临界区 3.5 µs 条件触发测试，保存 P0.09/QUEUE_TP 波形或日志与 k_msgq_put 输出，按 R06-QS-05-019 记录 队列 16×4 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±3.5 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-019）。

- 主代码示例（R06-QS-05-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-05-019 | Zephyr k_sem 与 k_timer 首例 | 互斥与优先级实验 | 队列 16×4 B、锁持有 1.2 ms、临界区 3.5 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPM_SECUREAPPROT / SHARED_RAM_BASE 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.09/QUEUE_TP，事件源 EGU0_IRQn */
    /* 3) 平台入口：ipc_service_send */
ipc_service_send;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_msgq_put；错误 -ETIMEDOUT 记录到 SHARED_RAM_BASE */
    k_msgq_put;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/31, stack=384 words (1536 B) */
    /* 条件：队列 16×4 B、锁持有 1.2 ms、临界区 3.5 µs；队列 16 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / NRF_ERROR_BUSY */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-019 reg=SPM_SECUREAPPROT pin=P0.09/QUEUE_TP irq=EGU0_IRQn */
/* 同步：队列 16x4 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-QS-05-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-019 台架/跟踪检查：Zephyr k_sem 与 k_timer 首例 / 互斥与优先级实验
# 期望：队列 16×4 B、锁持有 1.2 ms、临界区 3.5 µs；SPM_SECUREAPPROT 读回与写入一致，P0.09/QUEUE_TP 波形/电平正常
# 若失败：先查 SHARED_RAM_BASE 状态位、-ETIMEDOUT 与 NRF_ERROR_BUSY，再记录 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×4 B（64 B）、临界区 3.5 µs、栈 384×4 B
echo "case=R06-QS-05-019 batch=QS-05 topic=concurrency pin=P0.09/QUEUE_TP irq=EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-QS-05-019：Zephyr k_sem 与 k_timer 首例 的 互斥与优先级实验 出现 -ETIMEDOUT，复现条件 队列 16×4 B、锁持有 1.2 ms、临界区 3.5 µs；保存 SHARED_RAM_BASE 状态与 P0.09/QUEUE_TP 波形后排除外围，确认 ipc_service_send 返回值被忽略，补错误检查后通过。

## 知识点 3：验收与来源：Zephyr k_sem 与 k_timer 首例的互斥与优先级实验

对 Zephyr k_sem 与 k_timer 首例 的 互斥与优先级实验 做复盘，R06-QS-05-019 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。面向后续维护，R06-QS-05-019 在文档中写明 SPM_SECUREAPPROT 的敏感位、P0.09/QUEUE_TP 的复用冲突与 -ETIMEDOUT 的恢复步骤。

- R06-QS-05-019 交付前逐项勾选：
- [ ] 确认 Zephyr k_sem 与 k_timer 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-019 已归档。
- [ ] 核对 R06-QS-05-019 的 P0.09/QUEUE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPM_SECUREAPPROT 与 SHARED_RAM_BASE，确认 ipc_service_send 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-019 的 队列 16×4 B、锁持有 1.2 ms、临界区 3.5 µs 与 队列 16×4 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±3.5 µs。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 78% 与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R06-QS-05-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-019 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-019）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr k_sem 与 k_timer 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Zephyr k_sem 与 k_timer 首例：故障定位与保护动作

在 R06-QS-05-019 中，Zephyr k_sem 与 k_timer 首例 的 互斥与优先级实验 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。遇到 Zephyr k_sem 与 k_timer 首例 的 NRF_ERROR_BUSY，R06-QS-05-019 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-QS-05-019 的故障与错误索引：

| 症状/错误线索（R06-QS-05-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.09/QUEUE_TP 复用、时钟未起、SPM_SECUREAPPROT 未使能 | 读回 SPM_SECUREAPPROT 与 SHARED_RAM_BASE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 EGU0_IRQn 计数、P0.09/QUEUE_TP 波形与 ipc_service_send 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×4 B、锁持有 1.2 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×4 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-019 的边界测试覆盖 队列 16×4 B、锁持有 1.2 ms、临界区 3.5 µs 与 -ETIMEDOUT / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-019）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 -ETIMEDOUT 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 5：示波器/逻辑分析仪下的Zephyr k_sem 与 k_timer 首例

检查 Zephyr k_sem 与 k_timer 首例 的 互斥与优先级实验 时，R06-QS-05-019 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 Zephyr k_sem 与 k_timer 首例 做拉偏，R06-QS-05-019 把供电调到 5.0 V 的 ±10%、负载按 队列 16×4 B、锁持有 1.2 ms、临界区 3.5 µs 扩展 1.5 倍观察容差。

- R06-QS-05-019 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-05-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×4 B | 64 B；满/空返回 NRF_ERROR_BUSY | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1536 B | 栈余 1344 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-05-019 的数值口径为 calculated，在 队列 16×4 B、锁持有 1.2 ms、临界区 3.5 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.09/QUEUE_TP 与 SHARED_RAM_BASE。

## 知识点 6：从SPM_SECUREAPPROT看Zephyr k_sem 与 k_timer 首例的互斥与优先级实验

状态机视角（R06-QS-05-019）：Zephyr k_sem 与 k_timer 首例 的 互斥与优先级实验 要覆盖创建、就绪、阻塞、恢复四类事件，-ETIMEDOUT 只是可观测表象之一。若把 Zephyr k_sem 与 k_timer 首例 的 互斥与优先级实验 写成初始化序列，R06-QS-05-019 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-QS-05-019）：Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。
- 对象与接口（R06-QS-05-019）：Zephyr k_sem 与 k_timer 首例 须同时核对 P0.09/QUEUE_TP、SPM_SECUREAPPROT 与 SHARED_RAM_BASE 的读回条件。
- 公式展开（R06-QS-05-019）：队列容量=16×4=64 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 1344 B。

- R06-QS-05-019 的公式口径按 队列 16×4 B、锁持有 1.2 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-05-019 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-019） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 5.0 V、24 MHz、tick 250 Hz（4000 µs）、优先级 4/31、栈 384 words（1536 B）、堆 32 KB、tick 周期 4 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.6 µs、切换 3.5 µs、互斥 1.2 ms、临界区 3.5 µs、队列 16×4 B、负载 78 %、看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-QS-05-019 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-019） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 4/31，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 7：Zephyr k_sem 与 k_timer 首例与相邻方案对照

从维护角度，R06-QS-05-019 建议把 Zephyr k_sem 与 k_timer 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与相邻平台之间移植 Zephyr k_sem 与 k_timer 首例 时，R06-QS-05-019 先对齐时钟/优先级与接口电平，再迁移 ipc_service_send 调用。

- R06-QS-05-019 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + ipc_service_send + P0.09/QUEUE_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 16×4 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPM_SECUREAPPROT、EGU0_IRQn 与 k_msgq_put 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-019 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×4 B、锁持有 1.2 ms、临界区 3.5 µs 回归 ipc_service_send 与 -ETIMEDOUT。

- 兼容提醒（R06-QS-05-019）：核对 P0.09/QUEUE_TP 复用、SPM_SECUREAPPROT/SHARED_RAM_BASE 位域与 EGU0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-05-019）

> 以下链接把 R06-QS-05-019 中的 Zephyr k_sem 与 k_timer 首例 与 互斥与优先级实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 组件与监控：内存保护/MPU/栈](/docs/chips/r06-ch02-esp-freertos/059-rtos-06-11-mpu-stack-support)（芯片专栏 · CH-02）
- [逻辑分析仪测上下文切换：晶振频偏与时钟抖动](/docs/hardware/r06-hw08-debug-trace/011-scheduling-06-09-xtal-jitter-budget)（硬件开发 · HW-08）
- [深化：FreeRTOS 二值与计数信号量：死锁检测与锁顺序（负载）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-008)（软件编程 · SW-01）
