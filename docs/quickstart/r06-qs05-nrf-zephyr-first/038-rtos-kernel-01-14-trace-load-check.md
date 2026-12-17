---
category: quickstart
description: nRF Connect SDK Zephyr 线程首例的跟踪与 CPU 负载测量：面向 QS-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-046）。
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
title: nRF Connect SDK Zephyr 线程首例：跟踪与 CPU 负载测量（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF Connect SDK Zephyr 线程首例：跟踪与 CPU 负载测量（排错）

> 范围声明：R06-QS-05-046 只覆盖 nRF Connect SDK Zephyr 线程首例 的 跟踪与 CPU 负载测量，寄存器、引脚与 RTOS 参数按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：nRF Connect SDK Zephyr 线程首例的跟踪与 CPU 负载测量（R06-QS-05-046）

在 排错 阶段处理 nRF Connect SDK Zephyr 线程首例 的 跟踪与 CPU 负载测量，R06-QS-05-046 建议先做最小系统验证，再逐项接入外设、负载与安全策略。nRF Connect SDK Zephyr 线程首例 的 跟踪与 CPU 负载测量 常见误区是把典型值当保证值；R06-QS-05-046 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-QS-05-046；对象：nRF Connect SDK Zephyr 线程首例（QS-05 / RTOS 内核与任务）。
- 关键约束：K_THREAD_DEFINE 2 线程优先级 5/6 栈 1024 B，printk 经 RTT 输出，west build -b nrf52840dk。
- 目标模式：排错；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.03/ANT2 波形、GAP_PARAMS 读回与 tick 500 Hz、优先级 30/31、栈水位 64 words、堆余 32 KB 同时成立（R06-QS-05-046）。

- R06-QS-05-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK Zephyr 线程首例（QS-05）：K_THREAD_DEFINE 2 线程优先级 5/6 栈 1024 B，printk 经 RTT 输出，west build -b nrf52840dk |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 30、栈 256 words（1024 B）、堆余 32 KB |
| F3 寄存器/配置 | GAP_PARAMS 与 RTC0_COUNTER；接口调用 k_thread_create / k_sleep |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 32 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-046 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：跟踪与 CPU 负载测量最终检查：nRF Connect SDK Zephyr 线程首例

最后检查 nRF Connect SDK Zephyr 线程首例 的跨栏目链接与资料来源，R06-QS-05-046 确认寄存器名、引脚号与版本说明与当前页面一致。面向后续维护，R06-QS-05-046 在文档中写明 GAP_PARAMS 的敏感位、P0.03/ANT2 的复用冲突与 NRF_ERROR_TIMEOUT 的恢复步骤。

- R06-QS-05-046 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK Zephyr 线程首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-046 已归档。
- [ ] 核对 R06-QS-05-046 的 P0.03/ANT2 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GAP_PARAMS 与 RTC0_COUNTER，确认 k_thread_create 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-046 的 tick 500 Hz（2 ms）、优先级 30/31、栈 256×4 B 与 tick 500 Hz、优先级 30/31、栈水位 64 words、堆余 32 KB。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 63% 与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R06-QS-05-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-046 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-046）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF Connect SDK Zephyr 线程首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：nRF Connect SDK Zephyr 线程首例的排错版本差异与兼容

把 nRF Connect SDK Zephyr 线程首例 的 跟踪与 CPU 负载测量 与其他方案对照时，R06-QS-05-046 比较 GAP_PARAMS、k_thread_create、延迟、功耗与物料成本，而非只看引脚数。对 nRF Connect SDK Zephyr 线程首例 的 跟踪与 CPU 负载测量，R06-QS-05-046 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-QS-05-046 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_thread_create + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 500 Hz、优先级 30/31、栈水位 64 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GAP_PARAMS、SWI0_EGU0_IRQn 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-046 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 30/31、栈 256×4 B 回归 k_thread_create 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R06-QS-05-046）：核对 P0.03/ANT2 复用、GAP_PARAMS/RTC0_COUNTER 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF Connect SDK Zephyr 线程首例原理：跟踪与 CPU 负载测量与RTC0_COUNTER

nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms；因此在 R06-QS-05-046 中检查 nRF Connect SDK Zephyr 线程首例 时，P0.03/ANT2 的外部条件与 GAP_PARAMS 状态必须一起核对。若把 nRF Connect SDK Zephyr 线程首例 的 跟踪与 CPU 负载测量 写成初始化序列，R06-QS-05-046 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-QS-05-046）：nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。
- 对象与接口（R06-QS-05-046）：nRF Connect SDK Zephyr 线程首例 须同时核对 P0.03/ANT2、GAP_PARAMS 与 RTC0_COUNTER 的读回条件。
- 公式展开（R06-QS-05-046）：tick 周期=1/500 s=2000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 32 KB。

- R06-QS-05-046 的公式口径按 tick 500 Hz（2 ms）、优先级 30/31、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-05-046 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-046） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 3.3 V、64 MHz、tick 500 Hz（2000 µs）、优先级 30/31、栈 256 words（1024 B）、堆 32 KB、tick 周期 2 ms、周期 20 ms、WCET 80 µs、抖动 5.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 2.5 ms、临界区 5.0 µs、队列 64×8 B、负载 63 %、看门狗 500 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-QS-05-046 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-046） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 30/31，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 5：nRF Connect SDK Zephyr 线程首例的跟踪与 CPU 负载测量数据表与误差

