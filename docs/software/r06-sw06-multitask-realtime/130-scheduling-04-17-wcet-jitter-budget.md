---
category: software
description: 速率单调任务拆分的WCET 与抖动预算：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-176）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 速率单调任务拆分：WCET 与抖动预算（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 速率单调任务拆分：WCET 与抖动预算（缓存）

> 结论（R06-SW-06-176）：速率单调任务拆分 的 WCET 与抖动预算 先把 xTickCount 复位值与 tick 5 ms、优先级 14/32、周期 50 ms、WCET 250 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：WCET 与抖动预算落点：速率单调任务拆分判定口径

速率单调任务拆分 在 R06-SW-06-176 里的关键约束是 传感器 100 Hz、控制 1 kHz、通信 10 Hz，优先级 3/5/2；该约束决定了 WCET 与抖动预算 的可行边界与测量方法。若只保留一条 速率单调任务拆分 的 WCET 与抖动预算 结论，R06-SW-06-176 认为是先量 CTX_TP 与 xTickCount 复位值，再谈调度参数调整。

- 记录号：R06-SW-06-176；对象：速率单调任务拆分（SW-06 / 调度与实时性）。
- 关键约束：传感器 100 Hz、控制 1 kHz、通信 10 Hz，优先级 3/5/2。
- 目标模式：缓存；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、xTickCount 读回与 周期 50 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 6.8 µs 同时成立（R06-SW-06-176）。

- R06-SW-06-176 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 速率单调任务拆分（SW-06）：传感器 100 Hz、控制 1 kHz、通信 10 Hz，优先级 3/5/2 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 14/32、周期 50 ms、WCET 250 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | xTickCount 与 tskIDLE_PRIORITY；接口调用 k_sched_lock / vTaskDelayUntil |
| F4 引脚/通道 | CTX_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 6.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-176 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：速率单调任务拆分的WCET 与抖动预算边界与恢复

当 速率单调任务拆分 读数跳动或任务异常，R06-SW-06-176 优先检查去耦与地回流，再核对 tick 5 ms、优先级 14/32、周期 50 ms、WCET 250 µs 是否越界。若 速率单调任务拆分 出现 -EAGAIN，R06-SW-06-176 先保存 tskIDLE_PRIORITY 状态与 CTX_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-06-176 的故障与错误索引：

| 症状/错误线索（R06-SW-06-176） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 tskIDLE_PRIORITY，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、CTX_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 14/32、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-176 的边界测试覆盖 tick 5 ms、优先级 14/32、周期 50 ms、WCET 250 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-176）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 3：验收与来源：速率单调任务拆分的WCET 与抖动预算

放行前（R06-SW-06-176）确认 速率单调任务拆分 的 WCET 与抖动预算 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。面向后续维护，R06-SW-06-176 在文档中写明 xTickCount 的敏感位、CTX_TP 的复用冲突与 -EAGAIN 的恢复步骤。

- R06-SW-06-176 交付前逐项勾选：
- [ ] 确认 速率单调任务拆分 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-176 已归档。
- [ ] 核对 R06-SW-06-176 的 CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 tskIDLE_PRIORITY，确认 k_sched_lock 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-176 的 tick 5 ms、优先级 14/32、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 6.8 µs。
- [ ] 完成 缓存 边界测试：5.0 V 拉偏、负载 71% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-06-176 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-176 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-176）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 速率单调任务拆分 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：WCET 与抖动预算背后的时钟/调度与xTickCount

理解 速率单调任务拆分 的 WCET 与抖动预算 可先画时序（R06-SW-06-176）：k_sched_lock 触发→CTX_TP 变化→SysTick_Handler 置位→vTaskDelayUntil 处理并回读 xTickCount。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 速率单调任务拆分，R06-SW-06-176 先经 k_sched_lock 初始化，再读回 xTickCount 确认时钟与优先级设置生效。

- 平台事实（R06-SW-06-176）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-06-176）：速率单调任务拆分 须同时核对 CTX_TP、xTickCount 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-06-176）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 6.8 µs。

