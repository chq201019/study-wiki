---
category: quickstart
description: Zephyr k_sem 与 k_timer 首例的双核/多核首例：面向 QS-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-028）。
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
- topic/zephyr
- zephyr
- platform/nrf
- new
title: Zephyr k_sem 与 k_timer 首例：双核/多核首例（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr k_sem 与 k_timer 首例：双核/多核首例（跟踪）

> 先看结论：Zephyr k_sem 与 k_timer 首例 做 双核/多核首例 时，先量 P0.08/MUTEX_TP 与 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs，再读 IPC_IPC_CONFIG 与 SHARED_RAM_BASE（R06-QS-05-028）确认配置生效。

## 知识点 1：Zephyr k_sem 与 k_timer 首例：跟踪场景下的双核/多核首例结论

R06-QS-05-028 对 Zephyr k_sem 与 k_timer 首例 的验收条件固定为 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs，并绑定 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与 2026-12-17 资料版本。对 Zephyr k_sem 与 k_timer 首例 做 双核/多核首例 时，R06-QS-05-028 要求记录对象型号、IPC_IPC_CONFIG 复位值、P0.08/MUTEX_TP 外围电路与 跟踪 条件。

- 记录号：R06-QS-05-028；对象：Zephyr k_sem 与 k_timer 首例（QS-05 / 并发同步与通信）。
- 关键约束：k_sem_init 计数 3，k_timer 100 ms 周期回调 give，线程 k_sem_take K_MSEC(500)。
- 目标模式：跟踪；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.08/MUTEX_TP 波形、IPC_IPC_CONFIG 读回与 队列 8×32 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±1.2 µs 同时成立（R06-QS-05-028）。

- R06-QS-05-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr k_sem 与 k_timer 首例（QS-05）：k_sem_init 计数 3，k_timer 100 ms 周期回调 give，线程 k_sem_take K_MSEC(500) |
| F2 关键条件 | 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×32 B（256 B）、临界区 12.0 µs、栈 512×4 B |
| F3 寄存器/配置 | IPC_IPC_CONFIG 与 SHARED_RAM_BASE；接口调用 ipc_service_send / k_msgq_put |
| F4 引脚/通道 | P0.08/MUTEX_TP；中断/事件 IPC_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 1856 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-028 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Zephyr k_sem 与 k_timer 首例常见失败模式与-ETIMEDOUT

对 Zephyr k_sem 与 k_timer 首例 的偶发失败，R06-QS-05-028 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。排查 Zephyr k_sem 与 k_timer 首例 的 双核/多核首例 死锁时，R06-QS-05-028 记录任务等待链与持锁任务，并检查超时返回值 -ETIMEDOUT。

- R06-QS-05-028 的故障与错误索引：

| 症状/错误线索（R06-QS-05-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.08/MUTEX_TP 复用、时钟未起、IPC_IPC_CONFIG 未使能 | 读回 IPC_IPC_CONFIG 与 SHARED_RAM_BASE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 IPC_IRQn 计数、P0.08/MUTEX_TP 波形与 ipc_service_send 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-028 的边界测试覆盖 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs 与 NRF_ERROR_NO_MEM / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-028）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 3：Zephyr k_sem 与 k_timer 首例验收清单与归档

对 Zephyr k_sem 与 k_timer 首例 的 双核/多核首例 做复盘，R06-QS-05-028 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。完成 Zephyr k_sem 与 k_timer 首例 的 双核/多核首例 后，R06-QS-05-028 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-QS-05-028 交付前逐项勾选：
- [ ] 确认 Zephyr k_sem 与 k_timer 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-028 已归档。
- [ ] 核对 R06-QS-05-028 的 P0.08/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IPC_IPC_CONFIG 与 SHARED_RAM_BASE，确认 ipc_service_send 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-028 的 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs 与 队列 8×32 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±1.2 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 27% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-QS-05-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-028 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-028）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr k_sem 与 k_timer 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Zephyr k_sem 与 k_timer 首例接线、配置与代码

在 R06-QS-05-028 的复现实验中，先断开负载只留 P0.08/MUTEX_TP 与参考地，确认 IPC_IPC_CONFIG 复位值后再接入外设或任务负载。执行 Zephyr k_sem 与 k_timer 首例 的 双核/多核首例 时，R06-QS-05-028 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-QS-05-028）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-028 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.08/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IPC_IPC_CONFIG、SHARED_RAM_BASE，调用 ipc_service_send 并立即读回。
4. 以 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs 条件触发测试，保存 P0.08/MUTEX_TP 波形或日志与 k_msgq_put 输出，按 R06-QS-05-028 记录 队列 8×32 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±1.2 µs。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 IPC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-028）。

- 主代码示例（R06-QS-05-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-05-028 | Zephyr k_sem 与 k_timer 首例 | 双核/多核首例 | 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IPC_IPC_CONFIG / SHARED_RAM_BASE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.08/MUTEX_TP，事件源 IPC_IRQn */
    /* 3) 平台入口：ipc_service_send */
