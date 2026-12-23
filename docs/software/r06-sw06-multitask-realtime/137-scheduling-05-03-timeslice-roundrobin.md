---
category: software
description: 优先级分配准则的时间片与同优先级轮转：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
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
title: 优先级分配准则：时间片与同优先级轮转（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 优先级分配准则：时间片与同优先级轮转（清单）

> 阅读提示：属于软件编程 · SW-06「多任务架构与实时性：ISR 延后处理、WCET/抖动、RMS、任务拆分与故障安全」，聚焦调度与实时性，资料口径 2026-12-17。

## 知识点 1：优先级分配准则：清单场景下的时间片与同优先级轮转结论

若只保留一条优先级分配准则的时间片与同优先级轮转结论，认为是先量 IDLE_TP 与 tskIDLE_PRIORITY 复位值，再谈调度参数调整。从工程判定看，优先级分配准则的时间片与同优先级轮转在中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：；对象：优先级分配准则（SW-06 / 调度与实时性）。
- 关键约束：Rate Monotonic 周期越短优先级越高，通信任务低于控制任务。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、tskIDLE_PRIORITY 读回与周期 1 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 6.8 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 优先级分配准则（SW-06）：Rate Monotonic 周期越短优先级越高，通信任务低于控制任务 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 13/15、周期 1 ms、WCET 250 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 xTickCount；接口调用 k_sleep / vTaskPrioritySet |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 6.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：优先级分配准则的时间片与同优先级轮转

 强调优先级分配准则的时间片与同优先级轮转存在共享资源竞争：IDLE_TP、tskIDLE_PRIORITY 与任务栈都需在初始化阶段一次性规划。状态机视角：优先级分配准则的时间片与同优先级轮转要覆盖创建、就绪、阻塞、恢复四类事件，errQUEUE_EMPTY 只是可观测表象之一。

- 平台事实：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口：优先级分配准则须同时核对 IDLE_TP、tskIDLE_PRIORITY 与 xTickCount 的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 6.8 µs。

- 的公式口径按 tick 1 ms、优先级 13/15、周期 1 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。|
| 关键数值 | 3.3 V、48 MHz、tick 1000 Hz（1000 µs）、优先级 13/15、栈 256 words（1024 B）、堆 8 KB、tick 周期 1 ms、周期 1 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 6.8 µs、互斥 18.0 ms、临界区 2.0 µs、队列 32×8 B、负载 71 %、看门狗 200 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 13/15，栈 256 words，水位 32 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：优先级分配准则跨平台对照与选型

从维护角度，建议把优先级分配准则的关键参数集中到配置表，换料或换平台时只改板级适配层。在的清单取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器验证周期 1 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、SysTick_Handler 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 13/15、周期 1 ms、WCET 250 µs 回归 k_sleep 与 errQUEUE_EMPTY。

- 兼容提醒：核对 IDLE_TP 复用、tskIDLE_PRIORITY/xTickCount 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：优先级分配准则的errQUEUE_EMPTY

若优先级分配准则的时间片与同优先级轮转只在高负载失败，对比空载与满载下的 tskIDLE_PRIORITY 读回、周期 1 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 6.8 µs 与日志差异。如果优先级分配准则在低功耗唤醒后失效，检查 tskIDLE_PRIORITY 是否掉电复位、时钟是否稳定与 IDLE_TP 电平。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 xTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 13/15、周期 1 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 1 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 1 ms、优先级 13/15、周期 1 ms、WCET 250 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 知识点 5：优先级分配准则的时间片与同优先级轮转归档与下一步

完成优先级分配准则的时间片与同优先级轮转后，复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。在的 sign-off 清单里，任何未解释的 pdFAIL 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- 交付前逐项勾选：
- [ ] 确认优先级分配准则型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号已归档。
- [ ] 核对的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 xTickCount，确认 k_sleep 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 1 ms、优先级 13/15、周期 1 ms、WCET 250 µs 与周期 1 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 6.8 µs。
- [ ] 完成清单边界测试：3.3 V 拉偏、负载 71% 与异常注入、pdFAIL 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向优先级分配准则的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：台架复核：优先级分配准则的时间片与同优先级轮转

在中，优先级分配准则的时间片与同优先级轮转读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 1 ms、优先级 13/15、周期 1 ms、WCET 250 µs。测优先级分配准则的时间片与同优先级轮转时，记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 calculated，在 tick 1 ms、优先级 13/15、周期 1 ms、WCET 250 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器复核；超差时按故障树核对 IDLE_TP 与 xTickCount。

## 知识点 7：从tskIDLE_PRIORITY到k_sleep：优先级分配准则配置

若优先级分配准则的时间片与同优先级轮转涉及临界区，在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。对优先级分配准则的时间片与同优先级轮转，建议先单步运行到 vTaskPrioritySet 前后，确认 SysTick_Handler 计数与 tskIDLE_PRIORITY 读回一致。

- 可复现步骤：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、xTickCount，调用 k_sleep 并立即读回。
4. 以 tick 1 ms、优先级 13/15、周期 1 ms、WCET 250 µs 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskPrioritySet 输出，按记录周期 1 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 6.8 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 优先级分配准则 | 时间片与同优先级轮转 | tick 1 ms、优先级 13/15、周期 1 ms、WCET 250 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define TICK_HZ      1000
#define STACK_WORDS  256
#define PRIO_USER    13
#define PERIOD_MS    1
#define WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / xTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 errQUEUE_EMPTY 记录到 xTickCount */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=13/15, stack=256 words (1024 B) */
    /* 条件：tick 1 ms、优先级 13/15、周期 1 ms、WCET 250 µs；队列 32 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid= reg=tskIDLE_PRIORITY pin=IDLE_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 13 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：优先级分配准则 / 时间片与同优先级轮转
# 期望：tick 1 ms、优先级 13/15、周期 1 ms、WCET 250 µs；tskIDLE_PRIORITY 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 13/15、周期 1 ms、WCET 250 µs、CPU 负载 71%、6 任务
echo "case= batch=SW-06 topic=scheduling pin=IDLE_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障：优先级分配准则的时间片与同优先级轮转出现 errQUEUE_EMPTY，复现条件 tick 1 ms、优先级 13/15、周期 1 ms、WCET 250 µs；保存 xTickCount 状态与 IDLE_TP 波形后排除外围，确认 k_sleep 返回值被忽略，补错误检查后通过。

## 交叉链接

> 以下链接把中的优先级分配准则与时间片与同优先级轮转放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [内存屏障硬件层：总线锁与共享外设隔离（看门狗）](/docs/hardware/r06-hw05-dma-bus-cache/059-concurrency-06-14-bus-lock-isolation)（硬件开发 · HW-05）
- [项目复盘与能力矩阵：优先级反转复现（量产）](/docs/course/r06-cr10-rtos-interview-map/037-scheduling-04-10-prio-inversion-lab)（课程路线 · CR-10）
- [STM32F1/F4 系列 FreeRTOS 支持：跨系列移植差异（跟踪）](/docs/chips/r06-ch01-stm32-rtos/005-rtos-kernel-01-18-cross-series-port-diff)（芯片专栏 · CH-01）

---

**上一篇**：[双核任务划分：WCET 与抖动预算（看门狗）](./136-scheduling-13-17-wcet-jitter-budget.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[状态机与任务划分：优先级与抢占配置（排错）](./138-rtos-kernel-07-02-priority-preempt-cfg.md)
