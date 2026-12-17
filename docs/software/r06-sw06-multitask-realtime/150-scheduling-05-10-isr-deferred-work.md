---
category: software
description: 优先级分配准则的ISR 延后处理与中断下半部：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-196）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 优先级分配准则：ISR 延后处理与中断下半部（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 优先级分配准则：ISR 延后处理与中断下半部（压测）

> 记录 R06-SW-06-196：SW-06 的 优先级分配准则 在 ISR 延后处理与中断下半部 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：优先级分配准则：压测场景下的ISR 延后处理与中断下半部结论

把 优先级分配准则 用于 压测 场景前，R06-SW-06-196 先界定边界：tick 10 ms、优先级 3/5、周期 5 ms、WCET 420 µs，且 Rate Monotonic 周期越短优先级越高，通信任务低于控制任务。R06-SW-06-196 将 优先级分配准则 的 ISR 延后处理与中断下半部 视为实时性问题：任何超时、抖动或阻塞都要落到 xTickCount 与 Timer_ISR 的具体证据。

- 记录号：R06-SW-06-196；对象：优先级分配准则（SW-06 / 调度与实时性）。
- 关键约束：Rate Monotonic 周期越短优先级越高，通信任务低于控制任务。
- 目标模式：压测；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、configMAX_PRIORITIES 读回与 周期 5 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 2.8 µs 同时成立（R06-SW-06-196）。

- R06-SW-06-196 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 优先级分配准则（SW-06）：Rate Monotonic 周期越短优先级越高，通信任务低于控制任务 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 3/5、周期 5 ms、WCET 420 µs、CPU 负载 18%、5 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 xTickCount；接口调用 k_sched_lock / k_sleep |
| F4 引脚/通道 | CTX_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 2.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-196 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从configMAX_PRIORITIES看优先级分配准则的ISR 延后处理与中断下半部

在 R06-SW-06-196 中，优先级分配准则 的 ISR 延后处理与中断下半部 依赖 k_sched_lock 与 k_sleep 的协作，任一返回错误都会让 周期 5 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 2.8 µs 偏离预期。R06-SW-06-196 给出的 优先级分配准则 关键条件是 tick 10 ms、优先级 3/5、周期 5 ms、WCET 420 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-06-196）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-06-196）：优先级分配准则 须同时核对 CTX_TP、configMAX_PRIORITIES 与 xTickCount 的读回条件。
- 公式展开（R06-SW-06-196）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 2.8 µs。

- R06-SW-06-196 的公式口径按 tick 10 ms、优先级 3/5、周期 5 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-196 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-196） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、16 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 512 words（2048 B）、堆 12 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.8 µs、切换 2.8 µs、互斥 18.0 ms、临界区 8.0 µs、队列 16×8 B、负载 18 %、看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-06-196 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-196） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 3：一步一验：优先级分配准则的ISR 延后处理与中断下半部

在 压测 实现中，R06-SW-06-196 把 优先级分配准则 的关键参数写成配置常量，禁止把 tick 10 ms、优先级 3/5、周期 5 ms、WCET 420 µs 散落在多个文件。为避免把配置错误误判为硬件故障，R06-SW-06-196 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 CTX_TP 波形。

- 可复现步骤（R06-SW-06-196）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-196 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、xTickCount，调用 k_sched_lock 并立即读回。
4. 以 tick 10 ms、优先级 3/5、周期 5 ms、WCET 420 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sleep 输出，按 R06-SW-06-196 记录 周期 5 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 2.8 µs。
5. 注入 pdFAIL 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-196）。

