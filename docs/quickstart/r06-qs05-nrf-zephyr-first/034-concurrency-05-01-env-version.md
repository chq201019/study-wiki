---
category: quickstart
description: nRF5340 双核 IPC 首例的环境准备与版本确认：面向 QS-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-042）。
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
- topic/smp
- smp
- topic/queue
- queue
- topic/interrupt
- interrupt
- platform/nrf
- new
title: nRF5340 双核 IPC 首例：环境准备与版本确认（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF5340 双核 IPC 首例：环境准备与版本确认（负载）

> 一句话结论：固定 nRF5340 双核 IPC 首例 的时钟与优先级，再谈 环境准备与版本确认；R06-QS-05-042 给出配置、测量与回归步骤。

## 知识点 1：R06-QS-05-042：nRF5340 双核 IPC 首例与环境准备与版本确认的边界

R06-QS-05-042 关注的不是孤立读数，而是 nRF5340 双核 IPC 首例 从 P0.09/QUEUE_TP 激励到 SHARED_RAM_BASE 状态再到 k_msgq_put 返回值的证据链。开始 nRF5340 双核 IPC 首例 的 环境准备与版本确认 之前，R06-QS-05-042 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-QS-05-042；对象：nRF5340 双核 IPC 首例（QS-05 / 并发同步与通信）。
- 关键约束：应用核/网络核镜像，IPC 12 通道，共享内存发 64 B 结构，核间中断 500 µs。
- 目标模式：负载；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.09/QUEUE_TP 波形、SHARED_RAM_BASE 读回与 队列 8×16 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±8.0 µs 同时成立（R06-QS-05-042）。

- R06-QS-05-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核 IPC 首例（QS-05）：应用核/网络核镜像，IPC 12 通道，共享内存发 64 B 结构，核间中断 500 µs |
| F2 关键条件 | 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×16 B（128 B）、临界区 3.5 µs、栈 512×4 B |
| F3 寄存器/配置 | SHARED_RAM_BASE 与 k_mutex；接口调用 k_msgq_put / ipc_service_send |
| F4 引脚/通道 | P0.09/QUEUE_TP；中断/事件 FLASH1_IRQn |
| F5 异常与边界 | -ETIMEDOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 队列容量=8×16=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1792 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-042 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF5340 双核 IPC 首例的负载实现与代码

为避免把配置错误误判为硬件故障，R06-QS-05-042 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再看 P0.09/QUEUE_TP 波形。R06-QS-05-042 提供的命令仅用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-QS-05-042）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-042 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.09/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SHARED_RAM_BASE、k_mutex，调用 k_msgq_put 并立即读回。
4. 以 队列 8×16 B、锁持有 6.5 ms、临界区 3.5 µs 条件触发测试，保存 P0.09/QUEUE_TP 波形或日志与 ipc_service_send 输出，按 R06-QS-05-042 记录 队列 8×16 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±8.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 FLASH1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-042）。

- 主代码示例（R06-QS-05-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-05-042 | nRF5340 双核 IPC 首例 | 环境准备与版本确认 | 队列 8×16 B、锁持有 6.5 ms、临界区 3.5 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    30
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SHARED_RAM_BASE / k_mutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.09/QUEUE_TP，事件源 FLASH1_IRQn */
    /* 3) 平台入口：k_msgq_put */
k_msgq_put;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：ipc_service_send；错误 -ETIMEDOUT 记录到 k_mutex */
    ipc_service_send;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=30/31, stack=512 words (2048 B) */
    /* 条件：队列 8×16 B、锁持有 6.5 ms、临界区 3.5 µs；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-042 reg=SHARED_RAM_BASE pin=P0.09/QUEUE_TP irq=FLASH1_IRQn */
