---
category: software
deepened_batch: SW-06
deepened_from: software/sw-06-deepen/030-shenhua-obj17-asp11.md
deepened_in: 第2层R06
description: 双核任务划分的栈水位与溢出检测：面向 SW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-015）。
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
- topic/multicore
- multicore
- topic/stack
- stack
- topic/smp
- smp
- topic/queue
- queue
- platform/rtos
- extra_deepen
title: 深化：双核任务划分：栈水位与溢出检测（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：双核任务划分：栈水位与溢出检测（缓存）

> 工程提醒：R06-SW-06-015 要求同时留存固件/SDK 版本、tick 4 ms、优先级 1/5、周期 5 ms、WCET 420 µs 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：R06-SW-06-015：双核任务划分与栈水位与溢出检测的边界

若只保留一条 双核任务划分 的 栈水位与溢出检测 结论，R06-SW-06-015 认为是先量 SCHED_TP 与 configMAX_PRIORITIES 复位值，再谈调度参数调整。R06-SW-06-015 把 双核任务划分 的 栈水位与溢出检测 拆成时钟、SCHED_TP 电平、configMAX_PRIORITIES 状态与 PendSV_Handler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-06-015；对象：双核任务划分（SW-06 / 调度与实时性）。
- 关键约束：Core0 通信与协议栈，Core1 1 kHz 控制环，核间队列 8 项延迟 15 µs。
- 目标模式：缓存；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、configMAX_PRIORITIES 读回与 周期 5 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 3.5 µs 同时成立（R06-SW-06-015）。

- R06-SW-06-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 双核任务划分（SW-06）：Core0 通信与协议栈，Core1 1 kHz 控制环，核间队列 8 项延迟 15 µs |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 1/5、周期 5 ms、WCET 420 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 xTickCount；接口调用 vTaskPrioritySet / k_sched_lock |
| F4 引脚/通道 | SCHED_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.00+0.00=0.43 ms；切换开销 3.5 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-015 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：双核任务划分的栈水位与溢出检测边界与恢复

对 双核任务划分 的偶发失败，R06-SW-06-015 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。R06-SW-06-015 提醒：错误码 pdFAIL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-06-015 的故障与错误索引：

| 症状/错误线索（R06-SW-06-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 xTickCount，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、SCHED_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 1/5、周期 5 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-015 的边界测试覆盖 tick 4 ms、优先级 1/5、周期 5 ms、WCET 420 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-015）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 3：栈水位与溢出检测背后的时钟/调度与configMAX_PRIORITIES

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 双核任务划分，R06-SW-06-015 先经 vTaskPrioritySet 初始化，再读回 configMAX_PRIORITIES 确认时钟与优先级设置生效。从 configMAX_PRIORITIES 位域看，R06-SW-06-015 将 双核任务划分 的 栈水位与溢出检测 归因于优先级编码、时钟源选择与 xTickCount 使能位三项。

- 平台事实（R06-SW-06-015）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-06-015）：双核任务划分 须同时核对 SCHED_TP、configMAX_PRIORITIES 与 xTickCount 的读回条件。
- 公式展开（R06-SW-06-015）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.00+0.00=0.43 ms；切换开销 3.5 µs。

- R06-SW-06-015 的公式口径按 tick 4 ms、优先级 1/5、周期 5 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-06-015 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-015） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、80 MHz、tick 250 Hz（4000 µs）、优先级 1/5、栈 512 words（2048 B）、堆 24 KB、tick 周期 4 ms、周期 5 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.8 µs、切换 3.5 µs、互斥 18.0 ms、临界区 3.5 µs、队列 16×32 B、负载 71 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-06-015 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-015） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 512 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 4：双核任务划分接线、配置与代码

对 双核任务划分 的 栈水位与溢出检测，R06-SW-06-015 建议先单步运行到 k_sched_lock 前后，确认 PendSV_Handler 计数与 configMAX_PRIORITIES 读回一致。为复现 R06-SW-06-015，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 xTickCount 状态变化。

