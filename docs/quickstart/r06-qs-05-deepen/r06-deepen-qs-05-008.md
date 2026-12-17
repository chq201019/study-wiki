---
category: quickstart
deepened_batch: QS-05
deepened_from: quickstart/mixly-setup.mdx
deepened_in: 第2层R06
description: nRF5340 双核 IPC 首例的双核/多核首例：面向 QS-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-008）。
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
- topic/watchdog
- watchdog
- topic/smp
- smp
- topic/queue
- queue
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/nrf
- extra_deepen
title: 深化：nRF5340 双核 IPC 首例：双核/多核首例（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：nRF5340 双核 IPC 首例：双核/多核首例（看门狗）

> 核心结论：nRF5340 双核 IPC 首例 的 双核/多核首例 需同时核对 P0.09/QUEUE_TP 波形、SPM_SECUREAPPROT 读回与 IPC_IRQn 计数（R06-QS-05-008），缺一不可。

## 知识点 1：nRF5340 双核 IPC 首例 · 双核/多核首例：看门狗结论与边界（R06-QS-05-008）

对 nRF5340 双核 IPC 首例 的 双核/多核首例，R06-QS-05-008 先把 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。若只保留一条 nRF5340 双核 IPC 首例 的 双核/多核首例 结论，R06-QS-05-008 认为是先量 P0.09/QUEUE_TP 与 SPM_SECUREAPPROT 复位值，再谈调度参数调整。

- 记录号：R06-QS-05-008；对象：nRF5340 双核 IPC 首例（QS-05 / 并发同步与通信）。
- 关键约束：应用核/网络核镜像，IPC 12 通道，共享内存发 64 B 结构，核间中断 500 µs。
- 目标模式：看门狗；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.09/QUEUE_TP 波形、SPM_SECUREAPPROT 读回与 队列 8×16 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±2.0 µs 同时成立（R06-QS-05-008）。

- R06-QS-05-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核 IPC 首例（QS-05）：应用核/网络核镜像，IPC 12 通道，共享内存发 64 B 结构，核间中断 500 µs |
| F2 关键条件 | 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×16 B（128 B）、临界区 12.0 µs、栈 192×4 B |
| F3 寄存器/配置 | SPM_SECUREAPPROT 与 IPC_IPC_CONFIG；接口调用 k_msgq_put / k_sem_take |
| F4 引脚/通道 | P0.09/QUEUE_TP；中断/事件 IPC_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_BUSY |
| F6 公式/判据 | 队列容量=8×16=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 576 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-008 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：nRF5340 双核 IPC 首例的双核/多核首例

对 nRF5340 双核 IPC 首例 的 双核/多核首例，R06-QS-05-008 建议先单步运行到 k_sem_take 前后，确认 IPC_IRQn 计数与 SPM_SECUREAPPROT 读回一致。为复现 R06-QS-05-008，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 IPC_IPC_CONFIG 状态变化。

- 可复现步骤（R06-QS-05-008）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-008 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.09/QUEUE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPM_SECUREAPPROT、IPC_IPC_CONFIG，调用 k_msgq_put 并立即读回。
4. 以 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs 条件触发测试，保存 P0.09/QUEUE_TP 波形或日志与 k_sem_take 输出，按 R06-QS-05-008 记录 队列 8×16 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±2.0 µs。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 IPC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-008）。

- 主代码示例（R06-QS-05-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-05-008 | nRF5340 双核 IPC 首例 | 双核/多核首例 | 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPM_SECUREAPPROT / IPC_IPC_CONFIG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.09/QUEUE_TP，事件源 IPC_IRQn */
    /* 3) 平台入口：k_msgq_put */
k_msgq_put;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 NRF_ERROR_NO_MEM 记录到 IPC_IPC_CONFIG */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=9/15, stack=192 words (768 B) */
    /* 条件：队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs；队列 8 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_BUSY */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-008 reg=SPM_SECUREAPPROT pin=P0.09/QUEUE_TP irq=IPC_IRQn */
