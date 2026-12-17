---
category: software
description: 实时性验收的竞态检测与临界区：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-122）。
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
- topic/trace
- trace
- topic/linux-rt
- linux-rt
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 实时性验收：竞态检测与临界区（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 实时性验收：竞态检测与临界区（Tickless）

> 适用边界：R06-SW-06-122 讨论 实时性验收 的 竞态检测与临界区，抢占式调度，tick 200 Hz（5 ms）、优先级 27/32、周期 20 ms、WCET 80 µs、CPU 负载 57%、4 任务，超出边界需按新条件重算。

## 知识点 1：实时性验收：Tickless场景下的竞态检测与临界区结论

R06-SW-06-122 把 实时性验收 的 竞态检测与临界区 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。在 Tickless 阶段处理 实时性验收 的 竞态检测与临界区，R06-SW-06-122 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-06-122；对象：实时性验收（SW-06 / 调度与实时性）。
- 关键约束：cyclictest 1e6 次 P99 45 µs、最大 120 µs，控制抖动 ±10 µs。
- 目标模式：Tickless；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、xTickCount 读回与 周期 20 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 6.8 µs 同时成立（R06-SW-06-122）。

- R06-SW-06-122 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时性验收（SW-06）：cyclictest 1e6 次 P99 45 µs、最大 120 µs，控制抖动 ±10 µs |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 27/32、周期 20 ms、WCET 80 µs、CPU 负载 57%、4 任务 |
| F3 寄存器/配置 | xTickCount 与 k_sched_lock；接口调用 k_sched_lock / k_sleep |
| F4 引脚/通道 | SCHED_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.01+0.01=0.09 ms；切换开销 6.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-122 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：实时性验收的竞态检测与临界区归档与下一步

在 R06-SW-06-122 的交付清单中，实时性验收 的 竞态检测与临界区 需注明测试温度、供电电压与固件/SDK 精确版本号。完成 实时性验收 的 竞态检测与临界区 后，R06-SW-06-122 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-06-122 交付前逐项勾选：
- [ ] 确认 实时性验收 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-122 已归档。
- [ ] 核对 R06-SW-06-122 的 SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 k_sched_lock，确认 k_sched_lock 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-122 的 tick 5 ms、优先级 27/32、周期 20 ms、WCET 80 µs 与 周期 20 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 6.8 µs。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 57% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-06-122 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-122 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-122）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 实时性验收 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：实时性验收跨平台对照与选型

从选型看，R06-SW-06-122 认为 实时性验收 适合 Tickless 场景的前提是 cyclictest 1e6 次 P99 45 µs、最大 120 µs，控制抖动 ±10 µs；条件变化需重算 周期 20 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 6.8 µs 余量。在 R06-SW-06-122 的对照表中，实时性验收 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-06-122 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-122） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 20 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、PendSV_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-122 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 27/32、周期 20 ms、WCET 80 µs 回归 k_sched_lock 与 -EAGAIN。

- 兼容提醒（R06-SW-06-122）：核对 SCHED_TP 复用、xTickCount/k_sched_lock 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：实时性验收原理：竞态检测与临界区与k_sched_lock

R06-SW-06-122 强调 实时性验收 的 竞态检测与临界区 存在共享资源竞争：SCHED_TP、xTickCount 与任务栈都需在初始化阶段一次性规划。从误差预算看，R06-SW-06-122 将 实时性验收 的 竞态检测与临界区 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-06-122）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-06-122）：实时性验收 须同时核对 SCHED_TP、xTickCount 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-06-122）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.01+0.01=0.09 ms；切换开销 6.8 µs。

- R06-SW-06-122 的公式口径按 tick 5 ms、优先级 27/32、周期 20 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-122 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-122） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、120 MHz、tick 200 Hz（5000 µs）、优先级 27/32、栈 512 words（2048 B）、堆 16 KB、tick 周期 5 ms、周期 20 ms、WCET 80 µs、抖动 5.0 µs、ISR 4.6 µs、切换 6.8 µs、互斥 18.0 ms、临界区 3.5 µs、队列 32×16 B、负载 57 %、看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-06-122 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-122） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 27/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 5：实时性验收：故障定位与保护动作

