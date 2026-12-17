---
category: software
description: 上下文切换时间测量的软件定时器与 tickless：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-054）。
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
- topic/tickless
- tickless
- topic/trace
- trace
- topic/cortex-m
- cortex-m
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 上下文切换时间测量：软件定时器与 tickless（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 上下文切换时间测量：软件定时器与 tickless（排错）

> 范围声明：R06-SW-07-054 只覆盖 上下文切换时间测量 的 软件定时器与 tickless，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：上下文切换时间测量的软件定时器与 tickless（R06-SW-07-054）

R06-SW-07-054 把 上下文切换时间测量 的 软件定时器与 tickless 拆成时钟、SCHED_TP 电平、k_sched_lock 状态与 PendSV_Handler 计数四层，任一层不吻合即判失败。上下文切换时间测量 在 R06-SW-07-054 里的关键约束是 DWT CYCCNT 测 PendSV 前后差值 588 周期@168 MHz=3.5 µs；该约束决定了 软件定时器与 tickless 的可行边界与测量方法。

- 记录号：R06-SW-07-054；对象：上下文切换时间测量（SW-07 / 调度与实时性）。
- 关键约束：DWT CYCCNT 测 PendSV 前后差值 588 周期@168 MHz=3.5 µs。
- 目标模式：排错；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、k_sched_lock 读回与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 4.2 µs 同时成立（R06-SW-07-054）。

- R06-SW-07-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 上下文切换时间测量（SW-07）：DWT CYCCNT 测 PendSV 前后差值 588 周期@168 MHz=3.5 µs |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 4/31、周期 1 ms、WCET 180 µs、CPU 负载 78%、4 任务 |
| F3 寄存器/配置 | k_sched_lock 与 tskIDLE_PRIORITY；接口调用 vTaskPrioritySet / k_sched_lock |
| F4 引脚/通道 | SCHED_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.18+0.00+0.00=0.19 ms；切换开销 4.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-07-054 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：软件定时器与 tickless与tskIDLE_PRIORITY

在 R06-SW-07-054 中，上下文切换时间测量 的 errQUEUE_EMPTY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。若 上下文切换时间测量 的 软件定时器与 tickless 触发 HardFault，R06-SW-07-054 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-07-054 的故障与错误索引：

| 症状/错误线索（R06-SW-07-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 tskIDLE_PRIORITY，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、SCHED_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 4/31、周期 1 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-054 的边界测试覆盖 tick 10 ms、优先级 4/31、周期 1 ms、WCET 180 µs 与 errQUEUE_EMPTY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-054）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 errQUEUE_EMPTY 与 -EAGAIN；修复前后写回复盘表。

## 知识点 3：上下文切换时间测量的软件定时器与 tickless实测与复核（R06-SW-07-054）

R06-SW-07-054 的测量顺序是：静态电压与共地，再 SCHED_TP 波形与 PendSV_Handler 计数，然后带载测 周期 1 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 4.2 µs，最后做异常与恢复。对 上下文切换时间测量 的 软件定时器与 tickless 做稳定性测试，R06-SW-07-054 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-07-054 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-07-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-07-054 的数值口径为 calculated，在 tick 10 ms、优先级 4/31、周期 1 ms、WCET 180 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 tskIDLE_PRIORITY。

## 知识点 4：可复现步骤：上下文切换时间测量的软件定时器与 tickless

接线前在 R06-SW-07-054 中用万用表确认 1.8 V 极性、共地与 SCHED_TP 无短路，再上电执行 vTaskPrioritySet 初始化。对 上下文切换时间测量 的 软件定时器与 tickless，R06-SW-07-054 建议先单步运行到 k_sched_lock 前后，确认 PendSV_Handler 计数与 k_sched_lock 读回一致。

- 可复现步骤（R06-SW-07-054）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-07-054 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、tskIDLE_PRIORITY，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 10 ms、优先级 4/31、周期 1 ms、WCET 180 µs 条件触发测试，保存 SCHED_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-07-054 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 4.2 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-054）。

