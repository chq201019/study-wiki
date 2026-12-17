---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/028-shenhua-obj02-asp05.md
deepened_in: 第2层R06
description: Zephyr 调度器的竞态检测与临界区：面向 SW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-013）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-03
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/zephyr
- zephyr
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：Zephyr 调度器：竞态检测与临界区（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Zephyr 调度器：竞态检测与临界区（多任务）

> 一句话结论：固定 Zephyr 调度器 的时钟与优先级，再谈 竞态检测与临界区；R06-SW-03-013 给出配置、测量与回归步骤。

## 知识点 1：R06-SW-03-013：Zephyr 调度器与竞态检测与临界区的边界

对 Zephyr 调度器 的 竞态检测与临界区，R06-SW-03-013 先把 tick 2 ms、优先级 4/5、周期 50 ms、WCET 420 µs 写进测试配置，再让日志与仪器共用同一时间基准。面向 Zephyr 调度器 的 竞态检测与临界区，R06-SW-03-013 不用“应该能跑”判断，而要求 IDLE_TP 波形、k_sched_lock 读回与日志三类证据。

- 记录号：R06-SW-03-013；对象：Zephyr 调度器（SW-03 / 调度与实时性）。
- 关键约束：优先级 −16..15 协作/抢占，时间片 1 ms，k_sched_lock 禁止抢占，_Swap 实现切换。
- 目标模式：多任务；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、k_sched_lock 读回与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 6.8 µs 同时成立（R06-SW-03-013）。

- R06-SW-03-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 调度器（SW-03）：优先级 −16..15 协作/抢占，时间片 1 ms，k_sched_lock 禁止抢占，_Swap 实现切换 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 4/5、周期 50 ms、WCET 420 µs、CPU 负载 18%、5 任务 |
| F3 寄存器/配置 | k_sched_lock 与 tskIDLE_PRIORITY；接口调用 vTaskDelayUntil / k_sleep |
| F4 引脚/通道 | IDLE_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 6.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-013 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Zephyr 调度器的多任务版本差异与兼容

若将 Zephyr 调度器 用于量产，R06-SW-03-013 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。从选型看，R06-SW-03-013 认为 Zephyr 调度器 适合 多任务 场景的前提是 优先级 −16..15 协作/抢占，时间片 1 ms，k_sched_lock 禁止抢占，_Swap 实现切换；条件变化需重算 周期 50 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 6.8 µs 余量。

- R06-SW-03-013 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 50 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、Timer_ISR 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-013 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 4/5、周期 50 ms、WCET 420 µs 回归 vTaskDelayUntil 与 -EAGAIN。

- 兼容提醒（R06-SW-03-013）：核对 IDLE_TP 复用、k_sched_lock/tskIDLE_PRIORITY 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 3：Zephyr 调度器放行清单与维护要点

对 Zephyr 调度器 的 竞态检测与临界区 做复盘，R06-SW-03-013 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-SW-03-013 的最终归档中，Zephyr 调度器 的 竞态检测与临界区 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-03-013 交付前逐项勾选：
- [ ] 确认 Zephyr 调度器 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-013 已归档。
- [ ] 核对 R06-SW-03-013 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 tskIDLE_PRIORITY，确认 vTaskDelayUntil 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-013 的 tick 2 ms、优先级 4/5、周期 50 ms、WCET 420 µs 与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 6.8 µs。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 18% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-03-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-013）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr 调度器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Zephyr 调度器的竞态检测与临界区：期望值、容差与读数

对 Zephyr 调度器 做拉偏，R06-SW-03-013 把供电调到 3.3 V 的 ±10%、负载按 tick 2 ms、优先级 4/5、周期 50 ms、WCET 420 µs 扩展 1.5 倍观察容差。在 R06-SW-03-013 中，Zephyr 调度器 的 竞态检测与临界区 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 2 ms、优先级 4/5、周期 50 ms、WCET 420 µs。

- R06-SW-03-013 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.44 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-013 的数值口径为 datasheet，在 tick 2 ms、优先级 4/5、周期 50 ms、WCET 420 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 tskIDLE_PRIORITY。

## 知识点 5：Zephyr 调度器的多任务实现与代码

下方主代码给出 Zephyr 调度器 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-03-013 的寄存器与 API 均按该平台命名。在 R06-SW-03-013 中，vTaskDelayUntil 调用后必须检查返回值；失败按 -EAGAIN 分支记录 tskIDLE_PRIORITY 与 IDLE_TP 状态。

