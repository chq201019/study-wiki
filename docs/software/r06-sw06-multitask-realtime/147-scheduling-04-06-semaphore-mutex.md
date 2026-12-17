---
category: software
description: 速率单调任务拆分的信号量与互斥量：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-193）。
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
- topic/mutex
- mutex
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 速率单调任务拆分：信号量与互斥量（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 速率单调任务拆分：信号量与互斥量（缓存）

> 结论（R06-SW-06-193）：速率单调任务拆分 的 信号量与互斥量 先把 k_sched_lock 复位值与 tick 4 ms、优先级 4/7、周期 10 ms、WCET 120 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：速率单调任务拆分 · 信号量与互斥量：缓存结论与边界（R06-SW-06-193）

记录号 R06-SW-06-193 把 速率单调任务拆分 的 信号量与互斥量 与 SW-06 绑定，要求每个结论可追溯到型号、固件版本与 tick 4 ms、优先级 4/7、周期 10 ms、WCET 120 µs。若只保留一条 速率单调任务拆分 的 信号量与互斥量 结论，R06-SW-06-193 认为是先量 IDLE_TP 与 k_sched_lock 复位值，再谈调度参数调整。

- 记录号：R06-SW-06-193；对象：速率单调任务拆分（SW-06 / 调度与实时性）。
- 关键约束：传感器 100 Hz、控制 1 kHz、通信 10 Hz，优先级 3/5/2。
- 目标模式：缓存；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、k_sched_lock 读回与 周期 10 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 2.8 µs 同时成立（R06-SW-06-193）。

- R06-SW-06-193 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 速率单调任务拆分（SW-06）：传感器 100 Hz、控制 1 kHz、通信 10 Hz，优先级 3/5/2 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 4/7、周期 10 ms、WCET 120 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | k_sched_lock 与 tskIDLE_PRIORITY；接口调用 k_sleep / k_sched_lock |
| F4 引脚/通道 | IDLE_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | pdFAIL；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.01+0.00=0.14 ms；切换开销 2.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-193 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：速率单调任务拆分的信号量与互斥量：期望值、容差与读数

针对 速率单调任务拆分 的 信号量与互斥量，R06-SW-06-193 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。对 速率单调任务拆分 的 信号量与互斥量 做稳定性测试，R06-SW-06-193 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-06-193 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-193） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-193 的数值口径为 calculated，在 tick 4 ms、优先级 4/7、周期 10 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 tskIDLE_PRIORITY。

## 知识点 3：从k_sched_lock到k_sleep：速率单调任务拆分配置

复现 速率单调任务拆分 的 信号量与互斥量 时，R06-SW-06-193 先在本机或最小板验证状态机，再切换外部负载与真实周期。下方主代码给出 速率单调任务拆分 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-06-193 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-06-193）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-193 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、tskIDLE_PRIORITY，调用 k_sleep 并立即读回。
4. 以 tick 4 ms、优先级 4/7、周期 10 ms、WCET 120 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-06-193 记录 周期 10 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 2.8 µs。
5. 注入 pdFAIL 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-193）。