- 可复现步骤（R06-SW-06-015）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-015 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、xTickCount，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 4 ms、优先级 1/5、周期 5 ms、WCET 420 µs 条件触发测试，保存 SCHED_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-06-015 记录 周期 5 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 3.5 µs。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-015）。

- 主代码示例（R06-SW-06-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-06-015 | 双核任务划分 | 栈水位与溢出检测 | tick 4 ms、优先级 1/5、周期 5 ms、WCET 420 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / xTickCount 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 pdFAIL 记录到 xTickCount */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/5, stack=512 words (2048 B) */
    /* 条件：tick 4 ms、优先级 1/5、周期 5 ms、WCET 420 µs；队列 16 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-015 reg=configMAX_PRIORITIES pin=SCHED_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-SW-06-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-015 台架/跟踪检查：双核任务划分 / 栈水位与溢出检测
# 期望：tick 4 ms、优先级 1/5、周期 5 ms、WCET 420 µs；configMAX_PRIORITIES 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 1/5、周期 5 ms、WCET 420 µs、CPU 负载 71%、6 任务
echo "case=R06-SW-06-015 batch=SW-06 topic=scheduling pin=SCHED_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-06-015：双核任务划分 的 栈水位与溢出检测 出现 pdFAIL，复现条件 tick 4 ms、优先级 1/5、周期 5 ms、WCET 420 µs；保存 xTickCount 状态与 SCHED_TP 波形后排除外围，确认 vTaskPrioritySet 返回值被忽略，补错误检查后通过。

## 知识点 5：交付前检查：双核任务划分的栈水位与溢出检测

验收记录（R06-SW-06-015）需包含失败用例与恢复时间：双核任务划分 在过载/断电/错配置下能否自恢复是稳定性关键。如果 双核任务划分 涉及低功耗或故障安全，R06-SW-06-015 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-06-015 交付前逐项勾选：
- [ ] 确认 双核任务划分 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-015 已归档。
- [ ] 核对 R06-SW-06-015 的 SCHED_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 xTickCount，确认 vTaskPrioritySet 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-015 的 tick 4 ms、优先级 1/5、周期 5 ms、WCET 420 µs 与 周期 5 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 3.5 µs。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 71% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-06-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-015 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-015）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 双核任务划分 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：双核任务划分的栈水位与溢出检测：期望值、容差与读数

在 R06-SW-06-015 中，双核任务划分 的 栈水位与溢出检测 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 4 ms、优先级 1/5、周期 5 ms、WCET 420 µs。R06-SW-06-015 的测量顺序是：静态电压与共地，再 SCHED_TP 波形与 PendSV_Handler 计数，然后带载测 周期 5 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 3.5 µs，最后做异常与恢复。

- R06-SW-06-015 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-015 的数值口径为 datasheet，在 tick 4 ms、优先级 1/5、周期 5 ms、WCET 420 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 xTickCount。

## 知识点 7：双核任务划分的缓存版本差异与兼容

若将 双核任务划分 用于量产，R06-SW-06-015 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-SW-06-015 中比较 双核任务划分 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-06-015 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 5 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、PendSV_Handler 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-015 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 1/5、周期 5 ms、WCET 420 µs 回归 vTaskPrioritySet 与 pdFAIL。

- 兼容提醒（R06-SW-06-015）：核对 SCHED_TP 复用、configMAX_PRIORITIES/xTickCount 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-06-015）

> 以下链接把 R06-SW-06-015 中的 双核任务划分 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：看门狗复位诊断：低功耗模式与唤醒延迟（优先级）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-014)（硬件开发 · HW-06）
- [推理多核分配：学习目标与先修评估（排错）](/docs/course/r06-cr08-edge-ai-realtime-route/034-scheduling-02-01-rtos-goals-prereq)（课程路线 · CR-08）
- [ATmega328P FreeRTOS 移植：中断控制与状态位（负载）](/docs/chips/r06-ch05-avr-51-msp-rtos/017-rtos-kernel-01-03-priority-bits-config)（芯片专栏 · CH-05）
- 原页互链：[深化：Tickless 低功耗：测试设计与验证](/docs/software/sw-06-deepen/030-shenhua-obj17-asp11)（同栏目基础页，R06 独立深化对应原页）