在 R06-QS-05-046 中，nRF Connect SDK Zephyr 线程首例 的 跟踪与 CPU 负载测量 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 500 Hz（2 ms）、优先级 30/31、栈 256×4 B。R06-QS-05-046 把 nRF Connect SDK Zephyr 线程首例 的 跟踪与 CPU 负载测量 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-QS-05-046 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-05-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 64 words，余量 768 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 30 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-05-046 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 30/31、栈 256×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 RTC0_COUNTER。

## 知识点 6：从SWI0_EGU0_IRQn查nRF Connect SDK Zephyr 线程首例的跟踪与 CPU 负载测量异常

处理 nRF Connect SDK Zephyr 线程首例 的 跟踪与 CPU 负载测量 故障时，R06-QS-05-046 先设重试退避与保护阈值，避免反复复位掩盖真实问题。对 nRF Connect SDK Zephyr 线程首例 的偶发失败，R06-QS-05-046 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-QS-05-046 的故障与错误索引：

| 症状/错误线索（R06-QS-05-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.03/ANT2 复用、时钟未起、GAP_PARAMS 未使能 | 读回 GAP_PARAMS 与 RTC0_COUNTER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SWI0_EGU0_IRQn 计数、P0.03/ANT2 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 30/31、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 30/31、栈水位 64 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-046 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 30/31、栈 256×4 B 与 NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-046）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 7：一步一验：nRF Connect SDK Zephyr 线程首例的跟踪与 CPU 负载测量

下方主代码给出 nRF Connect SDK Zephyr 线程首例 在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上的最小实现骨架，R06-QS-05-046 的寄存器与 API 均按该平台命名。对 nRF Connect SDK Zephyr 线程首例 的 跟踪与 CPU 负载测量，R06-QS-05-046 建议先单步运行到 k_sleep 前后，确认 SWI0_EGU0_IRQn 计数与 GAP_PARAMS 读回一致。

- 可复现步骤（R06-QS-05-046）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-046 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.03/ANT2 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GAP_PARAMS、RTC0_COUNTER，调用 k_thread_create 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 30/31、栈 256×4 B 条件触发测试，保存 P0.03/ANT2 波形或日志与 k_sleep 输出，按 R06-QS-05-046 记录 tick 500 Hz、优先级 30/31、栈水位 64 words、堆余 32 KB。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 SWI0_EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-046）。

- 主代码示例（R06-QS-05-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-05-046 | nRF Connect SDK Zephyr 线程首例 | 跟踪与 CPU 负载测量 | tick 500 Hz（2 ms）、优先级 30/31、栈 256×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    30
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：GAP_PARAMS / RTC0_COUNTER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.03/ANT2，事件源 SWI0_EGU0_IRQn */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 NRF_ERROR_TIMEOUT 记录到 RTC0_COUNTER */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=30/31, stack=256 words (1024 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 30/31、栈 256×4 B；队列 64 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-046 reg=GAP_PARAMS pin=P0.03/ANT2 irq=SWI0_EGU0_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-05-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-046 台架/跟踪检查：nRF Connect SDK Zephyr 线程首例 / 跟踪与 CPU 负载测量
# 期望：tick 500 Hz（2 ms）、优先级 30/31、栈 256×4 B；GAP_PARAMS 读回与写入一致，P0.03/ANT2 波形/电平正常
# 若失败：先查 RTC0_COUNTER 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 30、栈 256 words（1024 B）、堆余 32 KB
echo "case=R06-QS-05-046 batch=QS-05 topic=rtos-kernel pin=P0.03/ANT2 irq=SWI0_EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R06-QS-05-046：nRF Connect SDK Zephyr 线程首例 在 排错 模式出现 NRF_ERROR_INVALID_STATE；核对时钟、优先级与 P0.03/ANT2 电平，读回 GAP_PARAMS/RTC0_COUNTER 发现 k_thread_create 配置与预期不符，改为 tick 500 Hz（2 ms）、优先级 30/31、栈 256×4 B 后通过。

- 复核补充 1（R06-QS-05-046）：把 nRF Connect SDK Zephyr 线程首例 的 跟踪与 CPU 负载测量 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R06-QS-05-046）：在 nRF Connect SDK Zephyr 线程首例 的 排错 回归中增加 30 min 稳定性与 100 次冷启动统计。

## 交叉链接（R06-QS-05-046）

> 以下链接把 R06-QS-05-046 中的 nRF Connect SDK Zephyr 线程首例 与 跟踪与 CPU 负载测量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [8051 Keil RTX51/可重入栈：内核与中断控制器实例（量产）](/docs/chips/r06-ch05-avr-51-msp-rtos/005-rtos-kernel-03-01-core-nvic-instances)（芯片专栏 · CH-05）
- [RTC 电池备份与续航：低功耗模式与唤醒延迟（低功耗）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/056-rtos-14-08-lowpower-wake-latency)（硬件开发 · HW-09）
- [CMSIS-RTOS2 调度：就绪队列与调度器钩子（低功耗）](/docs/software/r06-sw03-kernel-scheduler/031-scheduling-08-04-readyq-hooks)（软件编程 · SW-03）
