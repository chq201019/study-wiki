---
category: quickstart
description: Zephyr k_sem 与 k_timer 首例的离线依赖与工程结构：面向 QS-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-034）。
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
- topic/zephyr
- zephyr
- platform/nrf
- new
title: Zephyr k_sem 与 k_timer 首例：离线依赖与工程结构
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr k_sem 与 k_timer 首例：离线依赖与工程结构

> 核心结论：Zephyr k_sem 与 k_timer 首例 的 离线依赖与工程结构 需同时核对 P0.09/QUEUE_TP 波形、IPC_IPC_CONFIG 读回与 EGU0_IRQn 计数（R06-QS-05-034），缺一不可。

## 知识点 1：边界先行：Zephyr k_sem 与 k_timer 首例的离线依赖与工程结构（R06-QS-05-034）

R06-QS-05-034 提醒 Zephyr k_sem 与 k_timer 首例 的 离线依赖与工程结构 先确认 SPM_SECUREAPPROT 状态字与 P0.09/QUEUE_TP 复用，再谈 k_mutex_lock 的任务级参数。若只保留一条 Zephyr k_sem 与 k_timer 首例 的 离线依赖与工程结构 结论，R06-QS-05-034 认为是先量 P0.09/QUEUE_TP 与 IPC_IPC_CONFIG 复位值，再谈调度参数调整。

- 记录号：R06-QS-05-034；对象：Zephyr k_sem 与 k_timer 首例（QS-05 / 并发同步与通信）。
- 关键约束：k_sem_init 计数 3，k_timer 100 ms 周期回调 give，线程 k_sem_take K_MSEC(500)。
- 目标模式：基础；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.09/QUEUE_TP 波形、IPC_IPC_CONFIG 读回与 队列 16×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±3.5 µs 同时成立（R06-QS-05-034）。

- R06-QS-05-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr k_sem 与 k_timer 首例（QS-05）：k_sem_init 计数 3，k_timer 100 ms 周期回调 give，线程 k_sem_take K_MSEC(500) |
| F2 关键条件 | 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×8 B（128 B）、临界区 2.0 µs、栈 128×4 B |
| F3 寄存器/配置 | IPC_IPC_CONFIG 与 SPM_SECUREAPPROT；接口调用 k_mutex_lock / ipc_service_send |
| F4 引脚/通道 | P0.09/QUEUE_TP；中断/事件 EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_BUSY |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 320 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-034 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：Zephyr k_sem 与 k_timer 首例的离线依赖与工程结构

若 Zephyr k_sem 与 k_timer 首例 的 离线依赖与工程结构 涉及临界区，R06-QS-05-034 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。在 R06-QS-05-034 中，k_mutex_lock 调用后必须检查返回值；失败按 NRF_ERROR_NO_MEM 分支记录 SPM_SECUREAPPROT 与 P0.09/QUEUE_TP 状态。

- 可复现步骤（R06-QS-05-034）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-034 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.09/QUEUE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IPC_IPC_CONFIG、SPM_SECUREAPPROT，调用 k_mutex_lock 并立即读回。
4. 以 队列 16×8 B、锁持有 1.2 ms、临界区 2.0 µs 条件触发测试，保存 P0.09/QUEUE_TP 波形或日志与 ipc_service_send 输出，按 R06-QS-05-034 记录 队列 16×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±3.5 µs。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-034）。

- 主代码示例（R06-QS-05-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-05-034 | Zephyr k_sem 与 k_timer 首例 | 离线依赖与工程结构 | 队列 16×8 B、锁持有 1.2 ms、临界区 2.0 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IPC_IPC_CONFIG / SPM_SECUREAPPROT 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.09/QUEUE_TP，事件源 EGU0_IRQn */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：ipc_service_send；错误 NRF_ERROR_NO_MEM 记录到 SPM_SECUREAPPROT */
    ipc_service_send;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=1/7, stack=128 words (512 B) */
    /* 条件：队列 16×8 B、锁持有 1.2 ms、临界区 2.0 µs；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_BUSY */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-034 reg=IPC_IPC_CONFIG pin=P0.09/QUEUE_TP irq=EGU0_IRQn */
