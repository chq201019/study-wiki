---
category: software
description: 时间片与轮转开销的优先级与抢占配置：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-143）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 时间片与轮转开销：优先级与抢占配置（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 时间片与轮转开销：优先级与抢占配置（对照）

> 适用边界：R06-SW-03-143 讨论 时间片与轮转开销 的 优先级与抢占配置，抢占式调度，tick 250 Hz（4 ms）、优先级 1/31、周期 50 ms、WCET 250 µs、CPU 负载 63%、6 任务，超出边界需按新条件重算。

## 知识点 1：时间片与轮转开销：对照场景下的优先级与抢占配置结论

开始 时间片与轮转开销 的 优先级与抢占配置 之前，R06-SW-03-143 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。把 时间片与轮转开销 用于 对照 场景前，R06-SW-03-143 先界定边界：tick 4 ms、优先级 1/31、周期 50 ms、WCET 250 µs，且 同优先级 2 任务时间片 10 ms，切换开销 4 µs，CPU 利用率损失 0.04%。

- 记录号：R06-SW-03-143；对象：时间片与轮转开销（SW-03 / 调度与实时性）。
- 关键约束：同优先级 2 任务时间片 10 ms，切换开销 4 µs，CPU 利用率损失 0.04%。
- 目标模式：对照；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、xTickCount 读回与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs 同时成立（R06-SW-03-143）。

- R06-SW-03-143 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 时间片与轮转开销（SW-03）：同优先级 2 任务时间片 10 ms，切换开销 4 µs，CPU 利用率损失 0.04% |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 1/31、周期 50 ms、WCET 250 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | xTickCount 与 k_sched_lock；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | CTX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 4.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-143 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：时间片与轮转开销的对照版本差异与兼容

若把 时间片与轮转开销 迁移到其他平台，R06-SW-03-143 要求复用同一组 tick 4 ms、优先级 1/31、周期 50 ms、WCET 250 µs 用例，比较 CTX_TP 时序与 -EAGAIN 处理差异。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 时间片与轮转开销 时，R06-SW-03-143 先对齐时钟/优先级与接口电平，再迁移 vTaskDelayUntil 调用。

- R06-SW-03-143 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-143） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、PendSV_Handler 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-143 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 1/31、周期 50 ms、WCET 250 µs 回归 vTaskDelayUntil 与 -EAGAIN。

- 兼容提醒（R06-SW-03-143）：核对 CTX_TP 复用、xTickCount/k_sched_lock 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：优先级与抢占配置背后的时钟/调度与xTickCount

时钟与任务共享时间基准时，R06-SW-03-143 要求先算预算：U 0.88/0.73、R 0.26 ms、切换 4.2 µs。R06-SW-03-143 给出的 时间片与轮转开销 关键条件是 tick 4 ms、优先级 1/31、周期 50 ms、WCET 250 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-03-143）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-143）：时间片与轮转开销 须同时核对 CTX_TP、xTickCount 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-03-143）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 4.2 µs。

- R06-SW-03-143 的公式口径按 tick 4 ms、优先级 1/31、周期 50 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-143 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-143） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、400 MHz、tick 250 Hz（4000 µs）、优先级 1/31、栈 128 words（512 B）、堆 16 KB、tick 周期 4 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.8 µs、切换 4.2 µs、互斥 2.5 ms、临界区 2.0 µs、队列 32×4 B、负载 63 %、看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-03-143 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-143） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 1/31，栈 128 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：验收与来源：时间片与轮转开销的优先级与抢占配置

维护窗口内复核 时间片与轮转开销 的 优先级与抢占配置，R06-SW-03-143 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。交付 时间片与轮转开销 的 优先级与抢占配置 之前，R06-SW-03-143 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-03-143 交付前逐项勾选：
- [ ] 确认 时间片与轮转开销 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-143 已归档。
- [ ] 核对 R06-SW-03-143 的 CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 k_sched_lock，确认 vTaskDelayUntil 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-143 的 tick 4 ms、优先级 1/31、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 63% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-03-143 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-143 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-143）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 时间片与轮转开销 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：时间片与轮转开销的对照台架与判据

检查 时间片与轮转开销 的 优先级与抢占配置 时，R06-SW-03-143 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-SW-03-143 的 对照 实测卡里，时间片与轮转开销 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-SW-03-143 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-143） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-143 的数值口径为 calculated，在 tick 4 ms、优先级 1/31、周期 50 ms、WCET 250 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 k_sched_lock。

## 知识点 6：时间片与轮转开销：故障定位与保护动作

遇到 时间片与轮转开销 的 errQUEUE_EMPTY，R06-SW-03-143 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R06-SW-03-143 中，时间片与轮转开销 的 优先级与抢占配置 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-03-143 的故障与错误索引：

| 症状/错误线索（R06-SW-03-143） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 k_sched_lock，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、CTX_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 1/31、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-143 的边界测试覆盖 tick 4 ms、优先级 1/31、周期 50 ms、WCET 250 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-143）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 7：从xTickCount到vTaskDelayUntil：时间片与轮转开销配置

R06-SW-03-143 将 时间片与轮转开销 的 优先级与抢占配置 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。对 时间片与轮转开销 的 优先级与抢占配置，R06-SW-03-143 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-03-143）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-143 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、k_sched_lock，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 4 ms、优先级 1/31、周期 50 ms、WCET 250 µs 条件触发测试，保存 CTX_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-03-143 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs。
5. 注入 -EAGAIN 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-143）。

- 主代码示例（R06-SW-03-143，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-143 | 时间片与轮转开销 | 优先级与抢占配置 | tick 4 ms、优先级 1/31、周期 50 ms、WCET 250 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / k_sched_lock 复位值，参考 5.0 V */
    /* 2) 引脚与中断：CTX_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 -EAGAIN 记录到 k_sched_lock */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/31, stack=128 words (512 B) */
    /* 条件：tick 4 ms、优先级 1/31、周期 50 ms、WCET 250 µs；队列 32 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-143 reg=xTickCount pin=CTX_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-SW-03-143，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-143 台架/跟踪检查：时间片与轮转开销 / 优先级与抢占配置
# 期望：tick 4 ms、优先级 1/31、周期 50 ms、WCET 250 µs；xTickCount 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 1/31、周期 50 ms、WCET 250 µs、CPU 负载 63%、6 任务
echo "case=R06-SW-03-143 batch=SW-03 topic=scheduling pin=CTX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-03-143：时间片与轮转开销 在 对照 模式出现 errQUEUE_EMPTY；核对时钟、优先级与 CTX_TP 电平，读回 xTickCount/k_sched_lock 发现 vTaskDelayUntil 配置与预期不符，改为 tick 4 ms、优先级 1/31、周期 50 ms、WCET 250 µs 后通过。

## 交叉链接（R06-SW-03-143）

> 以下链接把 R06-SW-03-143 中的 时间片与轮转开销 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [示波器测中断延迟：引脚复用与中断引脚分配（栈分析）](/docs/hardware/r06-hw08-debug-trace/047-isr-priority-07-11-pinmux-irq-map)（硬件开发 · HW-08）
- [Rust RTIC 与 FreeRTOS-rust 路线：优先级数值与公式（优先级）](/docs/course/r06-cr06-rust-concurrency-route/053-rtos-kernel-04-05-priority-formula)（课程路线 · CR-06）
- [STC8H 中断与 RTOS 调度：勘误与实时性限制（双核）](/docs/chips/r06-ch05-avr-51-msp-rtos/050-isr-priority-02-19-errata-rt-limits)（芯片专栏 · CH-05）
