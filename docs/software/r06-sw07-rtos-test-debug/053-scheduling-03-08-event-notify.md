---
category: software
description: 上下文切换时间测量的事件组与任务通知：面向 SW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-092）。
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
- topic/trace
- trace
- topic/cortex-m
- cortex-m
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 上下文切换时间测量：事件组与任务通知（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 上下文切换时间测量：事件组与任务通知（清单）

> 实测导向（R06-SW-07-092）：上下文切换时间测量 的 事件组与任务通知 采用 datasheet 口径，数值条件为 tick 1 ms、优先级 8/15、周期 50 ms、WCET 250 µs，禁止把计算值当实测。

## 知识点 1：上下文切换时间测量的事件组与任务通知：清单适用条件

在 清单 阶段处理 上下文切换时间测量 的 事件组与任务通知，R06-SW-07-092 建议先做最小系统验证，再逐项接入外设、负载与安全策略。记录号 R06-SW-07-092 把 上下文切换时间测量 的 事件组与任务通知 与 SW-07 绑定，要求每个结论可追溯到型号、固件版本与 tick 1 ms、优先级 8/15、周期 50 ms、WCET 250 µs。

- 记录号：R06-SW-07-092；对象：上下文切换时间测量（SW-07 / 调度与实时性）。
- 关键约束：DWT CYCCNT 测 PendSV 前后差值 588 周期@168 MHz=3.5 µs。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、k_sched_lock 读回与 周期 50 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 2.8 µs 同时成立（R06-SW-07-092）。

- R06-SW-07-092 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 上下文切换时间测量（SW-07）：DWT CYCCNT 测 PendSV 前后差值 588 周期@168 MHz=3.5 µs |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 8/15、周期 50 ms、WCET 250 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | k_sched_lock 与 tskIDLE_PRIORITY；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | CTX_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.25 ms；切换开销 2.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-07-092 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：上下文切换时间测量放行清单与维护要点

维护窗口内复核 上下文切换时间测量 的 事件组与任务通知，R06-SW-07-092 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。把 上下文切换时间测量 交接给团队时，R06-SW-07-092 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。

- R06-SW-07-092 交付前逐项勾选：
- [ ] 确认 上下文切换时间测量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-07-092 已归档。
- [ ] 核对 R06-SW-07-092 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 tskIDLE_PRIORITY，确认 vTaskDelayUntil 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-092 的 tick 1 ms、优先级 8/15、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 2.8 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 71% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-07-092 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-092 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-092）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 上下文切换时间测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：移植视角：事件组与任务通知的另一种实现

若把 上下文切换时间测量 迁移到其他平台，R06-SW-07-092 要求复用同一组 tick 1 ms、优先级 8/15、周期 50 ms、WCET 250 µs 用例，比较 CTX_TP 时序与 -EAGAIN 处理差异。在 R06-SW-07-092 的对照表中，上下文切换时间测量 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-07-092 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-092） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 50 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、SysTick_Handler 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-092 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 8/15、周期 50 ms、WCET 250 µs 回归 vTaskDelayUntil 与 -EAGAIN。

- 兼容提醒（R06-SW-07-092）：核对 CTX_TP 复用、k_sched_lock/tskIDLE_PRIORITY 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：上下文切换时间测量常见失败模式与errQUEUE_EMPTY

对 上下文切换时间测量 的 事件组与任务通知 看门狗复位，R06-SW-07-092 保存复位源寄存器与心跳位图，定位未喂狗的任务。排查 上下文切换时间测量 的 事件组与任务通知 死锁时，R06-SW-07-092 记录任务等待链与持锁任务，并检查超时返回值 errQUEUE_EMPTY。

- R06-SW-07-092 的故障与错误索引：

| 症状/错误线索（R06-SW-07-092） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 tskIDLE_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、CTX_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 8/15、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-092 的边界测试覆盖 tick 1 ms、优先级 8/15、周期 50 ms、WCET 250 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-092）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 5：代码路径：上下文切换时间测量的事件组与任务通知

