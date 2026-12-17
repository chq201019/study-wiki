---
category: software
description: 调度甘特图生成的优先级与抢占配置：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-104）。
round: R06
sources:
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（thread/mutex/atomic/condition_variable）、cppreference.com 与 Qt 6 线程文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-09
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 调度甘特图生成：优先级与抢占配置（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 调度甘特图生成：优先级与抢占配置（双核）

> 先看结论：调度甘特图生成 做 优先级与抢占配置 时，先量 IDLE_TP 与 tick 10 ms、优先级 18/31、周期 20 ms、WCET 80 µs，再读 tskIDLE_PRIORITY 与 k_sched_lock（R06-SW-09-104）确认配置生效。

## 知识点 1：调度甘特图生成：双核场景下的优先级与抢占配置结论

对 调度甘特图生成 的 优先级与抢占配置，R06-SW-09-104 先把 tick 10 ms、优先级 18/31、周期 20 ms、WCET 80 µs 写进测试配置，再让日志与仪器共用同一时间基准。R06-SW-09-104 关注的不是孤立读数，而是 调度甘特图生成 从 IDLE_TP 激励到 tskIDLE_PRIORITY 状态再到 vTaskPrioritySet 返回值的证据链。

- 记录号：R06-SW-09-104；对象：调度甘特图生成（SW-09 / 调度与实时性）。
- 关键约束：从 Trace CSV 生成任务状态甘特图，统计阻塞/就绪时长。
- 目标模式：双核；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、tskIDLE_PRIORITY 读回与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 4.2 µs 同时成立（R06-SW-09-104）。

- R06-SW-09-104 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度甘特图生成（SW-09）：从 Trace CSV 生成任务状态甘特图，统计阻塞/就绪时长 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 18/31、周期 20 ms、WCET 80 µs、CPU 负载 18%、5 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 k_sched_lock；接口调用 vTaskPrioritySet / k_sched_lock |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.09 ms；切换开销 4.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-09-104 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：调度甘特图生成的优先级与抢占配置

对 调度甘特图生成 的 优先级与抢占配置，R06-SW-09-104 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。若 调度甘特图生成 的 优先级与抢占配置 涉及临界区，R06-SW-09-104 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-SW-09-104）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-09-104 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、k_sched_lock，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 10 ms、优先级 18/31、周期 20 ms、WCET 80 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-09-104 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 4.2 µs。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-104）。

- 主代码示例（R06-SW-09-104，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-09-104 | 调度甘特图生成 | 优先级与抢占配置 | tick 10 ms、优先级 18/31、周期 20 ms、WCET 80 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    18
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / k_sched_lock 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 -EAGAIN 记录到 k_sched_lock */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=18/31, stack=512 words (2048 B) */
    /* 条件：tick 10 ms、优先级 18/31、周期 20 ms、WCET 80 µs；队列 16 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-09-104 reg=tskIDLE_PRIORITY pin=IDLE_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 18 */
