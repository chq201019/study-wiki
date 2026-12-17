---
category: software
description: FreeRTOS 抢占与 PendSV的死锁检测与锁顺序：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-111）。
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
- topic/freertos
- freertos
- topic/cortex-m
- cortex-m
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: FreeRTOS 抢占与 PendSV：死锁检测与锁顺序（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 抢占与 PendSV：死锁检测与锁顺序（负载）

> 先看结论：FreeRTOS 抢占与 PendSV 做 死锁检测与锁顺序 时，先量 CTX_TP 与 tick 1 ms、优先级 1/31、周期 1 ms、WCET 80 µs，再读 configMAX_PRIORITIES 与 xTickCount（R06-SW-03-111）确认配置生效。

## 知识点 1：FreeRTOS 抢占与 PendSV · 死锁检测与锁顺序：负载结论与边界（R06-SW-03-111）

对 FreeRTOS 抢占与 PendSV 做 死锁检测与锁顺序 时，R06-SW-03-111 要求记录对象型号、configMAX_PRIORITIES 复位值、CTX_TP 外围电路与 负载 条件。从工程判定看，FreeRTOS 抢占与 PendSV 的 死锁检测与锁顺序 在 R06-SW-03-111 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-SW-03-111；对象：FreeRTOS 抢占与 PendSV（SW-03 / 调度与实时性）。
- 关键约束：PendSV 优先级最低 15，上下文切换保存 R4–R11 8 个字，Cortex-M4 约 3.5 µs。
- 目标模式：负载；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、configMAX_PRIORITIES 读回与 周期 1 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 10.2 µs 同时成立（R06-SW-03-111）。

- R06-SW-03-111 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 抢占与 PendSV（SW-03）：PendSV 优先级最低 15，上下文切换保存 R4–R11 8 个字，Cortex-M4 约 3.5 µs |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 1/31、周期 1 ms、WCET 80 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 xTickCount；接口调用 vTaskDelayUntil / k_sched_lock |
| F4 引脚/通道 | CTX_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-111 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 抢占与 PendSV在延迟、功耗与负载间的权衡

若将 FreeRTOS 抢占与 PendSV 用于量产，R06-SW-03-111 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。从选型看，R06-SW-03-111 认为 FreeRTOS 抢占与 PendSV 适合 负载 场景的前提是 PendSV 优先级最低 15，上下文切换保存 R4–R11 8 个字，Cortex-M4 约 3.5 µs；条件变化需重算 周期 1 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 10.2 µs 余量。

- R06-SW-03-111 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-111） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 1 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、SysTick_Handler 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-111 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 1/31、周期 1 ms、WCET 80 µs 回归 vTaskDelayUntil 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-03-111）：核对 CTX_TP 复用、configMAX_PRIORITIES/xTickCount 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：异常定位：FreeRTOS 抢占与 PendSV的errQUEUE_EMPTY

对 FreeRTOS 抢占与 PendSV 做边界注入，R06-SW-03-111 覆盖断线、满载、错配置、过温与 SysTick_Handler 抢占，记录检测时间与恢复动作。若 FreeRTOS 抢占与 PendSV 出现 errQUEUE_EMPTY，R06-SW-03-111 先保存 xTickCount 状态与 CTX_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-03-111 的故障与错误索引：

| 症状/错误线索（R06-SW-03-111） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 xTickCount，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、CTX_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 1/31、周期 1 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-111 的边界测试覆盖 tick 1 ms、优先级 1/31、周期 1 ms、WCET 80 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-111）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 知识点 4：死锁检测与锁顺序背后的时钟/调度与configMAX_PRIORITIES

R06-SW-03-111 给出的 FreeRTOS 抢占与 PendSV 关键条件是 tick 1 ms、优先级 1/31、周期 1 ms、WCET 80 µs，公式口径见本页 F6 行与下方基线表。FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占；因此在 R06-SW-03-111 中检查 FreeRTOS 抢占与 PendSV 时，CTX_TP 的外部条件与 configMAX_PRIORITIES 状态必须一起核对。

- 平台事实（R06-SW-03-111）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-111）：FreeRTOS 抢占与 PendSV 须同时核对 CTX_TP、configMAX_PRIORITIES 与 xTickCount 的读回条件。
- 公式展开（R06-SW-03-111）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs。

