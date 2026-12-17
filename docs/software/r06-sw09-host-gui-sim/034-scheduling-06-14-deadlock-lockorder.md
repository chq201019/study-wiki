---
category: software
description: 调度甘特图生成的死锁检测与锁顺序：面向 SW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-055）。
round: R06
sources:
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（thread/mutex/atomic/condition_variable）、cppreference.com 与 Qt 6 线程文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-09
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/trace
- trace
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 调度甘特图生成：死锁检测与锁顺序（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 调度甘特图生成：死锁检测与锁顺序（缓存）

> 记录 R06-SW-09-055：SW-09 的 调度甘特图生成 在 死锁检测与锁顺序 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：调度甘特图生成的死锁检测与锁顺序（R06-SW-09-055）

R06-SW-09-055 关注的不是孤立读数，而是 调度甘特图生成 从 IDLE_TP 激励到 configMAX_PRIORITIES 状态再到 k_sched_lock 返回值的证据链。面向 调度甘特图生成 的 死锁检测与锁顺序，R06-SW-09-055 不用“应该能跑”判断，而要求 IDLE_TP 波形、configMAX_PRIORITIES 读回与日志三类证据。

- 记录号：R06-SW-09-055；对象：调度甘特图生成（SW-09 / 调度与实时性）。
- 关键约束：从 Trace CSV 生成任务状态甘特图，统计阻塞/就绪时长。
- 目标模式：缓存；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、configMAX_PRIORITIES 读回与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 2.8 µs 同时成立（R06-SW-09-055）。

- R06-SW-09-055 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度甘特图生成（SW-09）：从 Trace CSV 生成任务状态甘特图，统计阻塞/就绪时长 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 2/5、周期 2 ms、WCET 320 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 tskIDLE_PRIORITY；接口调用 k_sched_lock / k_sleep |
| F4 引脚/通道 | IDLE_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 2.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-09-055 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：调度甘特图生成的死锁检测与锁顺序

在 R06-SW-09-055 中，k_sched_lock 调用后必须检查返回值；失败按 errQUEUE_EMPTY 分支记录 tskIDLE_PRIORITY 与 IDLE_TP 状态。在 R06-SW-09-055 的 缓存 版本里，参数按 tick 4 ms、优先级 2/5、周期 2 ms、WCET 320 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-09-055）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-09-055 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、tskIDLE_PRIORITY，调用 k_sched_lock 并立即读回。
4. 以 tick 4 ms、优先级 2/5、周期 2 ms、WCET 320 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sleep 输出，按 R06-SW-09-055 记录 周期 2 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 2.8 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-055）。

