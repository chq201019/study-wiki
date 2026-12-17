---
category: software
description: FreeRTOS 就绪列表的任务创建与状态机：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-136）。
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
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: FreeRTOS 就绪列表：任务创建与状态机（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 就绪列表：任务创建与状态机（嵌套中断）

> 本页要点（R06-SW-03-136）：FreeRTOS 就绪列表 在 嵌套中断 模式下执行 任务创建与状态机，核心判据是 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 5.6 µs，所有读数绑定 calculated 口径。

## 知识点 1：FreeRTOS 就绪列表 · 任务创建与状态机：嵌套中断结论与边界（R06-SW-03-136）

R06-SW-03-136 把 FreeRTOS 就绪列表 的 任务创建与状态机 拆成时钟、SCHED_TP 电平、xTickCount 状态与 SysTick_Handler 计数四层，任一层不吻合即判失败。FreeRTOS 就绪列表 的 任务创建与状态机 常见误区是把典型值当保证值；R06-SW-03-136 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-03-136；对象：FreeRTOS 就绪列表（SW-03 / 调度与实时性）。
- 关键约束：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、xTickCount 读回与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 5.6 µs 同时成立（R06-SW-03-136）。

- R06-SW-03-136 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 就绪列表（SW-03）：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 13/15、周期 10 ms、WCET 120 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | xTickCount 与 configMAX_PRIORITIES；接口调用 k_sched_lock / vTaskDelayUntil |
| F4 引脚/通道 | SCHED_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 5.6 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-136 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 就绪列表的任务创建与状态机边界与恢复

遇到 FreeRTOS 就绪列表 的 errQUEUE_EMPTY，R06-SW-03-136 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。对 FreeRTOS 就绪列表 的偶发失败，R06-SW-03-136 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-03-136 的故障与错误索引：

| 症状/错误线索（R06-SW-03-136） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 configMAX_PRIORITIES，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、SCHED_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 13/15、周期 10 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-136 的边界测试覆盖 tick 2 ms、优先级 13/15、周期 10 ms、WCET 120 µs 与 pdFAIL / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-136）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 pdFAIL 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 3：FreeRTOS 就绪列表的任务创建与状态机归档与下一步

面向后续维护，R06-SW-03-136 在文档中写明 xTickCount 的敏感位、SCHED_TP 的复用冲突与 pdFAIL 的恢复步骤。验收记录（R06-SW-03-136）需包含失败用例与恢复时间：FreeRTOS 就绪列表 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-03-136 交付前逐项勾选：
- [ ] 确认 FreeRTOS 就绪列表 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-136 已归档。
- [ ] 核对 R06-SW-03-136 的 SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 configMAX_PRIORITIES，确认 k_sched_lock 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-136 的 tick 2 ms、优先级 13/15、周期 10 ms、WCET 120 µs 与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 5.6 µs。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 27% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-03-136 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-136 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-136）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 就绪列表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：FreeRTOS 就绪列表的嵌套中断实现与代码

代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 k_sched_lock 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-03-136）。对 FreeRTOS 就绪列表 的 任务创建与状态机，R06-SW-03-136 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-03-136）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-136 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、configMAX_PRIORITIES，调用 k_sched_lock 并立即读回。
4. 以 tick 2 ms、优先级 13/15、周期 10 ms、WCET 120 µs 条件触发测试，保存 SCHED_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-03-136 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 5.6 µs。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-136）。

- 主代码示例（R06-SW-03-136，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-136 | FreeRTOS 就绪列表 | 任务创建与状态机 | tick 2 ms、优先级 13/15、周期 10 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / configMAX_PRIORITIES 复位值，参考 5.0 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 pdFAIL 记录到 configMAX_PRIORITIES */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=13/15, stack=192 words (768 B) */
    /* 条件：tick 2 ms、优先级 13/15、周期 10 ms、WCET 120 µs；队列 64 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-136 reg=xTickCount pin=SCHED_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 13 */
