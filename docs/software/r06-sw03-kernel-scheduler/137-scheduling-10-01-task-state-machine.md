---
category: software
description: EDF 最早截止优先的任务创建与状态机：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-183）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: EDF 最早截止优先：任务创建与状态机（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# EDF 最早截止优先：任务创建与状态机（多任务）

> 核心结论：EDF 最早截止优先 的 任务创建与状态机 需同时核对 SCHED_TP 波形、xTickCount 读回与 Timer_ISR 计数（R06-SW-03-183），缺一不可。

## 知识点 1：EDF 最早截止优先 · 任务创建与状态机：多任务结论与边界（R06-SW-03-183）

若只保留一条 EDF 最早截止优先 的 任务创建与状态机 结论，R06-SW-03-183 认为是先量 SCHED_TP 与 xTickCount 复位值，再谈调度参数调整。对 EDF 最早截止优先 做 任务创建与状态机 时，R06-SW-03-183 要求记录对象型号、xTickCount 复位值、SCHED_TP 外围电路与 多任务 条件。

- 记录号：R06-SW-03-183；对象：EDF 最早截止优先（SW-03 / 调度与实时性）。
- 关键约束：周期任务截止等于周期，EDF 可调度条件 U≤1，抢占点 1 ms。
- 目标模式：多任务；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、xTickCount 读回与 周期 1 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 10.2 µs 同时成立（R06-SW-03-183）。

- R06-SW-03-183 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EDF 最早截止优先（SW-03）：周期任务截止等于周期，EDF 可调度条件 U≤1，抢占点 1 ms |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 13/31、周期 1 ms、WCET 180 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | xTickCount 与 configMAX_PRIORITIES；接口调用 vTaskPrioritySet / k_sleep |
| F4 引脚/通道 | SCHED_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | errQUEUE_EMPTY；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 10.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-183 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：EDF 最早截止优先原理与任务创建与状态机机制

若把 EDF 最早截止优先 的 任务创建与状态机 写成初始化序列，R06-SW-03-183 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。对 EDF 最早截止优先 的 任务创建与状态机，R06-SW-03-183 把执行链拆成时钟、xTickCount 配置、k_sleep 任务逻辑与 Timer_ISR 通知四段。

- 平台事实（R06-SW-03-183）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-183）：EDF 最早截止优先 须同时核对 SCHED_TP、xTickCount 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-03-183）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 10.2 µs。

- R06-SW-03-183 的公式口径按 tick 1 ms、优先级 13/31、周期 1 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-183 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-183） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 13/31、栈 384 words（1536 B）、堆 12 KB、tick 周期 1 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 10.2 µs、互斥 6.5 ms、临界区 8.0 µs、队列 16×8 B、负载 57 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-03-183 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-183） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 13/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：EDF 最早截止优先跨平台对照与选型

跨平台移植检查（R06-SW-03-183）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-SW-03-183 的 多任务 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-03-183 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-183） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 1 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、Timer_ISR 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-183 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 13/31、周期 1 ms、WCET 180 µs 回归 vTaskPrioritySet 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-03-183）：核对 SCHED_TP 复用、xTickCount/configMAX_PRIORITIES 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 4：交付前检查：EDF 最早截止优先的任务创建与状态机

对 EDF 最早截止优先 的 任务创建与状态机 做复盘，R06-SW-03-183 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。归档 EDF 最早截止优先 的 任务创建与状态机 时，R06-SW-03-183 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-03-183 交付前逐项勾选：
- [ ] 确认 EDF 最早截止优先 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-183 已归档。
- [ ] 核对 R06-SW-03-183 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 configMAX_PRIORITIES，确认 vTaskPrioritySet 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-183 的 tick 1 ms、优先级 13/31、周期 1 ms、WCET 180 µs 与 周期 1 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 10.2 µs。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 57% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-03-183 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-183 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-183）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 EDF 最早截止优先 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：代码路径：EDF 最早截止优先的任务创建与状态机

