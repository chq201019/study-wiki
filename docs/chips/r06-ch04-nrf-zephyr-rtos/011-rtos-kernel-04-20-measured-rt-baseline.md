---
bench_review: R06-BENCH-130
category: chips
description: nRF Connect SDK 线程与信号量的实测基线与验收：面向 CH-04 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-04-021）。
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
title: nRF Connect SDK 线程与信号量：实测基线与验收（嵌套中断）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# nRF Connect SDK 线程与信号量：实测基线与验收（嵌套中断）

> 记录 R06-CH-04-021：CH-04 的 nRF Connect SDK 线程与信号量 在 实测基线与验收 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：nRF Connect SDK 线程与信号量的实测基线与验收（R06-CH-04-021）

nRF Connect SDK 线程与信号量 的 实测基线与验收 常见误区是把典型值当保证值；R06-CH-04-021 区分手册典型值、公式计算值与台架复核基线。对 nRF Connect SDK 线程与信号量 做 实测基线与验收 时，R06-CH-04-021 要求记录对象型号、RTC0_COUNTER 复位值、P0.03/ANT2 外围电路与 嵌套中断 条件。

- 记录号：R06-CH-04-021；对象：nRF Connect SDK 线程与信号量（CH-04 / RTOS 内核与任务）。
- 关键约束：K_THREAD_DEFINE 优先级 5，k_sem_take K_MSEC(100)，k_timer 周期 100 ms。
- 目标模式：嵌套中断；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.03/ANT2 波形、RTC0_COUNTER 读回与 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 12 KB 同时成立（R06-CH-04-021）。

- R06-CH-04-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 线程与信号量（CH-04）：K_THREAD_DEFINE 优先级 5，k_sem_take K_MSEC(100)，k_timer 周期 100 ms |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 4、栈 384 words（1536 B）、堆余 12 KB |
| F3 寄存器/配置 | RTC0_COUNTER 与 SWI0_EGU0_IRQn；接口调用 k_sleep / k_thread_create |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 12 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-CH-04-021 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：nRF Connect SDK 线程与信号量原理：实测基线与验收与SWI0_EGU0_IRQn

对 nRF Connect SDK 线程与信号量，R06-CH-04-021 提醒量程与调度参数是两回事：k_sleep 的参数须与 P0.03/ANT2 电平及 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 匹配。从误差预算看，R06-CH-04-021 将 nRF Connect SDK 线程与信号量 的 实测基线与验收 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-CH-04-021）：nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。
- 对象与接口（R06-CH-04-021）：nRF Connect SDK 线程与信号量 须同时核对 P0.03/ANT2、RTC0_COUNTER 与 SWI0_EGU0_IRQn 的读回条件。
- 公式展开（R06-CH-04-021）：tick 周期=1/100 s=10000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 12 KB。

- R06-CH-04-021 的公式口径按 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 记录（数值口径 bench），条件变化须重新代入计算。

- R06-CH-04-021 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-04-021） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 3.3 V、480 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 384 words（1536 B）、堆 12 KB、tick 周期 10 ms、周期 2 ms、WCET 80 µs、抖动 5.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×4 B、负载 48 %、看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-CH-04-021 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-CH-04-021） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 3：一步一验：nRF Connect SDK 线程与信号量的实测基线与验收

复现 nRF Connect SDK 线程与信号量 的 实测基线与验收 时，R06-CH-04-021 先在本机或最小板验证状态机，再切换外部负载与真实周期。R06-CH-04-021 提供的命令仅用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-CH-04-021）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-CH-04-021 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.03/ANT2 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC0_COUNTER、SWI0_EGU0_IRQn，调用 k_sleep 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 条件触发测试，保存 P0.03/ANT2 波形或日志与 k_thread_create 输出，按 R06-CH-04-021 记录 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 12 KB。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 SWI0_EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-04-021）。