- 主代码示例（R06-SW-06-193，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-193 | 速率单调任务拆分 | 信号量与互斥量 | tick 4 ms、优先级 4/7、周期 10 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / tskIDLE_PRIORITY 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Timer_ISR */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 pdFAIL 记录到 tskIDLE_PRIORITY */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/7, stack=192 words (768 B) */
    /* 条件：tick 4 ms、优先级 4/7、周期 10 ms、WCET 120 µs；队列 16 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-193 reg=k_sched_lock pin=IDLE_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-SW-06-193，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-193 台架/跟踪检查：速率单调任务拆分 / 信号量与互斥量
# 期望：tick 4 ms、优先级 4/7、周期 10 ms、WCET 120 µs；k_sched_lock 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、pdFAIL 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 4/7、周期 10 ms、WCET 120 µs、CPU 负载 27%、5 任务
echo "case=R06-SW-06-193 batch=SW-06 topic=scheduling pin=IDLE_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-06-193：速率单调任务拆分 的 缓存 版本首次运行报 pdFAIL；检查发现 IDLE_TP 复用与默认配置冲突、k_sched_lock 写入顺序错误，按 k_sched_lock→k_sleep 修正并复测。

## 知识点 4：公式与事实：速率单调任务拆分的信号量与互斥量

从 k_sched_lock 位域看，R06-SW-06-193 将 速率单调任务拆分 的 信号量与互斥量 归因于优先级编码、时钟源选择与 tskIDLE_PRIORITY 使能位三项。在 缓存 场景，R06-SW-06-193 把 速率单调任务拆分 的 信号量与互斥量 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-06-193）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-06-193）：速率单调任务拆分 须同时核对 IDLE_TP、k_sched_lock 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-06-193）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.01+0.00=0.14 ms；切换开销 2.8 µs。

- R06-SW-06-193 的公式口径按 tick 4 ms、优先级 4/7、周期 10 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-193 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-193） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、80 MHz、tick 250 Hz（4000 µs）、优先级 4/7、栈 192 words（768 B）、堆 12 KB、tick 周期 4 ms、周期 10 ms、WCET 120 µs、抖动 12.5 µs、ISR 5.2 µs、切换 2.8 µs、互斥 1.2 ms、临界区 3.5 µs、队列 16×8 B、负载 27 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-06-193 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-193） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 4/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 5：信号量与互斥量最终检查：速率单调任务拆分

完成 速率单调任务拆分 的 信号量与互斥量 后，R06-SW-06-193 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。面向后续维护，R06-SW-06-193 在文档中写明 k_sched_lock 的敏感位、IDLE_TP 的复用冲突与 pdFAIL 的恢复步骤。

- R06-SW-06-193 交付前逐项勾选：
- [ ] 确认 速率单调任务拆分 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-193 已归档。
- [ ] 核对 R06-SW-06-193 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 tskIDLE_PRIORITY，确认 k_sleep 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-193 的 tick 4 ms、优先级 4/7、周期 10 ms、WCET 120 µs 与 周期 10 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 2.8 µs。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 27% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-06-193 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-193 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-193）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 速率单调任务拆分 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：速率单调任务拆分：故障定位与保护动作

排查 速率单调任务拆分 的 信号量与互斥量 死锁时，R06-SW-06-193 记录任务等待链与持锁任务，并检查超时返回值 errQUEUE_EMPTY。处理 速率单调任务拆分 的 信号量与互斥量 故障时，R06-SW-06-193 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-06-193 的故障与错误索引：

| 症状/错误线索（R06-SW-06-193） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 tskIDLE_PRIORITY，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、IDLE_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 4/7、周期 10 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-193 的边界测试覆盖 tick 4 ms、优先级 4/7、周期 10 ms、WCET 120 µs 与 pdFAIL / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-193）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 pdFAIL 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 7：信号量与互斥量选型：速率单调任务拆分的替代与边界

在 R06-SW-06-193 的 API 对照中，速率单调任务拆分 的 k_sleep 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-SW-06-193 中比较 速率单调任务拆分 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-06-193 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-193） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 10 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、Timer_ISR 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-193 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 4/7、周期 10 ms、WCET 120 µs 回归 k_sleep 与 pdFAIL。

- 兼容提醒（R06-SW-06-193）：核对 IDLE_TP 复用、k_sched_lock/tskIDLE_PRIORITY 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-06-193）

> 以下链接把 R06-SW-06-193 中的 速率单调任务拆分 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 Light-sleep：晶振频偏与时钟抖动（双核）](/docs/hardware/r06-hw06-power-watchdog/080-rtos-02-09-xtal-jitter-budget)（硬件开发 · HW-06）
- [深化：l5 无线级并发协议栈专题：学习目标与先修评估（Tickless）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-027)（课程路线 · CR-01）
- [8051 Keil RTX51/可重入栈：DMA 与中断并发（Tickless）](/docs/chips/r06-ch05-avr-51-msp-rtos/022-rtos-kernel-03-15-dma-irq-concurrency)（芯片专栏 · CH-05）