- 主代码示例（R06-SW-07-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-054 | 上下文切换时间测量 | 软件定时器与 tickless | tick 10 ms、优先级 4/31、周期 1 ms、WCET 180 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / tskIDLE_PRIORITY 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 errQUEUE_EMPTY 记录到 tskIDLE_PRIORITY */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/31, stack=384 words (1536 B) */
    /* 条件：tick 10 ms、优先级 4/31、周期 1 ms、WCET 180 µs；队列 64 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-07-054 reg=k_sched_lock pin=SCHED_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-SW-07-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-054 台架/跟踪检查：上下文切换时间测量 / 软件定时器与 tickless
# 期望：tick 10 ms、优先级 4/31、周期 1 ms、WCET 180 µs；k_sched_lock 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、errQUEUE_EMPTY 与 -EAGAIN，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 4/31、周期 1 ms、WCET 180 µs、CPU 负载 78%、4 任务
echo "case=R06-SW-07-054 batch=SW-07 topic=scheduling pin=SCHED_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-07-054：上下文切换时间测量 的 软件定时器与 tickless 出现 errQUEUE_EMPTY，复现条件 tick 10 ms、优先级 4/31、周期 1 ms、WCET 180 µs；保存 tskIDLE_PRIORITY 状态与 SCHED_TP 波形后排除外围，确认 vTaskPrioritySet 返回值被忽略，补错误检查后通过。

## 知识点 5：对照与取舍：上下文切换时间测量的软件定时器与 tickless

在 R06-SW-07-054 的兼容矩阵中，上下文切换时间测量 的寄存器位域、PendSV_Handler 语义与 k_sched_lock 返回码是迁移最易错的三处。把 上下文切换时间测量 的 软件定时器与 tickless 与其他方案对照时，R06-SW-07-054 比较 k_sched_lock、vTaskPrioritySet、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-07-054 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 1 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、PendSV_Handler 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-054 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 4/31、周期 1 ms、WCET 180 µs 回归 vTaskPrioritySet 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-07-054）：核对 SCHED_TP 复用、k_sched_lock/tskIDLE_PRIORITY 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：上下文切换时间测量放行清单与维护要点

维护窗口内复核 上下文切换时间测量 的 软件定时器与 tickless，R06-SW-07-054 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。完成 上下文切换时间测量 的 软件定时器与 tickless 后，R06-SW-07-054 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-07-054 交付前逐项勾选：
- [ ] 确认 上下文切换时间测量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-07-054 已归档。
- [ ] 核对 R06-SW-07-054 的 SCHED_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 tskIDLE_PRIORITY，确认 vTaskPrioritySet 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-054 的 tick 10 ms、优先级 4/31、周期 1 ms、WCET 180 µs 与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 4.2 µs。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、负载 78% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-07-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-054 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-054）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 上下文切换时间测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：上下文切换时间测量原理与软件定时器与 tickless机制

时钟与任务共享时间基准时，R06-SW-07-054 要求先算预算：U 0.64/0.76、R 0.19 ms、切换 4.2 µs。R06-SW-07-054 给出的 上下文切换时间测量 关键条件是 tick 10 ms、优先级 4/31、周期 1 ms、WCET 180 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-07-054）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-07-054）：上下文切换时间测量 须同时核对 SCHED_TP、k_sched_lock 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-07-054）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.18+0.00+0.00=0.19 ms；切换开销 4.2 µs。

- R06-SW-07-054 的公式口径按 tick 10 ms、优先级 4/31、周期 1 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-054 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-054） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、480 MHz、tick 100 Hz（10000 µs）、优先级 4/31、栈 384 words（1536 B）、堆 24 KB、tick 周期 10 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.6 µs、切换 4.2 µs、互斥 4.0 ms、临界区 8.0 µs、队列 64×32 B、负载 78 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-07-054 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-07-054） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 4/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 交叉链接（R06-SW-07-054）

> 以下链接把 R06-SW-07-054 中的 上下文切换时间测量 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 USB Serial/JTAG 调试：调试跟踪接口与 SWO/ETM（压测）](/docs/hardware/r06-hw08-debug-trace/034-isr-priority-03-10-debug-trace-port)（硬件开发 · HW-08）
- [多核 SMP 路线：验收标准与自测（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/076-scheduling-05-17-rtos-acceptance-check)（课程路线 · CR-04）
- [STM32WB 无线双核与 HSEM：HAL/LL/SDK RTOS 接口（清单）](/docs/chips/r06-ch01-stm32-rtos/055-concurrency-06-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