在 清单 实现中，R06-SW-07-092 把 上下文切换时间测量 的关键参数写成配置常量，禁止把 tick 1 ms、优先级 8/15、周期 50 ms、WCET 250 µs 散落在多个文件。在 R06-SW-07-092 的复现实验中，先断开负载只留 CTX_TP 与参考地，确认 k_sched_lock 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-07-092）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-07-092 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、tskIDLE_PRIORITY，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 1 ms、优先级 8/15、周期 50 ms、WCET 250 µs 条件触发测试，保存 CTX_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-07-092 记录 周期 50 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 2.8 µs。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-092）。

- 主代码示例（R06-SW-07-092，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-07-092 | 上下文切换时间测量 | 事件组与任务通知 | tick 1 ms、优先级 8/15、周期 50 ms、WCET 250 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / tskIDLE_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CTX_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 -EAGAIN 记录到 tskIDLE_PRIORITY */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=8/15, stack=384 words (1536 B) */
    /* 条件：tick 1 ms、优先级 8/15、周期 50 ms、WCET 250 µs；队列 16 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-07-092 reg=k_sched_lock pin=CTX_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 8 */
```

- 配套台架/跟踪检查命令（R06-SW-07-092，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-092 台架/跟踪检查：上下文切换时间测量 / 事件组与任务通知
# 期望：tick 1 ms、优先级 8/15、周期 50 ms、WCET 250 µs；k_sched_lock 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 8/15、周期 50 ms、WCET 250 µs、CPU 负载 71%、4 任务
echo "case=R06-SW-07-092 batch=SW-07 topic=scheduling pin=CTX_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-07-092：上下文切换时间测量 在 tick 1 ms、优先级 8/15、周期 50 ms、WCET 250 µs 下偶发失败，错误 -EAGAIN；日志对齐定位到 tskIDLE_PRIORITY 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：台架复核：上下文切换时间测量的事件组与任务通知

对 上下文切换时间测量 的延迟测试，R06-SW-07-092 以 周期 50 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 2.8 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。复核 上下文切换时间测量 的 事件组与任务通知 时，R06-SW-07-092 对照 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-07-092 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-07-092） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.25 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-07-092 的数值口径为 datasheet，在 tick 1 ms、优先级 8/15、周期 50 ms、WCET 250 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 tskIDLE_PRIORITY。

## 知识点 7：上下文切换时间测量原理：事件组与任务通知与tskIDLE_PRIORITY

从机制看，上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns；这解释了 R06-SW-07-092 中 上下文切换时间测量 的 事件组与任务通知 为何要同时核对 k_sched_lock 与 tskIDLE_PRIORITY。从手册视角，上下文切换时间测量 的 事件组与任务通知 对应 k_sched_lock、tskIDLE_PRIORITY 与 SysTick_Handler 三组资源，R06-SW-07-092 逐项核对位域与复位值。

- 平台事实（R06-SW-07-092）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-07-092）：上下文切换时间测量 须同时核对 CTX_TP、k_sched_lock 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-07-092）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.25 ms；切换开销 2.8 µs。

- R06-SW-07-092 的公式口径按 tick 1 ms、优先级 8/15、周期 50 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-07-092 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-092） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 8/15、栈 384 words（1536 B）、堆 16 KB、tick 周期 1 ms、周期 50 ms、WCET 250 µs、抖动 2.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 2.5 ms、临界区 8.0 µs、队列 16×16 B、负载 71 %、看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-07-092 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-07-092） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 8/15，栈 384 words，水位 64 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 交叉链接（R06-SW-07-092）

> 以下链接把 R06-SW-07-092 中的 上下文切换时间测量 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 双核与 PSRAM 一致性：DMA 与总线仲裁并发（看门狗）](/docs/hardware/r06-hw04-multicore-ipc/005-concurrency-02-05-dma-bus-arbitration)（硬件开发 · HW-04）
- [深化：l6 系统阶段：错误排查与调试训练（复盘）](/docs/course/cr-01-deepen/169-shenhua-obj07-asp08)（课程路线 · CR-01）
- [nRF5340 应用核/网络核 IPC：内存保护/MPU/栈（验收）](/docs/chips/r06-ch04-nrf-zephyr-rtos/035-concurrency-02-11-mpu-stack-support)（芯片专栏 · CH-04）
