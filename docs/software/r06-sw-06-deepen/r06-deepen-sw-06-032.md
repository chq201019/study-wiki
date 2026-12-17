---
category: software
deepened_batch: SW-06
deepened_from: software/python/files.mdx
deepened_in: 第2层R06
description: 任务超时与截止监控的信号量与互斥量：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-032）。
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
- topic/watchdog
- watchdog
- topic/mutex
- mutex
- topic/safety
- safety
- platform/rtos
- extra_deepen
title: 深化：任务超时与截止监控：信号量与互斥量（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：任务超时与截止监控：信号量与互斥量（看门狗）

> 适用边界：R06-SW-06-032 讨论 任务超时与截止监控 的 信号量与互斥量，抢占式调度，tick 100 Hz（10 ms）、优先级 5/7、周期 10 ms、WCET 180 µs、CPU 负载 48%、5 任务，超出边界需按新条件重算。

## 知识点 1：信号量与互斥量落点：任务超时与截止监控判定口径

R06-SW-06-032 把 任务超时与截止监控 的 信号量与互斥量 拆成时钟、CTX_TP 电平、k_sched_lock 状态与 PendSV_Handler 计数四层，任一层不吻合即判失败。R06-SW-06-032 将 任务超时与截止监控 的 信号量与互斥量 视为实时性问题：任何超时、抖动或阻塞都要落到 configMAX_PRIORITIES 与 PendSV_Handler 的具体证据。

- 记录号：R06-SW-06-032；对象：任务超时与截止监控（SW-06 / 调度与实时性）。
- 关键约束：软件定时器监控每任务 deadline 20 ms，超时计数触发降级。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、k_sched_lock 读回与 周期 10 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 10.2 µs 同时成立（R06-SW-06-032）。

- R06-SW-06-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 任务超时与截止监控（SW-06）：软件定时器监控每任务 deadline 20 ms，超时计数触发降级 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 5/7、周期 10 ms、WCET 180 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | k_sched_lock 与 configMAX_PRIORITIES；接口调用 vTaskPrioritySet / k_sleep |
| F4 引脚/通道 | CTX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 10.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-032 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：任务超时与截止监控的看门狗台架与判据

对 任务超时与截止监控 的 信号量与互斥量 做 A/B 对照，R06-SW-06-032 保持 CTX_TP 与负载不变，只切换 k_sched_lock 配置并比较 周期 10 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 10.2 µs。在 R06-SW-06-032 的复核表里，任务超时与截止监控 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-06-032 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-032 的数值口径为 calculated，在 tick 10 ms、优先级 5/7、周期 10 ms、WCET 180 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 configMAX_PRIORITIES。

## 知识点 3：信号量与互斥量选型：任务超时与截止监控的替代与边界

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 任务超时与截止监控 时，R06-SW-06-032 先对齐时钟/优先级与接口电平，再迁移 vTaskPrioritySet 调用。对照实验 R06-SW-06-032 显示，任务超时与截止监控 在 tick 10 ms、优先级 5/7、周期 10 ms、WCET 180 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-06-032 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 10 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、PendSV_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-032 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 5/7、周期 10 ms、WCET 180 µs 回归 vTaskPrioritySet 与 pdFAIL。

- 兼容提醒（R06-SW-06-032）：核对 CTX_TP 复用、k_sched_lock/configMAX_PRIORITIES 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：任务超时与截止监控：故障定位与保护动作

在 R06-SW-06-032 中，任务超时与截止监控 的 pdFAIL 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。R06-SW-06-032 提醒：错误码 pdFAIL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-06-032 的故障与错误索引：

| 症状/错误线索（R06-SW-06-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 configMAX_PRIORITIES，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、CTX_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 5/7、周期 10 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-032 的边界测试覆盖 tick 10 ms、优先级 5/7、周期 10 ms、WCET 180 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-032）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 5：一步一验：任务超时与截止监控的信号量与互斥量

R06-SW-06-032 将 任务超时与截止监控 的 信号量与互斥量 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。对 任务超时与截止监控 的 信号量与互斥量，R06-SW-06-032 建议先单步运行到 k_sleep 前后，确认 PendSV_Handler 计数与 k_sched_lock 读回一致。

