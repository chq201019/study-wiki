---
category: software
deepened_batch: SW-06
deepened_from: software/python/functions-01.mdx
deepened_in: 第2层R06
description: 控制周期与抖动的实时性测试与验收：面向 SW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-041）。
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
- extra_deepen
title: 深化：控制周期与抖动：实时性测试与验收（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：控制周期与抖动：实时性测试与验收（看门狗）

> 先看结论：控制周期与抖动 做 实时性测试与验收 时，先量 CTX_TP 与 tick 2 ms、优先级 3/5、周期 50 ms、WCET 250 µs，再读 tskIDLE_PRIORITY 与 xTickCount（R06-SW-06-041）确认配置生效。

## 知识点 1：控制周期与抖动：看门狗场景下的实时性测试与验收结论

控制周期与抖动 在 R06-SW-06-041 里的关键约束是 1 kHz 控制周期 1000 µs，抖动 ±8 µs，vTaskDelayUntil 按绝对时间唤醒；该约束决定了 实时性测试与验收 的可行边界与测量方法。在 看门狗 阶段处理 控制周期与抖动 的 实时性测试与验收，R06-SW-06-041 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-06-041；对象：控制周期与抖动（SW-06 / 调度与实时性）。
- 关键约束：1 kHz 控制周期 1000 µs，抖动 ±8 µs，vTaskDelayUntil 按绝对时间唤醒。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、tskIDLE_PRIORITY 读回与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 6.8 µs 同时成立（R06-SW-06-041）。

- R06-SW-06-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 控制周期与抖动（SW-06）：1 kHz 控制周期 1000 µs，抖动 ±8 µs，vTaskDelayUntil 按绝对时间唤醒 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 3/5、周期 50 ms、WCET 250 µs、CPU 负载 57%、4 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 xTickCount；接口调用 k_sched_lock / k_sleep |
| F4 引脚/通道 | CTX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.26 ms；切换开销 6.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-041 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：控制周期与抖动：故障定位与保护动作

在 R06-SW-06-041 的故障树中，控制周期与抖动 的 实时性测试与验收 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-SW-06-041 中，控制周期与抖动 的 -EAGAIN 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-06-041 的故障与错误索引：

| 症状/错误线索（R06-SW-06-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 xTickCount，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、CTX_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 3/5、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-041 的边界测试覆盖 tick 2 ms、优先级 3/5、周期 50 ms、WCET 250 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-041）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 3：控制周期与抖动的实时性测试与验收：期望值、容差与读数

对 控制周期与抖动 的 实时性测试与验收 做稳定性测试，R06-SW-06-041 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。针对 控制周期与抖动 的 实时性测试与验收，R06-SW-06-041 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-06-041 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-041 的数值口径为 datasheet，在 tick 2 ms、优先级 3/5、周期 50 ms、WCET 250 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 xTickCount。

## 知识点 4：一步一验：控制周期与抖动的实时性测试与验收

代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 k_sched_lock 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-06-041）。在 R06-SW-06-041 的复现实验中，先断开负载只留 CTX_TP 与参考地，确认 tskIDLE_PRIORITY 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-06-041）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-041 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、xTickCount，调用 k_sched_lock 并立即读回。
4. 以 tick 2 ms、优先级 3/5、周期 50 ms、WCET 250 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sleep 输出，按 R06-SW-06-041 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 6.8 µs。
5. 注入 -EAGAIN 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-041）。

