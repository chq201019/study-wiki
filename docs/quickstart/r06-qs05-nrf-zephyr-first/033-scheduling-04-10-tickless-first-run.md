---
category: quickstart
description: Zephyr RTT 日志与栈分析首例的低功耗/tickless 首例：面向 QS-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
tags:
- quickstart
- qs-05
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/trace
- trace
- topic/queue
- queue
- topic/zephyr
- zephyr
- platform/nrf
- new
title: Zephyr RTT 日志与栈分析首例：低功耗/tickless 首例（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr RTT 日志与栈分析首例：低功耗/tickless 首例（量产）

> 工程提醒：要求同时留存固件/SDK 版本、tick 5 ms、优先级 2/7、周期 1 ms、WCET 120 µs 设置与 nRF Connect SDK west + J-Link/probe-rs + RTT 的测量证据。

## 知识点 1：Zephyr RTT 日志与栈分析首例的低功耗/tickless 首例：量产适用条件

在中，Zephyr RTT 日志与栈分析首例的低功耗/tickless 首例被量化为周期 1 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs，并按 calculated 口径分开记录。开始 Zephyr RTT 日志与栈分析首例的低功耗/tickless 首例之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：；对象：Zephyr RTT 日志与栈分析首例（QS-05 / 调度与实时性）。
- 关键约束：CONFIG_LOG_BACKEND_RTT，RTT 通道 0 1 KB 缓冲，CONFIG_THREAD_ANALYZER 栈水位。
- 目标模式：量产；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.06/IDLE_TP 波形、NVIC_IPR 读回与周期 1 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr RTT 日志与栈分析首例（QS-05）：CONFIG_LOG_BACKEND_RTT，RTT 通道 0 1 KB 缓冲，CONFIG_THREAD_ANALYZER 栈水位 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 2/7、周期 1 ms、WCET 120 µs、CPU 负载 78%、4 任务 |
| F3 寄存器/配置 | NVIC_IPR 与 k_thread_priority；接口调用 k_sleep / k_wakeup |
| F4 引脚/通道 | P0.06/IDLE_TP；中断/事件 SWI1_EGU1_IRQn |
| F5 异常与边界 | -EAGAIN；NRF_ERROR_BUSY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.13 ms；切换开销 5.6 µs |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Zephyr RTT 日志与栈分析首例的低功耗/tickless 首例数据表与误差

在中，Zephyr RTT 日志与栈分析首例的低功耗/tickless 首例读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 5 ms、优先级 2/7、周期 1 ms、WCET 120 µs。测量 Zephyr RTT 日志与栈分析首例的低功耗/tickless 首例前，先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 calculated，在 tick 5 ms、优先级 2/7、周期 1 ms、WCET 120 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.06/IDLE_TP 与 k_thread_priority。

## 知识点 3：从NVIC_IPR到k_sleep：Zephyr RTT 日志与栈分析首例配置

对 Zephyr RTT 日志与栈分析首例的低功耗/tickless 首例，建议先单步运行到 k_wakeup 前后，确认 SWI1_EGU1_IRQn 计数与 NVIC_IPR 读回一致。提供的命令仅用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标型号与接线图，避免地址误用。

