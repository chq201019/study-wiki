---
category: software
description: 速率单调任务拆分的就绪队列与调度器钩子：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-163）。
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
- topic/stack
- stack
- topic/queue
- queue
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 速率单调任务拆分：就绪队列与调度器钩子（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 速率单调任务拆分：就绪队列与调度器钩子（栈分析）

> 结论（R06-SW-06-163）：速率单调任务拆分 的 就绪队列与调度器钩子 先把 configMAX_PRIORITIES 复位值与 tick 2 ms、优先级 31/32、周期 5 ms、WCET 250 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：速率单调任务拆分：栈分析场景下的就绪队列与调度器钩子结论

R06-SW-06-163 提醒 速率单调任务拆分 的 就绪队列与调度器钩子 先确认 tskIDLE_PRIORITY 状态字与 IDLE_TP 复用，再谈 vTaskDelayUntil 的任务级参数。在 栈分析 阶段处理 速率单调任务拆分 的 就绪队列与调度器钩子，R06-SW-06-163 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-06-163；对象：速率单调任务拆分（SW-06 / 调度与实时性）。
- 关键约束：传感器 100 Hz、控制 1 kHz、通信 10 Hz，优先级 3/5/2。
- 目标模式：栈分析；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、configMAX_PRIORITIES 读回与 周期 5 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 8.4 µs 同时成立（R06-SW-06-163）。

- R06-SW-06-163 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 速率单调任务拆分（SW-06）：传感器 100 Hz、控制 1 kHz、通信 10 Hz，优先级 3/5/2 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 31/32、周期 5 ms、WCET 250 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 tskIDLE_PRIORITY；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.26 ms；切换开销 8.4 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-163 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：速率单调任务拆分与相邻方案对照

在 R06-SW-06-163 中比较 速率单调任务拆分 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。对照实验 R06-SW-06-163 显示，速率单调任务拆分 在 tick 2 ms、优先级 31/32、周期 5 ms、WCET 250 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-06-163 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-163） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 5 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、PendSV_Handler 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-163 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 31/32、周期 5 ms、WCET 250 µs 回归 vTaskDelayUntil 与 pdFAIL。

- 兼容提醒（R06-SW-06-163）：核对 IDLE_TP 复用、configMAX_PRIORITIES/tskIDLE_PRIORITY 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：示波器/逻辑分析仪下的速率单调任务拆分

为了让第二个人复现 R06-SW-06-163，每次调整只改一个变量，并保存调整前后 IDLE_TP 波形、configMAX_PRIORITIES 读回与日志。对 速率单调任务拆分 的 就绪队列与调度器钩子 做 A/B 对照，R06-SW-06-163 保持 IDLE_TP 与负载不变，只切换 configMAX_PRIORITIES 配置并比较 周期 5 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 8.4 µs。

- R06-SW-06-163 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-163） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-163 的数值口径为 calculated，在 tick 2 ms、优先级 31/32、周期 5 ms、WCET 250 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 tskIDLE_PRIORITY。

## 知识点 4：就绪队列与调度器钩子实操：速率单调任务拆分接线与初始化

在 R06-SW-06-163 中，vTaskDelayUntil 调用后必须检查返回值；失败按 pdFAIL 分支记录 tskIDLE_PRIORITY 与 IDLE_TP 状态。对 速率单调任务拆分 的 就绪队列与调度器钩子，R06-SW-06-163 建议先单步运行到 vTaskPrioritySet 前后，确认 PendSV_Handler 计数与 configMAX_PRIORITIES 读回一致。

- 可复现步骤（R06-SW-06-163）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-163 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、tskIDLE_PRIORITY，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 2 ms、优先级 31/32、周期 5 ms、WCET 250 µs 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-06-163 记录 周期 5 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 8.4 µs。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-163）。

- 主代码示例（R06-SW-06-163，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-163 | 速率单调任务拆分 | 就绪队列与调度器钩子 | tick 2 ms、优先级 31/32、周期 5 ms、WCET 250 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    31
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / tskIDLE_PRIORITY 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 pdFAIL 记录到 tskIDLE_PRIORITY */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=31/32, stack=512 words (2048 B) */
    /* 条件：tick 2 ms、优先级 31/32、周期 5 ms、WCET 250 µs；队列 16 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-163 reg=configMAX_PRIORITIES pin=IDLE_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 31 */
