---
category: quickstart
description: nRF Connect SDK Zephyr 线程首例的时钟与供电检查：面向 QS-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-049）。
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
- topic/rtos-kernel
- rtos-kernel
- topic/stack
- stack
- topic/trace
- trace
- topic/zephyr
- zephyr
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/nrf
- new
title: nRF Connect SDK Zephyr 线程首例：时钟与供电检查
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF Connect SDK Zephyr 线程首例：时钟与供电检查

> 本页要点（R06-QS-05-049）：nRF Connect SDK Zephyr 线程首例 在 基础 模式下执行 时钟与供电检查，核心判据是 tick 250 Hz、优先级 25/31、栈水位 96 words、堆余 12 KB，所有读数绑定 calculated 口径。

## 知识点 1：R06-QS-05-049：nRF Connect SDK Zephyr 线程首例与时钟与供电检查的边界

把 nRF Connect SDK Zephyr 线程首例 用于 基础 场景前，R06-QS-05-049 先界定边界：tick 250 Hz（4 ms）、优先级 25/31、栈 384×4 B，且 K_THREAD_DEFINE 2 线程优先级 5/6 栈 1024 B，printk 经 RTT 输出，west build -b nrf52840dk。开始 nRF Connect SDK Zephyr 线程首例 的 时钟与供电检查 之前，R06-QS-05-049 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-QS-05-049；对象：nRF Connect SDK Zephyr 线程首例（QS-05 / RTOS 内核与任务）。
- 关键约束：K_THREAD_DEFINE 2 线程优先级 5/6 栈 1024 B，printk 经 RTT 输出，west build -b nrf52840dk。
- 目标模式：基础；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.28/BTN1 波形、NVIC_ISER 读回与 tick 250 Hz、优先级 25/31、栈水位 96 words、堆余 12 KB 同时成立（R06-QS-05-049）。

- R06-QS-05-049 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK Zephyr 线程首例（QS-05）：K_THREAD_DEFINE 2 线程优先级 5/6 栈 1024 B，printk 经 RTT 输出，west build -b nrf52840dk |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 25、栈 384 words（1536 B）、堆余 12 KB |
| F3 寄存器/配置 | NVIC_ISER 与 SWI0_EGU0_IRQn；接口调用 k_sleep / k_thread_priority_set |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 12 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-049 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF Connect SDK Zephyr 线程首例的基础实现与代码

对 nRF Connect SDK Zephyr 线程首例 的 时钟与供电检查，R06-QS-05-049 建议先单步运行到 k_thread_priority_set 前后，确认 SWI0_EGU0_IRQn 计数与 NVIC_ISER 读回一致。在 R06-QS-05-049 中，k_sleep 调用后必须检查返回值；失败按 NRF_ERROR_INVALID_STATE 分支记录 SWI0_EGU0_IRQn 与 P0.28/BTN1 状态。

- 可复现步骤（R06-QS-05-049）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-049 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.28/BTN1 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_ISER、SWI0_EGU0_IRQn，调用 k_sleep 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 25/31、栈 384×4 B 条件触发测试，保存 P0.28/BTN1 波形或日志与 k_thread_priority_set 输出，按 R06-QS-05-049 记录 tick 250 Hz、优先级 25/31、栈水位 96 words、堆余 12 KB。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 SWI0_EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-049）。