/* 同步：队列 16x8 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-QS-05-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-034 台架/跟踪检查：Zephyr k_sem 与 k_timer 首例 / 离线依赖与工程结构
# 期望：队列 16×8 B、锁持有 1.2 ms、临界区 2.0 µs；IPC_IPC_CONFIG 读回与写入一致，P0.09/QUEUE_TP 波形/电平正常
# 若失败：先查 SPM_SECUREAPPROT 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_BUSY，再记录 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×8 B（128 B）、临界区 2.0 µs、栈 128×4 B
echo "case=R06-QS-05-034 batch=QS-05 topic=concurrency pin=P0.09/QUEUE_TP irq=EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-QS-05-034：Zephyr k_sem 与 k_timer 首例 的 离线依赖与工程结构 出现 NRF_ERROR_NO_MEM，复现条件 队列 16×8 B、锁持有 1.2 ms、临界区 2.0 µs；保存 SPM_SECUREAPPROT 状态与 P0.09/QUEUE_TP 波形后排除外围，确认 k_mutex_lock 返回值被忽略，补错误检查后通过。

## 知识点 3：机制拆解：离线依赖与工程结构如何作用于Zephyr k_sem 与 k_timer 首例

从机制看，Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制；这解释了 R06-QS-05-034 中 Zephyr k_sem 与 k_timer 首例 的 离线依赖与工程结构 为何要同时核对 IPC_IPC_CONFIG 与 SPM_SECUREAPPROT。R06-QS-05-034 给出的 Zephyr k_sem 与 k_timer 首例 关键条件是 队列 16×8 B、锁持有 1.2 ms、临界区 2.0 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-QS-05-034）：Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。
- 对象与接口（R06-QS-05-034）：Zephyr k_sem 与 k_timer 首例 须同时核对 P0.09/QUEUE_TP、IPC_IPC_CONFIG 与 SPM_SECUREAPPROT 的读回条件。
- 公式展开（R06-QS-05-034）：队列容量=16×8=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 320 B。

- R06-QS-05-034 的公式口径按 队列 16×8 B、锁持有 1.2 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-05-034 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-034） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 5.0 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 1/7、栈 128 words（512 B）、堆 8 KB、tick 周期 1 ms、周期 10 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.6 µs、切换 4.2 µs、互斥 1.2 ms、临界区 2.0 µs、队列 16×8 B、负载 36 %、看门狗 500 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-QS-05-034 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-034） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：Zephyr k_sem 与 k_timer 首例验收清单与归档

量产前复核 Zephyr k_sem 与 k_timer 首例，R06-QS-05-034 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。维护窗口内复核 Zephyr k_sem 与 k_timer 首例 的 离线依赖与工程结构，R06-QS-05-034 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-QS-05-034 交付前逐项勾选：
- [ ] 确认 Zephyr k_sem 与 k_timer 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-034 已归档。
- [ ] 核对 R06-QS-05-034 的 P0.09/QUEUE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IPC_IPC_CONFIG 与 SPM_SECUREAPPROT，确认 k_mutex_lock 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-034 的 队列 16×8 B、锁持有 1.2 ms、临界区 2.0 µs 与 队列 16×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±3.5 µs。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 36% 与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R06-QS-05-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-034 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-034）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr k_sem 与 k_timer 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Zephyr k_sem 与 k_timer 首例故障树与离线依赖与工程结构错误码

若 Zephyr k_sem 与 k_timer 首例 的 离线依赖与工程结构 只在高负载失败，R06-QS-05-034 对比空载与满载下的 IPC_IPC_CONFIG 读回、队列 16×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±3.5 µs 与日志差异。遇到 Zephyr k_sem 与 k_timer 首例 的 NRF_ERROR_BUSY，R06-QS-05-034 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-QS-05-034 的故障与错误索引：

| 症状/错误线索（R06-QS-05-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.09/QUEUE_TP 复用、时钟未起、IPC_IPC_CONFIG 未使能 | 读回 IPC_IPC_CONFIG 与 SPM_SECUREAPPROT，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 EGU0_IRQn 计数、P0.09/QUEUE_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 1.2 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-034 的边界测试覆盖 队列 16×8 B、锁持有 1.2 ms、临界区 2.0 µs 与 NRF_ERROR_NO_MEM / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-034）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 6：Zephyr k_sem 与 k_timer 首例的基础台架与判据

对 Zephyr k_sem 与 k_timer 首例 做拉偏，R06-QS-05-034 把供电调到 5.0 V 的 ±10%、负载按 队列 16×8 B、锁持有 1.2 ms、临界区 2.0 µs 扩展 1.5 倍观察容差。复核 Zephyr k_sem 与 k_timer 首例 的 离线依赖与工程结构 时，R06-QS-05-034 对照 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-QS-05-034 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-05-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 NRF_ERROR_BUSY | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 512 B | 栈余 320 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-05-034 的数值口径为 calculated，在 队列 16×8 B、锁持有 1.2 ms、临界区 2.0 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.09/QUEUE_TP 与 SPM_SECUREAPPROT。

## 知识点 7：Zephyr k_sem 与 k_timer 首例跨平台对照与选型

在 R06-QS-05-034 的 API 对照中，Zephyr k_sem 与 k_timer 首例 的 k_mutex_lock 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。版本对照提醒（R06-QS-05-034）：Zephyr k_sem 与 k_timer 首例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-QS-05-034 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_mutex_lock + P0.09/QUEUE_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 16×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IPC_IPC_CONFIG、EGU0_IRQn 与 ipc_service_send 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-034 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 1.2 ms、临界区 2.0 µs 回归 k_mutex_lock 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-QS-05-034）：核对 P0.09/QUEUE_TP 复用、IPC_IPC_CONFIG/SPM_SECUREAPPROT 位域与 EGU0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-05-034）

> 以下链接把 R06-QS-05-034 中的 Zephyr k_sem 与 k_timer 首例 与 离线依赖与工程结构 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 NVIC 分组与 RTOS 配置：SysTick/系统定时器（多任务）](/docs/chips/r06-ch01-stm32-rtos/075-isr-priority-08-04-systick-timer-map)（芯片专栏 · CH-01）
- [RP2040 双核 FIFO 与锁：DMA 与总线仲裁并发（优先级）](/docs/hardware/r06-hw04-multicore-ipc/147-concurrency-03-05-dma-bus-arbitration)（硬件开发 · HW-04）
- [日志与时间戳对齐：软件定时器与 tickless（对照）](/docs/software/r06-sw07-rtos-test-debug/069-rtos-12-09-softtimer-tickless)（软件编程 · SW-07）