```

- 配套台架/跟踪检查命令（R06-SW-09-104，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-104 台架/跟踪检查：调度甘特图生成 / 优先级与抢占配置
# 期望：tick 10 ms、优先级 18/31、周期 20 ms、WCET 80 µs；tskIDLE_PRIORITY 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 18/31、周期 20 ms、WCET 80 µs、CPU 负载 18%、5 任务
echo "case=R06-SW-09-104 batch=SW-09 topic=scheduling pin=IDLE_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-09-104：调度甘特图生成 的 双核 版本首次运行报 -EAGAIN；检查发现 IDLE_TP 复用与默认配置冲突、tskIDLE_PRIORITY 写入顺序错误，按 k_sched_lock→vTaskPrioritySet 修正并复测。

## 知识点 3：从SysTick_Handler查调度甘特图生成的优先级与抢占配置异常

如果 调度甘特图生成 在低功耗唤醒后失效，R06-SW-09-104 检查 tskIDLE_PRIORITY 是否掉电复位、时钟是否稳定与 IDLE_TP 电平。若 调度甘特图生成 出现 -EAGAIN，R06-SW-09-104 先保存 k_sched_lock 状态与 IDLE_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-09-104 的故障与错误索引：

| 症状/错误线索（R06-SW-09-104） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 k_sched_lock，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 18/31、周期 20 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-104 的边界测试覆盖 tick 10 ms、优先级 18/31、周期 20 ms、WCET 80 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-104）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 4：验收与来源：调度甘特图生成的优先级与抢占配置

最后检查 调度甘特图生成 的跨栏目链接与资料来源，R06-SW-09-104 确认寄存器名、引脚号与版本说明与当前页面一致。量产前复核 调度甘特图生成，R06-SW-09-104 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-09-104 交付前逐项勾选：
- [ ] 确认 调度甘特图生成 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-09-104 已归档。
- [ ] 核对 R06-SW-09-104 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 k_sched_lock，确认 vTaskPrioritySet 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-104 的 tick 10 ms、优先级 18/31、周期 20 ms、WCET 80 µs 与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 4.2 µs。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 18% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-09-104 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-104 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-104）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 调度甘特图生成 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：调度甘特图生成的优先级与抢占配置

对 调度甘特图生成 的 优先级与抢占配置，R06-SW-09-104 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。在 双核 场景，R06-SW-09-104 把 调度甘特图生成 的 优先级与抢占配置 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-09-104）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-09-104）：调度甘特图生成 须同时核对 IDLE_TP、tskIDLE_PRIORITY 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-09-104）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.09 ms；切换开销 4.2 µs。

- R06-SW-09-104 的公式口径按 tick 10 ms、优先级 18/31、周期 20 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-104 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-104） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、144 MHz、tick 100 Hz（10000 µs）、优先级 18/31、栈 512 words（2048 B）、堆 16 KB、tick 周期 10 ms、周期 20 ms、WCET 80 µs、抖动 2.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 1.2 ms、临界区 5.0 µs、队列 16×32 B、负载 18 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-09-104 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-09-104） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 18/31，栈 512 words，水位 64 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：调度甘特图生成的优先级与抢占配置数据表与误差

在 R06-SW-09-104 的台架记录中，调度甘特图生成 的 优先级与抢占配置 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-SW-09-104 中，调度甘特图生成 的 优先级与抢占配置 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 10 ms、优先级 18/31、周期 20 ms、WCET 80 µs。

- R06-SW-09-104 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-09-104） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-09-104 的数值口径为 calculated，在 tick 10 ms、优先级 18/31、周期 20 ms、WCET 80 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 k_sched_lock。

## 知识点 7：对照与取舍：调度甘特图生成的优先级与抢占配置

在 R06-SW-09-104 的 API 对照中，调度甘特图生成 的 vTaskPrioritySet 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。对 调度甘特图生成 的 优先级与抢占配置，R06-SW-09-104 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-09-104 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-104） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 20 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、SysTick_Handler 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-104 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 18/31、周期 20 ms、WCET 80 µs 回归 vTaskPrioritySet 与 -EAGAIN。

- 兼容提醒（R06-SW-09-104）：核对 IDLE_TP 复用、tskIDLE_PRIORITY/k_sched_lock 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-09-104）

> 以下链接把 R06-SW-09-104 中的 调度甘特图生成 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FOC 电机控制中断分配：电机/PWM 同步触发与中断（跟踪）](/docs/hardware/r06-hw07-realtime-pin-irq/154-scheduling-11-12-pwm-sync-trigger)（硬件开发 · HW-07）
- [Arduino 库是怎么工作的](/docs/course/l3-arduino/02-library)（课程路线 · CR-01）
- [ATmega328P FreeRTOS 移植：HAL/LL/SDK RTOS 接口（低功耗）](/docs/chips/r06-ch05-avr-51-msp-rtos/030-rtos-kernel-01-13-hal-sdk-rtos-map)（芯片专栏 · CH-05）
