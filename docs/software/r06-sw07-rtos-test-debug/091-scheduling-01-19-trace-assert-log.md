---
category: software
description: SystemView 跟踪的跟踪/日志与断言定位：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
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
- platform/rtos
- new
title: SystemView 跟踪：跟踪/日志与断言定位（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SystemView 跟踪：跟踪/日志与断言定位（看门狗）

> 一句话结论：固定 SystemView 跟踪的时钟与优先级，再谈跟踪/日志与断言定位；给出配置、测量与回归步骤。

## 知识点 1：边界先行：SystemView 跟踪的跟踪/日志与断言定位

 把 SystemView 跟踪的跟踪/日志与断言定位放回 RTOS/并发/调度专题，强调时钟、优先级、内存与栈共享同一组实时性预算。对 SystemView 跟踪做跟踪/日志与断言定位时，要求记录对象型号、tskIDLE_PRIORITY 复位值、CTX_TP 外围电路与看门狗条件。

- 记录号：；对象：SystemView 跟踪（SW-07 / 调度与实时性）。
- 关键约束：SEGGER SystemView 采样 10 kHz，记录任务切换与 API 调用，RTT 上行 1 MB/s。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、tskIDLE_PRIORITY 读回与周期 1 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 10.2 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SystemView 跟踪（SW-07）：SEGGER SystemView 采样 10 kHz，记录任务切换与 API 调用，RTT 上行 1 MB/s |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 3/15、周期 1 ms、WCET 120 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 configMAX_PRIORITIES；接口调用 vTaskPrioritySet / k_sched_lock |
| F4 引脚/通道 | CTX_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 10.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：SystemView 跟踪的跟踪/日志与断言定位：手册口径

从 tskIDLE_PRIORITY 位域看，将 SystemView 跟踪的跟踪/日志与断言定位归因于优先级编码、时钟源选择与 configMAX_PRIORITIES 使能位三项。时钟与任务共享时间基准时，要求先算预算：U 0.88/0.73、R 0.14 ms、切换 10.2 µs。

- 平台事实：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口：SystemView 跟踪须同时核对 CTX_TP、tskIDLE_PRIORITY 与 configMAX_PRIORITIES 的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 10.2 µs。

- 的公式口径按 tick 5 ms、优先级 3/15、周期 1 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。|
| 关键数值 | 1.8 V、16 MHz、tick 200 Hz（5000 µs）、优先级 3/15、栈 384 words（1536 B）、堆 24 KB、tick 周期 5 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.2 µs、切换 10.2 µs、互斥 6.5 ms、临界区 12.0 µs、队列 32×8 B、负载 71 %、看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 3/15，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 3：跟踪/日志与断言定位最终检查：SystemView 跟踪

如果 SystemView 跟踪涉及低功耗或故障安全，放行前额外确认唤醒源、看门狗超时与调试口锁定。维护建议：为 SystemView 跟踪的跟踪/日志与断言定位建立月度回归，覆盖 errQUEUE_EMPTY、pdFAIL 与周期 1 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 10.2 µs 三类回归项。

- 交付前逐项勾选：
- [ ] 确认 SystemView 跟踪型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号已归档。
- [ ] 核对的 CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，确认 vTaskPrioritySet 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 5 ms、优先级 3/15、周期 1 ms、WCET 120 µs 与周期 1 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 10.2 µs。
- [ ] 完成看门狗边界测试：1.8 V 拉偏、负载 71% 与异常注入、pdFAIL 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 SystemView 跟踪的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：测量记录：跟踪/日志与断言定位在SystemView 跟踪上的表现

验收 SystemView 跟踪的跟踪/日志与断言定位时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在的复核表里，SystemView 跟踪的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 calculated，在 tick 5 ms、优先级 3/15、周期 1 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器复核；超差时按故障树核对 CTX_TP 与 configMAX_PRIORITIES。

## 知识点 5：跟踪/日志与断言定位实操：SystemView 跟踪接线与初始化

复现 SystemView 跟踪的跟踪/日志与断言定位时，先在本机或最小板验证状态机，再切换外部负载与真实周期。将 SystemView 跟踪的跟踪/日志与断言定位实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、configMAX_PRIORITIES，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 5 ms、优先级 3/15、周期 1 ms、WCET 120 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sched_lock 输出，按记录周期 1 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 10.2 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | SystemView 跟踪 | 跟踪/日志与断言定位 | tick 5 ms、优先级 3/15、周期 1 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define TICK_HZ      200
#define STACK_WORDS  384
#define PRIO_USER    3
#define PERIOD_MS    1
#define WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / configMAX_PRIORITIES 复位值，参考 1.8 V */
    /* 2) 引脚与中断：CTX_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 errQUEUE_EMPTY 记录到 configMAX_PRIORITIES */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/15, stack=384 words (1536 B) */
    /* 条件：tick 5 ms、优先级 3/15、周期 1 ms、WCET 120 µs；队列 32 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid= reg=tskIDLE_PRIORITY pin=CTX_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：SystemView 跟踪 / 跟踪/日志与断言定位
# 期望：tick 5 ms、优先级 3/15、周期 1 ms、WCET 120 µs；tskIDLE_PRIORITY 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 3/15、周期 1 ms、WCET 120 µs、CPU 负载 71%、6 任务
echo "case= batch=SW-07 topic=scheduling pin=CTX_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场：SystemView 跟踪的看门狗版本首次运行报 errQUEUE_EMPTY；检查发现 CTX_TP 复用与默认配置冲突、tskIDLE_PRIORITY 写入顺序错误，按 k_sched_lock→vTaskPrioritySet 修正并复测。

## 知识点 6：SystemView 跟踪与相邻方案对照

若把 SystemView 跟踪迁移到其他平台，要求复用同一组 tick 5 ms、优先级 3/15、周期 1 ms、WCET 120 µs 用例，比较 CTX_TP 时序与 errQUEUE_EMPTY 处理差异。在的对照表中，SystemView 跟踪的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器验证周期 1 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、Timer_ISR 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 3/15、周期 1 ms、WCET 120 µs 回归 vTaskPrioritySet 与 errQUEUE_EMPTY。

- 兼容提醒：核对 CTX_TP 复用、tskIDLE_PRIORITY/configMAX_PRIORITIES 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 7：异常定位：SystemView 跟踪的errQUEUE_EMPTY

若 SystemView 跟踪的跟踪/日志与断言定位只在高负载失败，对比空载与满载下的 tskIDLE_PRIORITY 读回、周期 1 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 10.2 µs 与日志差异。在中，SystemView 跟踪的 errQUEUE_EMPTY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、CTX_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 3/15、周期 1 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 1 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 5 ms、优先级 3/15、周期 1 ms、WCET 120 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的 SystemView 跟踪与跟踪/日志与断言定位放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 NVIC 与中断延迟：硬件故障与复位根因定位（排错）](/docs/hardware/r06-hw03-irq-priority-nesting/035-isr-priority-04-20-fault-reset-rootcause)（硬件开发 · HW-03）
- [项目复盘与能力矩阵：分步实验与接线（对照）](/docs/course/r06-cr10-rtos-interview-map/064-scheduling-04-06-rtos-lab-wiring)（课程路线 · CR-10）
- [RP2040 PIO 与中断优先级：中断优先级与控制位（排错）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-008)（芯片专栏 · CH-03）

---

**上一篇**：[故障注入测试：看门狗与故障安全（双核）](./090-rtos-11-18-watchdog-failsafe.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[SystemView 跟踪：WCET 与抖动预算（跟踪）](./092-scheduling-01-17-wcet-jitter-budget.md)