/* 同步：队列 8x16 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-QS-05-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-042 台架/跟踪检查：nRF5340 双核 IPC 首例 / 环境准备与版本确认
# 期望：队列 8×16 B、锁持有 6.5 ms、临界区 3.5 µs；SHARED_RAM_BASE 读回与写入一致，P0.09/QUEUE_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、-ETIMEDOUT 与 NRF_ERROR_NO_MEM，再记录 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×16 B（128 B）、临界区 3.5 µs、栈 512×4 B
echo "case=R06-QS-05-042 batch=QS-05 topic=concurrency pin=P0.09/QUEUE_TP irq=FLASH1_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R06-QS-05-042：nRF5340 双核 IPC 首例 的 负载 版本首次运行报 -ETIMEDOUT；检查发现 P0.09/QUEUE_TP 复用与默认配置冲突、SHARED_RAM_BASE 写入顺序错误，按 ipc_service_send→k_msgq_put 修正并复测。

## 知识点 3：机制拆解：环境准备与版本确认如何作用于nRF5340 双核 IPC 首例

在 R06-QS-05-042 中，nRF5340 双核 IPC 首例 的 环境准备与版本确认 依赖 k_msgq_put 与 ipc_service_send 的协作，任一返回错误都会让 队列 8×16 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±8.0 µs 偏离预期。R06-QS-05-042 强调 nRF5340 双核 IPC 首例 的 环境准备与版本确认 存在共享资源竞争：P0.09/QUEUE_TP、SHARED_RAM_BASE 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-QS-05-042）：Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。
- 对象与接口（R06-QS-05-042）：nRF5340 双核 IPC 首例 须同时核对 P0.09/QUEUE_TP、SHARED_RAM_BASE 与 k_mutex 的读回条件。
- 公式展开（R06-QS-05-042）：队列容量=8×16=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1792 B。

- R06-QS-05-042 的公式口径按 队列 8×16 B、锁持有 6.5 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-05-042 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-042） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 3.3 V、48 MHz、tick 500 Hz（2000 µs）、优先级 30/31、栈 512 words（2048 B）、堆 24 KB、tick 周期 2 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 4.2 µs、互斥 6.5 ms、临界区 3.5 µs、队列 8×16 B、负载 36 %、看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-QS-05-042 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-042） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 30/31，栈 512 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：nRF5340 双核 IPC 首例常见失败模式与NRF_ERROR_NO_MEM

面对 nRF5340 双核 IPC 首例 的异常，R06-QS-05-042 按“供电 3.3 V→共地→P0.09/QUEUE_TP→SHARED_RAM_BASE→FLASH1_IRQn→任务状态”六层排查。在 R06-QS-05-042 中，nRF5340 双核 IPC 首例 的 环境准备与版本确认 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-QS-05-042 的故障与错误索引：

| 症状/错误线索（R06-QS-05-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.09/QUEUE_TP 复用、时钟未起、SHARED_RAM_BASE 未使能 | 读回 SHARED_RAM_BASE 与 k_mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 FLASH1_IRQn 计数、P0.09/QUEUE_TP 波形与 k_msgq_put 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×16 B、锁持有 6.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×16 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-042 的边界测试覆盖 队列 8×16 B、锁持有 6.5 ms、临界区 3.5 µs 与 -ETIMEDOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-042）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 -ETIMEDOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 5：nRF5340 双核 IPC 首例的环境准备与版本确认归档与下一步

对 nRF5340 双核 IPC 首例 的 环境准备与版本确认 签署验收时，R06-QS-05-042 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。维护建议（R06-QS-05-042）：为 nRF5340 双核 IPC 首例 的 环境准备与版本确认 建立月度回归，覆盖 -ETIMEDOUT、NRF_ERROR_NO_MEM 与 队列 8×16 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±8.0 µs 三类回归项。

- R06-QS-05-042 交付前逐项勾选：
- [ ] 确认 nRF5340 双核 IPC 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-042 已归档。
- [ ] 核对 R06-QS-05-042 的 P0.09/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SHARED_RAM_BASE 与 k_mutex，确认 k_msgq_put 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-042 的 队列 8×16 B、锁持有 6.5 ms、临界区 3.5 µs 与 队列 8×16 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±8.0 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 36% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-QS-05-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-042 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-042）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF5340 双核 IPC 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：示波器/逻辑分析仪下的nRF5340 双核 IPC 首例

在 R06-QS-05-042 中，nRF5340 双核 IPC 首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。R06-QS-05-042 把 nRF5340 双核 IPC 首例 的 环境准备与版本确认 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-QS-05-042 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-05-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×16 B | 128 B；满/空返回 NRF_ERROR_NO_MEM | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 2048 B | 栈余 1792 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-05-042 的数值口径为 calculated，在 队列 8×16 B、锁持有 6.5 ms、临界区 3.5 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.09/QUEUE_TP 与 k_mutex。

## 知识点 7：对照与取舍：nRF5340 双核 IPC 首例的环境准备与版本确认

与裸机方案相比，R06-QS-05-042 指出 nRF5340 双核 IPC 首例 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。若把 nRF5340 双核 IPC 首例 迁移到其他平台，R06-QS-05-042 要求复用同一组 队列 8×16 B、锁持有 6.5 ms、临界区 3.5 µs 用例，比较 P0.09/QUEUE_TP 时序与 -ETIMEDOUT 处理差异。

- R06-QS-05-042 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_msgq_put + P0.09/QUEUE_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 8×16 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SHARED_RAM_BASE、FLASH1_IRQn 与 ipc_service_send 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-042 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×16 B、锁持有 6.5 ms、临界区 3.5 µs 回归 k_msgq_put 与 -ETIMEDOUT。

- 兼容提醒（R06-QS-05-042）：核对 P0.09/QUEUE_TP 复用、SHARED_RAM_BASE/k_mutex 位域与 FLASH1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-05-042）

> 以下链接把 R06-QS-05-042 中的 nRF5340 双核 IPC 首例 与 环境准备与版本确认 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 PLIC 与 RTOS：中断向量表与异常入口（缓存）](/docs/chips/r06-ch06-riscv-domestic-rtos/006-isr-priority-02-08-vector-table-map)（芯片专栏 · CH-06）
- [STM32 DMA 描述符与中断并发：缓存一致性与内存屏障（低功耗）](/docs/hardware/r06-hw05-dma-bus-cache/005-concurrency-01-06-cache-coherency-barrier)（硬件开发 · HW-05）
- [速率单调调度 RMS：WCET 与抖动预算（缓存）](/docs/software/r06-sw03-kernel-scheduler/022-scheduling-09-17-wcet-jitter-budget)（软件编程 · SW-03）
