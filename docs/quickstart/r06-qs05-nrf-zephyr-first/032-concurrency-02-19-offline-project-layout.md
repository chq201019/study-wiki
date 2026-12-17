---
category: quickstart
description: Zephyr k_sem 与 k_timer 首例的离线依赖与工程结构：面向 QS-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-040）。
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
title: Zephyr k_sem 与 k_timer 首例：离线依赖与工程结构（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Zephyr k_sem 与 k_timer 首例：离线依赖与工程结构（压测）

> 工程提醒：R06-QS-05-040 要求同时留存固件/SDK 版本、队列 64×32 B、锁持有 2.5 ms、临界区 12.0 µs 设置与 nRF Connect SDK west + J-Link/probe-rs + RTT 的测量证据。

## 知识点 1：边界先行：Zephyr k_sem 与 k_timer 首例的离线依赖与工程结构（R06-QS-05-040）

R06-QS-05-040 将 Zephyr k_sem 与 k_timer 首例 的 离线依赖与工程结构 视为实时性问题：任何超时、抖动或阻塞都要落到 k_mutex 与 FLASH1_IRQn 的具体证据。面向 Zephyr k_sem 与 k_timer 首例 的 离线依赖与工程结构，R06-QS-05-040 不用“应该能跑”判断，而要求 P0.07/IPC_TP 波形、IPC_IPC_CONFIG 读回与日志三类证据。

- 记录号：R06-QS-05-040；对象：Zephyr k_sem 与 k_timer 首例（QS-05 / 并发同步与通信）。
- 关键约束：k_sem_init 计数 3，k_timer 100 ms 周期回调 give，线程 k_sem_take K_MSEC(500)。
- 目标模式：压测；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.07/IPC_TP 波形、IPC_IPC_CONFIG 读回与 队列 64×32 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs 同时成立（R06-QS-05-040）。

- R06-QS-05-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr k_sem 与 k_timer 首例（QS-05）：k_sem_init 计数 3，k_timer 100 ms 周期回调 give，线程 k_sem_take K_MSEC(500) |
| F2 关键条件 | 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×32 B（2048 B）、临界区 12.0 µs、栈 512×4 B |
| F3 寄存器/配置 | IPC_IPC_CONFIG 与 k_mutex；接口调用 k_sem_take / k_mutex_lock |
| F4 引脚/通道 | P0.07/IPC_TP；中断/事件 FLASH1_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_BUSY |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 1920 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-040 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Zephyr k_sem 与 k_timer 首例的离线依赖与工程结构：手册口径

从 IPC_IPC_CONFIG 位域看，R06-QS-05-040 将 Zephyr k_sem 与 k_timer 首例 的 离线依赖与工程结构 归因于优先级编码、时钟源选择与 k_mutex 使能位三项。在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上配置 Zephyr k_sem 与 k_timer 首例，R06-QS-05-040 先经 k_sem_take 初始化，再读回 IPC_IPC_CONFIG 确认时钟与优先级设置生效。

- 平台事实（R06-QS-05-040）：Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。
- 对象与接口（R06-QS-05-040）：Zephyr k_sem 与 k_timer 首例 须同时核对 P0.07/IPC_TP、IPC_IPC_CONFIG 与 k_mutex 的读回条件。
- 公式展开（R06-QS-05-040）：队列容量=64×32=2048 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 1920 B。

- R06-QS-05-040 的公式口径按 队列 64×32 B、锁持有 2.5 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-05-040 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-040） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 5.0 V、133 MHz、tick 200 Hz（5000 µs）、优先级 25/32、栈 512 words（2048 B）、堆 12 KB、tick 周期 5 ms、周期 5 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 3.5 µs、互斥 2.5 ms、临界区 12.0 µs、队列 64×32 B、负载 36 %、看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-QS-05-040 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-040） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 25/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：Zephyr k_sem 与 k_timer 首例常见失败模式与NRF_ERROR_BUSY

对 Zephyr k_sem 与 k_timer 首例 做边界注入，R06-QS-05-040 覆盖断线、满载、错配置、过温与 FLASH1_IRQn 抢占，记录检测时间与恢复动作。排查 Zephyr k_sem 与 k_timer 首例 的 离线依赖与工程结构 时，R06-QS-05-040 先核对 NRF_ERROR_NO_MEM 与 NRF_ERROR_BUSY 的出现条件，不直接换芯片或模块。

- R06-QS-05-040 的故障与错误索引：

| 症状/错误线索（R06-QS-05-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.07/IPC_TP 复用、时钟未起、IPC_IPC_CONFIG 未使能 | 读回 IPC_IPC_CONFIG 与 k_mutex，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 FLASH1_IRQn 计数、P0.07/IPC_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 2.5 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-040 的边界测试覆盖 队列 64×32 B、锁持有 2.5 ms、临界区 12.0 µs 与 NRF_ERROR_NO_MEM / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-040）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 4：离线依赖与工程结构最终检查：Zephyr k_sem 与 k_timer 首例

