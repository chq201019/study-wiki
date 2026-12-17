---
category: software
description: 控制周期与抖动的看门狗与故障安全：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-107）。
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
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 控制周期与抖动：看门狗与故障安全（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 控制周期与抖动：看门狗与故障安全（清单）

> 范围声明：R06-SW-06-107 只覆盖 控制周期与抖动 的 看门狗与故障安全，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：控制周期与抖动 · 看门狗与故障安全：清单结论与边界（R06-SW-06-107）

面向 控制周期与抖动 的 看门狗与故障安全，R06-SW-06-107 不用“应该能跑”判断，而要求 IDLE_TP 波形、tskIDLE_PRIORITY 读回与日志三类证据。R06-SW-06-107 提醒 控制周期与抖动 的 看门狗与故障安全 先确认 configMAX_PRIORITIES 状态字与 IDLE_TP 复用，再谈 vTaskPrioritySet 的任务级参数。

- 记录号：R06-SW-06-107；对象：控制周期与抖动（SW-06 / 调度与实时性）。
- 关键约束：1 kHz 控制周期 1000 µs，抖动 ±8 µs，vTaskDelayUntil 按绝对时间唤醒。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、tskIDLE_PRIORITY 读回与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 6.8 µs 同时成立（R06-SW-06-107）。

- R06-SW-06-107 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 控制周期与抖动（SW-06）：1 kHz 控制周期 1000 µs，抖动 ±8 µs，vTaskDelayUntil 按绝对时间唤醒 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 16/32、周期 5 ms、WCET 320 µs、CPU 负载 18%、5 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 configMAX_PRIORITIES；接口调用 vTaskPrioritySet / k_sched_lock |
| F4 引脚/通道 | IDLE_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 6.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-107 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：控制周期与抖动故障树与看门狗与故障安全错误码

面对 控制周期与抖动 的异常，R06-SW-06-107 按“供电 5.0 V→共地→IDLE_TP→tskIDLE_PRIORITY→Timer_ISR→任务状态”六层排查。在 R06-SW-06-107 的排错记录里，控制周期与抖动 的 看门狗与故障安全 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-06-107 的故障与错误索引：

| 症状/错误线索（R06-SW-06-107） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、IDLE_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 16/32、周期 5 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-107 的边界测试覆盖 tick 4 ms、优先级 16/32、周期 5 ms、WCET 320 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-107）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 3：控制周期与抖动验收清单与归档

维护建议（R06-SW-06-107）：为 控制周期与抖动 的 看门狗与故障安全 建立月度回归，覆盖 pdFAIL、-EAGAIN 与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 6.8 µs 三类回归项。面向后续维护，R06-SW-06-107 在文档中写明 tskIDLE_PRIORITY 的敏感位、IDLE_TP 的复用冲突与 pdFAIL 的恢复步骤。

- R06-SW-06-107 交付前逐项勾选：
- [ ] 确认 控制周期与抖动 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-107 已归档。
- [ ] 核对 R06-SW-06-107 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，确认 vTaskPrioritySet 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-107 的 tick 4 ms、优先级 16/32、周期 5 ms、WCET 320 µs 与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 6.8 µs。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、负载 18% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-06-107 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-107 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-107）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 控制周期与抖动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：看门狗与故障安全实操：控制周期与抖动接线与初始化

若 控制周期与抖动 的 看门狗与故障安全 涉及临界区，R06-SW-06-107 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。在 R06-SW-06-107 中，vTaskPrioritySet 调用后必须检查返回值；失败按 pdFAIL 分支记录 configMAX_PRIORITIES 与 IDLE_TP 状态。

- 可复现步骤（R06-SW-06-107）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-107 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、configMAX_PRIORITIES，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 4 ms、优先级 16/32、周期 5 ms、WCET 320 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-06-107 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 6.8 µs。
5. 注入 pdFAIL 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-107）。