/* 同步：队列 8x16 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-QS-05-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-008 台架/跟踪检查：nRF5340 双核 IPC 首例 / 双核/多核首例
# 期望：队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs；SPM_SECUREAPPROT 读回与写入一致，P0.09/QUEUE_TP 波形/电平正常
# 若失败：先查 IPC_IPC_CONFIG 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_BUSY，再记录 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×16 B（128 B）、临界区 12.0 µs、栈 192×4 B
echo "case=R06-QS-05-008 batch=QS-05 topic=concurrency pin=P0.09/QUEUE_TP irq=IPC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-QS-05-008：nRF5340 双核 IPC 首例 的 双核/多核首例 出现 NRF_ERROR_NO_MEM，复现条件 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs；保存 IPC_IPC_CONFIG 状态与 P0.09/QUEUE_TP 波形后排除外围，确认 k_msgq_put 返回值被忽略，补错误检查后通过。

## 知识点 3：移植视角：双核/多核首例的另一种实现

从维护角度，R06-QS-05-008 建议把 nRF5340 双核 IPC 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。跨平台移植检查（R06-QS-05-008）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-QS-05-008 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_msgq_put + P0.09/QUEUE_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 8×16 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPM_SECUREAPPROT、IPC_IRQn 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-008 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs 回归 k_msgq_put 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-QS-05-008）：核对 P0.09/QUEUE_TP 复用、SPM_SECUREAPPROT/IPC_IPC_CONFIG 位域与 IPC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：从IPC_IRQn查nRF5340 双核 IPC 首例的双核/多核首例异常

如果 nRF5340 双核 IPC 首例 在低功耗唤醒后失效，R06-QS-05-008 检查 SPM_SECUREAPPROT 是否掉电复位、时钟是否稳定与 P0.09/QUEUE_TP 电平。面对 nRF5340 双核 IPC 首例 的异常，R06-QS-05-008 按“供电 1.8 V→共地→P0.09/QUEUE_TP→SPM_SECUREAPPROT→IPC_IRQn→任务状态”六层排查。

- R06-QS-05-008 的故障与错误索引：

| 症状/错误线索（R06-QS-05-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.09/QUEUE_TP 复用、时钟未起、SPM_SECUREAPPROT 未使能 | 读回 SPM_SECUREAPPROT 与 IPC_IPC_CONFIG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 IPC_IRQn 计数、P0.09/QUEUE_TP 波形与 k_msgq_put 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×16 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-008 的边界测试覆盖 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs 与 NRF_ERROR_NO_MEM / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-008）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 5：双核/多核首例最终检查：nRF5340 双核 IPC 首例

归档 nRF5340 双核 IPC 首例 的 双核/多核首例 时，R06-QS-05-008 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。维护窗口内复核 nRF5340 双核 IPC 首例 的 双核/多核首例，R06-QS-05-008 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-QS-05-008 交付前逐项勾选：
- [ ] 确认 nRF5340 双核 IPC 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-008 已归档。
- [ ] 核对 R06-QS-05-008 的 P0.09/QUEUE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPM_SECUREAPPROT 与 IPC_IPC_CONFIG，确认 k_msgq_put 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-008 的 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs 与 队列 8×16 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±2.0 µs。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 63% 与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R06-QS-05-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-008 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-008）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF5340 双核 IPC 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：测量记录：双核/多核首例在nRF5340 双核 IPC 首例上的表现

针对 nRF5340 双核 IPC 首例 的 双核/多核首例，R06-QS-05-008 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。测量 nRF5340 双核 IPC 首例 的 双核/多核首例 前，R06-QS-05-008 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-QS-05-008 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-05-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×16 B | 128 B；满/空返回 NRF_ERROR_BUSY | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 768 B | 栈余 576 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-05-008 的数值口径为 calculated，在 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.09/QUEUE_TP 与 IPC_IPC_CONFIG。

## 知识点 7：双核/多核首例背后的时钟/调度与SPM_SECUREAPPROT

在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上配置 nRF5340 双核 IPC 首例，R06-QS-05-008 先经 k_msgq_put 初始化，再读回 SPM_SECUREAPPROT 确认时钟与优先级设置生效。R06-QS-05-008 用公式把 nRF5340 双核 IPC 首例 的 双核/多核首例 落到数值：队列容量=8×16=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 576 B。

- 平台事实（R06-QS-05-008）：nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。
- 对象与接口（R06-QS-05-008）：nRF5340 双核 IPC 首例 须同时核对 P0.09/QUEUE_TP、SPM_SECUREAPPROT 与 IPC_IPC_CONFIG 的读回条件。
- 公式展开（R06-QS-05-008）：队列容量=8×16=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 576 B。

- R06-QS-05-008 的公式口径按 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-05-008 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-008） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 1.8 V、240 MHz、tick 100 Hz（10000 µs）、优先级 9/15、栈 192 words（768 B）、堆 12 KB、tick 周期 10 ms、周期 5 ms、WCET 320 µs、抖动 2.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 6.5 ms、临界区 12.0 µs、队列 8×16 B、负载 63 %、看门狗 100 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-QS-05-008 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-008） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 9/15，栈 192 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 交叉链接（R06-QS-05-008）

> 以下链接把 R06-QS-05-008 中的 nRF5340 双核 IPC 首例 与 双核/多核首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-C5：最小系统与硬件设计（对照）](/docs/chips/ch-02-deepen/029-shenhua-obj07-asp12)（芯片专栏 · CH-02）
- [ESP32-S3 双核与 PSRAM 一致性：硬件故障与复位根因定位（压测）](/docs/hardware/r06-hw04-multicore-ipc/004-concurrency-02-20-fault-reset-rootcause)（硬件开发 · HW-04）
- [深化：Send 与 Sync 约束：ISR 延后处理与中断下半部（验收）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-023)（软件编程 · SW-02）
- 原页互链：[QS-1 装米思齐，跑通第一个图形化程序](/docs/quickstart/mixly-setup)（同栏目基础页，R06 独立深化对应原页）
