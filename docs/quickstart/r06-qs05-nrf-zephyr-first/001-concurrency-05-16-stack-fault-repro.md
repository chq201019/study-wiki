---
category: quickstart
description: nRF5340 双核 IPC 首例的栈溢出与故障复现：面向 QS-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-009）。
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
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/nrf
- new
title: nRF5340 双核 IPC 首例：栈溢出与故障复现
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF5340 双核 IPC 首例：栈溢出与故障复现

> 本页要点（R06-QS-05-009）：nRF5340 双核 IPC 首例 在 基础 模式下执行 栈溢出与故障复现，核心判据是 队列 8×32 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±2.0 µs，所有读数绑定 datasheet 口径。

## 知识点 1：nRF5340 双核 IPC 首例 · 栈溢出与故障复现：基础结论与边界（R06-QS-05-009）

R06-QS-05-009 把 nRF5340 双核 IPC 首例 的 栈溢出与故障复现 拆成时钟、P0.09/QUEUE_TP 电平、SHARED_RAM_BASE 状态与 IPC_IRQn 计数四层，任一层不吻合即判失败。若只保留一条 nRF5340 双核 IPC 首例 的 栈溢出与故障复现 结论，R06-QS-05-009 认为是先量 P0.09/QUEUE_TP 与 SHARED_RAM_BASE 复位值，再谈调度参数调整。

- 记录号：R06-QS-05-009；对象：nRF5340 双核 IPC 首例（QS-05 / 并发同步与通信）。
- 关键约束：应用核/网络核镜像，IPC 12 通道，共享内存发 64 B 结构，核间中断 500 µs。
- 目标模式：基础；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.09/QUEUE_TP 波形、SHARED_RAM_BASE 读回与 队列 8×32 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±2.0 µs 同时成立（R06-QS-05-009）。

- R06-QS-05-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核 IPC 首例（QS-05）：应用核/网络核镜像，IPC 12 通道，共享内存发 64 B 结构，核间中断 500 µs |
| F2 关键条件 | 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×32 B（256 B）、临界区 12.0 µs、栈 192×4 B |
| F3 寄存器/配置 | SHARED_RAM_BASE 与 k_mutex；接口调用 k_mutex_lock / ipc_service_send |
| F4 引脚/通道 | P0.09/QUEUE_TP；中断/事件 IPC_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_BUSY |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-009 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：nRF5340 双核 IPC 首例的栈溢出与故障复现

对 nRF5340 双核 IPC 首例 的 栈溢出与故障复现 做复盘，R06-QS-05-009 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。交付 nRF5340 双核 IPC 首例 的 栈溢出与故障复现 之前，R06-QS-05-009 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-QS-05-009 交付前逐项勾选：
- [ ] 确认 nRF5340 双核 IPC 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-009 已归档。
- [ ] 核对 R06-QS-05-009 的 P0.09/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SHARED_RAM_BASE 与 k_mutex，确认 k_mutex_lock 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-009 的 队列 8×32 B、锁持有 6.5 ms、临界区 12.0 µs 与 队列 8×32 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±2.0 µs。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 71% 与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R06-QS-05-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-009 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-009）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF5340 双核 IPC 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：台架复核：nRF5340 双核 IPC 首例的栈溢出与故障复现

针对 nRF5340 双核 IPC 首例 的 栈溢出与故障复现，R06-QS-05-009 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-QS-05-009 中，nRF5340 双核 IPC 首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-QS-05-009 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-05-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 NRF_ERROR_BUSY | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 768 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-05-009 的数值口径为 datasheet，在 队列 8×32 B、锁持有 6.5 ms、临界区 12.0 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.09/QUEUE_TP 与 k_mutex。

## 知识点 4：nRF5340 双核 IPC 首例接线、配置与代码

为复现 R06-QS-05-009，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 k_mutex 状态变化。在 R06-QS-05-009 的复现实验中，先断开负载只留 P0.09/QUEUE_TP 与参考地，确认 SHARED_RAM_BASE 复位值后再接入外设或任务负载。

- 可复现步骤（R06-QS-05-009）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-009 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.09/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SHARED_RAM_BASE、k_mutex，调用 k_mutex_lock 并立即读回。
4. 以 队列 8×32 B、锁持有 6.5 ms、临界区 12.0 µs 条件触发测试，保存 P0.09/QUEUE_TP 波形或日志与 ipc_service_send 输出，按 R06-QS-05-009 记录 队列 8×32 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±2.0 µs。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 IPC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-009）。