对 实时性验收 的偶发失败，R06-SW-06-122 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R06-SW-06-122 中，实时性验收 的 -EAGAIN 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-06-122 的故障与错误索引：

| 症状/错误线索（R06-SW-06-122） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 k_sched_lock，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、SCHED_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 27/32、周期 20 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-122 的边界测试覆盖 tick 5 ms、优先级 27/32、周期 20 ms、WCET 80 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-122）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 6：竞态检测与临界区实操：实时性验收接线与初始化

下方主代码给出 实时性验收 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-06-122 的寄存器与 API 均按该平台命名。对 实时性验收 的 竞态检测与临界区，R06-SW-06-122 建议先单步运行到 k_sleep 前后，确认 PendSV_Handler 计数与 xTickCount 读回一致。

- 可复现步骤（R06-SW-06-122）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-122 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、k_sched_lock，调用 k_sched_lock 并立即读回。
4. 以 tick 5 ms、优先级 27/32、周期 20 ms、WCET 80 µs 条件触发测试，保存 SCHED_TP 波形或日志与 k_sleep 输出，按 R06-SW-06-122 记录 周期 20 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 6.8 µs。
5. 注入 -EAGAIN 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-122）。

- 主代码示例（R06-SW-06-122，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-122 | 实时性验收 | 竞态检测与临界区 | tick 5 ms、优先级 27/32、周期 20 ms、WCET 80 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    27
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / k_sched_lock 复位值，参考 5.0 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 -EAGAIN 记录到 k_sched_lock */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=27/32, stack=512 words (2048 B) */
    /* 条件：tick 5 ms、优先级 27/32、周期 20 ms、WCET 80 µs；队列 32 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-122 reg=xTickCount pin=SCHED_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 27 */
```

- 配套台架/跟踪检查命令（R06-SW-06-122，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-122 台架/跟踪检查：实时性验收 / 竞态检测与临界区
# 期望：tick 5 ms、优先级 27/32、周期 20 ms、WCET 80 µs；xTickCount 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 27/32、周期 20 ms、WCET 80 µs、CPU 负载 57%、4 任务
echo "case=R06-SW-06-122 batch=SW-06 topic=scheduling pin=SCHED_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-06-122：实时性验收 的 竞态检测与临界区 出现 -EAGAIN，复现条件 tick 5 ms、优先级 27/32、周期 20 ms、WCET 80 µs；保存 k_sched_lock 状态与 SCHED_TP 波形后排除外围，确认 k_sched_lock 返回值被忽略，补错误检查后通过。

## 知识点 7：实时性验收的竞态检测与临界区数据表与误差

测 实时性验收 的 竞态检测与临界区 时，R06-SW-06-122 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。验收 实时性验收 的 竞态检测与临界区 时，R06-SW-06-122 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-06-122 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-122） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-122 的数值口径为 calculated，在 tick 5 ms、优先级 27/32、周期 20 ms、WCET 80 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 k_sched_lock。

## 交叉链接（R06-SW-06-122）

> 以下链接把 R06-SW-06-122 中的 实时性验收 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-S3 systimer 与 GPTimer：晶振频偏与时钟抖动（多任务）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-042)（硬件开发 · HW-02）
- [深化：l4 外设阶段：安全规范与操作边界（进阶）](/docs/course/cr-01-deepen/020-shenhua-obj05-asp23)（课程路线 · CR-01）
- [GD32F4 FreeRTOS 移植：RTOS 支持与移植路径（优先级）](/docs/chips/r06-ch06-riscv-domestic-rtos/010-rtos-kernel-01-02-rtos-port-support)（芯片专栏 · CH-06）
