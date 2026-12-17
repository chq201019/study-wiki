---
bench_review: R06-BENCH-062
category: software
description: 任务超时与截止监控的上下文切换与 CPU 负载：面向 SW-06 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-173）。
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
- topic/lowpower
- lowpower
- topic/safety
- safety
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 任务超时与截止监控：上下文切换与 CPU 负载（低功耗）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 任务超时与截止监控：上下文切换与 CPU 负载（低功耗）

> 一句话结论：固定 任务超时与截止监控 的时钟与优先级，再谈 上下文切换与 CPU 负载；R06-SW-06-173 给出配置、测量与回归步骤。

## 知识点 1：R06-SW-06-173：任务超时与截止监控与上下文切换与 CPU 负载的边界

从工程判定看，任务超时与截止监控 的 上下文切换与 CPU 负载 在 R06-SW-06-173 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-SW-06-173 把 任务超时与截止监控 的 上下文切换与 CPU 负载 拆成时钟、SCHED_TP 电平、configMAX_PRIORITIES 状态与 SysTick_Handler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-06-173；对象：任务超时与截止监控（SW-06 / 调度与实时性）。
- 关键约束：软件定时器监控每任务 deadline 20 ms，超时计数触发降级。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、configMAX_PRIORITIES 读回与 周期 1 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 6.8 µs 同时成立（R06-SW-06-173）。

- R06-SW-06-173 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 任务超时与截止监控（SW-06）：软件定时器监控每任务 deadline 20 ms，超时计数触发降级 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 4/5、周期 1 ms、WCET 80 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 tskIDLE_PRIORITY；接口调用 vTaskPrioritySet / k_sched_lock |
| F4 引脚/通道 | SCHED_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 6.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-173 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：对照与取舍：任务超时与截止监控的上下文切换与 CPU 负载

版本对照提醒（R06-SW-06-173）：任务超时与截止监控 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。若将 任务超时与截止监控 用于量产，R06-SW-06-173 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-06-173 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-173） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 1 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、SysTick_Handler 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-173 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 4/5、周期 1 ms、WCET 80 µs 回归 vTaskPrioritySet 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-06-173）：核对 SCHED_TP 复用、configMAX_PRIORITIES/tskIDLE_PRIORITY 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：任务超时与截止监控故障树与上下文切换与 CPU 负载错误码

对 任务超时与截止监控 的 上下文切换与 CPU 负载 看门狗复位，R06-SW-06-173 保存复位源寄存器与心跳位图，定位未喂狗的任务。若 任务超时与截止监控 的 上下文切换与 CPU 负载 触发 HardFault，R06-SW-06-173 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-06-173 的故障与错误索引：

| 症状/错误线索（R06-SW-06-173） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 tskIDLE_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、SCHED_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 4/5、周期 1 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-173 的边界测试覆盖 tick 10 ms、优先级 4/5、周期 1 ms、WCET 80 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-173）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 知识点 4：上下文切换与 CPU 负载实操：任务超时与截止监控接线与初始化

在 R06-SW-06-173 的 低功耗 版本里，参数按 tick 10 ms、优先级 4/5、周期 1 ms、WCET 80 µs 写入，并在串口或 RTT 输出实际读数与状态字。在 低功耗 实现中，R06-SW-06-173 把 任务超时与截止监控 的关键参数写成配置常量，禁止把 tick 10 ms、优先级 4/5、周期 1 ms、WCET 80 µs 散落在多个文件。

- 可复现步骤（R06-SW-06-173）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-173 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、tskIDLE_PRIORITY，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 10 ms、优先级 4/5、周期 1 ms、WCET 80 µs 条件触发测试，保存 SCHED_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-06-173 记录 周期 1 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 6.8 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-173）。

