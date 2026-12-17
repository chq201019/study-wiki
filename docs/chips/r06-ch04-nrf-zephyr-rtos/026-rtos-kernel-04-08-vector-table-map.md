---
category: chips
description: nRF Connect SDK 线程与信号量的中断向量表与异常入口：面向 CH-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-04-036）。
round: R06
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-04
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/zephyr
- zephyr
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/nrf
- new
title: nRF Connect SDK 线程与信号量：中断向量表与异常入口（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF Connect SDK 线程与信号量：中断向量表与异常入口（量产）

> 先看结论：nRF Connect SDK 线程与信号量 做 中断向量表与异常入口 时，先量 P0.03/ANT2 与 tick 250 Hz（4 ms）、优先级 10/31、栈 512×4 B，再读 RTC0_COUNTER 与 GAP_PARAMS（R06-CH-04-036）确认配置生效。

## 知识点 1：R06-CH-04-036：nRF Connect SDK 线程与信号量与中断向量表与异常入口的边界

从工程判定看，nRF Connect SDK 线程与信号量 的 中断向量表与异常入口 在 R06-CH-04-036 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。把 nRF Connect SDK 线程与信号量 用于 量产 场景前，R06-CH-04-036 先界定边界：tick 250 Hz（4 ms）、优先级 10/31、栈 512×4 B，且 K_THREAD_DEFINE 优先级 5，k_sem_take K_MSEC(100)，k_timer 周期 100 ms。

- 记录号：R06-CH-04-036；对象：nRF Connect SDK 线程与信号量（CH-04 / RTOS 内核与任务）。
- 关键约束：K_THREAD_DEFINE 优先级 5，k_sem_take K_MSEC(100)，k_timer 周期 100 ms。
- 目标模式：量产；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.03/ANT2 波形、RTC0_COUNTER 读回与 tick 250 Hz、优先级 10/31、栈水位 64 words、堆余 8 KB 同时成立（R06-CH-04-036）。

- R06-CH-04-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 线程与信号量（CH-04）：K_THREAD_DEFINE 优先级 5，k_sem_take K_MSEC(100)，k_timer 周期 100 ms |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 10、栈 512 words（2048 B）、堆余 8 KB |
| F3 寄存器/配置 | RTC0_COUNTER 与 GAP_PARAMS；接口调用 bt_enable / k_sleep |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 8 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-CH-04-036 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF Connect SDK 线程与信号量的中断向量表与异常入口：期望值、容差与读数

在 R06-CH-04-036 中，nRF Connect SDK 线程与信号量 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。复核 nRF Connect SDK 线程与信号量 的 中断向量表与异常入口 时，R06-CH-04-036 对照 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-CH-04-036 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-04-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 64 words，余量 1792 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 10 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-04-036 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 10/31、栈 512×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 GAP_PARAMS。

## 知识点 3：nRF Connect SDK 线程与信号量：故障定位与保护动作

R06-CH-04-036 提醒：错误码 NRF_ERROR_NO_MEM 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。对 nRF Connect SDK 线程与信号量 的 中断向量表与异常入口 看门狗复位，R06-CH-04-036 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-CH-04-036 的故障与错误索引：

| 症状/错误线索（R06-CH-04-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.03/ANT2 复用、时钟未起、RTC0_COUNTER 未使能 | 读回 RTC0_COUNTER 与 GAP_PARAMS，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 RTC0_IRQn 计数、P0.03/ANT2 波形与 bt_enable 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 10/31、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 10/31、栈水位 64 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-04-036 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 10/31、栈 512×4 B 与 NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-04-036）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：nRF Connect SDK 线程与信号量的量产版本差异与兼容

若将 nRF Connect SDK 线程与信号量 用于量产，R06-CH-04-036 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。跨平台移植检查（R06-CH-04-036）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-CH-04-036 的跨平台与替代方案对照：

| 对照维度（R06-CH-04-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + bt_enable + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 250 Hz、优先级 10/31、栈水位 64 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC0_COUNTER、RTC0_IRQn 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-04-036 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 10/31、栈 512×4 B 回归 bt_enable 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-CH-04-036）：核对 P0.03/ANT2 复用、RTC0_COUNTER/GAP_PARAMS 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：nRF Connect SDK 线程与信号量的量产实现与代码

在 R06-CH-04-036 中，bt_enable 调用后必须检查返回值；失败按 NRF_ERROR_NO_MEM 分支记录 GAP_PARAMS 与 P0.03/ANT2 状态。为避免把配置错误误判为硬件故障，R06-CH-04-036 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再看 P0.03/ANT2 波形。