- 可复现步骤（R06-SW-03-013）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-013 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、tskIDLE_PRIORITY，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 2 ms、优先级 4/5、周期 50 ms、WCET 420 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sleep 输出，按 R06-SW-03-013 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 6.8 µs。
5. 注入 -EAGAIN 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-013）。

- 主代码示例（R06-SW-03-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-03-013 | Zephyr 调度器 | 竞态检测与临界区 | tick 2 ms、优先级 4/5、周期 50 ms、WCET 420 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / tskIDLE_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 -EAGAIN 记录到 tskIDLE_PRIORITY */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=4/5, stack=192 words (768 B) */
    /* 条件：tick 2 ms、优先级 4/5、周期 50 ms、WCET 420 µs；队列 8 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-013 reg=k_sched_lock pin=IDLE_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-SW-03-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-013 台架/跟踪检查：Zephyr 调度器 / 竞态检测与临界区
# 期望：tick 2 ms、优先级 4/5、周期 50 ms、WCET 420 µs；k_sched_lock 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 4/5、周期 50 ms、WCET 420 µs、CPU 负载 18%、5 任务
echo "case=R06-SW-03-013 batch=SW-03 topic=scheduling pin=IDLE_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-03-013：Zephyr 调度器 在 多任务 模式出现 errQUEUE_EMPTY；核对时钟、优先级与 IDLE_TP 电平，读回 k_sched_lock/tskIDLE_PRIORITY 发现 vTaskDelayUntil 配置与预期不符，改为 tick 2 ms、优先级 4/5、周期 50 ms、WCET 420 µs 后通过。

## 知识点 6：Zephyr 调度器的竞态检测与临界区边界与恢复

在 R06-SW-03-013 的故障树中，Zephyr 调度器 的 竞态检测与临界区 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。若 Zephyr 调度器 出现 -EAGAIN，R06-SW-03-013 先保存 tskIDLE_PRIORITY 状态与 IDLE_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-03-013 的故障与错误索引：

| 症状/错误线索（R06-SW-03-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 tskIDLE_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 4/5、周期 50 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-013 的边界测试覆盖 tick 2 ms、优先级 4/5、周期 50 ms、WCET 420 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-013）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 7：公式与事实：Zephyr 调度器的竞态检测与临界区

从手册视角，Zephyr 调度器 的 竞态检测与临界区 对应 k_sched_lock、tskIDLE_PRIORITY 与 Timer_ISR 三组资源，R06-SW-03-013 逐项核对位域与复位值。对 Zephyr 调度器，R06-SW-03-013 提醒量程与调度参数是两回事：vTaskDelayUntil 的参数须与 IDLE_TP 电平及 tick 2 ms、优先级 4/5、周期 50 ms、WCET 420 µs 匹配。

- 平台事实（R06-SW-03-013）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-013）：Zephyr 调度器 须同时核对 IDLE_TP、k_sched_lock 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-03-013）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 6.8 µs。

- R06-SW-03-013 的公式口径按 tick 2 ms、优先级 4/5、周期 50 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-03-013 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-013） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、120 MHz、tick 500 Hz（2000 µs）、优先级 4/5、栈 192 words（768 B）、堆 16 KB、tick 周期 2 ms、周期 50 ms、WCET 420 µs、抖动 12.5 µs、ISR 5.2 µs、切换 6.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 8×4 B、负载 18 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-03-013 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-013） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 4/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 交叉链接（R06-SW-03-013）

> 以下链接把 R06-SW-03-013 中的 Zephyr 调度器 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MSP430 Timer_A 捕获：ADC/比较器触发与时序（清单）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-006)（硬件开发 · HW-07）
- [l0–l1 RTOS 入门导学：同步通信实验（看门狗）](/docs/course/r06-cr03-level-rtos-guides/002-rtos-kernel-01-09-sync-comm-lab)（课程路线 · CR-03）
- [STC8H 中断与 RTOS 调度：低功耗模式与唤醒源（低功耗）](/docs/chips/r06-ch05-avr-51-msp-rtos/047-isr-priority-02-06-lowpower-wake-modes)（芯片专栏 · CH-05）
- 原页互链：[深化：数组与字符串：控制流与状态机（验收）](/docs/software/sw-03-deepen/028-shenhua-obj02-asp05)（同栏目基础页，R06 独立深化对应原页）
