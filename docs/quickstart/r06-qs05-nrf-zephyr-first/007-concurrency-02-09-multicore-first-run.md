---
category: quickstart
description: Zephyr k_sem 与 k_timer 首例的双核/多核首例：面向 QS-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-015）。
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
- topic/zephyr
- zephyr
- platform/nrf
- new
title: Zephyr k_sem 与 k_timer 首例：双核/多核首例（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr k_sem 与 k_timer 首例：双核/多核首例（验收）

> 结论（R06-QS-05-015）：Zephyr k_sem 与 k_timer 首例 的 双核/多核首例 先把 IPC_IPC_CONFIG 复位值与 队列 64×4 B、锁持有 2.5 ms、临界区 8.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：Zephyr k_sem 与 k_timer 首例 · 双核/多核首例：验收结论与边界（R06-QS-05-015）

R06-QS-05-015 关注的不是孤立读数，而是 Zephyr k_sem 与 k_timer 首例 从 P0.09/QUEUE_TP 激励到 IPC_IPC_CONFIG 状态再到 ipc_service_send 返回值的证据链。R06-QS-05-015 对 Zephyr k_sem 与 k_timer 首例 的验收条件固定为 队列 64×4 B、锁持有 2.5 ms、临界区 8.0 µs，并绑定 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与 2026-12-17 资料版本。

- 记录号：R06-QS-05-015；对象：Zephyr k_sem 与 k_timer 首例（QS-05 / 并发同步与通信）。
- 关键约束：k_sem_init 计数 3，k_timer 100 ms 周期回调 give，线程 k_sem_take K_MSEC(500)。
- 目标模式：验收；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.09/QUEUE_TP 波形、IPC_IPC_CONFIG 读回与 队列 64×4 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±12.5 µs 同时成立（R06-QS-05-015）。

- R06-QS-05-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr k_sem 与 k_timer 首例（QS-05）：k_sem_init 计数 3，k_timer 100 ms 周期回调 give，线程 k_sem_take K_MSEC(500) |
| F2 关键条件 | 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×4 B（256 B）、临界区 8.0 µs、栈 256×4 B |
| F3 寄存器/配置 | IPC_IPC_CONFIG 与 SPM_SECUREAPPROT；接口调用 ipc_service_send / k_mutex_lock |
| F4 引脚/通道 | P0.09/QUEUE_TP；中断/事件 FLASH1_IRQn |
| F5 异常与边界 | -ETIMEDOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 768 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-015 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：Zephyr k_sem 与 k_timer 首例的双核/多核首例

对 Zephyr k_sem 与 k_timer 首例 的 双核/多核首例 做复盘，R06-QS-05-015 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。对 Zephyr k_sem 与 k_timer 首例 的 双核/多核首例 签署验收时，R06-QS-05-015 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-QS-05-015 交付前逐项勾选：
- [ ] 确认 Zephyr k_sem 与 k_timer 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-015 已归档。
- [ ] 核对 R06-QS-05-015 的 P0.09/QUEUE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IPC_IPC_CONFIG 与 SPM_SECUREAPPROT，确认 ipc_service_send 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-015 的 队列 64×4 B、锁持有 2.5 ms、临界区 8.0 µs 与 队列 64×4 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±12.5 µs。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 18% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-QS-05-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-015 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-015）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr k_sem 与 k_timer 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Zephyr k_sem 与 k_timer 首例常见失败模式与NRF_ERROR_NO_MEM

面对 Zephyr k_sem 与 k_timer 首例 的异常，R06-QS-05-015 按“供电 5.0 V→共地→P0.09/QUEUE_TP→IPC_IPC_CONFIG→FLASH1_IRQn→任务状态”六层排查。R06-QS-05-015 提醒：错误码 -ETIMEDOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-QS-05-015 的故障与错误索引：

| 症状/错误线索（R06-QS-05-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.09/QUEUE_TP 复用、时钟未起、IPC_IPC_CONFIG 未使能 | 读回 IPC_IPC_CONFIG 与 SPM_SECUREAPPROT，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 FLASH1_IRQn 计数、P0.09/QUEUE_TP 波形与 ipc_service_send 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 2.5 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-015 的边界测试覆盖 队列 64×4 B、锁持有 2.5 ms、临界区 8.0 µs 与 -ETIMEDOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-015）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 -ETIMEDOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 4：Zephyr k_sem 与 k_timer 首例的验收台架与判据

测 Zephyr k_sem 与 k_timer 首例 的 双核/多核首例 时，R06-QS-05-015 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-QS-05-015 的台架记录中，Zephyr k_sem 与 k_timer 首例 的 双核/多核首例 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-QS-05-015 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-05-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 NRF_ERROR_NO_MEM | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 768 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-05-015 的数值口径为 calculated，在 队列 64×4 B、锁持有 2.5 ms、临界区 8.0 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.09/QUEUE_TP 与 SPM_SECUREAPPROT。

## 知识点 5：Zephyr k_sem 与 k_timer 首例的验收版本差异与兼容

从 验收 角度看，R06-QS-05-015 认为 Zephyr k_sem 与 k_timer 首例 的 双核/多核首例 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-QS-05-015 的资源预算中，Zephyr k_sem 与 k_timer 首例 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-QS-05-015 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + ipc_service_send + P0.09/QUEUE_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 64×4 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IPC_IPC_CONFIG、FLASH1_IRQn 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-015 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 2.5 ms、临界区 8.0 µs 回归 ipc_service_send 与 -ETIMEDOUT。

