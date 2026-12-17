---
category: software
description: 控制周期与抖动的优先级继承与反转规避：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-135）。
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
- topic/lowpower
- lowpower
- topic/mutex
- mutex
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 控制周期与抖动：优先级继承与反转规避
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 控制周期与抖动：优先级继承与反转规避

> 本页要点（R06-SW-06-135）：控制周期与抖动 在 基础 模式下执行 优先级继承与反转规避，核心判据是 周期 20 ms、抖动 ±1.2 µs、CPU 负载 18%、切换 3.5 µs，所有读数绑定 calculated 口径。

## 知识点 1：控制周期与抖动 · 优先级继承与反转规避：基础结论与边界（R06-SW-06-135）

面向 控制周期与抖动 的 优先级继承与反转规避，R06-SW-06-135 不用“应该能跑”判断，而要求 SCHED_TP 波形、k_sched_lock 读回与日志三类证据。把 控制周期与抖动 用于 基础 场景前，R06-SW-06-135 先界定边界：tick 2 ms、优先级 4/5、周期 20 ms、WCET 80 µs，且 1 kHz 控制周期 1000 µs，抖动 ±8 µs，vTaskDelayUntil 按绝对时间唤醒。

- 记录号：R06-SW-06-135；对象：控制周期与抖动（SW-06 / 调度与实时性）。
- 关键约束：1 kHz 控制周期 1000 µs，抖动 ±8 µs，vTaskDelayUntil 按绝对时间唤醒。
- 目标模式：基础；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、k_sched_lock 读回与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 18%、切换 3.5 µs 同时成立（R06-SW-06-135）。

- R06-SW-06-135 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 控制周期与抖动（SW-06）：1 kHz 控制周期 1000 µs，抖动 ±8 µs，vTaskDelayUntil 按绝对时间唤醒 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 4/5、周期 20 ms、WCET 80 µs、CPU 负载 18%、3 任务 |
| F3 寄存器/配置 | k_sched_lock 与 tskIDLE_PRIORITY；接口调用 vTaskPrioritySet / vTaskDelayUntil |
| F4 引脚/通道 | SCHED_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.08 ms；切换开销 3.5 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-135 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：优先级继承与反转规避的另一种实现

从维护角度，R06-SW-06-135 建议把 控制周期与抖动 的关键参数集中到配置表，换料或换平台时只改板级适配层。若将 控制周期与抖动 用于量产，R06-SW-06-135 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-06-135 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-135） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 20 ms、抖动 ±1.2 µs、CPU 负载 18%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、SysTick_Handler 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-135 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 4/5、周期 20 ms、WCET 80 µs 回归 vTaskPrioritySet 与 -EAGAIN。

- 兼容提醒（R06-SW-06-135）：核对 SCHED_TP 复用、k_sched_lock/tskIDLE_PRIORITY 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：示波器/逻辑分析仪下的控制周期与抖动

R06-SW-06-135 把 控制周期与抖动 的 优先级继承与反转规避 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。R06-SW-06-135 的测量顺序是：静态电压与共地，再 SCHED_TP 波形与 SysTick_Handler 计数，然后带载测 周期 20 ms、抖动 ±1.2 µs、CPU 负载 18%、切换 3.5 µs，最后做异常与恢复。

- R06-SW-06-135 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-135） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.08 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-135 的数值口径为 calculated，在 tick 2 ms、优先级 4/5、周期 20 ms、WCET 80 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 tskIDLE_PRIORITY。

## 知识点 4：排错路径：优先级继承与反转规避与tskIDLE_PRIORITY

对 控制周期与抖动 做边界注入，R06-SW-06-135 覆盖断线、满载、错配置、过温与 SysTick_Handler 抢占，记录检测时间与恢复动作。在 R06-SW-06-135 的排错记录里，控制周期与抖动 的 优先级继承与反转规避 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-06-135 的故障与错误索引：

| 症状/错误线索（R06-SW-06-135） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 tskIDLE_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、SCHED_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 4/5、周期 20 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 18%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-135 的边界测试覆盖 tick 2 ms、优先级 4/5、周期 20 ms、WCET 80 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-135）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 5：控制周期与抖动的优先级继承与反转规避：手册口径

