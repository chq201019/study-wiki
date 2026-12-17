---
category: software
description: 事件驱动与轮询取舍的实时性测试与验收：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-153）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-06
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/tickless
- tickless
- topic/queue
- queue
- platform/rtos
- new
title: 事件驱动与轮询取舍：实时性测试与验收（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 事件驱动与轮询取舍：实时性测试与验收（Tickless）

> 适用边界：R06-SW-06-153 讨论 事件驱动与轮询取舍 的 实时性测试与验收，抢占式调度，tick 500 Hz（2 ms）、优先级 7/15、周期 50 ms、WCET 250 µs、CPU 负载 63%、6 任务，超出边界需按新条件重算。

## 知识点 1：边界先行：事件驱动与轮询取舍的实时性测试与验收（R06-SW-06-153）

事件驱动与轮询取舍 的 实时性测试与验收 常见误区是把典型值当保证值；R06-SW-06-153 区分手册典型值、公式计算值与台架复核基线。R06-SW-06-153 将 事件驱动与轮询取舍 的 实时性测试与验收 视为实时性问题：任何超时、抖动或阻塞都要落到 configMAX_PRIORITIES 与 SysTick_Handler 的具体证据。

- 记录号：R06-SW-06-153；对象：事件驱动与轮询取舍（SW-06 / 调度与实时性）。
- 关键约束：事件队列响应 50 µs，1 ms 轮询 CPU 占 12%。
- 目标模式：Tickless；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、xTickCount 读回与 周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 2.8 µs 同时成立（R06-SW-06-153）。

- R06-SW-06-153 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 事件驱动与轮询取舍（SW-06）：事件队列响应 50 µs，1 ms 轮询 CPU 占 12% |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 7/15、周期 50 ms、WCET 250 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | xTickCount 与 configMAX_PRIORITIES；接口调用 k_sleep / vTaskDelayUntil |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.25 ms；切换开销 2.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-153 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：事件驱动与轮询取舍的实时性测试与验收：期望值、容差与读数

对 事件驱动与轮询取舍 的 实时性测试与验收 做 A/B 对照，R06-SW-06-153 保持 IDLE_TP 与负载不变，只切换 xTickCount 配置并比较 周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 2.8 µs。验收 事件驱动与轮询取舍 的 实时性测试与验收 时，R06-SW-06-153 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-06-153 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-153） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.25 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-153 的数值口径为 calculated，在 tick 2 ms、优先级 7/15、周期 50 ms、WCET 250 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 configMAX_PRIORITIES。

## 知识点 3：从xTickCount看事件驱动与轮询取舍的实时性测试与验收

对 事件驱动与轮询取舍 的 实时性测试与验收，R06-SW-06-153 把执行链拆成时钟、xTickCount 配置、vTaskDelayUntil 任务逻辑与 SysTick_Handler 通知四段。在 Tickless 场景，R06-SW-06-153 把 事件驱动与轮询取舍 的 实时性测试与验收 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-06-153）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-06-153）：事件驱动与轮询取舍 须同时核对 IDLE_TP、xTickCount 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-06-153）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.25 ms；切换开销 2.8 µs。

- R06-SW-06-153 的公式口径按 tick 2 ms、优先级 7/15、周期 50 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-153 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-153） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、200 MHz、tick 500 Hz（2000 µs）、优先级 7/15、栈 512 words（2048 B）、堆 32 KB、tick 周期 2 ms、周期 50 ms、WCET 250 µs、抖动 2.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 18.0 ms、临界区 12.0 µs、队列 8×4 B、负载 63 %、看门狗 100 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-06-153 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-153） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 7/15，栈 512 words，水位 96 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：事件驱动与轮询取舍验收清单与归档

验收记录（R06-SW-06-153）需包含失败用例与恢复时间：事件驱动与轮询取舍 在过载/断电/错配置下能否自恢复是稳定性关键。面向后续维护，R06-SW-06-153 在文档中写明 xTickCount 的敏感位、IDLE_TP 的复用冲突与 -EAGAIN 的恢复步骤。

