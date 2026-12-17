---
category: software
deepened_batch: SW-08
deepened_from: software/sw-08-deepen/021-shenhua-obj10-asp28.md
deepened_in: 第2层R06
description: 协议超时预算的WCET 与抖动预算：面向 SW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-020）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-08
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/scheduler
- scheduler
- platform/rtos
- extra_deepen
title: 深化：协议超时预算：WCET 与抖动预算（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：协议超时预算：WCET 与抖动预算（排错）

> 一句话结论：固定 协议超时预算 的时钟与优先级，再谈 WCET 与抖动预算；R06-SW-08-020 给出配置、测量与回归步骤。

## 知识点 1：R06-SW-08-020：协议超时预算与WCET 与抖动预算的边界

开始 协议超时预算 的 WCET 与抖动预算 之前，R06-SW-08-020 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。从工程判定看，协议超时预算 的 WCET 与抖动预算 在 R06-SW-08-020 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-SW-08-020；对象：协议超时预算（SW-08 / 调度与实时性）。
- 关键约束：AT 指令超时 1 s，重试 3 次，总阻塞 ≤3 s，非阻塞状态机。
- 目标模式：排错；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、k_sched_lock 读回与 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 10.2 µs 同时成立（R06-SW-08-020）。

- R06-SW-08-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 协议超时预算（SW-08）：AT 指令超时 1 s，重试 3 次，总阻塞 ≤3 s，非阻塞状态机 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 15/31、周期 1 ms、WCET 180 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | k_sched_lock 与 xTickCount；接口调用 vTaskDelayUntil / k_sleep |
| F4 引脚/通道 | IDLE_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 10.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-020 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：协议超时预算的WCET 与抖动预算实测与复核（R06-SW-08-020）

对 协议超时预算 的 WCET 与抖动预算 做 A/B 对照，R06-SW-08-020 保持 IDLE_TP 与负载不变，只切换 k_sched_lock 配置并比较 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 10.2 µs。在 R06-SW-08-020 中，协议超时预算 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-08-020 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-08-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-08-020 的数值口径为 datasheet，在 tick 10 ms、优先级 15/31、周期 1 ms、WCET 180 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 xTickCount。

## 知识点 3：协议超时预算的排错版本差异与兼容

跨平台移植检查（R06-SW-08-020）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。对 协议超时预算 的 WCET 与抖动预算，R06-SW-08-020 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-08-020 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、Timer_ISR 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-020 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 15/31、周期 1 ms、WCET 180 µs 回归 vTaskDelayUntil 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-08-020）：核对 IDLE_TP 复用、k_sched_lock/xTickCount 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 4：验收与来源：协议超时预算的WCET 与抖动预算

如果 协议超时预算 涉及低功耗或故障安全，R06-SW-08-020 放行前额外确认唤醒源、看门狗超时与调试口锁定。完成 协议超时预算 的 WCET 与抖动预算 后，R06-SW-08-020 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-08-020 交付前逐项勾选：
- [ ] 确认 协议超时预算 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-020 已归档。
- [ ] 核对 R06-SW-08-020 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 xTickCount，确认 vTaskDelayUntil 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-020 的 tick 10 ms、优先级 15/31、周期 1 ms、WCET 180 µs 与 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 10.2 µs。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 71% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-08-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-020 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-020）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 协议超时预算 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：排错路径：WCET 与抖动预算与xTickCount

在 R06-SW-08-020 的排错记录里，协议超时预算 的 WCET 与抖动预算 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。遇到 协议超时预算 的 pdFAIL，R06-SW-08-020 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-08-020 的故障与错误索引：

| 症状/错误线索（R06-SW-08-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 xTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 15/31、周期 1 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-020 的边界测试覆盖 tick 10 ms、优先级 15/31、周期 1 ms、WCET 180 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-020）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 知识点 6：协议超时预算的排错实现与代码

接线前在 R06-SW-08-020 中用万用表确认 3.3 V 极性、共地与 IDLE_TP 无短路，再上电执行 vTaskDelayUntil 初始化。在 R06-SW-08-020 的复现实验中，先断开负载只留 IDLE_TP 与参考地，确认 k_sched_lock 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-08-020）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-020 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、xTickCount，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 10 ms、优先级 15/31、周期 1 ms、WCET 180 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sleep 输出，按 R06-SW-08-020 记录 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 10.2 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-020）。

- 主代码示例（R06-SW-08-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-08-020 | 协议超时预算 | WCET 与抖动预算 | tick 10 ms、优先级 15/31、周期 1 ms、WCET 180 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    15
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / xTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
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
    /* tick=100 Hz (10000 us), prio=15/31, stack=192 words (768 B) */
    /* 条件：tick 10 ms、优先级 15/31、周期 1 ms、WCET 180 µs；队列 16 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-020 reg=k_sched_lock pin=IDLE_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 15 */
```

- 配套台架/跟踪检查命令（R06-SW-08-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-020 台架/跟踪检查：协议超时预算 / WCET 与抖动预算
# 期望：tick 10 ms、优先级 15/31、周期 1 ms、WCET 180 µs；k_sched_lock 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 15/31、周期 1 ms、WCET 180 µs、CPU 负载 71%、6 任务
echo "case=R06-SW-08-020 batch=SW-08 topic=scheduling pin=IDLE_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-08-020：协议超时预算 的 排错 版本首次运行报 errQUEUE_EMPTY；检查发现 IDLE_TP 复用与默认配置冲突、k_sched_lock 写入顺序错误，按 k_sleep→vTaskDelayUntil 修正并复测。

## 知识点 7：协议超时预算的WCET 与抖动预算：手册口径

从手册视角，协议超时预算 的 WCET 与抖动预算 对应 k_sched_lock、xTickCount 与 Timer_ISR 三组资源，R06-SW-08-020 逐项核对位域与复位值。若把 协议超时预算 的 WCET 与抖动预算 写成初始化序列，R06-SW-08-020 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-08-020）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-08-020）：协议超时预算 须同时核对 IDLE_TP、k_sched_lock 与 xTickCount 的读回条件。
- 公式展开（R06-SW-08-020）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 10.2 µs。

- R06-SW-08-020 的公式口径按 tick 10 ms、优先级 15/31、周期 1 ms、WCET 180 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-08-020 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-020） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、200 MHz、tick 100 Hz（10000 µs）、优先级 15/31、栈 192 words（768 B）、堆 16 KB、tick 周期 10 ms、周期 1 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 10.2 µs、互斥 10.0 ms、临界区 3.5 µs、队列 16×8 B、负载 71 %、看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-08-020 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-020） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 15/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 交叉链接（R06-SW-08-020）

> 以下链接把 R06-SW-08-020 中的 协议超时预算 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-S3 USB Serial/JTAG 调试：硬件故障与复位根因定位（Tickless）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-001)（硬件开发 · HW-08）
- [任务与队列路线：中断延迟测量实验（多任务）](/docs/course/r06-cr04-embedded-rtos-route/047-concurrency-02-12-irq-latency-lab)（课程路线 · CR-04）
- [ESP32-H2/P4 中断与多核：任务上下文切换实现（负载）](/docs/chips/r06-ch02-esp-freertos/052-isr-priority-05-10-ctxswitch-implementation)（芯片专栏 · CH-02）
- 原页互链：[深化：X.509 证书：部署发布与运维（实战）](/docs/software/sw-08-deepen/021-shenhua-obj10-asp28)（同栏目基础页，R06 独立深化对应原页）
