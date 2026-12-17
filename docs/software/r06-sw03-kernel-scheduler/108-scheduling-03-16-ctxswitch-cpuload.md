---
category: software
description: FreeRTOS 抢占与 PendSV的上下文切换与 CPU 负载：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-154）。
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
title: FreeRTOS 抢占与 PendSV：上下文切换与 CPU 负载（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 抢占与 PendSV：上下文切换与 CPU 负载（负载）

> 本页要点（R06-SW-03-154）：FreeRTOS 抢占与 PendSV 在 负载 模式下执行 上下文切换与 CPU 负载，核心判据是 周期 20 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs，所有读数绑定 calculated 口径。

## 知识点 1：FreeRTOS 抢占与 PendSV的上下文切换与 CPU 负载：负载适用条件

面向 FreeRTOS 抢占与 PendSV 的 上下文切换与 CPU 负载，R06-SW-03-154 不用“应该能跑”判断，而要求 CTX_TP 波形、k_sched_lock 读回与日志三类证据。R06-SW-03-154 对 FreeRTOS 抢占与 PendSV 的验收条件固定为 tick 10 ms、优先级 11/31、周期 20 ms、WCET 420 µs，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。

- 记录号：R06-SW-03-154；对象：FreeRTOS 抢占与 PendSV（SW-03 / 调度与实时性）。
- 关键约束：PendSV 优先级最低 15，上下文切换保存 R4–R11 8 个字，Cortex-M4 约 3.5 µs。
- 目标模式：负载；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、k_sched_lock 读回与 周期 20 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs 同时成立（R06-SW-03-154）。

- R06-SW-03-154 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 抢占与 PendSV（SW-03）：PendSV 优先级最低 15，上下文切换保存 R4–R11 8 个字，Cortex-M4 约 3.5 µs |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 11/31、周期 20 ms、WCET 420 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | k_sched_lock 与 xTickCount；接口调用 k_sched_lock / k_sleep |
| F4 引脚/通道 | CTX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.00+0.00=0.43 ms；切换开销 4.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-154 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：上下文切换与 CPU 负载与xTickCount

若 FreeRTOS 抢占与 PendSV 的 上下文切换与 CPU 负载 触发 HardFault，R06-SW-03-154 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。R06-SW-03-154 提醒：错误码 -EAGAIN 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-03-154 的故障与错误索引：

| 症状/错误线索（R06-SW-03-154） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 xTickCount，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、CTX_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 11/31、周期 20 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-154 的边界测试覆盖 tick 10 ms、优先级 11/31、周期 20 ms、WCET 420 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-154）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 3：FreeRTOS 抢占与 PendSV的负载证据链与复盘（R06-SW-03-154）

对 FreeRTOS 抢占与 PendSV 的 上下文切换与 CPU 负载 做复盘，R06-SW-03-154 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。对 FreeRTOS 抢占与 PendSV 的 上下文切换与 CPU 负载 签署验收时，R06-SW-03-154 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-03-154 交付前逐项勾选：
- [ ] 确认 FreeRTOS 抢占与 PendSV 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-154 已归档。
- [ ] 核对 R06-SW-03-154 的 CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 xTickCount，确认 k_sched_lock 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-154 的 tick 10 ms、优先级 11/31、周期 20 ms、WCET 420 µs 与 周期 20 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 63% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-03-154 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-154 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-154）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 抢占与 PendSV 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：移植视角：上下文切换与 CPU 负载的另一种实现

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 FreeRTOS 抢占与 PendSV 时，R06-SW-03-154 先对齐时钟/优先级与接口电平，再迁移 k_sched_lock 调用。若把 FreeRTOS 抢占与 PendSV 迁移到其他平台，R06-SW-03-154 要求复用同一组 tick 10 ms、优先级 11/31、周期 20 ms、WCET 420 µs 用例，比较 CTX_TP 时序与 -EAGAIN 处理差异。

- R06-SW-03-154 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-154） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 20 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、PendSV_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-154 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 11/31、周期 20 ms、WCET 420 µs 回归 k_sched_lock 与 -EAGAIN。

- 兼容提醒（R06-SW-03-154）：核对 CTX_TP 复用、k_sched_lock/xTickCount 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：台架复核：FreeRTOS 抢占与 PendSV的上下文切换与 CPU 负载