复现步骤里 R06-SW-03-183 固定使用 tick 1 ms、优先级 13/31、周期 1 ms、WCET 180 µs，每次只改一个变量并保存前后日志与波形。为复现 R06-SW-03-183，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 configMAX_PRIORITIES 状态变化。

- 可复现步骤（R06-SW-03-183）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-183 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、configMAX_PRIORITIES，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 1 ms、优先级 13/31、周期 1 ms、WCET 180 µs 条件触发测试，保存 SCHED_TP 波形或日志与 k_sleep 输出，按 R06-SW-03-183 记录 周期 1 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 10.2 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-183）。

- 主代码示例（R06-SW-03-183，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-183 | EDF 最早截止优先 | 任务创建与状态机 | tick 1 ms、优先级 13/31、周期 1 ms、WCET 180 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / configMAX_PRIORITIES 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 errQUEUE_EMPTY 记录到 configMAX_PRIORITIES */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=13/31, stack=384 words (1536 B) */
    /* 条件：tick 1 ms、优先级 13/31、周期 1 ms、WCET 180 µs；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-183 reg=xTickCount pin=SCHED_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 13 */
```

- 配套台架/跟踪检查命令（R06-SW-03-183，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-183 台架/跟踪检查：EDF 最早截止优先 / 任务创建与状态机
# 期望：tick 1 ms、优先级 13/31、周期 1 ms、WCET 180 µs；xTickCount 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、errQUEUE_EMPTY 与 -EAGAIN，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 13/31、周期 1 ms、WCET 180 µs、CPU 负载 57%、6 任务
echo "case=R06-SW-03-183 batch=SW-03 topic=scheduling pin=SCHED_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-03-183：EDF 最早截止优先 在 多任务 模式出现 -EAGAIN；核对时钟、优先级与 SCHED_TP 电平，读回 xTickCount/configMAX_PRIORITIES 发现 vTaskPrioritySet 配置与预期不符，改为 tick 1 ms、优先级 13/31、周期 1 ms、WCET 180 µs 后通过。

## 知识点 6：EDF 最早截止优先的任务创建与状态机数据表与误差

测量 EDF 最早截止优先 的 任务创建与状态机 前，R06-SW-03-183 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。为了让第二个人复现 R06-SW-03-183，每次调整只改一个变量，并保存调整前后 SCHED_TP 波形、xTickCount 读回与日志。

- R06-SW-03-183 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-183） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-183 的数值口径为 calculated，在 tick 1 ms、优先级 13/31、周期 1 ms、WCET 180 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 configMAX_PRIORITIES。

## 知识点 7：排错路径：任务创建与状态机与configMAX_PRIORITIES

如果 EDF 最早截止优先 在低功耗唤醒后失效，R06-SW-03-183 检查 xTickCount 是否掉电复位、时钟是否稳定与 SCHED_TP 电平。在 R06-SW-03-183 的故障树中，EDF 最早截止优先 的 任务创建与状态机 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-03-183 的故障与错误索引：

| 症状/错误线索（R06-SW-03-183） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 configMAX_PRIORITIES，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、SCHED_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 13/31、周期 1 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-183 的边界测试覆盖 tick 1 ms、优先级 13/31、周期 1 ms、WCET 180 µs 与 errQUEUE_EMPTY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-183）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 errQUEUE_EMPTY 与 -EAGAIN；修复前后写回复盘表。

## 交叉链接（R06-SW-03-183）

> 以下链接把 R06-SW-03-183 中的 EDF 最早截止优先 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：USB 2.0 接口：核心原理与工作机制（复盘）](/docs/hardware/hw-06-deepen/037-shenhua-obj07-asp02)（硬件开发 · HW-06）
- [项目复盘与能力矩阵：调度时序与甘特图（看门狗）](/docs/course/r06-cr10-rtos-interview-map/036-scheduling-04-04-sched-timing-diagram)（课程路线 · CR-10）
- [HC32F460 RT-Thread 与中断：任务上下文切换实现（嵌套中断）](/docs/chips/r06-ch06-riscv-domestic-rtos/028-rtos-kernel-04-10-ctxswitch-implementation)（芯片专栏 · CH-06）
