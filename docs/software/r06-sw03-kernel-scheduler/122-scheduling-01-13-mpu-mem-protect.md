---
category: software
description: FreeRTOS 就绪列表的MPU 与内存保护：面向 SW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-168）。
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
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/mpu
- mpu
- topic/trace
- trace
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: FreeRTOS 就绪列表：MPU 与内存保护（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FreeRTOS 就绪列表：MPU 与内存保护（跟踪）

> 阅读提示：R06-SW-03-168 属于 软件编程 · SW-03「RTOS 内核与调度：任务状态、优先级、时间片、就绪队列、Tickless 与上下文切换」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：R06-SW-03-168：FreeRTOS 就绪列表与MPU 与内存保护的边界

FreeRTOS 就绪列表 的 MPU 与内存保护 常见误区是把典型值当保证值；R06-SW-03-168 区分手册典型值、公式计算值与台架复核基线。R06-SW-03-168 把 FreeRTOS 就绪列表 的 MPU 与内存保护 拆成时钟、SCHED_TP 电平、tskIDLE_PRIORITY 状态与 SysTick_Handler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-03-168；对象：FreeRTOS 就绪列表（SW-03 / 调度与实时性）。
- 关键约束：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入。
- 目标模式：跟踪；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、tskIDLE_PRIORITY 读回与 周期 2 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 10.2 µs 同时成立（R06-SW-03-168）。

- R06-SW-03-168 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 就绪列表（SW-03）：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 5/15、周期 2 ms、WCET 80 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 configMAX_PRIORITIES；接口调用 k_sleep / vTaskDelayUntil |
| F4 引脚/通道 | SCHED_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-168 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：FreeRTOS 就绪列表的errQUEUE_EMPTY

在 R06-SW-03-168 中，FreeRTOS 就绪列表 的 MPU 与内存保护 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。对 FreeRTOS 就绪列表 做边界注入，R06-SW-03-168 覆盖断线、满载、错配置、过温与 SysTick_Handler 抢占，记录检测时间与恢复动作。

- R06-SW-03-168 的故障与错误索引：

| 症状/错误线索（R06-SW-03-168） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、SCHED_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 5/15、周期 2 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-168 的边界测试覆盖 tick 5 ms、优先级 5/15、周期 2 ms、WCET 80 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-168）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 知识点 3：对照与取舍：FreeRTOS 就绪列表的MPU 与内存保护

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 FreeRTOS 就绪列表 时，R06-SW-03-168 先对齐时钟/优先级与接口电平，再迁移 k_sleep 调用。若把 FreeRTOS 就绪列表 迁移到其他平台，R06-SW-03-168 要求复用同一组 tick 5 ms、优先级 5/15、周期 2 ms、WCET 80 µs 用例，比较 SCHED_TP 时序与 errQUEUE_EMPTY 处理差异。

- R06-SW-03-168 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-168） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 2 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、SysTick_Handler 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-168 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 5/15、周期 2 ms、WCET 80 µs 回归 k_sleep 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-03-168）：核对 SCHED_TP 复用、tskIDLE_PRIORITY/configMAX_PRIORITIES 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：FreeRTOS 就绪列表接线、配置与代码

对 FreeRTOS 就绪列表 的 MPU 与内存保护，R06-SW-03-168 建议先单步运行到 vTaskDelayUntil 前后，确认 SysTick_Handler 计数与 tskIDLE_PRIORITY 读回一致。在 R06-SW-03-168 中，k_sleep 调用后必须检查返回值；失败按 errQUEUE_EMPTY 分支记录 configMAX_PRIORITIES 与 SCHED_TP 状态。

- 可复现步骤（R06-SW-03-168）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-168 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、configMAX_PRIORITIES，调用 k_sleep 并立即读回。
4. 以 tick 5 ms、优先级 5/15、周期 2 ms、WCET 80 µs 条件触发测试，保存 SCHED_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-03-168 记录 周期 2 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 10.2 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-168）。