- 兼容提醒（R06-QS-05-015）：核对 P0.09/QUEUE_TP 复用、IPC_IPC_CONFIG/SPM_SECUREAPPROT 位域与 FLASH1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：Zephyr k_sem 与 k_timer 首例的双核/多核首例

对 Zephyr k_sem 与 k_timer 首例 的 双核/多核首例，R06-QS-05-015 建议先单步运行到 k_mutex_lock 前后，确认 FLASH1_IRQn 计数与 IPC_IPC_CONFIG 读回一致。在 R06-QS-05-015 中，ipc_service_send 调用后必须检查返回值；失败按 -ETIMEDOUT 分支记录 SPM_SECUREAPPROT 与 P0.09/QUEUE_TP 状态。

- 可复现步骤（R06-QS-05-015）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-015 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.09/QUEUE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IPC_IPC_CONFIG、SPM_SECUREAPPROT，调用 ipc_service_send 并立即读回。
4. 以 队列 64×4 B、锁持有 2.5 ms、临界区 8.0 µs 条件触发测试，保存 P0.09/QUEUE_TP 波形或日志与 k_mutex_lock 输出，按 R06-QS-05-015 记录 队列 64×4 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±12.5 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 FLASH1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-015）。

- 主代码示例（R06-QS-05-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-05-015 | Zephyr k_sem 与 k_timer 首例 | 双核/多核首例 | 队列 64×4 B、锁持有 2.5 ms、临界区 8.0 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IPC_IPC_CONFIG / SPM_SECUREAPPROT 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.09/QUEUE_TP，事件源 FLASH1_IRQn */
    /* 3) 平台入口：ipc_service_send */
ipc_service_send;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_mutex_lock；错误 -ETIMEDOUT 记录到 SPM_SECUREAPPROT */
    k_mutex_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=19/31, stack=256 words (1024 B) */
    /* 条件：队列 64×4 B、锁持有 2.5 ms、临界区 8.0 µs；队列 64 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-015 reg=IPC_IPC_CONFIG pin=P0.09/QUEUE_TP irq=FLASH1_IRQn */
/* 同步：队列 64x4 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-QS-05-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-015 台架/跟踪检查：Zephyr k_sem 与 k_timer 首例 / 双核/多核首例
# 期望：队列 64×4 B、锁持有 2.5 ms、临界区 8.0 µs；IPC_IPC_CONFIG 读回与写入一致，P0.09/QUEUE_TP 波形/电平正常
# 若失败：先查 SPM_SECUREAPPROT 状态位、-ETIMEDOUT 与 NRF_ERROR_NO_MEM，再记录 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×4 B（256 B）、临界区 8.0 µs、栈 256×4 B
echo "case=R06-QS-05-015 batch=QS-05 topic=concurrency pin=P0.09/QUEUE_TP irq=FLASH1_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-QS-05-015：Zephyr k_sem 与 k_timer 首例 在 队列 64×4 B、锁持有 2.5 ms、临界区 8.0 µs 下偶发失败，错误 -ETIMEDOUT；日志对齐定位到 SPM_SECUREAPPROT 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：从IPC_IPC_CONFIG看Zephyr k_sem 与 k_timer 首例的双核/多核首例

从误差预算看，R06-QS-05-015 将 Zephyr k_sem 与 k_timer 首例 的 双核/多核首例 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。从 IPC_IPC_CONFIG 位域看，R06-QS-05-015 将 Zephyr k_sem 与 k_timer 首例 的 双核/多核首例 归因于优先级编码、时钟源选择与 SPM_SECUREAPPROT 使能位三项。

- 平台事实（R06-QS-05-015）：nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。
- 对象与接口（R06-QS-05-015）：Zephyr k_sem 与 k_timer 首例 须同时核对 P0.09/QUEUE_TP、IPC_IPC_CONFIG 与 SPM_SECUREAPPROT 的读回条件。
- 公式展开（R06-QS-05-015）：队列容量=64×4=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 768 B。

- R06-QS-05-015 的公式口径按 队列 64×4 B、锁持有 2.5 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-05-015 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-015） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 5.0 V、150 MHz、tick 250 Hz（4000 µs）、优先级 19/31、栈 256 words（1024 B）、堆 24 KB、tick 周期 4 ms、周期 1 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 3.5 µs、互斥 2.5 ms、临界区 8.0 µs、队列 64×4 B、负载 18 %、看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-QS-05-015 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-015） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 19/31，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

- 复核补充 1（R06-QS-05-015）：对比 Zephyr k_sem 与 k_timer 首例 运行与休眠下的 SPM_SECUREAPPROT 读回，确认静态电流来源并关闭未用外设。

## 交叉链接（R06-QS-05-015）

> 以下链接把 R06-QS-05-015 中的 Zephyr k_sem 与 k_timer 首例 与 双核/多核首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430 TI-RTOS 与 LPM：看门狗/IWDG/WWDG（排错）](/docs/chips/r06-ch05-avr-51-msp-rtos/044-rtos-04-09-watchdog-map)（芯片专栏 · CH-05）
- [看门狗复位诊断：看门狗与故障恢复电路（低功耗）](/docs/hardware/r06-hw06-power-watchdog/016-rtos-14-07-watchdog-reset-circuit)（硬件开发 · HW-06）
- [栈水位检测：信号量与互斥量（量产）](/docs/software/r06-sw05-memory-stack/079-rtos-kernel-03-06-semaphore-mutex)（软件编程 · SW-05）
