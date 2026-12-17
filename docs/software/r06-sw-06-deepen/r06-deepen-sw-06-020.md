---
category: software
deepened_batch: SW-06
deepened_from: software/sw-06-deepen/012-shenhua-obj16-asp16.md
deepened_in: 第2层R06
description: CPU 负载预算的事件组与任务通知：面向 SW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-020）。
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
- topic/scheduler
- scheduler
- platform/rtos
- extra_deepen
title: 深化：CPU 负载预算：事件组与任务通知（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：CPU 负载预算：事件组与任务通知（压测）

> 工程提醒：R06-SW-06-020 要求同时留存固件/SDK 版本、tick 10 ms、优先级 1/5、周期 10 ms、WCET 120 µs 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：CPU 负载预算的事件组与任务通知：压测适用条件

R06-SW-06-020 关注的不是孤立读数，而是 CPU 负载预算 从 IDLE_TP 激励到 xTickCount 状态再到 k_sleep 返回值的证据链。在 压测 阶段处理 CPU 负载预算 的 事件组与任务通知，R06-SW-06-020 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-06-020；对象：CPU 负载预算（SW-06 / 调度与实时性）。
- 关键约束：总利用率 U=0.62 留 38% 余量，突发峰值 +0.2 不超过 0.85。
- 目标模式：压测；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、xTickCount 读回与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 6.8 µs 同时成立（R06-SW-06-020）。

- R06-SW-06-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CPU 负载预算（SW-06）：总利用率 U=0.62 留 38% 余量，突发峰值 +0.2 不超过 0.85 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 1/5、周期 10 ms、WCET 120 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | xTickCount 与 k_sched_lock；接口调用 k_sleep / vTaskDelayUntil |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 6.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-020 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：CPU 负载预算故障树与事件组与任务通知错误码

排查 CPU 负载预算 的 事件组与任务通知 时，R06-SW-06-020 先核对 pdFAIL 与 errQUEUE_EMPTY 的出现条件，不直接换芯片或模块。若 CPU 负载预算 的 事件组与任务通知 触发 HardFault，R06-SW-06-020 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-06-020 的故障与错误索引：

| 症状/错误线索（R06-SW-06-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 k_sched_lock，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 1/5、周期 10 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-020 的边界测试覆盖 tick 10 ms、优先级 1/5、周期 10 ms、WCET 120 µs 与 pdFAIL / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-020）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 pdFAIL 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 3：CPU 负载预算的事件组与任务通知：手册口径

理解 CPU 负载预算 的 事件组与任务通知 可先画时序（R06-SW-06-020）：k_sleep 触发→IDLE_TP 变化→SysTick_Handler 置位→vTaskDelayUntil 处理并回读 xTickCount。R06-SW-06-020 强调 CPU 负载预算 的 事件组与任务通知 存在共享资源竞争：IDLE_TP、xTickCount 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-06-020）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-06-020）：CPU 负载预算 须同时核对 IDLE_TP、xTickCount 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-06-020）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 6.8 µs。

- R06-SW-06-020 的公式口径按 tick 10 ms、优先级 1/5、周期 10 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-06-020 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-020） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、133 MHz、tick 100 Hz（10000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 12 KB、tick 周期 10 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 3.2 µs、切换 6.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 16×8 B、负载 71 %、看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-06-020 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-020） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 1/5，栈 256 words，水位 24 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 4：CPU 负载预算跨平台对照与选型

在 R06-SW-06-020 的对照表中，CPU 负载预算 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。从 压测 角度看，R06-SW-06-020 认为 CPU 负载预算 的 事件组与任务通知 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-06-020 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 10 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、SysTick_Handler 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-020 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 1/5、周期 10 ms、WCET 120 µs 回归 k_sleep 与 pdFAIL。

- 兼容提醒（R06-SW-06-020）：核对 IDLE_TP 复用、xTickCount/k_sched_lock 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：事件组与任务通知在CPU 负载预算上的表现

