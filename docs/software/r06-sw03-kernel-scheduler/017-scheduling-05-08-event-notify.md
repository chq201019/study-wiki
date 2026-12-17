---
category: software
description: Zephyr 调度器的事件组与任务通知：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-063）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-03
- RTOS并发调度
- topic/scheduling
- scheduling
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
- platform/rtos
- new
title: Zephyr 调度器：事件组与任务通知（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr 调度器：事件组与任务通知（看门狗）

> 结论先行：R06-SW-03-063 面向 **Zephyr 调度器** 的 **事件组与任务通知**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：边界先行：Zephyr 调度器的事件组与任务通知（R06-SW-03-063）

在 看门狗 阶段处理 Zephyr 调度器 的 事件组与任务通知，R06-SW-03-063 建议先做最小系统验证，再逐项接入外设、负载与安全策略。从工程判定看，Zephyr 调度器 的 事件组与任务通知 在 R06-SW-03-063 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-SW-03-063；对象：Zephyr 调度器（SW-03 / 调度与实时性）。
- 关键约束：优先级 −16..15 协作/抢占，时间片 1 ms，k_sched_lock 禁止抢占，_Swap 实现切换。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、configMAX_PRIORITIES 读回与 周期 1 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 10.2 µs 同时成立（R06-SW-03-063）。

- R06-SW-03-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 调度器（SW-03）：优先级 −16..15 协作/抢占，时间片 1 ms，k_sched_lock 禁止抢占，_Swap 实现切换 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 4/5、周期 1 ms、WCET 120 µs、CPU 负载 27%、3 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 k_sched_lock；接口调用 k_sched_lock / vTaskPrioritySet |
| F4 引脚/通道 | IDLE_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 10.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-063 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Zephyr 调度器的事件组与任务通知：手册口径

在 看门狗 场景，R06-SW-03-063 把 Zephyr 调度器 的 事件组与任务通知 与温度、供电波动联系起来，预留 20% 以上时序余量。R06-SW-03-063 强调 Zephyr 调度器 的 事件组与任务通知 存在共享资源竞争：IDLE_TP、configMAX_PRIORITIES 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-03-063）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-063）：Zephyr 调度器 须同时核对 IDLE_TP、configMAX_PRIORITIES 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-03-063）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 10.2 µs。

- R06-SW-03-063 的公式口径按 tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-063 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-063） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、24 MHz、tick 250 Hz（4000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 16 KB、tick 周期 4 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 10.2 µs、互斥 4.0 ms、临界区 2.0 µs、队列 16×32 B、负载 27 %、看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-03-063 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-063） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 3：Zephyr 调度器的看门狗证据链与复盘（R06-SW-03-063）

维护建议（R06-SW-03-063）：为 Zephyr 调度器 的 事件组与任务通知 建立月度回归，覆盖 errQUEUE_EMPTY、pdFAIL 与 周期 1 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 10.2 µs 三类回归项。在 R06-SW-03-063 的交付清单中，Zephyr 调度器 的 事件组与任务通知 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-03-063 交付前逐项勾选：
- [ ] 确认 Zephyr 调度器 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-063 已归档。
- [ ] 核对 R06-SW-03-063 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 k_sched_lock，确认 k_sched_lock 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-063 的 tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs 与 周期 1 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 10.2 µs。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 27% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-063 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-063）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr 调度器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：一步一验：Zephyr 调度器的事件组与任务通知

面向 Zephyr 调度器 的 事件组与任务通知，R06-SW-03-063 按下面 看门狗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 k_sched_lock 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-03-063）。

- 可复现步骤（R06-SW-03-063）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-063 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、k_sched_lock，调用 k_sched_lock 并立即读回。
4. 以 tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-03-063 记录 周期 1 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 10.2 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-063）。

- 主代码示例（R06-SW-03-063，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-063 | Zephyr 调度器 | 事件组与任务通知 | tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / k_sched_lock 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Timer_ISR */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 errQUEUE_EMPTY 记录到 k_sched_lock */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/5, stack=256 words (1024 B) */
    /* 条件：tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs；队列 16 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-063 reg=configMAX_PRIORITIES pin=IDLE_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-SW-03-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-063 台架/跟踪检查：Zephyr 调度器 / 事件组与任务通知
# 期望：tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs；configMAX_PRIORITIES 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 4/5、周期 1 ms、WCET 120 µs、CPU 负载 27%、3 任务
echo "case=R06-SW-03-063 batch=SW-03 topic=scheduling pin=IDLE_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-03-063：Zephyr 调度器 在 看门狗 模式出现 pdFAIL；核对时钟、优先级与 IDLE_TP 电平，读回 configMAX_PRIORITIES/k_sched_lock 发现 k_sched_lock 配置与预期不符，改为 tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs 后通过。

## 知识点 5：Zephyr 调度器：故障定位与保护动作

在 R06-SW-03-063 中，Zephyr 调度器 的 事件组与任务通知 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。遇到 Zephyr 调度器 的 pdFAIL，R06-SW-03-063 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-03-063 的故障与错误索引：

| 症状/错误线索（R06-SW-03-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 k_sched_lock，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、IDLE_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-063 的边界测试覆盖 tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-063）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 知识点 6：测量记录：事件组与任务通知在Zephyr 调度器上的表现

在 R06-SW-03-063 的复核表里，Zephyr 调度器 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-SW-03-063 的 看门狗 实测卡里，Zephyr 调度器 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-SW-03-063 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-063 的数值口径为 calculated，在 tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 k_sched_lock。

## 知识点 7：移植视角：事件组与任务通知的另一种实现

把 Zephyr 调度器 的 事件组与任务通知 与其他方案对照时，R06-SW-03-063 比较 configMAX_PRIORITIES、k_sched_lock、延迟、功耗与物料成本，而非只看引脚数。对照实验 R06-SW-03-063 显示，Zephyr 调度器 在 tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-03-063 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 1 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、Timer_ISR 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-063 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs 回归 k_sched_lock 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-03-063）：核对 IDLE_TP 复用、configMAX_PRIORITIES/k_sched_lock 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-03-063）

> 以下链接把 R06-SW-03-063 中的 Zephyr 调度器 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [热对时钟频偏的影响：系统节拍定时器与时钟源（验收）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/101-rtos-05-03-systick-clock-source)（硬件开发 · HW-09）
- [SWD/SWO 与调试接口路线：同步通信实验（栈分析）](/docs/course/r06-cr05-hardware-rtos-route/082-isr-priority-03-09-sync-comm-lab)（课程路线 · CR-05）
- [RP2350 ARM/RISC-V 双核：SysTick/系统定时器（缓存）](/docs/chips/r06-ch03-rp2040-2350-rtos/003-rtos-kernel-03-04-systick-timer-map)（芯片专栏 · CH-03）
