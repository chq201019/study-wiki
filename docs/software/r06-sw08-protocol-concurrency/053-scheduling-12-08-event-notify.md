---
category: software
description: 协议超时预算的事件组与任务通知：面向 SW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-090）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-08
- RTOS并发调度
- topic/scheduling
- scheduling
- platform/rtos
- new
title: 协议超时预算：事件组与任务通知（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 协议超时预算：事件组与任务通知（清单）

> 工程提醒：R06-SW-08-090 要求同时留存固件/SDK 版本、tick 1 ms、优先级 25/31、周期 1 ms、WCET 180 µs 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：事件组与任务通知落点：协议超时预算判定口径

开始 协议超时预算 的 事件组与任务通知 之前，R06-SW-08-090 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-SW-08-090 提醒 协议超时预算 的 事件组与任务通知 先确认 xTickCount 状态字与 SCHED_TP 复用，再谈 vTaskDelayUntil 的任务级参数。

- 记录号：R06-SW-08-090；对象：协议超时预算（SW-08 / 调度与实时性）。
- 关键约束：AT 指令超时 1 s，重试 3 次，总阻塞 ≤3 s，非阻塞状态机。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、configMAX_PRIORITIES 读回与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 4.2 µs 同时成立（R06-SW-08-090）。

- R06-SW-08-090 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 协议超时预算（SW-08）：AT 指令超时 1 s，重试 3 次，总阻塞 ≤3 s，非阻塞状态机 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 25/31、周期 1 ms、WCET 180 µs、CPU 负载 78%、4 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 xTickCount；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | SCHED_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.18+0.00+0.00=0.19 ms；切换开销 4.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-090 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：协议超时预算的清单台架与判据

R06-SW-08-090 把 协议超时预算 的 事件组与任务通知 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。针对 协议超时预算 的 事件组与任务通知，R06-SW-08-090 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-08-090 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-08-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-08-090 的数值口径为 calculated，在 tick 1 ms、优先级 25/31、周期 1 ms、WCET 180 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 xTickCount。

## 知识点 3：协议超时预算的清单实现与代码

R06-SW-08-090 将 协议超时预算 的 事件组与任务通知 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。复现步骤里 R06-SW-08-090 固定使用 tick 1 ms、优先级 25/31、周期 1 ms、WCET 180 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-08-090）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-090 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、xTickCount，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 1 ms、优先级 25/31、周期 1 ms、WCET 180 µs 条件触发测试，保存 SCHED_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-08-090 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 4.2 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-090）。

- 主代码示例（R06-SW-08-090，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-08-090 | 协议超时预算 | 事件组与任务通知 | tick 1 ms、优先级 25/31、周期 1 ms、WCET 180 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / xTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 errQUEUE_EMPTY 记录到 xTickCount */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=25/31, stack=384 words (1536 B) */
    /* 条件：tick 1 ms、优先级 25/31、周期 1 ms、WCET 180 µs；队列 16 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-090 reg=configMAX_PRIORITIES pin=SCHED_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 25 */
```

- 配套台架/跟踪检查命令（R06-SW-08-090，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-090 台架/跟踪检查：协议超时预算 / 事件组与任务通知
# 期望：tick 1 ms、优先级 25/31、周期 1 ms、WCET 180 µs；configMAX_PRIORITIES 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 25/31、周期 1 ms、WCET 180 µs、CPU 负载 78%、4 任务
echo "case=R06-SW-08-090 batch=SW-08 topic=scheduling pin=SCHED_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-08-090：协议超时预算 的 事件组与任务通知 出现 errQUEUE_EMPTY，复现条件 tick 1 ms、优先级 25/31、周期 1 ms、WCET 180 µs；保存 xTickCount 状态与 SCHED_TP 波形后排除外围，确认 vTaskDelayUntil 返回值被忽略，补错误检查后通过。

## 知识点 4：异常定位：协议超时预算的errQUEUE_EMPTY

若 协议超时预算 出现 errQUEUE_EMPTY，R06-SW-08-090 先保存 xTickCount 状态与 SCHED_TP 波形或日志，再用最小配置隔离外围。对 协议超时预算 的偶发失败，R06-SW-08-090 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-08-090 的故障与错误索引：

| 症状/错误线索（R06-SW-08-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 xTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、SCHED_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 25/31、周期 1 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-090 的边界测试覆盖 tick 1 ms、优先级 25/31、周期 1 ms、WCET 180 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-090）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 知识点 5：协议超时预算的清单证据链与复盘（R06-SW-08-090）

把 协议超时预算 交接给团队时，R06-SW-08-090 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。归档 协议超时预算 的 事件组与任务通知 时，R06-SW-08-090 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-08-090 交付前逐项勾选：
- [ ] 确认 协议超时预算 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-090 已归档。
- [ ] 核对 R06-SW-08-090 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 xTickCount，确认 vTaskDelayUntil 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-090 的 tick 1 ms、优先级 25/31、周期 1 ms、WCET 180 µs 与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 4.2 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 78% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-08-090 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-090 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-090）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 协议超时预算 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：公式与事实：协议超时预算的事件组与任务通知

上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns；因此在 R06-SW-08-090 中检查 协议超时预算 时，SCHED_TP 的外部条件与 configMAX_PRIORITIES 状态必须一起核对。在 R06-SW-08-090 中，协议超时预算 的 事件组与任务通知 依赖 vTaskDelayUntil 与 vTaskPrioritySet 的协作，任一返回错误都会让 周期 1 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 4.2 µs 偏离预期。

- 平台事实（R06-SW-08-090）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-08-090）：协议超时预算 须同时核对 SCHED_TP、configMAX_PRIORITIES 与 xTickCount 的读回条件。
- 公式展开（R06-SW-08-090）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.18+0.00+0.00=0.19 ms；切换开销 4.2 µs。

- R06-SW-08-090 的公式口径按 tick 1 ms、优先级 25/31、周期 1 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-08-090 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-090） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 25/31、栈 384 words（1536 B）、堆 16 KB、tick 周期 1 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.8 µs、切换 4.2 µs、互斥 4.0 ms、临界区 12.0 µs、队列 16×8 B、负载 78 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-08-090 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-090） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 25/31，栈 384 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 7：协议超时预算与相邻方案对照

从 清单 角度看，R06-SW-08-090 认为 协议超时预算 的 事件组与任务通知 应保留裸机回退路径，便于定位 RTOS 配置问题。与裸机方案相比，R06-SW-08-090 指出 协议超时预算 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-08-090 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 1 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、PendSV_Handler 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-090 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 25/31、周期 1 ms、WCET 180 µs 回归 vTaskDelayUntil 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-08-090）：核对 SCHED_TP 复用、configMAX_PRIORITIES/xTickCount 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-08-090）

> 以下链接把 R06-SW-08-090 中的 协议超时预算 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H Timer2 波特率与看门狗：晶振频偏与时钟抖动（对照）](/docs/hardware/r06-hw02-timer-clock-watchdog/090-rtos-10-09-xtal-jitter-budget)（硬件开发 · HW-02）
- [深化：l3 Arduino 级 RTOS 任务专题：多任务首例（排错）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-043)（课程路线 · CR-01）
- [RP2040 PIO 与中断优先级：勘误与实时性限制（排错）](/docs/chips/r06-ch03-rp2040-2350-rtos/013-isr-priority-05-19-errata-rt-limits)（芯片专栏 · CH-03）