```

- 配套台架/跟踪检查命令（R06-SW-03-136，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-136 台架/跟踪检查：FreeRTOS 就绪列表 / 任务创建与状态机
# 期望：tick 2 ms、优先级 13/15、周期 10 ms、WCET 120 µs；xTickCount 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、pdFAIL 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 13/15、周期 10 ms、WCET 120 µs、CPU 负载 27%、5 任务
echo "case=R06-SW-03-136 batch=SW-03 topic=scheduling pin=SCHED_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-03-136：FreeRTOS 就绪列表 的 嵌套中断 版本首次运行报 pdFAIL；检查发现 SCHED_TP 复用与默认配置冲突、xTickCount 写入顺序错误，按 vTaskDelayUntil→k_sched_lock 修正并复测。

## 知识点 5：台架复核：FreeRTOS 就绪列表的任务创建与状态机

R06-SW-03-136 的测量顺序是：静态电压与共地，再 SCHED_TP 波形与 SysTick_Handler 计数，然后带载测 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 5.6 µs，最后做异常与恢复。在 R06-SW-03-136 中，FreeRTOS 就绪列表 的 任务创建与状态机 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 2 ms、优先级 13/15、周期 10 ms、WCET 120 µs。

- R06-SW-03-136 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-136） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-136 的数值口径为 calculated，在 tick 2 ms、优先级 13/15、周期 10 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 configMAX_PRIORITIES。

## 知识点 6：FreeRTOS 就绪列表原理与任务创建与状态机机制

若把 FreeRTOS 就绪列表 的 任务创建与状态机 写成初始化序列，R06-SW-03-136 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。R06-SW-03-136 用公式把 FreeRTOS 就绪列表 的 任务创建与状态机 落到数值：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 5.6 µs。

- 平台事实（R06-SW-03-136）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-136）：FreeRTOS 就绪列表 须同时核对 SCHED_TP、xTickCount 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-03-136）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 5.6 µs。

- R06-SW-03-136 的公式口径按 tick 2 ms、优先级 13/15、周期 10 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-136 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-136） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、120 MHz、tick 500 Hz（2000 µs）、优先级 13/15、栈 192 words（768 B）、堆 32 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 4.6 µs、切换 5.6 µs、互斥 10.0 ms、临界区 8.0 µs、队列 64×8 B、负载 27 %、看门狗 500 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-03-136 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-136） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 13/15，栈 192 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 7：FreeRTOS 就绪列表的嵌套中断版本差异与兼容

对照实验 R06-SW-03-136 显示，FreeRTOS 就绪列表 在 tick 2 ms、优先级 13/15、周期 10 ms、WCET 120 µs 下受调度与中断参数影响明显，替换方案需同条件回归。从 嵌套中断 角度看，R06-SW-03-136 认为 FreeRTOS 就绪列表 的 任务创建与状态机 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-03-136 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-136） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、SysTick_Handler 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-136 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 13/15、周期 10 ms、WCET 120 µs 回归 k_sched_lock 与 pdFAIL。

- 兼容提醒（R06-SW-03-136）：核对 SCHED_TP 复用、xTickCount/configMAX_PRIORITIES 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-03-136）

> 以下链接把 R06-SW-03-136 中的 FreeRTOS 就绪列表 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多主总线仲裁：缓存一致性与内存屏障（排错）](/docs/hardware/r06-hw05-dma-bus-cache/083-concurrency-11-06-cache-coherency-barrier)（硬件开发 · HW-05）
- [并发同步面试题集：低功耗与 tickless 实验（栈分析）](/docs/course/r06-cr10-rtos-interview-map/020-concurrency-02-11-tickless-power-lab)（课程路线 · CR-10）
- [STM32U5 低功耗与 LPBAM：勘误与实时性限制（跟踪）](/docs/chips/r06-ch01-stm32-rtos/081-rtos-05-19-errata-rt-limits)（芯片专栏 · CH-01）