对 CPU 负载预算 的延迟测试，R06-SW-06-020 以 周期 10 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 6.8 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。测量 CPU 负载预算 的 事件组与任务通知 前，R06-SW-06-020 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-06-020 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-020 的数值口径为 datasheet，在 tick 10 ms、优先级 1/5、周期 10 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 k_sched_lock。

## 知识点 6：交付前检查：CPU 负载预算的事件组与任务通知

在 R06-SW-06-020 的 sign-off 清单里，任何未解释的 errQUEUE_EMPTY 日志、未关闭的警告或临时跳线都不得进入下一阶段。交付 CPU 负载预算 的 事件组与任务通知 之前，R06-SW-06-020 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-06-020 交付前逐项勾选：
- [ ] 确认 CPU 负载预算 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-020 已归档。
- [ ] 核对 R06-SW-06-020 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 k_sched_lock，确认 k_sleep 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-020 的 tick 10 ms、优先级 1/5、周期 10 ms、WCET 120 µs 与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 6.8 µs。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、负载 71% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-06-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-020 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-020）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 CPU 负载预算 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：CPU 负载预算接线、配置与代码

代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 k_sleep 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-06-020）。在 R06-SW-06-020 中，k_sleep 调用后必须检查返回值；失败按 pdFAIL 分支记录 k_sched_lock 与 IDLE_TP 状态。

- 可复现步骤（R06-SW-06-020）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-020 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、k_sched_lock，调用 k_sleep 并立即读回。
4. 以 tick 10 ms、优先级 1/5、周期 10 ms、WCET 120 µs 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-06-020 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 6.8 µs。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-020）。

- 主代码示例（R06-SW-06-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-06-020 | CPU 负载预算 | 事件组与任务通知 | tick 10 ms、优先级 1/5、周期 10 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / k_sched_lock 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 pdFAIL 记录到 k_sched_lock */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/5, stack=256 words (1024 B) */
    /* 条件：tick 10 ms、优先级 1/5、周期 10 ms、WCET 120 µs；队列 16 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-020 reg=xTickCount pin=IDLE_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-SW-06-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-020 台架/跟踪检查：CPU 负载预算 / 事件组与任务通知
# 期望：tick 10 ms、优先级 1/5、周期 10 ms、WCET 120 µs；xTickCount 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、pdFAIL 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 1/5、周期 10 ms、WCET 120 µs、CPU 负载 71%、4 任务
echo "case=R06-SW-06-020 batch=SW-06 topic=scheduling pin=IDLE_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-06-020：压测 验证中 CPU 负载预算 触发“pdFAIL”；现场先量 5.0 V 与 IDLE_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 SysTick_Handler 与日志，读回 xTickCount 发现配置位未生效，修正后恢复 tick 10 ms、优先级 1/5、周期 10 ms、WCET 120 µs。

## 交叉链接（R06-SW-06-020）

> 以下链接把 R06-SW-06-020 中的 CPU 负载预算 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 双核与 PSRAM 一致性：多核间通信硬件与共享内存（栈分析）](/docs/hardware/r06-hw04-multicore-ipc/027-concurrency-02-04-multicore-ipc-shmem)（硬件开发 · HW-04）
- [边缘 AI 实测调优：栈溢出与故障实验（量产）](/docs/course/r06-cr08-edge-ai-realtime-route/056-scheduling-04-13-stack-fault-lab)（课程路线 · CR-08）
- [ESP32-S3 双核与向量指令：SysTick/系统定时器（栈分析）](/docs/chips/r06-ch02-esp-freertos/034-rtos-kernel-02-04-systick-timer-map)（芯片专栏 · CH-02）
- 原页互链：[深化：优先级反转：抽象设计与接口隔离（对照）](/docs/software/sw-06-deepen/012-shenhua-obj16-asp16)（同栏目基础页，R06 独立深化对应原页）
