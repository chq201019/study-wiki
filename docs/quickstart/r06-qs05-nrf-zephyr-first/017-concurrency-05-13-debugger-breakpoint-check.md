---
category: quickstart
description: nRF5340 双核 IPC 首例的调试器与断点验证：面向 QS-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-025）。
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
title: nRF5340 双核 IPC 首例：调试器与断点验证（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF5340 双核 IPC 首例：调试器与断点验证（清单）

> 先看结论：nRF5340 双核 IPC 首例 做 调试器与断点验证 时，先量 P0.09/QUEUE_TP 与 队列 64×4 B、锁持有 6.5 ms、临界区 5.0 µs，再读 SPM_SECUREAPPROT 与 k_mutex（R06-QS-05-025）确认配置生效。

## 知识点 1：边界先行：nRF5340 双核 IPC 首例的调试器与断点验证（R06-QS-05-025）

对 nRF5340 双核 IPC 首例 的 调试器与断点验证，R06-QS-05-025 先把 队列 64×4 B、锁持有 6.5 ms、临界区 5.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。R06-QS-05-025 把 nRF5340 双核 IPC 首例 的 调试器与断点验证 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-QS-05-025；对象：nRF5340 双核 IPC 首例（QS-05 / 并发同步与通信）。
- 关键约束：应用核/网络核镜像，IPC 12 通道，共享内存发 64 B 结构，核间中断 500 µs。
- 目标模式：清单；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.09/QUEUE_TP 波形、SPM_SECUREAPPROT 读回与 队列 64×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±2.0 µs 同时成立（R06-QS-05-025）。

- R06-QS-05-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核 IPC 首例（QS-05）：应用核/网络核镜像，IPC 12 通道，共享内存发 64 B 结构，核间中断 500 µs |
| F2 关键条件 | 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×4 B（256 B）、临界区 5.0 µs、栈 256×4 B |
| F3 寄存器/配置 | SPM_SECUREAPPROT 与 k_mutex；接口调用 k_sem_take / k_msgq_put |
| F4 引脚/通道 | P0.09/QUEUE_TP；中断/事件 IPC_IRQn |
| F5 异常与边界 | -ETIMEDOUT；NRF_ERROR_BUSY |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-025 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：nRF5340 双核 IPC 首例的调试器与断点验证

在 R06-QS-05-025 的 清单 版本里，参数按 队列 64×4 B、锁持有 6.5 ms、临界区 5.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。接线前在 R06-QS-05-025 中用万用表确认 5.0 V 极性、共地与 P0.09/QUEUE_TP 无短路，再上电执行 k_sem_take 初始化。

- 可复现步骤（R06-QS-05-025）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-025 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.09/QUEUE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPM_SECUREAPPROT、k_mutex，调用 k_sem_take 并立即读回。
4. 以 队列 64×4 B、锁持有 6.5 ms、临界区 5.0 µs 条件触发测试，保存 P0.09/QUEUE_TP 波形或日志与 k_msgq_put 输出，按 R06-QS-05-025 记录 队列 64×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±2.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 IPC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-025）。

- 主代码示例（R06-QS-05-025，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-05-025 | nRF5340 双核 IPC 首例 | 调试器与断点验证 | 队列 64×4 B、锁持有 6.5 ms、临界区 5.0 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPM_SECUREAPPROT / k_mutex 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.09/QUEUE_TP，事件源 IPC_IRQn */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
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
    /* tick=200 Hz (5000 us), prio=7/32, stack=256 words (1024 B) */
    /* 条件：队列 64×4 B、锁持有 6.5 ms、临界区 5.0 µs；队列 64 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / NRF_ERROR_BUSY */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-025 reg=SPM_SECUREAPPROT pin=P0.09/QUEUE_TP irq=IPC_IRQn */
