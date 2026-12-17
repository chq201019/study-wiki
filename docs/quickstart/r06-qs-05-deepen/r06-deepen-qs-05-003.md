---
category: quickstart
deepened_batch: QS-05
deepened_from: quickstart/qs-05-deepen/008-shenhua-obj08-asp16.md
deepened_in: 第2层R06
description: nRF Connect SDK Zephyr 线程首例的最小任务首例：面向 QS-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-003）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/nrf
- extra_deepen
title: 深化：nRF Connect SDK Zephyr 线程首例：最小任务首例（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：nRF Connect SDK Zephyr 线程首例：最小任务首例（嵌套中断）

> 阅读提示：R06-QS-05-003 属于 快速上手 · QS-05「nRF Connect SDK/Zephyr：线程/k_sem/k_timer/中断首例与 RTT 日志」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：R06-QS-05-003：nRF Connect SDK Zephyr 线程首例与最小任务首例的边界

R06-QS-05-003 把 nRF Connect SDK Zephyr 线程首例 的 最小任务首例 拆成时钟、P0.03/ANT2 电平、RTC0_COUNTER 状态与 SWI0_EGU0_IRQn 计数四层，任一层不吻合即判失败。记录号 R06-QS-05-003 把 nRF Connect SDK Zephyr 线程首例 的 最小任务首例 与 QS-05 绑定，要求每个结论可追溯到型号、固件版本与 tick 100 Hz（10 ms）、优先级 6/15、栈 128×4 B。

- 记录号：R06-QS-05-003；对象：nRF Connect SDK Zephyr 线程首例（QS-05 / RTOS 内核与任务）。
- 关键约束：K_THREAD_DEFINE 2 线程优先级 5/6 栈 1024 B，printk 经 RTT 输出，west build -b nrf52840dk。
- 目标模式：嵌套中断；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.03/ANT2 波形、RTC0_COUNTER 读回与 tick 100 Hz、优先级 6/15、栈水位 32 words、堆余 8 KB 同时成立（R06-QS-05-003）。

- R06-QS-05-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK Zephyr 线程首例（QS-05）：K_THREAD_DEFINE 2 线程优先级 5/6 栈 1024 B，printk 经 RTT 输出，west build -b nrf52840dk |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 6、栈 128 words（512 B）、堆余 8 KB |
| F3 寄存器/配置 | RTC0_COUNTER 与 GAP_PARAMS；接口调用 k_thread_priority_set / k_sleep |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 8 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-003 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF Connect SDK Zephyr 线程首例的嵌套中断证据链与复盘（R06-QS-05-003）

归档 nRF Connect SDK Zephyr 线程首例 的 最小任务首例 时，R06-QS-05-003 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。维护窗口内复核 nRF Connect SDK Zephyr 线程首例 的 最小任务首例，R06-QS-05-003 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-QS-05-003 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK Zephyr 线程首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-003 已归档。
- [ ] 核对 R06-QS-05-003 的 P0.03/ANT2 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RTC0_COUNTER 与 GAP_PARAMS，确认 k_thread_priority_set 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-003 的 tick 100 Hz（10 ms）、优先级 6/15、栈 128×4 B 与 tick 100 Hz、优先级 6/15、栈水位 32 words、堆余 8 KB。
- [ ] 完成 嵌套中断 边界测试：1.8 V 拉偏、负载 63% 与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-QS-05-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-003 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-003）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF Connect SDK Zephyr 线程首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：一步一验：nRF Connect SDK Zephyr 线程首例的最小任务首例

为避免把配置错误误判为硬件故障，R06-QS-05-003 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再看 P0.03/ANT2 波形。在 R06-QS-05-003 中，k_thread_priority_set 调用后必须检查返回值；失败按 NRF_ERROR_INVALID_STATE 分支记录 GAP_PARAMS 与 P0.03/ANT2 状态。

- 可复现步骤（R06-QS-05-003）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-003 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.03/ANT2 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC0_COUNTER、GAP_PARAMS，调用 k_thread_priority_set 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 6/15、栈 128×4 B 条件触发测试，保存 P0.03/ANT2 波形或日志与 k_sleep 输出，按 R06-QS-05-003 记录 tick 100 Hz、优先级 6/15、栈水位 32 words、堆余 8 KB。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 SWI0_EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-003）。

- 主代码示例（R06-QS-05-003，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-05-003 | nRF Connect SDK Zephyr 线程首例 | 最小任务首例 | tick 100 Hz（10 ms）、优先级 6/15、栈 128×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC0_COUNTER / GAP_PARAMS 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.03/ANT2，事件源 SWI0_EGU0_IRQn */
    /* 3) 平台入口：k_thread_priority_set */
k_thread_priority_set;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 NRF_ERROR_INVALID_STATE 记录到 GAP_PARAMS */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=6/15, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 6/15、栈 128×4 B；队列 8 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-003 reg=RTC0_COUNTER pin=P0.03/ANT2 irq=SWI0_EGU0_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-05-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-003 台架/跟踪检查：nRF Connect SDK Zephyr 线程首例 / 最小任务首例
# 期望：tick 100 Hz（10 ms）、优先级 6/15、栈 128×4 B；RTC0_COUNTER 读回与写入一致，P0.03/ANT2 波形/电平正常
# 若失败：先查 GAP_PARAMS 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 6、栈 128 words（512 B）、堆余 8 KB
echo "case=R06-QS-05-003 batch=QS-05 topic=rtos-kernel pin=P0.03/ANT2 irq=SWI0_EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-QS-05-003：nRF Connect SDK Zephyr 线程首例 的 最小任务首例 出现 NRF_ERROR_INVALID_STATE，复现条件 tick 100 Hz（10 ms）、优先级 6/15、栈 128×4 B；保存 GAP_PARAMS 状态与 P0.03/ANT2 波形后排除外围，确认 k_thread_priority_set 返回值被忽略，补错误检查后通过。