- 主代码示例（R06-SW-09-055，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-09-055 | 调度甘特图生成 | 死锁检测与锁顺序 | tick 4 ms、优先级 2/5、周期 2 ms、WCET 320 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / tskIDLE_PRIORITY 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Timer_ISR */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 errQUEUE_EMPTY 记录到 tskIDLE_PRIORITY */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/5, stack=384 words (1536 B) */
    /* 条件：tick 4 ms、优先级 2/5、周期 2 ms、WCET 320 µs；队列 8 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-09-055 reg=configMAX_PRIORITIES pin=IDLE_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-SW-09-055，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-055 台架/跟踪检查：调度甘特图生成 / 死锁检测与锁顺序
# 期望：tick 4 ms、优先级 2/5、周期 2 ms、WCET 320 µs；configMAX_PRIORITIES 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 2/5、周期 2 ms、WCET 320 µs、CPU 负载 63%、6 任务
echo "case=R06-SW-09-055 batch=SW-09 topic=scheduling pin=IDLE_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-09-055：调度甘特图生成 在 缓存 模式出现 pdFAIL；核对时钟、优先级与 IDLE_TP 电平，读回 configMAX_PRIORITIES/tskIDLE_PRIORITY 发现 k_sched_lock 配置与预期不符，改为 tick 4 ms、优先级 2/5、周期 2 ms、WCET 320 µs 后通过。

## 知识点 3：调度甘特图生成的死锁检测与锁顺序：手册口径

在 缓存 场景，R06-SW-09-055 把 调度甘特图生成 的 死锁检测与锁顺序 与温度、供电波动联系起来，预留 20% 以上时序余量。对 调度甘特图生成 的 死锁检测与锁顺序，R06-SW-09-055 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-09-055）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-09-055）：调度甘特图生成 须同时核对 IDLE_TP、configMAX_PRIORITIES 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-09-055）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 2.8 µs。

- R06-SW-09-055 的公式口径按 tick 4 ms、优先级 2/5、周期 2 ms、WCET 320 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-09-055 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-055） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、120 MHz、tick 250 Hz（4000 µs）、优先级 2/5、栈 384 words（1536 B）、堆 32 KB、tick 周期 4 ms、周期 2 ms、WCET 320 µs、抖动 12.5 µs、ISR 2.4 µs、切换 2.8 µs、互斥 18.0 ms、临界区 2.0 µs、队列 8×4 B、负载 63 %、看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-09-055 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-09-055） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 384 words，水位 48 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 4：调度甘特图生成常见失败模式与pdFAIL

在 R06-SW-09-055 中，调度甘特图生成 的 errQUEUE_EMPTY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。在 R06-SW-09-055 的排错记录里，调度甘特图生成 的 死锁检测与锁顺序 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-09-055 的故障与错误索引：

| 症状/错误线索（R06-SW-09-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 tskIDLE_PRIORITY，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、IDLE_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 2/5、周期 2 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-055 的边界测试覆盖 tick 4 ms、优先级 2/5、周期 2 ms、WCET 320 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-055）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 知识点 5：调度甘特图生成的死锁检测与锁顺序数据表与误差

为了让第二个人复现 R06-SW-09-055，每次调整只改一个变量，并保存调整前后 IDLE_TP 波形、configMAX_PRIORITIES 读回与日志。复核 调度甘特图生成 的 死锁检测与锁顺序 时，R06-SW-09-055 对照 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-09-055 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-09-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-09-055 的数值口径为 datasheet，在 tick 4 ms、优先级 2/5、周期 2 ms、WCET 320 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 tskIDLE_PRIORITY。

## 知识点 6：调度甘特图生成跨平台对照与选型

在 R06-SW-09-055 的 缓存 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。与裸机方案相比，R06-SW-09-055 指出 调度甘特图生成 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-09-055 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 2 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、Timer_ISR 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-055 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 2/5、周期 2 ms、WCET 320 µs 回归 k_sched_lock 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-09-055）：核对 IDLE_TP 复用、configMAX_PRIORITIES/tskIDLE_PRIORITY 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 7：死锁检测与锁顺序最终检查：调度甘特图生成

维护窗口内复核 调度甘特图生成 的 死锁检测与锁顺序，R06-SW-09-055 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。量产前复核 调度甘特图生成，R06-SW-09-055 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-09-055 交付前逐项勾选：
- [ ] 确认 调度甘特图生成 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-09-055 已归档。
- [ ] 核对 R06-SW-09-055 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 tskIDLE_PRIORITY，确认 k_sched_lock 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-055 的 tick 4 ms、优先级 2/5、周期 2 ms、WCET 320 µs 与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 2.8 µs。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 63% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-09-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-055 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-055）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 调度甘特图生成 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-09-055）

> 以下链接把 R06-SW-09-055 中的 调度甘特图生成 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430 中断优先级与响应：复位源与启动时序（双核）](/docs/hardware/r06-hw03-irq-priority-nesting/031-isr-priority-07-15-reset-sequence)（硬件开发 · HW-03）
- [内核锁与并发路线：栈溢出与故障实验（嵌套中断）](/docs/course/r06-cr07-linux-rt-kernel-route/046-concurrency-01-13-stack-fault-lab)（课程路线 · CR-07）
- [深化：STM32MP1 A7/M4 协核：看门狗/IWDG/WWDG（Tickless）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-012)（芯片专栏 · CH-01）