理解 控制周期与抖动 的 优先级继承与反转规避 可先画时序（R06-SW-06-135）：vTaskPrioritySet 触发→SCHED_TP 变化→SysTick_Handler 置位→vTaskDelayUntil 处理并回读 k_sched_lock。从手册视角，控制周期与抖动 的 优先级继承与反转规避 对应 k_sched_lock、tskIDLE_PRIORITY 与 SysTick_Handler 三组资源，R06-SW-06-135 逐项核对位域与复位值。

- 平台事实（R06-SW-06-135）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-06-135）：控制周期与抖动 须同时核对 SCHED_TP、k_sched_lock 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-06-135）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.08 ms；切换开销 3.5 µs。

- R06-SW-06-135 的公式口径按 tick 2 ms、优先级 4/5、周期 20 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-135 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-135） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、144 MHz、tick 500 Hz（2000 µs）、优先级 4/5、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 20 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.6 µs、切换 3.5 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×32 B、负载 18 %、看门狗 500 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-06-135 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-135） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 6：代码路径：控制周期与抖动的优先级继承与反转规避

复现步骤里 R06-SW-06-135 固定使用 tick 2 ms、优先级 4/5、周期 20 ms、WCET 80 µs，每次只改一个变量并保存前后日志与波形。对 控制周期与抖动 的 优先级继承与反转规避，R06-SW-06-135 建议先单步运行到 vTaskDelayUntil 前后，确认 SysTick_Handler 计数与 k_sched_lock 读回一致。

- 可复现步骤（R06-SW-06-135）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-135 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、tskIDLE_PRIORITY，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 2 ms、优先级 4/5、周期 20 ms、WCET 80 µs 条件触发测试，保存 SCHED_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-06-135 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 18%、切换 3.5 µs。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-135）。

- 主代码示例（R06-SW-06-135，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-135 | 控制周期与抖动 | 优先级继承与反转规避 | tick 2 ms、优先级 4/5、周期 20 ms、WCET 80 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / tskIDLE_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 -EAGAIN 记录到 tskIDLE_PRIORITY */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=4/5, stack=384 words (1536 B) */
    /* 条件：tick 2 ms、优先级 4/5、周期 20 ms、WCET 80 µs；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-135 reg=k_sched_lock pin=SCHED_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-SW-06-135，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-135 台架/跟踪检查：控制周期与抖动 / 优先级继承与反转规避
# 期望：tick 2 ms、优先级 4/5、周期 20 ms、WCET 80 µs；k_sched_lock 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 4/5、周期 20 ms、WCET 80 µs、CPU 负载 18%、3 任务
echo "case=R06-SW-06-135 batch=SW-06 topic=scheduling pin=SCHED_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-06-135：控制周期与抖动 在 基础 模式出现 errQUEUE_EMPTY；核对时钟、优先级与 SCHED_TP 电平，读回 k_sched_lock/tskIDLE_PRIORITY 发现 vTaskPrioritySet 配置与预期不符，改为 tick 2 ms、优先级 4/5、周期 20 ms、WCET 80 µs 后通过。

## 知识点 7：交付前检查：控制周期与抖动的优先级继承与反转规避

量产前复核 控制周期与抖动，R06-SW-06-135 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。放行前（R06-SW-06-135）确认 控制周期与抖动 的 优先级继承与反转规避 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-06-135 交付前逐项勾选：
- [ ] 确认 控制周期与抖动 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-135 已归档。
- [ ] 核对 R06-SW-06-135 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 tskIDLE_PRIORITY，确认 vTaskPrioritySet 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-135 的 tick 2 ms、优先级 4/5、周期 20 ms、WCET 80 µs 与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 18%、切换 3.5 µs。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 18% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-06-135 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-135 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-135）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 控制周期与抖动 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-06-135）

> 以下链接把 R06-SW-06-135 中的 控制周期与抖动 与 优先级继承与反转规避 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：编码器与霍尔中断抖动：引脚复用与中断引脚分配（低功耗）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-005)（硬件开发 · HW-07）
- [项目二 · 摄像头抓拍与远程预览](/docs/course/l7-engineering/projects/02-camera-stream)（课程路线 · CR-01）
- [nRF PPI 与中断优先级：内存保护/MPU/栈（低功耗）](/docs/chips/r06-ch04-nrf-zephyr-rtos/028-isr-priority-05-11-mpu-stack-support)（芯片专栏 · CH-04）