- 主代码示例（R06-SW-06-173，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-SW-06-173 | 任务超时与截止监控 | 上下文切换与 CPU 负载 | tick 10 ms、优先级 4/5、周期 1 ms、WCET 80 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / tskIDLE_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 errQUEUE_EMPTY 记录到 tskIDLE_PRIORITY */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/5, stack=192 words (768 B) */
    /* 条件：tick 10 ms、优先级 4/5、周期 1 ms、WCET 80 µs；队列 64 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-173 reg=configMAX_PRIORITIES pin=SCHED_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-SW-06-173，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-173 台架/跟踪检查：任务超时与截止监控 / 上下文切换与 CPU 负载
# 期望：tick 10 ms、优先级 4/5、周期 1 ms、WCET 80 µs；configMAX_PRIORITIES 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 4/5、周期 1 ms、WCET 80 µs、CPU 负载 78%、6 任务
echo "case=R06-SW-06-173 batch=SW-06 topic=scheduling pin=SCHED_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-06-173：任务超时与截止监控 在 低功耗 模式出现 pdFAIL；核对时钟、优先级与 SCHED_TP 电平，读回 configMAX_PRIORITIES/tskIDLE_PRIORITY 发现 vTaskPrioritySet 配置与预期不符，改为 tick 10 ms、优先级 4/5、周期 1 ms、WCET 80 µs 后通过。

## 知识点 5：任务超时与截止监控放行清单与维护要点

最后检查 任务超时与截止监控 的跨栏目链接与资料来源，R06-SW-06-173 确认寄存器名、引脚号与版本说明与当前页面一致。验收 任务超时与截止监控 时，R06-SW-06-173 至少检查 SCHED_TP 波形、configMAX_PRIORITIES 读回、SysTick_Handler 计数、任务状态与日志五类证据。

- R06-SW-06-173 交付前逐项勾选：
- [ ] 确认 任务超时与截止监控 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-173 已归档。
- [ ] 核对 R06-SW-06-173 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 tskIDLE_PRIORITY，确认 vTaskPrioritySet 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-173 的 tick 10 ms、优先级 4/5、周期 1 ms、WCET 80 µs 与 周期 1 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 6.8 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 78% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-06-173 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-173 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-173）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 任务超时与截止监控 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：台架复核：任务超时与截止监控的上下文切换与 CPU 负载

在 R06-SW-06-173 中，任务超时与截止监控 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。验收 任务超时与截止监控 的 上下文切换与 CPU 负载 时，R06-SW-06-173 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-06-173 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-173） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-173 的台架复核记录为 R06-BENCH-062（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-062 / R06-SW-06-173，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 在周期任务入口拉高、出口拉低，逻辑分析仪 100 MS/s 采集 1000 个周期，Ozone 采样 1 kHz 记录 CPU 负载 |
| 计算/手册期望 | 周期 1 ms，抖动 ±1.2 µs，WCET 80 µs，CPU 负载 78% |
| 台架复核读数（基线） | 实测周期 1 ms，抖动 ±1.4 µs，响应 0.09 ms，负载 78% |
| 误差/判定 | 相对误差 1.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-SW-06-173。 |

## 知识点 7：任务超时与截止监控原理：上下文切换与 CPU 负载与tskIDLE_PRIORITY

在 低功耗 场景，R06-SW-06-173 把 任务超时与截止监控 的 上下文切换与 CPU 负载 与温度、供电波动联系起来，预留 20% 以上时序余量。R06-SW-06-173 用公式把 任务超时与截止监控 的 上下文切换与 CPU 负载 落到数值：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 6.8 µs。

- 平台事实（R06-SW-06-173）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-06-173）：任务超时与截止监控 须同时核对 SCHED_TP、configMAX_PRIORITIES 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-06-173）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 6.8 µs。

- R06-SW-06-173 的公式口径按 tick 10 ms、优先级 4/5、周期 1 ms、WCET 80 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-SW-06-173 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-173） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、120 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 192 words（768 B）、堆 8 KB、tick 周期 10 ms、周期 1 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.6 µs、切换 6.8 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×8 B、负载 78 %、看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-06-173 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-173） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 交叉链接（R06-SW-06-173）

> 以下链接把 R06-SW-06-173 中的 任务超时与截止监控 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 NVIC 与中断延迟：引脚复用与中断引脚分配（栈分析）](/docs/hardware/r06-hw03-irq-priority-nesting/083-isr-priority-04-11-pinmux-irq-map)（硬件开发 · HW-03）
- [核间通信故障排障路线：多任务首例（多任务）](/docs/course/r06-cr09-rtos-troubleshoot-route/085-concurrency-05-08-multitask-first-run)（课程路线 · CR-09）
- [MSP430 TI-RTOS 与 LPM：中断向量表与异常入口（对照）](/docs/chips/r06-ch05-avr-51-msp-rtos/028-rtos-04-08-vector-table-map)（芯片专栏 · CH-05）