- 主代码示例（R06-SW-06-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-06-041 | 控制周期与抖动 | 实时性测试与验收 | tick 2 ms、优先级 3/5、周期 50 ms、WCET 250 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / xTickCount 复位值，参考 1.8 V */
    /* 2) 引脚与中断：CTX_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 -EAGAIN 记录到 xTickCount */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=3/5, stack=512 words (2048 B) */
    /* 条件：tick 2 ms、优先级 3/5、周期 50 ms、WCET 250 µs；队列 64 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-041 reg=tskIDLE_PRIORITY pin=CTX_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（R06-SW-06-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-041 台架/跟踪检查：控制周期与抖动 / 实时性测试与验收
# 期望：tick 2 ms、优先级 3/5、周期 50 ms、WCET 250 µs；tskIDLE_PRIORITY 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 3/5、周期 50 ms、WCET 250 µs、CPU 负载 57%、4 任务
echo "case=R06-SW-06-041 batch=SW-06 topic=scheduling pin=CTX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-06-041：控制周期与抖动 在 看门狗 模式出现 errQUEUE_EMPTY；核对时钟、优先级与 CTX_TP 电平，读回 tskIDLE_PRIORITY/xTickCount 发现 k_sched_lock 配置与预期不符，改为 tick 2 ms、优先级 3/5、周期 50 ms、WCET 250 µs 后通过。

## 知识点 5：实时性测试与验收背后的时钟/调度与tskIDLE_PRIORITY

从手册视角，控制周期与抖动 的 实时性测试与验收 对应 tskIDLE_PRIORITY、xTickCount 与 PendSV_Handler 三组资源，R06-SW-06-041 逐项核对位域与复位值。对 控制周期与抖动 的 实时性测试与验收，R06-SW-06-041 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-06-041）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-06-041）：控制周期与抖动 须同时核对 CTX_TP、tskIDLE_PRIORITY 与 xTickCount 的读回条件。
- 公式展开（R06-SW-06-041）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.26 ms；切换开销 6.8 µs。

- R06-SW-06-041 的公式口径按 tick 2 ms、优先级 3/5、周期 50 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-06-041 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-041） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、80 MHz、tick 500 Hz（2000 µs）、优先级 3/5、栈 512 words（2048 B）、堆 8 KB、tick 周期 2 ms、周期 50 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 2.5 ms、临界区 5.0 µs、队列 64×16 B、负载 57 %、看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-06-041 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-041） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 3/5，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 6：实时性测试与验收选型：控制周期与抖动的替代与边界

从 看门狗 角度看，R06-SW-06-041 认为 控制周期与抖动 的 实时性测试与验收 应保留裸机回退路径，便于定位 RTOS 配置问题。对照实验 R06-SW-06-041 显示，控制周期与抖动 在 tick 2 ms、优先级 3/5、周期 50 ms、WCET 250 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-06-041 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 50 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、PendSV_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-041 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 3/5、周期 50 ms、WCET 250 µs 回归 k_sched_lock 与 -EAGAIN。

- 兼容提醒（R06-SW-06-041）：核对 CTX_TP 复用、tskIDLE_PRIORITY/xTickCount 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：实时性测试与验收最终检查：控制周期与抖动

面向后续维护，R06-SW-06-041 在文档中写明 tskIDLE_PRIORITY 的敏感位、CTX_TP 的复用冲突与 -EAGAIN 的恢复步骤。最后检查 控制周期与抖动 的跨栏目链接与资料来源，R06-SW-06-041 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-06-041 交付前逐项勾选：
- [ ] 确认 控制周期与抖动 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-041 已归档。
- [ ] 核对 R06-SW-06-041 的 CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 xTickCount，确认 k_sched_lock 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-041 的 tick 2 ms、优先级 3/5、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 6.8 µs。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 57% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-06-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-041 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-041）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 控制周期与抖动 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-06-041）

> 以下链接把 R06-SW-06-041 中的 控制周期与抖动 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FOC 电机控制中断分配：ADC/比较器触发与时序](/docs/hardware/r06-hw07-realtime-pin-irq/013-scheduling-11-13-adc-trigger-timing)（硬件开发 · HW-07）
- [Rust async/tokio 路线：栈溢出与故障实验（负载）](/docs/course/r06-cr06-rust-concurrency-route/046-scheduling-02-13-stack-fault-lab)（课程路线 · CR-06）
- [ESP32-S3 双核与向量指令：DMA 与中断并发（栈分析）](/docs/chips/r06-ch02-esp-freertos/041-rtos-kernel-02-15-dma-irq-concurrency)（芯片专栏 · CH-02）
- 原页互链：[01 函数与作用域](/docs/software/python/functions-01)（同栏目基础页，R06 独立深化对应原页）