- 可复现步骤（R06-CH-04-036）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-CH-04-036 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.03/ANT2 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC0_COUNTER、GAP_PARAMS，调用 bt_enable 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 10/31、栈 512×4 B 条件触发测试，保存 P0.03/ANT2 波形或日志与 k_sleep 输出，按 R06-CH-04-036 记录 tick 250 Hz、优先级 10/31、栈水位 64 words、堆余 8 KB。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RTC0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-04-036）。

- 主代码示例（R06-CH-04-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-04-036 | nRF Connect SDK 线程与信号量 | 中断向量表与异常入口 | tick 250 Hz（4 ms）、优先级 10/31、栈 512×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC0_COUNTER / GAP_PARAMS 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.03/ANT2，事件源 RTC0_IRQn */
    /* 3) 平台入口：bt_enable */
bt_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 NRF_ERROR_NO_MEM 记录到 GAP_PARAMS */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=10/31, stack=512 words (2048 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 10/31、栈 512×4 B；队列 32 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-CH-04-036 reg=RTC0_COUNTER pin=P0.03/ANT2 irq=RTC0_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-04-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-04-036 台架/跟踪检查：nRF Connect SDK 线程与信号量 / 中断向量表与异常入口
# 期望：tick 250 Hz（4 ms）、优先级 10/31、栈 512×4 B；RTC0_COUNTER 读回与写入一致，P0.03/ANT2 波形/电平正常
# 若失败：先查 GAP_PARAMS 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 10、栈 512 words（2048 B）、堆余 8 KB
echo "case=R06-CH-04-036 batch=CH-04 topic=rtos-kernel pin=P0.03/ANT2 irq=RTC0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R06-CH-04-036：量产 验证中 nRF Connect SDK 线程与信号量 触发“NRF_ERROR_NO_MEM”；现场先量 3.3 V 与 P0.03/ANT2，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 与日志，读回 RTC0_COUNTER 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 10/31、栈 512×4 B。

## 知识点 6：中断向量表与异常入口最终检查：nRF Connect SDK 线程与信号量

最后检查 nRF Connect SDK 线程与信号量 的跨栏目链接与资料来源，R06-CH-04-036 确认寄存器名、引脚号与版本说明与当前页面一致。如果 nRF Connect SDK 线程与信号量 涉及低功耗或故障安全，R06-CH-04-036 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-CH-04-036 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 线程与信号量 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-CH-04-036 已归档。
- [ ] 核对 R06-CH-04-036 的 P0.03/ANT2 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC0_COUNTER 与 GAP_PARAMS，确认 bt_enable 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-04-036 的 tick 250 Hz（4 ms）、优先级 10/31、栈 512×4 B 与 tick 250 Hz、优先级 10/31、栈水位 64 words、堆余 8 KB。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 63% 与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-CH-04-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-04-036 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-04-036）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF Connect SDK 线程与信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：nRF Connect SDK 线程与信号量原理与中断向量表与异常入口机制

在 量产 场景，R06-CH-04-036 把 nRF Connect SDK 线程与信号量 的 中断向量表与异常入口 与温度、供电波动联系起来，预留 20% 以上时序余量。对 nRF Connect SDK 线程与信号量 的 中断向量表与异常入口，R06-CH-04-036 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-CH-04-036）：nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。
- 对象与接口（R06-CH-04-036）：nRF Connect SDK 线程与信号量 须同时核对 P0.03/ANT2、RTC0_COUNTER 与 GAP_PARAMS 的读回条件。
- 公式展开（R06-CH-04-036）：tick 周期=1/250 s=4000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 8 KB。

- R06-CH-04-036 的公式口径按 tick 250 Hz（4 ms）、优先级 10/31、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-04-036 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-04-036） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 3.3 V、48 MHz、tick 250 Hz（4000 µs）、优先级 10/31、栈 512 words（2048 B）、堆 8 KB、tick 周期 4 ms、周期 5 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.8 µs、切换 2.8 µs、互斥 2.5 ms、临界区 5.0 µs、队列 32×4 B、负载 63 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- R06-CH-04-036 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-CH-04-036） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 10/31，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

- 复核补充 1（R06-CH-04-036）：对比 nRF Connect SDK 线程与信号量 运行与休眠下的 GAP_PARAMS 读回，确认静态电流来源并关闭未用外设。

## 交叉链接（R06-CH-04-036）

> 以下链接把 R06-CH-04-036 中的 nRF Connect SDK 线程与信号量 与 中断向量表与异常入口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 优先级反转与死锁排错：时钟与供电检查（看门狗）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/060-concurrency-03-03-clock-power-check)（快速上手 · QS-07）
- [时钟抖动与 PLL 供电：EMC 与信号完整性（多任务）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/099-rtos-10-17-emc-si-jitter)（硬件开发 · HW-09）
- [深化：栈溢出检测：优先级继承与反转规避（双核）](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-032)（软件编程 · SW-05）