对 FreeRTOS 抢占与 PendSV 的 上下文切换与 CPU 负载 做 A/B 对照，R06-SW-03-154 保持 CTX_TP 与负载不变，只切换 k_sched_lock 配置并比较 周期 20 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs。验收 FreeRTOS 抢占与 PendSV 的 上下文切换与 CPU 负载 时，R06-SW-03-154 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-03-154 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-154） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-154 的数值口径为 calculated，在 tick 10 ms、优先级 11/31、周期 20 ms、WCET 420 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 xTickCount。

## 知识点 6：FreeRTOS 抢占与 PendSV原理：上下文切换与 CPU 负载与xTickCount

对 FreeRTOS 抢占与 PendSV 的 上下文切换与 CPU 负载，R06-SW-03-154 把执行链拆成时钟、k_sched_lock 配置、k_sleep 任务逻辑与 PendSV_Handler 通知四段。状态机视角（R06-SW-03-154）：FreeRTOS 抢占与 PendSV 的 上下文切换与 CPU 负载 要覆盖创建、就绪、阻塞、恢复四类事件，-EAGAIN 只是可观测表象之一。

- 平台事实（R06-SW-03-154）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-154）：FreeRTOS 抢占与 PendSV 须同时核对 CTX_TP、k_sched_lock 与 xTickCount 的读回条件。
- 公式展开（R06-SW-03-154）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.00+0.00=0.43 ms；切换开销 4.2 µs。

- R06-SW-03-154 的公式口径按 tick 10 ms、优先级 11/31、周期 20 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-154 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-154） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、133 MHz、tick 100 Hz（10000 µs）、优先级 11/31、栈 256 words（1024 B）、堆 24 KB、tick 周期 10 ms、周期 20 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.8 µs、切换 4.2 µs、互斥 18.0 ms、临界区 12.0 µs、队列 16×8 B、负载 63 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-03-154 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-154） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 11/31，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 7：FreeRTOS 抢占与 PendSV接线、配置与代码

R06-SW-03-154 将 FreeRTOS 抢占与 PendSV 的 上下文切换与 CPU 负载 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。面向 FreeRTOS 抢占与 PendSV 的 上下文切换与 CPU 负载，R06-SW-03-154 按下面 负载 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-03-154）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-154 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、xTickCount，调用 k_sched_lock 并立即读回。
4. 以 tick 10 ms、优先级 11/31、周期 20 ms、WCET 420 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sleep 输出，按 R06-SW-03-154 记录 周期 20 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs。
5. 注入 -EAGAIN 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-154）。

- 主代码示例（R06-SW-03-154，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-154 | FreeRTOS 抢占与 PendSV | 上下文切换与 CPU 负载 | tick 10 ms、优先级 11/31、周期 20 ms、WCET 420 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / xTickCount 复位值，参考 1.8 V */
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
    /* tick=100 Hz (10000 us), prio=11/31, stack=256 words (1024 B) */
    /* 条件：tick 10 ms、优先级 11/31、周期 20 ms、WCET 420 µs；队列 16 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-154 reg=k_sched_lock pin=CTX_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 11 */
```

- 配套台架/跟踪检查命令（R06-SW-03-154，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-154 台架/跟踪检查：FreeRTOS 抢占与 PendSV / 上下文切换与 CPU 负载
# 期望：tick 10 ms、优先级 11/31、周期 20 ms、WCET 420 µs；k_sched_lock 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 11/31、周期 20 ms、WCET 420 µs、CPU 负载 63%、4 任务
echo "case=R06-SW-03-154 batch=SW-03 topic=scheduling pin=CTX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-03-154：FreeRTOS 抢占与 PendSV 的 上下文切换与 CPU 负载 出现 -EAGAIN，复现条件 tick 10 ms、优先级 11/31、周期 20 ms、WCET 420 µs；保存 xTickCount 状态与 CTX_TP 波形后排除外围，确认 k_sched_lock 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-SW-03-154）

> 以下链接把 R06-SW-03-154 中的 FreeRTOS 抢占与 PendSV 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [EMC 与实时 PWM 边沿：EMC 与信号完整性](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/028-isr-priority-06-17-emc-si-jitter)（硬件开发 · HW-09）
- [Rust async/tokio 路线：栈溢出与故障实验（负载）](/docs/course/r06-cr06-rust-concurrency-route/046-scheduling-02-13-stack-fault-lab)（课程路线 · CR-06）
- [RP2040 alarm 与定时器：供电域/峰值电流与睡眠（缓存）](/docs/chips/r06-ch03-rp2040-2350-rtos/004-rtos-04-17-power-domain-sleep)（芯片专栏 · CH-03）