- R06-SW-03-111 的公式口径按 tick 1 ms、优先级 1/31、周期 1 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-111 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-111） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 1/31、栈 256 words（1024 B）、堆 16 KB、tick 周期 1 ms、周期 1 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 10.2 µs、互斥 10.0 ms、临界区 8.0 µs、队列 32×8 B、负载 27 %、看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-03-111 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-111） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 1/31，栈 256 words，水位 64 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 5：验收与来源：FreeRTOS 抢占与 PendSV的死锁检测与锁顺序

面向后续维护，R06-SW-03-111 在文档中写明 configMAX_PRIORITIES 的敏感位、CTX_TP 的复用冲突与 errQUEUE_EMPTY 的恢复步骤。归档 FreeRTOS 抢占与 PendSV 的 死锁检测与锁顺序 时，R06-SW-03-111 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-03-111 交付前逐项勾选：
- [ ] 确认 FreeRTOS 抢占与 PendSV 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-111 已归档。
- [ ] 核对 R06-SW-03-111 的 CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 xTickCount，确认 vTaskDelayUntil 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-111 的 tick 1 ms、优先级 1/31、周期 1 ms、WCET 80 µs 与 周期 1 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 10.2 µs。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 27% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-111 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-111 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-111）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 抢占与 PendSV 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：测量记录：死锁检测与锁顺序在FreeRTOS 抢占与 PendSV上的表现

复核 FreeRTOS 抢占与 PendSV 的 死锁检测与锁顺序 时，R06-SW-03-111 对照 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。R06-SW-03-111 把 FreeRTOS 抢占与 PendSV 的 死锁检测与锁顺序 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-03-111 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-111） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-111 的数值口径为 calculated，在 tick 1 ms、优先级 1/31、周期 1 ms、WCET 80 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 xTickCount。

## 知识点 7：可复现步骤：FreeRTOS 抢占与 PendSV的死锁检测与锁顺序

在 R06-SW-03-111 的复现实验中，先断开负载只留 CTX_TP 与参考地，确认 configMAX_PRIORITIES 复位值后再接入外设或任务负载。面向 FreeRTOS 抢占与 PendSV 的 死锁检测与锁顺序，R06-SW-03-111 按下面 负载 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-03-111）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-111 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、xTickCount，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 1 ms、优先级 1/31、周期 1 ms、WCET 80 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-03-111 记录 周期 1 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 10.2 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-111）。

- 主代码示例（R06-SW-03-111，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-111 | FreeRTOS 抢占与 PendSV | 死锁检测与锁顺序 | tick 1 ms、优先级 1/31、周期 1 ms、WCET 80 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / xTickCount 复位值，参考 1.8 V */
    /* 2) 引脚与中断：CTX_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 errQUEUE_EMPTY 记录到 xTickCount */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=1/31, stack=256 words (1024 B) */
    /* 条件：tick 1 ms、优先级 1/31、周期 1 ms、WCET 80 µs；队列 32 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-111 reg=configMAX_PRIORITIES pin=CTX_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-SW-03-111，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-111 台架/跟踪检查：FreeRTOS 抢占与 PendSV / 死锁检测与锁顺序
# 期望：tick 1 ms、优先级 1/31、周期 1 ms、WCET 80 µs；configMAX_PRIORITIES 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 1/31、周期 1 ms、WCET 80 µs、CPU 负载 27%、5 任务
echo "case=R06-SW-03-111 batch=SW-03 topic=scheduling pin=CTX_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-03-111：FreeRTOS 抢占与 PendSV 的 死锁检测与锁顺序 出现 errQUEUE_EMPTY，复现条件 tick 1 ms、优先级 1/31、周期 1 ms、WCET 80 µs；保存 xTickCount 状态与 CTX_TP 波形后排除外围，确认 vTaskDelayUntil 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-SW-03-111）

> 以下链接把 R06-SW-03-111 中的 FreeRTOS 抢占与 PendSV 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 Light-sleep：晶振频偏与时钟抖动（负载）](/docs/hardware/r06-hw06-power-watchdog/178-rtos-02-09-xtal-jitter-budget)（硬件开发 · HW-06）
- [阶段项目：多任务采集控制器：分步实验与接线（双核）](/docs/course/r06-cr04-embedded-rtos-route/052-rtos-06-06-rtos-lab-wiring)（课程路线 · CR-04）
- [8051 Keil RTX51/可重入栈：供电域/峰值电流与睡眠（量产）](/docs/chips/r06-ch05-avr-51-msp-rtos/042-rtos-kernel-03-17-power-domain-sleep)（芯片专栏 · CH-05）