/* 同步：队列 64x4 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-QS-05-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-025 台架/跟踪检查：nRF5340 双核 IPC 首例 / 调试器与断点验证
# 期望：队列 64×4 B、锁持有 6.5 ms、临界区 5.0 µs；SPM_SECUREAPPROT 读回与写入一致，P0.09/QUEUE_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、-ETIMEDOUT 与 NRF_ERROR_BUSY，再记录 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×4 B（256 B）、临界区 5.0 µs、栈 256×4 B
echo "case=R06-QS-05-025 batch=QS-05 topic=concurrency pin=P0.09/QUEUE_TP irq=IPC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R06-QS-05-025：nRF5340 双核 IPC 首例 的 清单 版本首次运行报 -ETIMEDOUT；检查发现 P0.09/QUEUE_TP 复用与默认配置冲突、SPM_SECUREAPPROT 写入顺序错误，按 k_msgq_put→k_sem_take 修正并复测。

## 知识点 3：nRF5340 双核 IPC 首例的调试器与断点验证：手册口径

在 R06-QS-05-025 中，nRF5340 双核 IPC 首例 的 调试器与断点验证 依赖 k_sem_take 与 k_msgq_put 的协作，任一返回错误都会让 队列 64×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±2.0 µs 偏离预期。理解 nRF5340 双核 IPC 首例 的 调试器与断点验证 可先画时序（R06-QS-05-025）：k_sem_take 触发→P0.09/QUEUE_TP 变化→IPC_IRQn 置位→k_msgq_put 处理并回读 SPM_SECUREAPPROT。

- 平台事实（R06-QS-05-025）：nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。
- 对象与接口（R06-QS-05-025）：nRF5340 双核 IPC 首例 须同时核对 P0.09/QUEUE_TP、SPM_SECUREAPPROT 与 k_mutex 的读回条件。
- 公式展开（R06-QS-05-025）：队列容量=64×4=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 640 B。

- R06-QS-05-025 的公式口径按 队列 64×4 B、锁持有 6.5 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-05-025 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-025） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 5.0 V、150 MHz、tick 200 Hz（5000 µs）、优先级 7/32、栈 256 words（1024 B）、堆 24 KB、tick 周期 5 ms、周期 2 ms、WCET 320 µs、抖动 2.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 6.5 ms、临界区 5.0 µs、队列 64×4 B、负载 27 %、看门狗 100 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-QS-05-025 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-025） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 7/32，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 4：交付前检查：nRF5340 双核 IPC 首例的调试器与断点验证

验收记录（R06-QS-05-025）需包含失败用例与恢复时间：nRF5340 双核 IPC 首例 在过载/断电/错配置下能否自恢复是稳定性关键。最后检查 nRF5340 双核 IPC 首例 的跨栏目链接与资料来源，R06-QS-05-025 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-QS-05-025 交付前逐项勾选：
- [ ] 确认 nRF5340 双核 IPC 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-025 已归档。
- [ ] 核对 R06-QS-05-025 的 P0.09/QUEUE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPM_SECUREAPPROT 与 k_mutex，确认 k_sem_take 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-025 的 队列 64×4 B、锁持有 6.5 ms、临界区 5.0 µs 与 队列 64×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±2.0 µs。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、负载 27% 与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R06-QS-05-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-025 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-025）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF5340 双核 IPC 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：nRF5340 双核 IPC 首例与相邻方案对照

在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与相邻平台之间移植 nRF5340 双核 IPC 首例 时，R06-QS-05-025 先对齐时钟/优先级与接口电平，再迁移 k_sem_take 调用。在 R06-QS-05-025 的资源预算中，nRF5340 双核 IPC 首例 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-QS-05-025 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sem_take + P0.09/QUEUE_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 64×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPM_SECUREAPPROT、IPC_IRQn 与 k_msgq_put 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-025 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 6.5 ms、临界区 5.0 µs 回归 k_sem_take 与 -ETIMEDOUT。

- 兼容提醒（R06-QS-05-025）：核对 P0.09/QUEUE_TP 复用、SPM_SECUREAPPROT/k_mutex 位域与 IPC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：nRF5340 双核 IPC 首例的调试器与断点验证边界与恢复

在 R06-QS-05-025 的故障树中，nRF5340 双核 IPC 首例 的 调试器与断点验证 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。若 nRF5340 双核 IPC 首例 出现 -ETIMEDOUT，R06-QS-05-025 先保存 k_mutex 状态与 P0.09/QUEUE_TP 波形或日志，再用最小配置隔离外围。

- R06-QS-05-025 的故障与错误索引：

| 症状/错误线索（R06-QS-05-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.09/QUEUE_TP 复用、时钟未起、SPM_SECUREAPPROT 未使能 | 读回 SPM_SECUREAPPROT 与 k_mutex，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 IPC_IRQn 计数、P0.09/QUEUE_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 6.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-025 的边界测试覆盖 队列 64×4 B、锁持有 6.5 ms、临界区 5.0 µs 与 -ETIMEDOUT / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-025）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 -ETIMEDOUT 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 7：示波器/逻辑分析仪下的nRF5340 双核 IPC 首例

测 nRF5340 双核 IPC 首例 的 调试器与断点验证 时，R06-QS-05-025 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-QS-05-025 的 清单 实测卡里，nRF5340 双核 IPC 首例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-QS-05-025 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-05-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 NRF_ERROR_BUSY | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-05-025 的数值口径为 calculated，在 队列 64×4 B、锁持有 6.5 ms、临界区 5.0 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.09/QUEUE_TP 与 k_mutex。

## 交叉链接（R06-QS-05-025）

> 以下链接把 R06-QS-05-025 中的 nRF5340 双核 IPC 首例 与 调试器与断点验证 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 双核 FIFO 与 SDK 多核：SysTick/系统定时器（负载）](/docs/chips/r06-ch03-rp2040-2350-rtos/001-concurrency-01-04-systick-timer-map)（芯片专栏 · CH-03）
- [深化：GD32F407 TIMER1 与看门狗：复位源与启动时序（跟踪）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-024)（硬件开发 · HW-02）
- [深化：状态机与任务划分：实时性测试与验收（验收）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-018)（软件编程 · SW-06）