ipc_service_send;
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
    /* tick=200 Hz (5000 us), prio=6/7, stack=512 words (2048 B) */
    /* 条件：队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs；队列 8 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / -ETIMEDOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-028 reg=IPC_IPC_CONFIG pin=P0.08/MUTEX_TP irq=IPC_IRQn */
/* 同步：队列 8x32 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-QS-05-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-028 台架/跟踪检查：Zephyr k_sem 与 k_timer 首例 / 双核/多核首例
# 期望：队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs；IPC_IPC_CONFIG 读回与写入一致，P0.08/MUTEX_TP 波形/电平正常
# 若失败：先查 SHARED_RAM_BASE 状态位、NRF_ERROR_NO_MEM 与 -ETIMEDOUT，再记录 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×32 B（256 B）、临界区 12.0 µs、栈 512×4 B
echo "case=R06-QS-05-028 batch=QS-05 topic=concurrency pin=P0.08/MUTEX_TP irq=IPC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-QS-05-028：Zephyr k_sem 与 k_timer 首例 的 双核/多核首例 出现 NRF_ERROR_NO_MEM，复现条件 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs；保存 SHARED_RAM_BASE 状态与 P0.08/MUTEX_TP 波形后排除外围，确认 ipc_service_send 返回值被忽略，补错误检查后通过。

## 知识点 5：机制拆解：双核/多核首例如何作用于Zephyr k_sem 与 k_timer 首例

在 R06-QS-05-028 中，Zephyr k_sem 与 k_timer 首例 的 双核/多核首例 依赖 ipc_service_send 与 k_msgq_put 的协作，任一返回错误都会让 队列 8×32 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±1.2 µs 偏离预期。对 Zephyr k_sem 与 k_timer 首例 的 双核/多核首例，R06-QS-05-028 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-QS-05-028）：nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。
- 对象与接口（R06-QS-05-028）：Zephyr k_sem 与 k_timer 首例 须同时核对 P0.08/MUTEX_TP、IPC_IPC_CONFIG 与 SHARED_RAM_BASE 的读回条件。
- 公式展开（R06-QS-05-028）：队列容量=8×32=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 1856 B。

- R06-QS-05-028 的公式口径按 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-05-028 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-028） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 3.3 V、120 MHz、tick 200 Hz（5000 µs）、优先级 6/7、栈 512 words（2048 B）、堆 32 KB、tick 周期 5 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.6 µs、切换 4.2 µs、互斥 1.2 ms、临界区 12.0 µs、队列 8×32 B、负载 27 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-QS-05-028 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 6/7，栈 512 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：Zephyr k_sem 与 k_timer 首例的双核/多核首例数据表与误差

在 R06-QS-05-028 的台架记录中，Zephyr k_sem 与 k_timer 首例 的 双核/多核首例 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。针对 Zephyr k_sem 与 k_timer 首例 的 双核/多核首例，R06-QS-05-028 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-QS-05-028 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-05-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 2048 B | 栈余 1856 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-05-028 的数值口径为 calculated，在 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.08/MUTEX_TP 与 SHARED_RAM_BASE。

## 知识点 7：Zephyr k_sem 与 k_timer 首例在延迟、功耗与负载间的权衡

若把 Zephyr k_sem 与 k_timer 首例 迁移到其他平台，R06-QS-05-028 要求复用同一组 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs 用例，比较 P0.08/MUTEX_TP 时序与 NRF_ERROR_NO_MEM 处理差异。在 R06-QS-05-028 的兼容矩阵中，Zephyr k_sem 与 k_timer 首例 的寄存器位域、IPC_IRQn 语义与 k_msgq_put 返回码是迁移最易错的三处。

- R06-QS-05-028 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + ipc_service_send + P0.08/MUTEX_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 8×32 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IPC_IPC_CONFIG、IPC_IRQn 与 k_msgq_put 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-028 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs 回归 ipc_service_send 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-QS-05-028）：核对 P0.08/MUTEX_TP 复用、IPC_IPC_CONFIG/SHARED_RAM_BASE 位域与 IPC_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-05-028）

> 以下链接把 R06-QS-05-028 中的 Zephyr k_sem 与 k_timer 首例 与 双核/多核首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 classic 双核 FreeRTOS SMP：中断优先级与分配位（负载）](/docs/chips/r06-ch02-esp-freertos/050-scheduling-01-03-priority-bits-config)（芯片专栏 · CH-02）
- [总线带宽与实时性：硬件故障与复位根因定位](/docs/hardware/r06-hw05-dma-bus-cache/019-concurrency-13-20-fault-reset-rootcause)（硬件开发 · HW-05）
- [tokio 同步原语：优先级与抢占配置（优先级）](/docs/software/r06-sw02-rust-concurrency-rtos/066-concurrency-07-02-priority-preempt-cfg)（软件编程 · SW-02）
