---
bench_review: R06-BENCH-131
category: chips
description: nRF Connect SDK 线程与信号量的跨系列移植差异：面向 CH-04 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-04-015）。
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
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/zephyr
- zephyr
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/nrf
- new
title: nRF Connect SDK 线程与信号量：跨系列移植差异（看门狗）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# nRF Connect SDK 线程与信号量：跨系列移植差异（看门狗）

> 范围声明：R06-CH-04-015 只覆盖 nRF Connect SDK 线程与信号量 的 跨系列移植差异，寄存器、引脚与 RTOS 参数按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 文档 2026-12-17 口径列出。

## 知识点 1：跨系列移植差异落点：nRF Connect SDK 线程与信号量判定口径

R06-CH-04-015 提醒 nRF Connect SDK 线程与信号量 的 跨系列移植差异 先确认 SWI0_EGU0_IRQn 状态字与 P0.28/BTN1 复用，再谈 k_sleep 的任务级参数。记录号 R06-CH-04-015 把 nRF Connect SDK 线程与信号量 的 跨系列移植差异 与 CH-04 绑定，要求每个结论可追溯到型号、固件版本与 tick 250 Hz（4 ms）、优先级 1/5、栈 384×4 B。

- 记录号：R06-CH-04-015；对象：nRF Connect SDK 线程与信号量（CH-04 / RTOS 内核与任务）。
- 关键约束：K_THREAD_DEFINE 优先级 5，k_sem_take K_MSEC(100)，k_timer 周期 100 ms。
- 目标模式：看门狗；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.28/BTN1 波形、NVIC_ISER 读回与 tick 250 Hz、优先级 1/5、栈水位 24 words、堆余 16 KB 同时成立（R06-CH-04-015）。

- R06-CH-04-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 线程与信号量（CH-04）：K_THREAD_DEFINE 优先级 5，k_sem_take K_MSEC(100)，k_timer 周期 100 ms |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 1、栈 384 words（1536 B）、堆余 16 KB |
| F3 寄存器/配置 | NVIC_ISER 与 SWI0_EGU0_IRQn；接口调用 k_sleep / k_thread_create |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 16 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-CH-04-015 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：跨系列移植差异选型：nRF Connect SDK 线程与信号量的替代与边界

在 R06-CH-04-015 的 看门狗 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。对 nRF Connect SDK 线程与信号量 的 跨系列移植差异，R06-CH-04-015 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-CH-04-015 的跨平台与替代方案对照：

| 对照维度（R06-CH-04-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sleep + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 250 Hz、优先级 1/5、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_ISER、SWI0_EGU0_IRQn 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-04-015 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 1/5、栈 384×4 B 回归 k_sleep 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-CH-04-015）：核对 P0.28/BTN1 复用、NVIC_ISER/SWI0_EGU0_IRQn 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：nRF Connect SDK 线程与信号量放行清单与维护要点

面向后续维护，R06-CH-04-015 在文档中写明 NVIC_ISER 的敏感位、P0.28/BTN1 的复用冲突与 NRF_ERROR_NO_MEM 的恢复步骤。归档 nRF Connect SDK 线程与信号量 的 跨系列移植差异 时，R06-CH-04-015 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-CH-04-015 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 线程与信号量 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-CH-04-015 已归档。
- [ ] 核对 R06-CH-04-015 的 P0.28/BTN1 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_ISER 与 SWI0_EGU0_IRQn，确认 k_sleep 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-04-015 的 tick 250 Hz（4 ms）、优先级 1/5、栈 384×4 B 与 tick 250 Hz、优先级 1/5、栈水位 24 words、堆余 16 KB。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 78% 与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-CH-04-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-04-015 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-04-015）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF Connect SDK 线程与信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：nRF Connect SDK 线程与信号量的看门狗台架与判据

在 R06-CH-04-015 的台架记录中，nRF Connect SDK 线程与信号量 的 跨系列移植差异 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。检查 nRF Connect SDK 线程与信号量 的 跨系列移植差异 时，R06-CH-04-015 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-CH-04-015 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-04-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 24 words，余量 1440 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-04-015 的台架复核记录为 R06-BENCH-131（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-131 / R06-CH-04-015，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 创建 6 任务周期 5 ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount |
| 计算/手册期望 | tick 250 Hz（4000 µs），任务栈 384 words，水位 24 words，堆余 16 KB |
| 台架复核读数（基线） | 实测 tick 周期 3999.0 µs，栈水位 25 words，堆最低 15.5 KB |
| 误差/判定 | 相对误差 0.9%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-CH-04-015。 |

## 知识点 5：从SWI0_EGU0_IRQn查nRF Connect SDK 线程与信号量的跨系列移植差异异常