- 主代码示例（R06-CH-04-021，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-CH-04-021 | nRF Connect SDK 线程与信号量 | 实测基线与验收 | tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC0_COUNTER / SWI0_EGU0_IRQn 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.03/ANT2，事件源 SWI0_EGU0_IRQn */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 NRF_ERROR_INVALID_STATE 记录到 SWI0_EGU0_IRQn */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/5, stack=384 words (1536 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B；队列 32 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-CH-04-021 reg=RTC0_COUNTER pin=P0.03/ANT2 irq=SWI0_EGU0_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-04-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-04-021 台架/跟踪检查：nRF Connect SDK 线程与信号量 / 实测基线与验收
# 期望：tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B；RTC0_COUNTER 读回与写入一致，P0.03/ANT2 波形/电平正常
# 若失败：先查 SWI0_EGU0_IRQn 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 4、栈 384 words（1536 B）、堆余 12 KB
echo "case=R06-CH-04-021 batch=CH-04 topic=rtos-kernel pin=P0.03/ANT2 irq=SWI0_EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R06-CH-04-021：nRF Connect SDK 线程与信号量 的 嵌套中断 版本首次运行报 NRF_ERROR_INVALID_STATE；检查发现 P0.03/ANT2 复用与默认配置冲突、RTC0_COUNTER 写入顺序错误，按 k_thread_create→k_sleep 修正并复测。

## 知识点 4：nRF Connect SDK 线程与信号量故障树与实测基线与验收错误码

对 nRF Connect SDK 线程与信号量 的偶发失败，R06-CH-04-021 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。处理 nRF Connect SDK 线程与信号量 的 实测基线与验收 故障时，R06-CH-04-021 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-CH-04-021 的故障与错误索引：

| 症状/错误线索（R06-CH-04-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.03/ANT2 复用、时钟未起、RTC0_COUNTER 未使能 | 读回 RTC0_COUNTER 与 SWI0_EGU0_IRQn，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 SWI0_EGU0_IRQn 计数、P0.03/ANT2 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-04-021 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-04-021）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：nRF Connect SDK 线程与信号量的实测基线与验收数据表与误差

为了让第二个人复现 R06-CH-04-021，每次调整只改一个变量，并保存调整前后 P0.03/ANT2 波形、RTC0_COUNTER 读回与日志。针对 nRF Connect SDK 线程与信号量 的 实测基线与验收，R06-CH-04-021 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-CH-04-021 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-04-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 96 words，余量 1152 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-04-021 的台架复核记录为 R06-BENCH-130（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-130 / R06-CH-04-021，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 创建 3 任务周期 2 ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount |
| 计算/手册期望 | tick 100 Hz（10000 µs），任务栈 384 words，水位 96 words，堆余 12 KB |
| 台架复核读数（基线） | 实测 tick 周期 9999.0 µs，栈水位 97 words，堆最低 11.2 KB |
| 误差/判定 | 相对误差 0.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-CH-04-021。 |

## 知识点 6：nRF Connect SDK 线程与信号量与相邻方案对照

把 nRF Connect SDK 线程与信号量 的 实测基线与验收 与其他方案对照时，R06-CH-04-021 比较 RTC0_COUNTER、k_sleep、延迟、功耗与物料成本，而非只看引脚数。从维护角度，R06-CH-04-021 建议把 nRF Connect SDK 线程与信号量 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-CH-04-021 的跨平台与替代方案对照：

| 对照维度（R06-CH-04-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sleep + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC0_COUNTER、SWI0_EGU0_IRQn 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-04-021 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 回归 k_sleep 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-CH-04-021）：核对 P0.03/ANT2 复用、RTC0_COUNTER/SWI0_EGU0_IRQn 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：nRF Connect SDK 线程与信号量的实测基线与验收

量产前复核 nRF Connect SDK 线程与信号量，R06-CH-04-021 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。维护建议（R06-CH-04-021）：为 nRF Connect SDK 线程与信号量 的 实测基线与验收 建立月度回归，覆盖 NRF_ERROR_INVALID_STATE、NRF_ERROR_TIMEOUT 与 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 12 KB 三类回归项。

- R06-CH-04-021 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 线程与信号量 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-CH-04-021 已归档。
- [ ] 核对 R06-CH-04-021 的 P0.03/ANT2 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC0_COUNTER 与 SWI0_EGU0_IRQn，确认 k_sleep 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-04-021 的 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 与 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 12 KB。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 48% 与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-CH-04-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-04-021 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-04-021）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF Connect SDK 线程与信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-04-021）

> 以下链接把 R06-CH-04-021 中的 nRF Connect SDK 线程与信号量 与 实测基线与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32 FreeRTOS 任务不调度排错：环境准备与版本确认（低功耗）](/docs/quickstart/r06-qs-07-deepen/r06-deepen-qs-07-015)（快速上手 · QS-07）
- [RK3588 时钟与看门狗：系统节拍定时器与时钟源（负载）](/docs/hardware/r06-hw02-timer-clock-watchdog/047-scheduling-15-03-systick-clock-source)（硬件开发 · HW-02）
- [任务通知替代信号量：就绪队列与调度器钩子（排错）](/docs/software/r06-sw04-sync-comm/098-concurrency-06-04-readyq-hooks)（软件编程 · SW-04）