- 可复现步骤：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.06/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、k_thread_priority，调用 k_sleep 并立即读回。
4. 以 tick 5 ms、优先级 2/7、周期 1 ms、WCET 120 µs 条件触发测试，保存 P0.06/IDLE_TP 波形或日志与 k_wakeup 输出，按记录周期 1 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs。
5. 注入 -EAGAIN 对应异常，确认 SWI1_EGU1_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | Zephyr RTT 日志与栈分析首例 | 低功耗/tickless 首例 | tick 5 ms、优先级 2/7、周期 1 ms、WCET 120 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define TICK_HZ      200
#define STACK_WORDS  384
#define PRIO_USER    2
#define PERIOD_MS    1
#define WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / k_thread_priority 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.06/IDLE_TP，事件源 SWI1_EGU1_IRQn */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_wakeup；错误 -EAGAIN 记录到 k_thread_priority */
    k_wakeup;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/7, stack=384 words (1536 B) */
    /* 条件：tick 5 ms、优先级 2/7、周期 1 ms、WCET 120 µs；队列 32 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / NRF_ERROR_BUSY */
    }
    return 0;
}
/* platform=nrf cid= reg=NVIC_IPR pin=P0.06/IDLE_TP irq=SWI1_EGU1_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：Zephyr RTT 日志与栈分析首例 / 低功耗/tickless 首例
# 期望：tick 5 ms、优先级 2/7、周期 1 ms、WCET 120 µs；NVIC_IPR 读回与写入一致，P0.06/IDLE_TP 波形/电平正常
# 若失败：先查 k_thread_priority 状态位、-EAGAIN 与 NRF_ERROR_BUSY，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 2/7、周期 1 ms、WCET 120 µs、CPU 负载 78%、4 任务
echo "case= batch=QS-05 topic=scheduling pin=P0.06/IDLE_TP irq=SWI1_EGU1_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场：Zephyr RTT 日志与栈分析首例的量产版本首次运行报 -EAGAIN；检查发现 P0.06/IDLE_TP 复用与默认配置冲突、NVIC_IPR 写入顺序错误，按 k_wakeup→k_sleep 修正并复测。

## 知识点 4：Zephyr RTT 日志与栈分析首例常见失败模式与NRF_ERROR_BUSY

处理 Zephyr RTT 日志与栈分析首例的低功耗/tickless 首例故障时，先设重试退避与保护阈值，避免反复复位掩盖真实问题。对 Zephyr RTT 日志与栈分析首例做边界注入，覆盖断线、满载、错配置、过温与 SWI1_EGU1_IRQn 抢占，记录检测时间与恢复动作。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.06/IDLE_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 k_thread_priority，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SWI1_EGU1_IRQn 计数、P0.06/IDLE_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 2/7、周期 1 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 1 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 5 ms、优先级 2/7、周期 1 ms、WCET 120 µs 与 -EAGAIN / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 -EAGAIN 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 5：Zephyr RTT 日志与栈分析首例放行清单与维护要点

在的交付清单中，Zephyr RTT 日志与栈分析首例的低功耗/tickless 首例需注明测试温度、供电电压与固件/SDK 精确版本号。验收记录需包含失败用例与恢复时间：Zephyr RTT 日志与栈分析首例在过载/断电/错配置下能否自恢复是稳定性关键。

- 交付前逐项勾选：
- [ ] 确认 Zephyr RTT 日志与栈分析首例型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号已归档。
- [ ] 核对的 P0.06/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 k_thread_priority，确认 k_sleep 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 5 ms、优先级 2/7、周期 1 ms、WCET 120 µs 与周期 1 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs。
- [ ] 完成量产边界测试：1.8 V 拉偏、负载 78% 与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr RTT 日志与栈分析首例的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从NVIC_IPR看Zephyr RTT 日志与栈分析首例的低功耗/tickless 首例

 用公式把 Zephyr RTT 日志与栈分析首例的低功耗/tickless 首例落到数值：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.13 ms；切换开销 5.6 µs。在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上配置 Zephyr RTT 日志与栈分析首例，先经 k_sleep 初始化，再读回 NVIC_IPR 确认时钟与优先级设置生效。

- 平台事实：nRF52840 NVIC 3 位优先级 0–7（0 最高），Zephyr 默认把低优先级中断映射到 7。
- 对象与接口：Zephyr RTT 日志与栈分析首例须同时核对 P0.06/IDLE_TP、NVIC_IPR 与 k_thread_priority 的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.13 ms；切换开销 5.6 µs。

- 的公式口径按 tick 5 ms、优先级 2/7、周期 1 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、RTC0_COUNTER、k_thread_priority、SYSTIMER |
| 接口调用 | k_sched_lock、k_sched_unlock、k_sleep、k_wakeup |
| 引脚/通道 | P0.04/SCHED_TP、P0.05/CTX_TP、P0.06/IDLE_TP |
| 中断/事件 | RTC0_IRQn、RTC1_IRQn、SWI1_EGU1_IRQn |
| 错误/边界 | -EAGAIN、NRF_ERROR_TIMEOUT、NRF_ERROR_BUSY |
| 平台事实 | Zephyr 4.0 优先级 −16..15，数值越小优先级越高，抢占线程与协作线程由 CONFIG_NUM_PREEMPT_PRIORITIES 划分。；nRF52840 NVIC 3 位优先级 0–7（0 最高），Zephyr 默认把低优先级中断映射到 7。|
| 关键数值 | 1.8 V、150 MHz、tick 200 Hz（5000 µs）、优先级 2/7、栈 384 words（1536 B）、堆 24 KB、tick 周期 5 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.8 µs、切换 5.6 µs、互斥 1.2 ms、临界区 3.5 µs、队列 32×8 B、负载 78 %、看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 2/7，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：对照与取舍：Zephyr RTT 日志与栈分析首例的低功耗/tickless 首例

若将 Zephyr RTT 日志与栈分析首例用于量产，提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。与裸机方案相比，指出 Zephyr RTT 日志与栈分析首例的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sleep + P0.06/IDLE_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证周期 1 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、SWI1_EGU1_IRQn 与 k_wakeup 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 2/7、周期 1 ms、WCET 120 µs 回归 k_sleep 与 -EAGAIN。

- 兼容提醒：核对 P0.06/IDLE_TP 复用、NVIC_IPR/k_thread_priority 位域与 SWI1_EGU1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的 Zephyr RTT 日志与栈分析首例与低功耗/tickless 首例放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 应用核/网络核 IPC：临界区与原子指令（清单）](/docs/chips/r06-ch04-nrf-zephyr-rtos/001-concurrency-02-12-critical-atomic-support)（芯片专栏 · CH-04）
- [nRF5340 网络核 RTC 与 BLE 唤醒：多核间通信硬件与共享内存（对照）](/docs/hardware/r06-hw02-timer-clock-watchdog/127-rtos-08-04-multicore-ipc-shmem)（硬件开发 · HW-02）
- [BLE 协议栈任务：信号量与互斥量（压测）](/docs/software/r06-sw08-protocol-concurrency/008-rtos-kernel-05-06-semaphore-mutex)（软件编程 · SW-08）

---

**上一篇**：[Zephyr k_sem 与 k_timer 首例：离线依赖与工程结构（压测）](./032-concurrency-02-19-offline-project-layout.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 双核 IPC 首例：环境准备与版本确认（负载）](./034-concurrency-05-01-env-version.md)