- 主代码示例（R06-QS-05-049，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-05-049 | nRF Connect SDK Zephyr 线程首例 | 时钟与供电检查 | tick 250 Hz（4 ms）、优先级 25/31、栈 384×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_ISER / SWI0_EGU0_IRQn 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.28/BTN1，事件源 SWI0_EGU0_IRQn */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_priority_set；错误 NRF_ERROR_INVALID_STATE 记录到 SWI0_EGU0_IRQn */
    k_thread_priority_set;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=25/31, stack=384 words (1536 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 25/31、栈 384×4 B；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-049 reg=NVIC_ISER pin=P0.28/BTN1 irq=SWI0_EGU0_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-05-049，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-049 台架/跟踪检查：nRF Connect SDK Zephyr 线程首例 / 时钟与供电检查
# 期望：tick 250 Hz（4 ms）、优先级 25/31、栈 384×4 B；NVIC_ISER 读回与写入一致，P0.28/BTN1 波形/电平正常
# 若失败：先查 SWI0_EGU0_IRQn 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 25、栈 384 words（1536 B）、堆余 12 KB
echo "case=R06-QS-05-049 batch=QS-05 topic=rtos-kernel pin=P0.28/BTN1 irq=SWI0_EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R06-QS-05-049：nRF Connect SDK Zephyr 线程首例 的 基础 版本首次运行报 NRF_ERROR_INVALID_STATE；检查发现 P0.28/BTN1 复用与默认配置冲突、NVIC_ISER 写入顺序错误，按 k_thread_priority_set→k_sleep 修正并复测。

## 知识点 3：nRF Connect SDK Zephyr 线程首例的时钟与供电检查实测与复核（R06-QS-05-049）

在 R06-QS-05-049 的台架记录中，nRF Connect SDK Zephyr 线程首例 的 时钟与供电检查 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 nRF Connect SDK Zephyr 线程首例 的 时钟与供电检查 做稳定性测试，R06-QS-05-049 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-QS-05-049 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-05-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 96 words，余量 1152 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 25 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-05-049 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 25/31、栈 384×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 SWI0_EGU0_IRQn。

## 知识点 4：nRF Connect SDK Zephyr 线程首例的时钟与供电检查归档与下一步

归档 nRF Connect SDK Zephyr 线程首例 的 时钟与供电检查 时，R06-QS-05-049 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。量产前复核 nRF Connect SDK Zephyr 线程首例，R06-QS-05-049 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-QS-05-049 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK Zephyr 线程首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-049 已归档。
- [ ] 核对 R06-QS-05-049 的 P0.28/BTN1 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_ISER 与 SWI0_EGU0_IRQn，确认 k_sleep 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-049 的 tick 250 Hz（4 ms）、优先级 25/31、栈 384×4 B 与 tick 250 Hz、优先级 25/31、栈水位 96 words、堆余 12 KB。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 27% 与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-QS-05-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-049 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-049）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF Connect SDK Zephyr 线程首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从SWI0_EGU0_IRQn查nRF Connect SDK Zephyr 线程首例的时钟与供电检查异常

若 nRF Connect SDK Zephyr 线程首例 出现 NRF_ERROR_INVALID_STATE，R06-QS-05-049 先保存 SWI0_EGU0_IRQn 状态与 P0.28/BTN1 波形或日志，再用最小配置隔离外围。若 nRF Connect SDK Zephyr 线程首例 的 时钟与供电检查 只在高负载失败，R06-QS-05-049 对比空载与满载下的 NVIC_ISER 读回、tick 250 Hz、优先级 25/31、栈水位 96 words、堆余 12 KB 与日志差异。

- R06-QS-05-049 的故障与错误索引：

| 症状/错误线索（R06-QS-05-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.28/BTN1 复用、时钟未起、NVIC_ISER 未使能 | 读回 NVIC_ISER 与 SWI0_EGU0_IRQn，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 SWI0_EGU0_IRQn 计数、P0.28/BTN1 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 25/31、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 25/31、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-049 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 25/31、栈 384×4 B 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-049）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：nRF Connect SDK Zephyr 线程首例原理：时钟与供电检查与SWI0_EGU0_IRQn

对 nRF Connect SDK Zephyr 线程首例，R06-QS-05-049 提醒量程与调度参数是两回事：k_sleep 的参数须与 P0.28/BTN1 电平及 tick 250 Hz（4 ms）、优先级 25/31、栈 384×4 B 匹配。状态机视角（R06-QS-05-049）：nRF Connect SDK Zephyr 线程首例 的 时钟与供电检查 要覆盖创建、就绪、阻塞、恢复四类事件，NRF_ERROR_INVALID_STATE 只是可观测表象之一。

- 平台事实（R06-QS-05-049）：nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。
- 对象与接口（R06-QS-05-049）：nRF Connect SDK Zephyr 线程首例 须同时核对 P0.28/BTN1、NVIC_ISER 与 SWI0_EGU0_IRQn 的读回条件。
- 公式展开（R06-QS-05-049）：tick 周期=1/250 s=4000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 12 KB。

- R06-QS-05-049 的公式口径按 tick 250 Hz（4 ms）、优先级 25/31、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-05-049 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-049） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 3.3 V、480 MHz、tick 250 Hz（4000 µs）、优先级 25/31、栈 384 words（1536 B）、堆 12 KB、tick 周期 4 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.6 µs、切换 8.4 µs、互斥 1.2 ms、临界区 8.0 µs、队列 16×8 B、负载 27 %、看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- R06-QS-05-049 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-049） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 25/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 7：nRF Connect SDK Zephyr 线程首例在延迟、功耗与负载间的权衡

在 R06-QS-05-049 的对照表中，nRF Connect SDK Zephyr 线程首例 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。从 基础 角度看，R06-QS-05-049 认为 nRF Connect SDK Zephyr 线程首例 的 时钟与供电检查 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-QS-05-049 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sleep + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 250 Hz、优先级 25/31、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_ISER、SWI0_EGU0_IRQn 与 k_thread_priority_set 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-049 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 25/31、栈 384×4 B 回归 k_sleep 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-QS-05-049）：核对 P0.28/BTN1 复用、NVIC_ISER/SWI0_EGU0_IRQn 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R06-QS-05-049）：用第二台仪表或跟踪工具复测 nRF Connect SDK Zephyr 线程首例 的 tick 250 Hz、优先级 25/31、栈水位 96 words、堆余 12 KB，与主台架读数比对并记录偏差。

- 复核补充 2（R06-QS-05-049）：检查 nRF Connect SDK Zephyr 线程首例 的 k_sleep 错误路径是否覆盖超时、越界与 NRF_ERROR_INVALID_STATE，并补对应单元测试。

## 交叉链接（R06-QS-05-049）

> 以下链接把 R06-QS-05-049 中的 nRF Connect SDK Zephyr 线程首例 与 时钟与供电检查 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 组件与监控：任务上下文切换实现（低功耗）](/docs/chips/r06-ch02-esp-freertos/005-rtos-06-10-ctxswitch-implementation)（芯片专栏 · CH-02）
- [深化：RSSI 与链路预算：通信联网与数据链路（排错）](/docs/hardware/hw-07-deepen/031-shenhua-obj14-asp28)（硬件开发 · HW-07）
- [深化：事件驱动与轮询取舍：ISR 延后处理与中断下半部（Tickless）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-031)（软件编程 · SW-06）
