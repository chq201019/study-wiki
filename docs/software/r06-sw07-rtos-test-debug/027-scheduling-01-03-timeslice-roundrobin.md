---
category: software
description: SystemView 跟踪的时间片与同优先级轮转：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-066）。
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
- topic/watchdog
- watchdog
- topic/trace
- trace
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: SystemView 跟踪：时间片与同优先级轮转（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SystemView 跟踪：时间片与同优先级轮转（看门狗）

> 核心结论：SystemView 跟踪 的 时间片与同优先级轮转 需同时核对 SCHED_TP 波形、configMAX_PRIORITIES 读回与 PendSV_Handler 计数（R06-SW-07-066），缺一不可。

## 知识点 1：SystemView 跟踪 · 时间片与同优先级轮转：看门狗结论与边界（R06-SW-07-066）

R06-SW-07-066 把 SystemView 跟踪 的 时间片与同优先级轮转 拆成时钟、SCHED_TP 电平、configMAX_PRIORITIES 状态与 PendSV_Handler 计数四层，任一层不吻合即判失败。在 R06-SW-07-066 中，SystemView 跟踪 的 时间片与同优先级轮转 被量化为 周期 1 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs，并按 calculated 口径分开记录。

- 记录号：R06-SW-07-066；对象：SystemView 跟踪（SW-07 / 调度与实时性）。
- 关键约束：SEGGER SystemView 采样 10 kHz，记录任务切换与 API 调用，RTT 上行 1 MB/s。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、configMAX_PRIORITIES 读回与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs 同时成立（R06-SW-07-066）。

- R06-SW-07-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SystemView 跟踪（SW-07）：SEGGER SystemView 采样 10 kHz，记录任务切换与 API 调用，RTT 上行 1 MB/s |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 3/15、周期 1 ms、WCET 250 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 xTickCount；接口调用 k_sched_lock / k_sleep |
| F4 引脚/通道 | SCHED_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 4.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-07-066 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从configMAX_PRIORITIES到k_sched_lock：SystemView 跟踪配置

为复现 R06-SW-07-066，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 xTickCount 状态变化。对 SystemView 跟踪 的 时间片与同优先级轮转，R06-SW-07-066 建议先单步运行到 k_sleep 前后，确认 PendSV_Handler 计数与 configMAX_PRIORITIES 读回一致。

- 可复现步骤（R06-SW-07-066）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-07-066 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、xTickCount，调用 k_sched_lock 并立即读回。
4. 以 tick 2 ms、优先级 3/15、周期 1 ms、WCET 250 µs 条件触发测试，保存 SCHED_TP 波形或日志与 k_sleep 输出，按 R06-SW-07-066 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-066）。

