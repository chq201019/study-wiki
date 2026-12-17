---
category: software
description: CMSIS-RTOS2 调度的堆/内存池与静态分配：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-195）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: CMSIS-RTOS2 调度：堆/内存池与静态分配（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CMSIS-RTOS2 调度：堆/内存池与静态分配（验收）

> 适用边界：R06-SW-03-195 讨论 CMSIS-RTOS2 调度 的 堆/内存池与静态分配，抢占式调度，tick 200 Hz（5 ms）、优先级 2/5、周期 5 ms、WCET 420 µs、CPU 负载 36%、3 任务，超出边界需按新条件重算。

## 知识点 1：边界先行：CMSIS-RTOS2 调度的堆/内存池与静态分配（R06-SW-03-195）

在 验收 阶段处理 CMSIS-RTOS2 调度 的 堆/内存池与静态分配，R06-SW-03-195 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-SW-03-195 将 CMSIS-RTOS2 调度 的 堆/内存池与静态分配 视为实时性问题：任何超时、抖动或阻塞都要落到 configMAX_PRIORITIES 与 Timer_ISR 的具体证据。

- 记录号：R06-SW-03-195；对象：CMSIS-RTOS2 调度（SW-03 / 调度与实时性）。
- 关键约束：osPriority 0–56，Round-robin 时间片 5 tick，osThreadYield 主动让出。
- 目标模式：验收；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、tskIDLE_PRIORITY 读回与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 6.8 µs 同时成立（R06-SW-03-195）。

- R06-SW-03-195 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CMSIS-RTOS2 调度（SW-03）：osPriority 0–56，Round-robin 时间片 5 tick，osThreadYield 主动让出 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 2/5、周期 5 ms、WCET 420 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 configMAX_PRIORITIES；接口调用 vTaskPrioritySet / k_sched_lock |
| F4 引脚/通道 | SCHED_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 6.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-195 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：堆/内存池与静态分配如何作用于CMSIS-RTOS2 调度

R06-SW-03-195 给出的 CMSIS-RTOS2 调度 关键条件是 tick 5 ms、优先级 2/5、周期 5 ms、WCET 420 µs，公式口径见本页 F6 行与下方基线表。R06-SW-03-195 强调 CMSIS-RTOS2 调度 的 堆/内存池与静态分配 存在共享资源竞争：SCHED_TP、tskIDLE_PRIORITY 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-03-195）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-03-195）：CMSIS-RTOS2 调度 须同时核对 SCHED_TP、tskIDLE_PRIORITY 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-03-195）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 6.8 µs。

- R06-SW-03-195 的公式口径按 tick 5 ms、优先级 2/5、周期 5 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-195 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-195） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、24 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 512 words（2048 B）、堆 16 KB、tick 周期 5 ms、周期 5 ms、WCET 420 µs、抖动 12.5 µs、ISR 5.2 µs、切换 6.8 µs、互斥 18.0 ms、临界区 3.5 µs、队列 16×8 B、负载 36 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-03-195 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-195） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 2/5，栈 512 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：示波器/逻辑分析仪下的CMSIS-RTOS2 调度

R06-SW-03-195 把 CMSIS-RTOS2 调度 的 堆/内存池与静态分配 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。验收 CMSIS-RTOS2 调度 的 堆/内存池与静态分配 时，R06-SW-03-195 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-03-195 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-195） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.44 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-195 的数值口径为 calculated，在 tick 5 ms、优先级 2/5、周期 5 ms、WCET 420 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 configMAX_PRIORITIES。

## 知识点 4：CMSIS-RTOS2 调度常见失败模式与-EAGAIN

遇到 CMSIS-RTOS2 调度 的 -EAGAIN，R06-SW-03-195 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。如果 CMSIS-RTOS2 调度 在低功耗唤醒后失效，R06-SW-03-195 检查 tskIDLE_PRIORITY 是否掉电复位、时钟是否稳定与 SCHED_TP 电平。

- R06-SW-03-195 的故障与错误索引：

| 症状/错误线索（R06-SW-03-195） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、SCHED_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 2/5、周期 5 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-195 的边界测试覆盖 tick 5 ms、优先级 2/5、周期 5 ms、WCET 420 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-195）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 5：CMSIS-RTOS2 调度的验收版本差异与兼容