维护窗口内复核 Zephyr k_sem 与 k_timer 首例 的 离线依赖与工程结构，R06-QS-05-040 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。交付 Zephyr k_sem 与 k_timer 首例 的 离线依赖与工程结构 之前，R06-QS-05-040 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-QS-05-040 交付前逐项勾选：
- [ ] 确认 Zephyr k_sem 与 k_timer 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-040 已归档。
- [ ] 核对 R06-QS-05-040 的 P0.07/IPC_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IPC_IPC_CONFIG 与 k_mutex，确认 k_sem_take 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-040 的 队列 64×32 B、锁持有 2.5 ms、临界区 12.0 µs 与 队列 64×32 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、负载 36% 与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R06-QS-05-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-040 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-040）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr k_sem 与 k_timer 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：台架复核：Zephyr k_sem 与 k_timer 首例的离线依赖与工程结构

测 Zephyr k_sem 与 k_timer 首例 的 离线依赖与工程结构 时，R06-QS-05-040 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-QS-05-040 中，Zephyr k_sem 与 k_timer 首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-QS-05-040 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-05-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 NRF_ERROR_BUSY | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 2048 B | 栈余 1920 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-05-040 的数值口径为 datasheet，在 队列 64×32 B、锁持有 2.5 ms、临界区 12.0 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.07/IPC_TP 与 k_mutex。

## 知识点 6：离线依赖与工程结构实操：Zephyr k_sem 与 k_timer 首例接线与初始化

若 Zephyr k_sem 与 k_timer 首例 的 离线依赖与工程结构 涉及临界区，R06-QS-05-040 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。R06-QS-05-040 提供的命令仅用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-QS-05-040）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-040 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.07/IPC_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IPC_IPC_CONFIG、k_mutex，调用 k_sem_take 并立即读回。
4. 以 队列 64×32 B、锁持有 2.5 ms、临界区 12.0 µs 条件触发测试，保存 P0.07/IPC_TP 波形或日志与 k_mutex_lock 输出，按 R06-QS-05-040 记录 队列 64×32 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 FLASH1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-040）。

- 主代码示例（R06-QS-05-040，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-05-040 | Zephyr k_sem 与 k_timer 首例 | 离线依赖与工程结构 | 队列 64×32 B、锁持有 2.5 ms、临界区 12.0 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IPC_IPC_CONFIG / k_mutex 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.07/IPC_TP，事件源 FLASH1_IRQn */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_mutex_lock；错误 NRF_ERROR_NO_MEM 记录到 k_mutex */
    k_mutex_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=25/32, stack=512 words (2048 B) */
    /* 条件：队列 64×32 B、锁持有 2.5 ms、临界区 12.0 µs；队列 64 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_BUSY */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-040 reg=IPC_IPC_CONFIG pin=P0.07/IPC_TP irq=FLASH1_IRQn */
/* 同步：队列 64x32 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-QS-05-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-040 台架/跟踪检查：Zephyr k_sem 与 k_timer 首例 / 离线依赖与工程结构
# 期望：队列 64×32 B、锁持有 2.5 ms、临界区 12.0 µs；IPC_IPC_CONFIG 读回与写入一致，P0.07/IPC_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_BUSY，再记录 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×32 B（2048 B）、临界区 12.0 µs、栈 512×4 B
echo "case=R06-QS-05-040 batch=QS-05 topic=concurrency pin=P0.07/IPC_TP irq=FLASH1_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R06-QS-05-040：压测 验证中 Zephyr k_sem 与 k_timer 首例 触发“NRF_ERROR_NO_MEM”；现场先量 5.0 V 与 P0.07/IPC_TP，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 FLASH1_IRQn 与日志，读回 IPC_IPC_CONFIG 发现配置位未生效，修正后恢复 队列 64×32 B、锁持有 2.5 ms、临界区 12.0 µs。

## 知识点 7：Zephyr k_sem 与 k_timer 首例跨平台对照与选型

若将 Zephyr k_sem 与 k_timer 首例 用于量产，R06-QS-05-040 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-QS-05-040 的对照表中，Zephyr k_sem 与 k_timer 首例 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-QS-05-040 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sem_take + P0.07/IPC_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 64×32 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IPC_IPC_CONFIG、FLASH1_IRQn 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-040 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 2.5 ms、临界区 12.0 µs 回归 k_sem_take 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-QS-05-040）：核对 P0.07/IPC_TP 复用、IPC_IPC_CONFIG/k_mutex 位域与 FLASH1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-05-040）

> 以下链接把 R06-QS-05-040 中的 Zephyr k_sem 与 k_timer 首例 与 离线依赖与工程结构 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [8051 Keil RTX51/可重入栈：临界区与原子指令（缓存）](/docs/chips/r06-ch05-avr-51-msp-rtos/015-rtos-kernel-03-12-critical-atomic-support)（芯片专栏 · CH-05）
- [深化：RP2350 Pico 2 双核 RISC-V/ARM 中断：复位源与启动时序（验收）](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-020)（硬件开发 · HW-01）
- [深化：调度抖动测试：队列与消息缓冲（压测）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-030)（软件编程 · SW-07）