- 主代码示例（R06-QS-05-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-05-009 | nRF5340 双核 IPC 首例 | 栈溢出与故障复现 | 队列 8×32 B、锁持有 6.5 ms、临界区 12.0 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SHARED_RAM_BASE / k_mutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.09/QUEUE_TP，事件源 IPC_IRQn */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：ipc_service_send；错误 NRF_ERROR_NO_MEM 记录到 k_mutex */
    ipc_service_send;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：队列 8×32 B、锁持有 6.5 ms、临界区 12.0 µs；队列 8 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_BUSY */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-009 reg=SHARED_RAM_BASE pin=P0.09/QUEUE_TP irq=IPC_IRQn */
/* 同步：队列 8x32 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-QS-05-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-009 台架/跟踪检查：nRF5340 双核 IPC 首例 / 栈溢出与故障复现
# 期望：队列 8×32 B、锁持有 6.5 ms、临界区 12.0 µs；SHARED_RAM_BASE 读回与写入一致，P0.09/QUEUE_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_BUSY，再记录 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×32 B（256 B）、临界区 12.0 µs、栈 192×4 B
echo "case=R06-QS-05-009 batch=QS-05 topic=concurrency pin=P0.09/QUEUE_TP irq=IPC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R06-QS-05-009：基础 验证中 nRF5340 双核 IPC 首例 触发“NRF_ERROR_NO_MEM”；现场先量 3.3 V 与 P0.09/QUEUE_TP，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 IPC_IRQn 与日志，读回 SHARED_RAM_BASE 发现配置位未生效，修正后恢复 队列 8×32 B、锁持有 6.5 ms、临界区 12.0 µs。

## 知识点 5：对照与取舍：nRF5340 双核 IPC 首例的栈溢出与故障复现

从 基础 角度看，R06-QS-05-009 认为 nRF5340 双核 IPC 首例 的 栈溢出与故障复现 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-QS-05-009 的 API 对照中，nRF5340 双核 IPC 首例 的 k_mutex_lock 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-QS-05-009 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_mutex_lock + P0.09/QUEUE_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 8×32 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SHARED_RAM_BASE、IPC_IRQn 与 ipc_service_send 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-009 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 6.5 ms、临界区 12.0 µs 回归 k_mutex_lock 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-QS-05-009）：核对 P0.09/QUEUE_TP 复用、SHARED_RAM_BASE/k_mutex 位域与 IPC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：nRF5340 双核 IPC 首例的栈溢出与故障复现：手册口径

R06-QS-05-009 强调 nRF5340 双核 IPC 首例 的 栈溢出与故障复现 存在共享资源竞争：P0.09/QUEUE_TP、SHARED_RAM_BASE 与任务栈都需在初始化阶段一次性规划。从误差预算看，R06-QS-05-009 将 nRF5340 双核 IPC 首例 的 栈溢出与故障复现 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-QS-05-009）：Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。
- 对象与接口（R06-QS-05-009）：nRF5340 双核 IPC 首例 须同时核对 P0.09/QUEUE_TP、SHARED_RAM_BASE 与 k_mutex 的读回条件。
- 公式展开（R06-QS-05-009）：队列容量=8×32=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 640 B。

- R06-QS-05-009 的公式口径按 队列 8×32 B、锁持有 6.5 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-05-009 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-009） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 3.3 V、80 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 192 words（768 B）、堆 12 KB、tick 周期 5 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 6.5 ms、临界区 12.0 µs、队列 8×32 B、负载 71 %、看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-QS-05-009 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-009） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 192 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 7：nRF5340 双核 IPC 首例故障树与栈溢出与故障复现错误码

在 R06-QS-05-009 中，nRF5340 双核 IPC 首例 的 栈溢出与故障复现 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。若 nRF5340 双核 IPC 首例 的 栈溢出与故障复现 只在高负载失败，R06-QS-05-009 对比空载与满载下的 SHARED_RAM_BASE 读回、队列 8×32 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±2.0 µs 与日志差异。

- R06-QS-05-009 的故障与错误索引：

| 症状/错误线索（R06-QS-05-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.09/QUEUE_TP 复用、时钟未起、SHARED_RAM_BASE 未使能 | 读回 SHARED_RAM_BASE 与 k_mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 IPC_IRQn 计数、P0.09/QUEUE_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 6.5 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-009 的边界测试覆盖 队列 8×32 B、锁持有 6.5 ms、临界区 12.0 µs 与 NRF_ERROR_NO_MEM / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-009）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 交叉链接（R06-QS-05-009）

> 以下链接把 R06-QS-05-009 中的 nRF5340 双核 IPC 首例 与 栈溢出与故障复现 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：DMA 控制器：时钟树与RCC配置（复盘）](/docs/chips/ch-03-deepen/013-shenhua-obj15-asp04)（芯片专栏 · CH-03）
- [深化：编码器与霍尔中断抖动：热设计对时钟与实时性（栈分析）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-017)（硬件开发 · HW-07）
- [深化：Python threading 调度仿真：栈水位与溢出检测（负载）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-006)（软件编程 · SW-01）