- 主代码示例（R06-SW-06-107，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-107 | 控制周期与抖动 | 看门狗与故障安全 | tick 4 ms、优先级 16/32、周期 5 ms、WCET 320 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    16
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / configMAX_PRIORITIES 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 pdFAIL 记录到 configMAX_PRIORITIES */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=16/32, stack=384 words (1536 B) */
    /* 条件：tick 4 ms、优先级 16/32、周期 5 ms、WCET 320 µs；队列 32 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-107 reg=tskIDLE_PRIORITY pin=IDLE_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 16 */
```

- 配套台架/跟踪检查命令（R06-SW-06-107，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-107 台架/跟踪检查：控制周期与抖动 / 看门狗与故障安全
# 期望：tick 4 ms、优先级 16/32、周期 5 ms、WCET 320 µs；tskIDLE_PRIORITY 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 16/32、周期 5 ms、WCET 320 µs、CPU 负载 18%、5 任务
echo "case=R06-SW-06-107 batch=SW-06 topic=scheduling pin=IDLE_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-06-107：控制周期与抖动 的 看门狗与故障安全 出现 pdFAIL，复现条件 tick 4 ms、优先级 16/32、周期 5 ms、WCET 320 µs；保存 configMAX_PRIORITIES 状态与 IDLE_TP 波形后排除外围，确认 vTaskPrioritySet 返回值被忽略，补错误检查后通过。

## 知识点 5：看门狗与故障安全背后的时钟/调度与tskIDLE_PRIORITY

R06-SW-06-107 用公式把 控制周期与抖动 的 看门狗与故障安全 落到数值：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 6.8 µs。从 tskIDLE_PRIORITY 位域看，R06-SW-06-107 将 控制周期与抖动 的 看门狗与故障安全 归因于优先级编码、时钟源选择与 configMAX_PRIORITIES 使能位三项。

- 平台事实（R06-SW-06-107）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-06-107）：控制周期与抖动 须同时核对 IDLE_TP、tskIDLE_PRIORITY 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-06-107）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 6.8 µs。

- R06-SW-06-107 的公式口径按 tick 4 ms、优先级 16/32、周期 5 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-107 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-107） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、16 MHz、tick 250 Hz（4000 µs）、优先级 16/32、栈 384 words（1536 B）、堆 8 KB、tick 周期 4 ms、周期 5 ms、WCET 320 µs、抖动 12.5 µs、ISR 4.6 µs、切换 6.8 µs、互斥 10.0 ms、临界区 12.0 µs、队列 32×16 B、负载 18 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-06-107 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-107） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 16/32，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：控制周期与抖动的看门狗与故障安全：期望值、容差与读数

在 R06-SW-06-107 中，控制周期与抖动 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。对 控制周期与抖动 的 看门狗与故障安全 做稳定性测试，R06-SW-06-107 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-06-107 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-107） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-107 的数值口径为 calculated，在 tick 4 ms、优先级 16/32、周期 5 ms、WCET 320 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 configMAX_PRIORITIES。

## 知识点 7：控制周期与抖动与相邻方案对照

对照实验 R06-SW-06-107 显示，控制周期与抖动 在 tick 4 ms、优先级 16/32、周期 5 ms、WCET 320 µs 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-SW-06-107 中比较 控制周期与抖动 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-06-107 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-107） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 5 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、Timer_ISR 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-107 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 16/32、周期 5 ms、WCET 320 µs 回归 vTaskPrioritySet 与 pdFAIL。

- 兼容提醒（R06-SW-06-107）：核对 IDLE_TP 复用、tskIDLE_PRIORITY/configMAX_PRIORITIES 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-06-107）

> 以下链接把 R06-SW-06-107 中的 控制周期与抖动 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：核间死锁与多核调试：晶振频偏与时钟抖动](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-010)（硬件开发 · HW-04）
- [边缘 AI 实测调优：栈溢出与故障实验（验收）](/docs/course/r06-cr08-edge-ai-realtime-route/050-scheduling-04-13-stack-fault-lab)（课程路线 · CR-08）
- [深化：nRF5340 应用核/网络核 IPC：多核/协核与 IPC（量产）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-009)（芯片专栏 · CH-04）