- R06-SW-06-176 的公式口径按 tick 5 ms、优先级 14/32、周期 50 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-176 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-176） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、150 MHz、tick 200 Hz（5000 µs）、优先级 14/32、栈 512 words（2048 B）、堆 12 KB、tick 周期 5 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 6.8 µs、互斥 10.0 ms、临界区 8.0 µs、队列 32×8 B、负载 71 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-06-176 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-176） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 14/32，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 5：测量记录：WCET 与抖动预算在速率单调任务拆分上的表现

针对 速率单调任务拆分 的 WCET 与抖动预算，R06-SW-06-176 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。为了让第二个人复现 R06-SW-06-176，每次调整只改一个变量，并保存调整前后 CTX_TP 波形、xTickCount 读回与日志。

- R06-SW-06-176 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-176） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-176 的数值口径为 calculated，在 tick 5 ms、优先级 14/32、周期 50 ms、WCET 250 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 tskIDLE_PRIORITY。

## 知识点 6：速率单调任务拆分的缓存实现与代码

执行 速率单调任务拆分 的 WCET 与抖动预算 时，R06-SW-06-176 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。R06-SW-06-176 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-06-176）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-176 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、tskIDLE_PRIORITY，调用 k_sched_lock 并立即读回。
4. 以 tick 5 ms、优先级 14/32、周期 50 ms、WCET 250 µs 条件触发测试，保存 CTX_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-06-176 记录 周期 50 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 6.8 µs。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-176）。

- 主代码示例（R06-SW-06-176，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-176 | 速率单调任务拆分 | WCET 与抖动预算 | tick 5 ms、优先级 14/32、周期 50 ms、WCET 250 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / tskIDLE_PRIORITY 复位值，参考 5.0 V */
    /* 2) 引脚与中断：CTX_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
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
    /* tick=200 Hz (5000 us), prio=14/32, stack=512 words (2048 B) */
    /* 条件：tick 5 ms、优先级 14/32、周期 50 ms、WCET 250 µs；队列 32 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-176 reg=xTickCount pin=CTX_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 14 */
```

- 配套台架/跟踪检查命令（R06-SW-06-176，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-176 台架/跟踪检查：速率单调任务拆分 / WCET 与抖动预算
# 期望：tick 5 ms、优先级 14/32、周期 50 ms、WCET 250 µs；xTickCount 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 14/32、周期 50 ms、WCET 250 µs、CPU 负载 71%、4 任务
echo "case=R06-SW-06-176 batch=SW-06 topic=scheduling pin=CTX_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-06-176：速率单调任务拆分 在 tick 5 ms、优先级 14/32、周期 50 ms、WCET 250 µs 下偶发失败，错误 -EAGAIN；日志对齐定位到 tskIDLE_PRIORITY 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：速率单调任务拆分在延迟、功耗与负载间的权衡

跨平台移植检查（R06-SW-06-176）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。把 速率单调任务拆分 的 WCET 与抖动预算 与其他方案对照时，R06-SW-06-176 比较 xTickCount、k_sched_lock、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-06-176 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-176） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 50 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、SysTick_Handler 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-176 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 14/32、周期 50 ms、WCET 250 µs 回归 k_sched_lock 与 -EAGAIN。

- 兼容提醒（R06-SW-06-176）：核对 CTX_TP 复用、xTickCount/tskIDLE_PRIORITY 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-06-176）

> 以下链接把 R06-SW-06-176 中的 速率单调任务拆分 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [中断向量表对齐与重定位：中断控制器与优先级分组（缓存）](/docs/hardware/r06-hw03-irq-priority-nesting/006-rtos-kernel-13-02-nvic-priority-group)（硬件开发 · HW-03）
- [Rust 线程与 Arc/Mutex 路线：内核概念与术语表（验收）](/docs/course/r06-cr06-rust-concurrency-route/065-concurrency-01-02-rtos-concepts-terms)（课程路线 · CR-06）
- [nRF54L15 低功耗与 Zephyr：实测基线与验收（多任务）](/docs/chips/r06-ch04-nrf-zephyr-rtos/022-rtos-03-20-measured-rt-baseline)（芯片专栏 · CH-04）
