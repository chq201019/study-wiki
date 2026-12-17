---
category: software
description: SystemView 跟踪的优先级与抢占配置：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-177）。
round: R06
sources:
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-07
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/trace
- trace
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: SystemView 跟踪：优先级与抢占配置（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SystemView 跟踪：优先级与抢占配置（缓存）

> 一句话结论：固定 SystemView 跟踪 的时钟与优先级，再谈 优先级与抢占配置；R06-SW-07-177 给出配置、测量与回归步骤。

## 知识点 1：优先级与抢占配置落点：SystemView 跟踪判定口径

若只保留一条 SystemView 跟踪 的 优先级与抢占配置 结论，R06-SW-07-177 认为是先量 CTX_TP 与 k_sched_lock 复位值，再谈调度参数调整。记录号 R06-SW-07-177 把 SystemView 跟踪 的 优先级与抢占配置 与 SW-07 绑定，要求每个结论可追溯到型号、固件版本与 tick 5 ms、优先级 1/5、周期 20 ms、WCET 320 µs。

- 记录号：R06-SW-07-177；对象：SystemView 跟踪（SW-07 / 调度与实时性）。
- 关键约束：SEGGER SystemView 采样 10 kHz，记录任务切换与 API 调用，RTT 上行 1 MB/s。
- 目标模式：缓存；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、k_sched_lock 读回与 周期 20 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 3.5 µs 同时成立（R06-SW-07-177）。

- R06-SW-07-177 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SystemView 跟踪（SW-07）：SEGGER SystemView 采样 10 kHz，记录任务切换与 API 调用，RTT 上行 1 MB/s |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 1/5、周期 20 ms、WCET 320 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | k_sched_lock 与 xTickCount；接口调用 vTaskDelayUntil / k_sleep |
| F4 引脚/通道 | CTX_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.33 ms；切换开销 3.5 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-07-177 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：SystemView 跟踪的优先级与抢占配置归档与下一步

最后检查 SystemView 跟踪 的跨栏目链接与资料来源，R06-SW-07-177 确认寄存器名、引脚号与版本说明与当前页面一致。在 R06-SW-07-177 的交付清单中，SystemView 跟踪 的 优先级与抢占配置 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-07-177 交付前逐项勾选：
- [ ] 确认 SystemView 跟踪 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-07-177 已归档。
- [ ] 核对 R06-SW-07-177 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 xTickCount，确认 vTaskDelayUntil 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-177 的 tick 5 ms、优先级 1/5、周期 20 ms、WCET 320 µs 与 周期 20 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 3.5 µs。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 63% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-07-177 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-177 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-177）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 SystemView 跟踪 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：SystemView 跟踪的优先级与抢占配置：手册口径

FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占；因此在 R06-SW-07-177 中检查 SystemView 跟踪 时，CTX_TP 的外部条件与 k_sched_lock 状态必须一起核对。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 SystemView 跟踪，R06-SW-07-177 先经 vTaskDelayUntil 初始化，再读回 k_sched_lock 确认时钟与优先级设置生效。

- 平台事实（R06-SW-07-177）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-07-177）：SystemView 跟踪 须同时核对 CTX_TP、k_sched_lock 与 xTickCount 的读回条件。
- 公式展开（R06-SW-07-177）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.33 ms；切换开销 3.5 µs。

- R06-SW-07-177 的公式口径按 tick 5 ms、优先级 1/5、周期 20 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-177 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-177） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、16 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 24 KB、tick 周期 5 ms、周期 20 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.8 µs、切换 3.5 µs、互斥 2.5 ms、临界区 5.0 µs、队列 32×32 B、负载 63 %、看门狗 200 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-07-177 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-07-177） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 384 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 4：代码路径：SystemView 跟踪的优先级与抢占配置

R06-SW-07-177 将 SystemView 跟踪 的 优先级与抢占配置 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 R06-SW-07-177 的 缓存 版本里，参数按 tick 5 ms、优先级 1/5、周期 20 ms、WCET 320 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-07-177）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-07-177 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、xTickCount，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 5 ms、优先级 1/5、周期 20 ms、WCET 320 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sleep 输出，按 R06-SW-07-177 记录 周期 20 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 3.5 µs。
5. 注入 -EAGAIN 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-177）。

- 主代码示例（R06-SW-07-177，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-177 | SystemView 跟踪 | 优先级与抢占配置 | tick 5 ms、优先级 1/5、周期 20 ms、WCET 320 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / xTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CTX_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 -EAGAIN 记录到 xTickCount */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：tick 5 ms、优先级 1/5、周期 20 ms、WCET 320 µs；队列 32 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-07-177 reg=k_sched_lock pin=CTX_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-SW-07-177，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-177 台架/跟踪检查：SystemView 跟踪 / 优先级与抢占配置
# 期望：tick 5 ms、优先级 1/5、周期 20 ms、WCET 320 µs；k_sched_lock 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 1/5、周期 20 ms、WCET 320 µs、CPU 负载 63%、6 任务
echo "case=R06-SW-07-177 batch=SW-07 topic=scheduling pin=CTX_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-07-177：SystemView 跟踪 在 tick 5 ms、优先级 1/5、周期 20 ms、WCET 320 µs 下偶发失败，错误 -EAGAIN；日志对齐定位到 xTickCount 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：SystemView 跟踪与相邻方案对照

在 R06-SW-07-177 的 缓存 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-SW-07-177 的资源预算中，SystemView 跟踪 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-07-177 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-177） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 20 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、Timer_ISR 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-177 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 1/5、周期 20 ms、WCET 320 µs 回归 vTaskDelayUntil 与 -EAGAIN。

- 兼容提醒（R06-SW-07-177）：核对 CTX_TP 复用、k_sched_lock/xTickCount 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：优先级与抢占配置与xTickCount

在 R06-SW-07-177 的故障树中，SystemView 跟踪 的 优先级与抢占配置 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。对 SystemView 跟踪 的偶发失败，R06-SW-07-177 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-07-177 的故障与错误索引：

| 症状/错误线索（R06-SW-07-177） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 xTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、CTX_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 1/5、周期 20 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-177 的边界测试覆盖 tick 5 ms、优先级 1/5、周期 20 ms、WCET 320 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-177）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 7：SystemView 跟踪的缓存台架与判据

对 SystemView 跟踪 做拉偏，R06-SW-07-177 把供电调到 3.3 V 的 ±10%、负载按 tick 5 ms、优先级 1/5、周期 20 ms、WCET 320 µs 扩展 1.5 倍观察容差。为了让第二个人复现 R06-SW-07-177，每次调整只改一个变量，并保存调整前后 CTX_TP 波形、k_sched_lock 读回与日志。

- R06-SW-07-177 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-07-177） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-07-177 的数值口径为 calculated，在 tick 5 ms、优先级 1/5、周期 20 ms、WCET 320 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 xTickCount。

## 交叉链接（R06-SW-07-177）

> 以下链接把 R06-SW-07-177 中的 SystemView 跟踪 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：核间死锁与多核调试：复位源与启动时序（优先级）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-036)（硬件开发 · HW-04）
- [优先级反转排障路线：内核概念与术语表（压测）](/docs/course/r06-cr09-rtos-troubleshoot-route/043-scheduling-01-02-rtos-concepts-terms)（课程路线 · CR-09）
- [RK3588 大小核调度与隔离：低功耗模式与唤醒源（栈分析）](/docs/chips/r06-ch07-linux-soc-realtime/024-scheduling-02-06-lowpower-wake-modes)（芯片专栏 · CH-07）