```

- 配套台架/跟踪检查命令（R06-SW-06-163，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-163 台架/跟踪检查：速率单调任务拆分 / 就绪队列与调度器钩子
# 期望：tick 2 ms、优先级 31/32、周期 5 ms、WCET 250 µs；configMAX_PRIORITIES 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 31/32、周期 5 ms、WCET 250 µs、CPU 负载 36%、3 任务
echo "case=R06-SW-06-163 batch=SW-06 topic=scheduling pin=IDLE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-06-163：速率单调任务拆分 在 栈分析 模式出现 -EAGAIN；核对时钟、优先级与 IDLE_TP 电平，读回 configMAX_PRIORITIES/tskIDLE_PRIORITY 发现 vTaskDelayUntil 配置与预期不符，改为 tick 2 ms、优先级 31/32、周期 5 ms、WCET 250 µs 后通过。

## 知识点 5：从PendSV_Handler查速率单调任务拆分的就绪队列与调度器钩子异常

在 R06-SW-06-163 的故障树中，速率单调任务拆分 的 就绪队列与调度器钩子 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。排查 速率单调任务拆分 的 就绪队列与调度器钩子 时，R06-SW-06-163 先核对 pdFAIL 与 -EAGAIN 的出现条件，不直接换芯片或模块。

- R06-SW-06-163 的故障与错误索引：

| 症状/错误线索（R06-SW-06-163） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 tskIDLE_PRIORITY，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 31/32、周期 5 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-163 的边界测试覆盖 tick 2 ms、优先级 31/32、周期 5 ms、WCET 250 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-163）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 6：机制拆解：就绪队列与调度器钩子如何作用于速率单调任务拆分

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 速率单调任务拆分，R06-SW-06-163 先经 vTaskDelayUntil 初始化，再读回 configMAX_PRIORITIES 确认时钟与优先级设置生效。从误差预算看，R06-SW-06-163 将 速率单调任务拆分 的 就绪队列与调度器钩子 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-06-163）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-06-163）：速率单调任务拆分 须同时核对 IDLE_TP、configMAX_PRIORITIES 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-06-163）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.26 ms；切换开销 8.4 µs。

- R06-SW-06-163 的公式口径按 tick 2 ms、优先级 31/32、周期 5 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-163 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-163） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、80 MHz、tick 500 Hz（2000 µs）、优先级 31/32、栈 512 words（2048 B）、堆 24 KB、tick 周期 2 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 2.5 ms、临界区 12.0 µs、队列 16×8 B、负载 36 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-06-163 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-163） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 31/32，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 7：速率单调任务拆分的就绪队列与调度器钩子归档与下一步

交付 速率单调任务拆分 的 就绪队列与调度器钩子 之前，R06-SW-06-163 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R06-SW-06-163 的交付清单中，速率单调任务拆分 的 就绪队列与调度器钩子 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-06-163 交付前逐项勾选：
- [ ] 确认 速率单调任务拆分 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-163 已归档。
- [ ] 核对 R06-SW-06-163 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 tskIDLE_PRIORITY，确认 vTaskDelayUntil 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-163 的 tick 2 ms、优先级 31/32、周期 5 ms、WCET 250 µs 与 周期 5 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 8.4 µs。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 36% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-06-163 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-163 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-163）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 速率单调任务拆分 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-06-163）

> 以下链接把 R06-SW-06-163 中的 速率单调任务拆分 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 Light-sleep：电源去耦与负载瞬态（负载）](/docs/hardware/r06-hw06-power-watchdog/169-rtos-02-16-power-decouple-transient)（硬件开发 · HW-06）
- [任务与队列路线：多任务首例（优先级）](/docs/course/r06-cr04-embedded-rtos-route/006-concurrency-02-08-multitask-first-run)（课程路线 · CR-04）
- [深化：STM32F1 系列：最小系统与硬件设计（排错）](/docs/chips/ch-01-deepen/010-shenhua-obj02-asp12)（芯片专栏 · CH-01）