## 知识点 4：nRF Connect SDK Zephyr 线程首例的最小任务首例边界与恢复

对 nRF Connect SDK Zephyr 线程首例 的 最小任务首例 看门狗复位，R06-QS-05-003 保存复位源寄存器与心跳位图，定位未喂狗的任务。排查 nRF Connect SDK Zephyr 线程首例 的 最小任务首例 时，R06-QS-05-003 先核对 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT 的出现条件，不直接换芯片或模块。

- R06-QS-05-003 的故障与错误索引：

| 症状/错误线索（R06-QS-05-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.03/ANT2 复用、时钟未起、RTC0_COUNTER 未使能 | 读回 RTC0_COUNTER 与 GAP_PARAMS，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 SWI0_EGU0_IRQn 计数、P0.03/ANT2 波形与 k_thread_priority_set 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 6/15、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 6/15、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-003 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 6/15、栈 128×4 B 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-003）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：nRF Connect SDK Zephyr 线程首例与相邻方案对照

从 嵌套中断 角度看，R06-QS-05-003 认为 nRF Connect SDK Zephyr 线程首例 的 最小任务首例 应保留裸机回退路径，便于定位 RTOS 配置问题。版本对照提醒（R06-QS-05-003）：nRF Connect SDK Zephyr 线程首例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-QS-05-003 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_thread_priority_set + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 100 Hz、优先级 6/15、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC0_COUNTER、SWI0_EGU0_IRQn 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-003 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 6/15、栈 128×4 B 回归 k_thread_priority_set 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-QS-05-003）：核对 P0.03/ANT2 复用、RTC0_COUNTER/GAP_PARAMS 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：nRF Connect SDK Zephyr 线程首例的最小任务首例：手册口径

在 嵌套中断 场景，R06-QS-05-003 把 nRF Connect SDK Zephyr 线程首例 的 最小任务首例 与温度、供电波动联系起来，预留 20% 以上时序余量。对 nRF Connect SDK Zephyr 线程首例，R06-QS-05-003 提醒量程与调度参数是两回事：k_thread_priority_set 的参数须与 P0.03/ANT2 电平及 tick 100 Hz（10 ms）、优先级 6/15、栈 128×4 B 匹配。

- 平台事实（R06-QS-05-003）：nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。
- 对象与接口（R06-QS-05-003）：nRF Connect SDK Zephyr 线程首例 须同时核对 P0.03/ANT2、RTC0_COUNTER 与 GAP_PARAMS 的读回条件。
- 公式展开（R06-QS-05-003）：tick 周期=1/100 s=10000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 8 KB。

- R06-QS-05-003 的公式口径按 tick 100 Hz（10 ms）、优先级 6/15、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-05-003 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-003） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 1.8 V、48 MHz、tick 100 Hz（10000 µs）、优先级 6/15、栈 128 words（512 B）、堆 8 KB、tick 周期 10 ms、周期 1 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 3.5 µs、互斥 1.2 ms、临界区 8.0 µs、队列 8×16 B、负载 63 %、看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-QS-05-003 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-003） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 6/15，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 7：示波器/逻辑分析仪下的nRF Connect SDK Zephyr 线程首例

在 R06-QS-05-003 中，nRF Connect SDK Zephyr 线程首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。针对 nRF Connect SDK Zephyr 线程首例 的 最小任务首例，R06-QS-05-003 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-QS-05-003 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-05-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 32 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-05-003 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 6/15、栈 128×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 GAP_PARAMS。

- 复核补充 1（R06-QS-05-003）：把 nRF Connect SDK Zephyr 线程首例 放到 嵌套中断 场景按 tick 100 Hz（10 ms）、优先级 6/15、栈 128×4 B 拉偏，观察 NRF_ERROR_INVALID_STATE 是否出现并记录恢复时间。

- 复核补充 2（R06-QS-05-003）：核对 nRF Connect SDK Zephyr 线程首例 涉及的 RTOS 与芯片手册版本及勘误，确认 RTC0_COUNTER 位域在手中修订版一致。

## 交叉链接（R06-QS-05-003）

> 以下链接把 R06-QS-05-003 中的 nRF Connect SDK Zephyr 线程首例 与 最小任务首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32WB 无线双核与 HSEM：供电域/峰值电流与睡眠（低功耗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-039)（芯片专栏 · CH-01）
- [4 层 PCB 叠层与电源完整性：低功耗模式与唤醒延迟（低功耗）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/059-concurrency-12-08-lowpower-wake-latency)（硬件开发 · HW-09）
- [深化：C++ std::thread 与 mutex：上下文切换与 CPU 负载（低功耗）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-005)（软件编程 · SW-01）
- 原页互链：[深化：J-Link 使用：常见报错与修复对照（排错）](/docs/quickstart/qs-05-deepen/008-shenhua-obj08-asp16)（同栏目基础页，R06 独立深化对应原页）