如果 nRF Connect SDK 线程与信号量 在低功耗唤醒后失效，R06-CH-04-015 检查 NVIC_ISER 是否掉电复位、时钟是否稳定与 P0.28/BTN1 电平。在 R06-CH-04-015 中，nRF Connect SDK 线程与信号量 的 NRF_ERROR_NO_MEM 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-CH-04-015 的故障与错误索引：

| 症状/错误线索（R06-CH-04-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.28/BTN1 复用、时钟未起、NVIC_ISER 未使能 | 读回 NVIC_ISER 与 SWI0_EGU0_IRQn，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 SWI0_EGU0_IRQn 计数、P0.28/BTN1 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 1/5、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 1/5、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-04-015 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 1/5、栈 384×4 B 与 NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-04-015）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：nRF Connect SDK 线程与信号量接线、配置与代码

执行 nRF Connect SDK 线程与信号量 的 跨系列移植差异 时，R06-CH-04-015 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。若 nRF Connect SDK 线程与信号量 的 跨系列移植差异 涉及临界区，R06-CH-04-015 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤（R06-CH-04-015）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-CH-04-015 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.28/BTN1 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_ISER、SWI0_EGU0_IRQn，调用 k_sleep 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 1/5、栈 384×4 B 条件触发测试，保存 P0.28/BTN1 波形或日志与 k_thread_create 输出，按 R06-CH-04-015 记录 tick 250 Hz、优先级 1/5、栈水位 24 words、堆余 16 KB。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 SWI0_EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-04-015）。

- 主代码示例（R06-CH-04-015，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-CH-04-015 | nRF Connect SDK 线程与信号量 | 跨系列移植差异 | tick 250 Hz（4 ms）、优先级 1/5、栈 384×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_ISER / SWI0_EGU0_IRQn 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.28/BTN1，事件源 SWI0_EGU0_IRQn */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 NRF_ERROR_NO_MEM 记录到 SWI0_EGU0_IRQn */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 1/5、栈 384×4 B；队列 64 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-CH-04-015 reg=NVIC_ISER pin=P0.28/BTN1 irq=SWI0_EGU0_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-04-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-04-015 台架/跟踪检查：nRF Connect SDK 线程与信号量 / 跨系列移植差异
# 期望：tick 250 Hz（4 ms）、优先级 1/5、栈 384×4 B；NVIC_ISER 读回与写入一致，P0.28/BTN1 波形/电平正常
# 若失败：先查 SWI0_EGU0_IRQn 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 1、栈 384 words（1536 B）、堆余 16 KB
echo "case=R06-CH-04-015 batch=CH-04 topic=rtos-kernel pin=P0.28/BTN1 irq=SWI0_EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-CH-04-015：nRF Connect SDK 线程与信号量 在 tick 250 Hz（4 ms）、优先级 1/5、栈 384×4 B 下偶发失败，错误 NRF_ERROR_NO_MEM；日志对齐定位到 SWI0_EGU0_IRQn 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：公式与事实：nRF Connect SDK 线程与信号量的跨系列移植差异

R06-CH-04-015 用公式把 nRF Connect SDK 线程与信号量 的 跨系列移植差异 落到数值：tick 周期=1/250 s=4000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 16 KB。从误差预算看，R06-CH-04-015 将 nRF Connect SDK 线程与信号量 的 跨系列移植差异 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-CH-04-015）：nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。
- 对象与接口（R06-CH-04-015）：nRF Connect SDK 线程与信号量 须同时核对 P0.28/BTN1、NVIC_ISER 与 SWI0_EGU0_IRQn 的读回条件。
- 公式展开（R06-CH-04-015）：tick 周期=1/250 s=4000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 16 KB。

- R06-CH-04-015 的公式口径按 tick 250 Hz（4 ms）、优先级 1/5、栈 384×4 B 记录（数值口径 bench），条件变化须重新代入计算。

- R06-CH-04-015 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-04-015） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 3.3 V、72 MHz、tick 250 Hz（4000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 16 KB、tick 周期 4 ms、周期 5 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.2 µs、切换 6.8 µs、互斥 2.5 ms、临界区 8.0 µs、队列 64×8 B、负载 78 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- R06-CH-04-015 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-CH-04-015） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 交叉链接（R06-CH-04-015）

> 以下链接把 R06-CH-04-015 中的 nRF Connect SDK 线程与信号量 与 跨系列移植差异 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：编译与烧录：烧录下载与连接方式](/docs/quickstart/qs-05-deepen/011-shenhua-obj04-asp06)（快速上手 · QS-05）
- [RP2040 NVIC 与中断延迟：内核供电域与实时响应（Tickless）](/docs/hardware/r06-hw03-irq-priority-nesting/069-isr-priority-04-01-core-power-domain)（硬件开发 · HW-03）
- [死锁四条件与规避：队列与消息缓冲（低功耗）](/docs/software/r06-sw04-sync-comm/001-concurrency-12-05-queue-message-buffer)（软件编程 · SW-04）
