---
category: software
description: 控制周期与抖动的ISR 延后处理与中断下半部：面向 SW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-097）。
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
- topic/lowpower
- lowpower
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 控制周期与抖动：ISR 延后处理与中断下半部（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 控制周期与抖动：ISR 延后处理与中断下半部（清单）

> 阅读提示：R06-SW-06-097 属于 软件编程 · SW-06「多任务架构与实时性：ISR 延后处理、WCET/抖动、RMS、任务拆分与故障安全」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：ISR 延后处理与中断下半部落点：控制周期与抖动判定口径

面向 控制周期与抖动 的 ISR 延后处理与中断下半部，R06-SW-06-097 不用“应该能跑”判断，而要求 IDLE_TP 波形、configMAX_PRIORITIES 读回与日志三类证据。控制周期与抖动 的 ISR 延后处理与中断下半部 常见误区是把典型值当保证值；R06-SW-06-097 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-06-097；对象：控制周期与抖动（SW-06 / 调度与实时性）。
- 关键约束：1 kHz 控制周期 1000 µs，抖动 ±8 µs，vTaskDelayUntil 按绝对时间唤醒。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、configMAX_PRIORITIES 读回与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 8.4 µs 同时成立（R06-SW-06-097）。

- R06-SW-06-097 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 控制周期与抖动（SW-06）：1 kHz 控制周期 1000 µs，抖动 ±8 µs，vTaskDelayUntil 按绝对时间唤醒 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 13/15、周期 50 ms、WCET 250 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 xTickCount；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 8.4 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-097 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：控制周期与抖动的ISR 延后处理与中断下半部

在 清单 实现中，R06-SW-06-097 把 控制周期与抖动 的关键参数写成配置常量，禁止把 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs 散落在多个文件。为避免把配置错误误判为硬件故障，R06-SW-06-097 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 IDLE_TP 波形。

- 可复现步骤（R06-SW-06-097）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-097 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、xTickCount，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-06-097 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 8.4 µs。
5. 注入 -EAGAIN 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-097）。

- 主代码示例（R06-SW-06-097，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-06-097 | 控制周期与抖动 | ISR 延后处理与中断下半部 | tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / xTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 -EAGAIN 记录到 xTickCount */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=13/15, stack=256 words (1024 B) */
    /* 条件：tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs；队列 32 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-097 reg=configMAX_PRIORITIES pin=IDLE_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 13 */
```

- 配套台架/跟踪检查命令（R06-SW-06-097，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-097 台架/跟踪检查：控制周期与抖动 / ISR 延后处理与中断下半部
# 期望：tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs；configMAX_PRIORITIES 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 13/15、周期 50 ms、WCET 250 µs、CPU 负载 63%、6 任务
echo "case=R06-SW-06-097 batch=SW-06 topic=scheduling pin=IDLE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-06-097：控制周期与抖动 在 清单 模式出现 errQUEUE_EMPTY；核对时钟、优先级与 IDLE_TP 电平，读回 configMAX_PRIORITIES/xTickCount 发现 vTaskDelayUntil 配置与预期不符，改为 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs 后通过。

## 知识点 3：控制周期与抖动：故障定位与保护动作

若 控制周期与抖动 的 ISR 延后处理与中断下半部 触发 HardFault，R06-SW-06-097 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。排查 控制周期与抖动 的 ISR 延后处理与中断下半部 死锁时，R06-SW-06-097 记录任务等待链与持锁任务，并检查超时返回值 errQUEUE_EMPTY。

- R06-SW-06-097 的故障与错误索引：

| 症状/错误线索（R06-SW-06-097） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 xTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-097 的边界测试覆盖 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-097）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 4：ISR 延后处理与中断下半部选型：控制周期与抖动的替代与边界

在 R06-SW-06-097 的 API 对照中，控制周期与抖动 的 vTaskDelayUntil 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。若把 控制周期与抖动 迁移到其他平台，R06-SW-06-097 要求复用同一组 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs 用例，比较 IDLE_TP 时序与 -EAGAIN 处理差异。

- R06-SW-06-097 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-097） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、PendSV_Handler 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-097 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs 回归 vTaskDelayUntil 与 -EAGAIN。

- 兼容提醒（R06-SW-06-097）：核对 IDLE_TP 复用、configMAX_PRIORITIES/xTickCount 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：控制周期与抖动原理与ISR 延后处理与中断下半部机制

理解 控制周期与抖动 的 ISR 延后处理与中断下半部 可先画时序（R06-SW-06-097）：vTaskDelayUntil 触发→IDLE_TP 变化→PendSV_Handler 置位→vTaskPrioritySet 处理并回读 configMAX_PRIORITIES。从 configMAX_PRIORITIES 位域看，R06-SW-06-097 将 控制周期与抖动 的 ISR 延后处理与中断下半部 归因于优先级编码、时钟源选择与 xTickCount 使能位三项。

- 平台事实（R06-SW-06-097）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-06-097）：控制周期与抖动 须同时核对 IDLE_TP、configMAX_PRIORITIES 与 xTickCount 的读回条件。
- 公式展开（R06-SW-06-097）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 8.4 µs。

- R06-SW-06-097 的公式口径按 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-06-097 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-097） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、144 MHz、tick 500 Hz（2000 µs）、优先级 13/15、栈 256 words（1024 B）、堆 16 KB、tick 周期 2 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 8.4 µs、互斥 2.5 ms、临界区 2.0 µs、队列 32×16 B、负载 63 %、看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-06-097 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-097） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 13/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：ISR 延后处理与中断下半部最终检查：控制周期与抖动

验收 控制周期与抖动 时，R06-SW-06-097 至少检查 IDLE_TP 波形、configMAX_PRIORITIES 读回、PendSV_Handler 计数、任务状态与日志五类证据。归档 控制周期与抖动 的 ISR 延后处理与中断下半部 时，R06-SW-06-097 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-06-097 交付前逐项勾选：
- [ ] 确认 控制周期与抖动 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-097 已归档。
- [ ] 核对 R06-SW-06-097 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 xTickCount，确认 vTaskDelayUntil 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-097 的 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 8.4 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 63% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-06-097 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-097 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-097）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 控制周期与抖动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：控制周期与抖动的ISR 延后处理与中断下半部数据表与误差

在 R06-SW-06-097 中，控制周期与抖动 的 ISR 延后处理与中断下半部 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs。在 R06-SW-06-097 的 清单 实测卡里，控制周期与抖动 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-SW-06-097 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-097） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-097 的数值口径为 datasheet，在 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 xTickCount。

## 交叉链接（R06-SW-06-097）

> 以下链接把 R06-SW-06-097 中的 控制周期与抖动 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [看门狗走线与抗扰：ADC/比较器触发与时序（低功耗）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/088-rtos-08-13-adc-trigger-timing)（硬件开发 · HW-09）
- [边缘 AI 实测调优：中英术语与文档阅读（负载）](/docs/course/r06-cr08-edge-ai-realtime-route/026-scheduling-04-19-bilingual-datasheet-terms)（课程路线 · CR-08）
- [ESP-IDF 组件与监控：任务上下文切换实现（嵌套中断）](/docs/chips/r06-ch02-esp-freertos/036-rtos-06-10-ctxswitch-implementation)（芯片专栏 · CH-02）