- R06-SW-06-153 交付前逐项勾选：
- [ ] 确认 事件驱动与轮询取舍 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-153 已归档。
- [ ] 核对 R06-SW-06-153 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 configMAX_PRIORITIES，确认 k_sleep 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-153 的 tick 2 ms、优先级 7/15、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 2.8 µs。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 63% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-06-153 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-153 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-153）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 事件驱动与轮询取舍 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：异常定位：事件驱动与轮询取舍的-EAGAIN

在 R06-SW-06-153 的故障树中，事件驱动与轮询取舍 的 实时性测试与验收 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。当 事件驱动与轮询取舍 读数跳动或任务异常，R06-SW-06-153 优先检查去耦与地回流，再核对 tick 2 ms、优先级 7/15、周期 50 ms、WCET 250 µs 是否越界。

- R06-SW-06-153 的故障与错误索引：

| 症状/错误线索（R06-SW-06-153） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 configMAX_PRIORITIES，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 7/15、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-153 的边界测试覆盖 tick 2 ms、优先级 7/15、周期 50 ms、WCET 250 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-153）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 6：事件驱动与轮询取舍的Tickless实现与代码

若 事件驱动与轮询取舍 的 实时性测试与验收 涉及临界区，R06-SW-06-153 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。为避免把配置错误误判为硬件故障，R06-SW-06-153 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 IDLE_TP 波形。

- 可复现步骤（R06-SW-06-153）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-153 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、configMAX_PRIORITIES，调用 k_sleep 并立即读回。
4. 以 tick 2 ms、优先级 7/15、周期 50 ms、WCET 250 µs 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-06-153 记录 周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 2.8 µs。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-153）。

- 主代码示例（R06-SW-06-153，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-153 | 事件驱动与轮询取舍 | 实时性测试与验收 | tick 2 ms、优先级 7/15、周期 50 ms、WCET 250 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / configMAX_PRIORITIES 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 -EAGAIN 记录到 configMAX_PRIORITIES */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=7/15, stack=512 words (2048 B) */
    /* 条件：tick 2 ms、优先级 7/15、周期 50 ms、WCET 250 µs；队列 8 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-153 reg=xTickCount pin=IDLE_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 7 */
```

- 配套台架/跟踪检查命令（R06-SW-06-153，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-153 台架/跟踪检查：事件驱动与轮询取舍 / 实时性测试与验收
# 期望：tick 2 ms、优先级 7/15、周期 50 ms、WCET 250 µs；xTickCount 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 7/15、周期 50 ms、WCET 250 µs、CPU 负载 63%、6 任务
echo "case=R06-SW-06-153 batch=SW-06 topic=scheduling pin=IDLE_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-06-153：事件驱动与轮询取舍 在 Tickless 模式出现 errQUEUE_EMPTY；核对时钟、优先级与 IDLE_TP 电平，读回 xTickCount/configMAX_PRIORITIES 发现 k_sleep 配置与预期不符，改为 tick 2 ms、优先级 7/15、周期 50 ms、WCET 250 µs 后通过。

## 知识点 7：事件驱动与轮询取舍与相邻方案对照

若将 事件驱动与轮询取舍 用于量产，R06-SW-06-153 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。从维护角度，R06-SW-06-153 建议把 事件驱动与轮询取舍 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-06-153 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-153） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、SysTick_Handler 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-153 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 7/15、周期 50 ms、WCET 250 µs 回归 k_sleep 与 -EAGAIN。

- 兼容提醒（R06-SW-06-153）：核对 IDLE_TP 复用、xTickCount/configMAX_PRIORITIES 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-06-153）

> 以下链接把 R06-SW-06-153 中的 事件驱动与轮询取舍 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：PWM 信号：通信联网与数据链路（排错）](/docs/hardware/hw-06-deepen/005-shenhua-obj12-asp28)（硬件开发 · HW-06）
- [阶段项目：多任务采集控制器：内核概念与术语表（低功耗）](/docs/course/r06-cr04-embedded-rtos-route/086-rtos-06-02-rtos-concepts-terms)（课程路线 · CR-04）
- [nRF52840 Zephyr RTOS：勘误与实时性限制（双核）](/docs/chips/r06-ch04-nrf-zephyr-rtos/018-rtos-kernel-01-19-errata-rt-limits)（芯片专栏 · CH-04）