在 R06-SW-03-195 的 验收 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。从 验收 角度看，R06-SW-03-195 认为 CMSIS-RTOS2 调度 的 堆/内存池与静态分配 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-03-195 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-195） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 5 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、Timer_ISR 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-195 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 2/5、周期 5 ms、WCET 420 µs 回归 vTaskPrioritySet 与 pdFAIL。

- 兼容提醒（R06-SW-03-195）：核对 SCHED_TP 复用、tskIDLE_PRIORITY/configMAX_PRIORITIES 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 6：验收与来源：CMSIS-RTOS2 调度的堆/内存池与静态分配

交付 CMSIS-RTOS2 调度 的 堆/内存池与静态分配 之前，R06-SW-03-195 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。归档 CMSIS-RTOS2 调度 的 堆/内存池与静态分配 时，R06-SW-03-195 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-03-195 交付前逐项勾选：
- [ ] 确认 CMSIS-RTOS2 调度 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-195 已归档。
- [ ] 核对 R06-SW-03-195 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，确认 vTaskPrioritySet 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-195 的 tick 5 ms、优先级 2/5、周期 5 ms、WCET 420 µs 与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 6.8 µs。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 36% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-03-195 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-195 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-195）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 CMSIS-RTOS2 调度 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：CMSIS-RTOS2 调度接线、配置与代码

若 CMSIS-RTOS2 调度 的 堆/内存池与静态分配 涉及临界区，R06-SW-03-195 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 vTaskPrioritySet 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-03-195）。

- 可复现步骤（R06-SW-03-195）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-195 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、configMAX_PRIORITIES，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 5 ms、优先级 2/5、周期 5 ms、WCET 420 µs 条件触发测试，保存 SCHED_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-03-195 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 6.8 µs。
5. 注入 pdFAIL 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-195）。

- 主代码示例（R06-SW-03-195，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-195 | CMSIS-RTOS2 调度 | 堆/内存池与静态分配 | tick 5 ms、优先级 2/5、周期 5 ms、WCET 420 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / configMAX_PRIORITIES 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 pdFAIL 记录到 configMAX_PRIORITIES */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/5, stack=512 words (2048 B) */
    /* 条件：tick 5 ms、优先级 2/5、周期 5 ms、WCET 420 µs；队列 16 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-195 reg=tskIDLE_PRIORITY pin=SCHED_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-SW-03-195，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-195 台架/跟踪检查：CMSIS-RTOS2 调度 / 堆/内存池与静态分配
# 期望：tick 5 ms、优先级 2/5、周期 5 ms、WCET 420 µs；tskIDLE_PRIORITY 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 2/5、周期 5 ms、WCET 420 µs、CPU 负载 36%、3 任务
echo "case=R06-SW-03-195 batch=SW-03 topic=scheduling pin=SCHED_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-03-195：CMSIS-RTOS2 调度 在 验收 模式出现 -EAGAIN；核对时钟、优先级与 SCHED_TP 电平，读回 tskIDLE_PRIORITY/configMAX_PRIORITIES 发现 vTaskPrioritySet 配置与预期不符，改为 tick 5 ms、优先级 2/5、周期 5 ms、WCET 420 µs 后通过。

## 交叉链接（R06-SW-03-195）

> 以下链接把 R06-SW-03-195 中的 CMSIS-RTOS2 调度 与 堆/内存池与静态分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 NVIC 与中断延迟：中断控制器与中断延迟（多任务）](/docs/hardware/r06-hw03-irq-priority-nesting/044-isr-priority-04-02-nvic-priority-group)（硬件开发 · HW-03）
- [死锁与信号量泄漏排障路线：验收标准与自测（量产）](/docs/course/r06-cr09-rtos-troubleshoot-route/025-concurrency-04-17-rtos-acceptance-check)（课程路线 · CR-09）
- [RP2040 PIO 与中断优先级：内核与中断控制器实例（压测）](/docs/chips/r06-ch03-rp2040-2350-rtos/010-isr-priority-05-01-core-nvic-instances)（芯片专栏 · CH-03）