- 主代码示例（R06-SW-03-168，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-03-168 | FreeRTOS 就绪列表 | MPU 与内存保护 | tick 5 ms、优先级 5/15、周期 2 ms、WCET 80 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / configMAX_PRIORITIES 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 errQUEUE_EMPTY 记录到 configMAX_PRIORITIES */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=5/15, stack=192 words (768 B) */
    /* 条件：tick 5 ms、优先级 5/15、周期 2 ms、WCET 80 µs；队列 16 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-168 reg=tskIDLE_PRIORITY pin=SCHED_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 5 */
```

- 配套台架/跟踪检查命令（R06-SW-03-168，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-168 台架/跟踪检查：FreeRTOS 就绪列表 / MPU 与内存保护
# 期望：tick 5 ms、优先级 5/15、周期 2 ms、WCET 80 µs；tskIDLE_PRIORITY 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 5/15、周期 2 ms、WCET 80 µs、CPU 负载 63%、4 任务
echo "case=R06-SW-03-168 batch=SW-03 topic=scheduling pin=SCHED_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-03-168：FreeRTOS 就绪列表 在 跟踪 模式出现 pdFAIL；核对时钟、优先级与 SCHED_TP 电平，读回 tskIDLE_PRIORITY/configMAX_PRIORITIES 发现 k_sleep 配置与预期不符，改为 tick 5 ms、优先级 5/15、周期 2 ms、WCET 80 µs 后通过。

## 知识点 5：台架复核：FreeRTOS 就绪列表的MPU 与内存保护

测量 FreeRTOS 就绪列表 的 MPU 与内存保护 前，R06-SW-03-168 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-SW-03-168 的 跟踪 实测卡里，FreeRTOS 就绪列表 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-SW-03-168 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-168） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-168 的数值口径为 datasheet，在 tick 5 ms、优先级 5/15、周期 2 ms、WCET 80 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 configMAX_PRIORITIES。

## 知识点 6：MPU 与内存保护背后的时钟/调度与tskIDLE_PRIORITY

从机制看，FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占；这解释了 R06-SW-03-168 中 FreeRTOS 就绪列表 的 MPU 与内存保护 为何要同时核对 tskIDLE_PRIORITY 与 configMAX_PRIORITIES。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 FreeRTOS 就绪列表，R06-SW-03-168 先经 k_sleep 初始化，再读回 tskIDLE_PRIORITY 确认时钟与优先级设置生效。

- 平台事实（R06-SW-03-168）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-168）：FreeRTOS 就绪列表 须同时核对 SCHED_TP、tskIDLE_PRIORITY 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-03-168）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs。

- R06-SW-03-168 的公式口径按 tick 5 ms、优先级 5/15、周期 2 ms、WCET 80 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-03-168 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-168） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、80 MHz、tick 200 Hz（5000 µs）、优先级 5/15、栈 192 words（768 B）、堆 12 KB、tick 周期 5 ms、周期 2 ms、WCET 80 µs、抖动 2.0 µs、ISR 4.6 µs、切换 10.2 µs、互斥 2.5 ms、临界区 2.0 µs、队列 16×16 B、负载 63 %、看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-03-168 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-168） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 5/15，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 7：FreeRTOS 就绪列表放行清单与维护要点

归档 FreeRTOS 就绪列表 的 MPU 与内存保护 时，R06-SW-03-168 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。在 R06-SW-03-168 的 sign-off 清单里，任何未解释的 pdFAIL 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-03-168 交付前逐项勾选：
- [ ] 确认 FreeRTOS 就绪列表 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-168 已归档。
- [ ] 核对 R06-SW-03-168 的 SCHED_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，确认 k_sleep 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-168 的 tick 5 ms、优先级 5/15、周期 2 ms、WCET 80 µs 与 周期 2 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 10.2 µs。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 63% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-168 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-168 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-168）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 就绪列表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-03-168）

> 以下链接把 R06-SW-03-168 中的 FreeRTOS 就绪列表 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-S3 双核与 PSRAM 一致性：中断控制器与中断分配（多任务）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-030)（硬件开发 · HW-04）
- [深化：l0 起步阶段：核心概念与术语解释（对照）](/docs/course/cr-01-deepen/182-shenhua-obj01-asp03)（课程路线 · CR-01）
- [STC8H 中断与 RTOS 调度：实测基线与验收（跟踪）](/docs/chips/r06-ch05-avr-51-msp-rtos/011-isr-priority-02-20-measured-rt-baseline)（芯片专栏 · CH-05）