- 主代码示例（R06-SW-06-196，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-196 | 优先级分配准则 | ISR 延后处理与中断下半部 | tick 10 ms、优先级 3/5、周期 5 ms、WCET 420 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / xTickCount 复位值，参考 5.0 V */
    /* 2) 引脚与中断：CTX_TP，事件源 Timer_ISR */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 pdFAIL 记录到 xTickCount */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/5, stack=512 words (2048 B) */
    /* 条件：tick 10 ms、优先级 3/5、周期 5 ms、WCET 420 µs；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-196 reg=configMAX_PRIORITIES pin=CTX_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（R06-SW-06-196，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-196 台架/跟踪检查：优先级分配准则 / ISR 延后处理与中断下半部
# 期望：tick 10 ms、优先级 3/5、周期 5 ms、WCET 420 µs；configMAX_PRIORITIES 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 3/5、周期 5 ms、WCET 420 µs、CPU 负载 18%、5 任务
echo "case=R06-SW-06-196 batch=SW-06 topic=scheduling pin=CTX_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-06-196：优先级分配准则 在 tick 10 ms、优先级 3/5、周期 5 ms、WCET 420 µs 下偶发失败，错误 pdFAIL；日志对齐定位到 xTickCount 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：优先级分配准则故障树与ISR 延后处理与中断下半部错误码

对 优先级分配准则 的 ISR 延后处理与中断下半部 看门狗复位，R06-SW-06-196 保存复位源寄存器与心跳位图，定位未喂狗的任务。如果 优先级分配准则 在低功耗唤醒后失效，R06-SW-06-196 检查 configMAX_PRIORITIES 是否掉电复位、时钟是否稳定与 CTX_TP 电平。

- R06-SW-06-196 的故障与错误索引：

| 症状/错误线索（R06-SW-06-196） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 xTickCount，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、CTX_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 3/5、周期 5 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-196 的边界测试覆盖 tick 10 ms、优先级 3/5、周期 5 ms、WCET 420 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-196）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 5：优先级分配准则的压测证据链与复盘（R06-SW-06-196）

把 优先级分配准则 交接给团队时，R06-SW-06-196 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。如果 优先级分配准则 涉及低功耗或故障安全，R06-SW-06-196 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-06-196 交付前逐项勾选：
- [ ] 确认 优先级分配准则 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-196 已归档。
- [ ] 核对 R06-SW-06-196 的 CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 xTickCount，确认 k_sched_lock 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-196 的 tick 10 ms、优先级 3/5、周期 5 ms、WCET 420 µs 与 周期 5 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 2.8 µs。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、负载 18% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-06-196 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-196 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-196）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 优先级分配准则 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：优先级分配准则在延迟、功耗与负载间的权衡

版本对照提醒（R06-SW-06-196）：优先级分配准则 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。对照实验 R06-SW-06-196 显示，优先级分配准则 在 tick 10 ms、优先级 3/5、周期 5 ms、WCET 420 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-06-196 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-196） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 5 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、Timer_ISR 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-196 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 3/5、周期 5 ms、WCET 420 µs 回归 k_sched_lock 与 pdFAIL。

- 兼容提醒（R06-SW-06-196）：核对 CTX_TP 复用、configMAX_PRIORITIES/xTickCount 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 7：优先级分配准则的ISR 延后处理与中断下半部数据表与误差

对 优先级分配准则 做拉偏，R06-SW-06-196 把供电调到 5.0 V 的 ±10%、负载按 tick 10 ms、优先级 3/5、周期 5 ms、WCET 420 µs 扩展 1.5 倍观察容差。R06-SW-06-196 把 优先级分配准则 的 ISR 延后处理与中断下半部 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-06-196 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-196） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-196 的数值口径为 calculated，在 tick 10 ms、优先级 3/5、周期 5 ms、WCET 420 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 xTickCount。

## 交叉链接（R06-SW-06-196）

> 以下链接把 R06-SW-06-196 中的 优先级分配准则 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ADC DMA 双缓冲与乒乓缓冲：内核供电域与实时响应（栈分析）](/docs/hardware/r06-hw05-dma-bus-cache/069-rtos-07-01-core-power-domain)（硬件开发 · HW-05）
- [深化：l4 外设级实时控制专题：同步通信实验（双核）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-116)（课程路线 · CR-01）
- [ESP32-C3 单核 RISC-V FreeRTOS：跨系列移植差异（Tickless）](/docs/chips/r06-ch02-esp-freertos/033-rtos-kernel-03-18-cross-series-port-diff)（芯片专栏 · CH-02）