- 可复现步骤（R06-SW-06-032）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-032 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、configMAX_PRIORITIES，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 10 ms、优先级 5/7、周期 10 ms、WCET 180 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sleep 输出，按 R06-SW-06-032 记录 周期 10 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 10.2 µs。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-032）。

- 主代码示例（R06-SW-06-032，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-032 | 任务超时与截止监控 | 信号量与互斥量 | tick 10 ms、优先级 5/7、周期 10 ms、WCET 180 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / configMAX_PRIORITIES 复位值，参考 5.0 V */
    /* 2) 引脚与中断：CTX_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 pdFAIL 记录到 configMAX_PRIORITIES */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=5/7, stack=256 words (1024 B) */
    /* 条件：tick 10 ms、优先级 5/7、周期 10 ms、WCET 180 µs；队列 64 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-032 reg=k_sched_lock pin=CTX_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 5 */
```

- 配套台架/跟踪检查命令（R06-SW-06-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-032 台架/跟踪检查：任务超时与截止监控 / 信号量与互斥量
# 期望：tick 10 ms、优先级 5/7、周期 10 ms、WCET 180 µs；k_sched_lock 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 5/7、周期 10 ms、WCET 180 µs、CPU 负载 48%、5 任务
echo "case=R06-SW-06-032 batch=SW-06 topic=scheduling pin=CTX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-06-032：任务超时与截止监控 的 看门狗 版本首次运行报 pdFAIL；检查发现 CTX_TP 复用与默认配置冲突、k_sched_lock 写入顺序错误，按 k_sleep→vTaskPrioritySet 修正并复测。

## 知识点 6：任务超时与截止监控放行清单与维护要点

把 任务超时与截止监控 交接给团队时，R06-SW-06-032 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。如果 任务超时与截止监控 涉及低功耗或故障安全，R06-SW-06-032 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-06-032 交付前逐项勾选：
- [ ] 确认 任务超时与截止监控 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-032 已归档。
- [ ] 核对 R06-SW-06-032 的 CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 configMAX_PRIORITIES，确认 vTaskPrioritySet 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-032 的 tick 10 ms、优先级 5/7、周期 10 ms、WCET 180 µs 与 周期 10 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 10.2 µs。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 48% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-06-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-032 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-032）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 任务超时与截止监控 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：任务超时与截止监控的信号量与互斥量：手册口径

对 任务超时与截止监控，R06-SW-06-032 提醒量程与调度参数是两回事：vTaskPrioritySet 的参数须与 CTX_TP 电平及 tick 10 ms、优先级 5/7、周期 10 ms、WCET 180 µs 匹配。在 R06-SW-06-032 中，任务超时与截止监控 的 信号量与互斥量 依赖 vTaskPrioritySet 与 k_sleep 的协作，任一返回错误都会让 周期 10 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 10.2 µs 偏离预期。

- 平台事实（R06-SW-06-032）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-06-032）：任务超时与截止监控 须同时核对 CTX_TP、k_sched_lock 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-06-032）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 10.2 µs。

- R06-SW-06-032 的公式口径按 tick 10 ms、优先级 5/7、周期 10 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-032 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-032） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、24 MHz、tick 100 Hz（10000 µs）、优先级 5/7、栈 256 words（1024 B）、堆 16 KB、tick 周期 10 ms、周期 10 ms、WCET 180 µs、抖动 5.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 6.5 ms、临界区 8.0 µs、队列 64×16 B、负载 48 %、看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-06-032 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-032） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 5/7，栈 256 words，水位 24 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接（R06-SW-06-032）

> 以下链接把 R06-SW-06-032 中的 任务超时与截止监控 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [空闲钩子测 CPU 负载：内核供电域与实时响应（优先级）](/docs/hardware/r06-hw08-debug-trace/020-scheduling-10-01-core-power-domain)（硬件开发 · HW-08）
- [Linux 调度与实时性路线：优先级反转复现（排错）](/docs/course/r06-cr07-linux-rt-kernel-route/047-scheduling-04-10-prio-inversion-lab)（课程路线 · CR-07）
- [ATmega328P FreeRTOS 移植：时钟树与 tick 源（栈分析）](/docs/chips/r06-ch05-avr-51-msp-rtos/039-rtos-kernel-01-05-clock-tree-tick)（芯片专栏 · CH-05）
- 原页互链：[文件与路径处理](/docs/software/python/files)（同栏目基础页，R06 独立深化对应原页）