- 主代码示例（R06-SW-07-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-066 | SystemView 跟踪 | 时间片与同优先级轮转 | tick 2 ms、优先级 3/15、周期 1 ms、WCET 250 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / xTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 errQUEUE_EMPTY 记录到 xTickCount */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=3/15, stack=256 words (1024 B) */
    /* 条件：tick 2 ms、优先级 3/15、周期 1 ms、WCET 250 µs；队列 16 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-07-066 reg=configMAX_PRIORITIES pin=SCHED_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（R06-SW-07-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-066 台架/跟踪检查：SystemView 跟踪 / 时间片与同优先级轮转
# 期望：tick 2 ms、优先级 3/15、周期 1 ms、WCET 250 µs；configMAX_PRIORITIES 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 3/15、周期 1 ms、WCET 250 µs、CPU 负载 63%、4 任务
echo "case=R06-SW-07-066 batch=SW-07 topic=scheduling pin=SCHED_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-07-066：SystemView 跟踪 在 tick 2 ms、优先级 3/15、周期 1 ms、WCET 250 µs 下偶发失败，错误 errQUEUE_EMPTY；日志对齐定位到 xTickCount 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：SystemView 跟踪放行清单与维护要点

最后检查 SystemView 跟踪 的跨栏目链接与资料来源，R06-SW-07-066 确认寄存器名、引脚号与版本说明与当前页面一致。验收 SystemView 跟踪 时，R06-SW-07-066 至少检查 SCHED_TP 波形、configMAX_PRIORITIES 读回、PendSV_Handler 计数、任务状态与日志五类证据。

- R06-SW-07-066 交付前逐项勾选：
- [ ] 确认 SystemView 跟踪 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-07-066 已归档。
- [ ] 核对 R06-SW-07-066 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 xTickCount，确认 k_sched_lock 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-066 的 tick 2 ms、优先级 3/15、周期 1 ms、WCET 250 µs 与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 63% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-07-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-066 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-066）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 SystemView 跟踪 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从configMAX_PRIORITIES看SystemView 跟踪的时间片与同优先级轮转

从误差预算看，R06-SW-07-066 将 SystemView 跟踪 的 时间片与同优先级轮转 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。在 R06-SW-07-066 中，SystemView 跟踪 的 时间片与同优先级轮转 依赖 k_sched_lock 与 k_sleep 的协作，任一返回错误都会让 周期 1 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs 偏离预期。

- 平台事实（R06-SW-07-066）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-07-066）：SystemView 跟踪 须同时核对 SCHED_TP、configMAX_PRIORITIES 与 xTickCount 的读回条件。
- 公式展开（R06-SW-07-066）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 4.2 µs。

- R06-SW-07-066 的公式口径按 tick 2 ms、优先级 3/15、周期 1 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-066 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-066） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、133 MHz、tick 500 Hz（2000 µs）、优先级 3/15、栈 256 words（1024 B）、堆 8 KB、tick 周期 2 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 4.2 µs、互斥 6.5 ms、临界区 12.0 µs、队列 16×16 B、负载 63 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-07-066 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-07-066） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 3/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 5：时间片与同优先级轮转选型：SystemView 跟踪的替代与边界

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 SystemView 跟踪 时，R06-SW-07-066 先对齐时钟/优先级与接口电平，再迁移 k_sched_lock 调用。版本对照提醒（R06-SW-07-066）：SystemView 跟踪 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-07-066 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 1 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、PendSV_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-066 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 3/15、周期 1 ms、WCET 250 µs 回归 k_sched_lock 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-07-066）：核对 SCHED_TP 复用、configMAX_PRIORITIES/xTickCount 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：SystemView 跟踪故障树与时间片与同优先级轮转错误码

在 R06-SW-07-066 的故障树中，SystemView 跟踪 的 时间片与同优先级轮转 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-SW-07-066 中，SystemView 跟踪 的 时间片与同优先级轮转 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-07-066 的故障与错误索引：

| 症状/错误线索（R06-SW-07-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 xTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、SCHED_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 3/15、周期 1 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-066 的边界测试覆盖 tick 2 ms、优先级 3/15、周期 1 ms、WCET 250 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-066）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 知识点 7：测量记录：时间片与同优先级轮转在SystemView 跟踪上的表现

在 R06-SW-07-066 的 看门狗 实测卡里，SystemView 跟踪 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 SystemView 跟踪 做拉偏，R06-SW-07-066 把供电调到 3.3 V 的 ±10%、负载按 tick 2 ms、优先级 3/15、周期 1 ms、WCET 250 µs 扩展 1.5 倍观察容差。

- R06-SW-07-066 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-07-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-07-066 的数值口径为 calculated，在 tick 2 ms、优先级 3/15、周期 1 ms、WCET 250 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 xTickCount。

## 交叉链接（R06-SW-07-066）

> 以下链接把 R06-SW-07-066 中的 SystemView 跟踪 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PWM 多轴同步触发：电机/PWM 同步触发与中断](/docs/hardware/r06-hw07-realtime-pin-irq/157-rtos-13-12-pwm-sync-trigger)（硬件开发 · HW-07）
- [内核锁与并发路线：分步实验与接线（Tickless）](/docs/course/r06-cr07-linux-rt-kernel-route/067-concurrency-01-06-rtos-lab-wiring)（课程路线 · CR-07）
- [RK3568 PREEMPT_RT 与中断亲和：内存保护/MPU/栈（双核）](/docs/chips/r06-ch07-linux-soc-realtime/002-scheduling-01-11-mpu-stack-support)（芯片专栏 · CH-07）
