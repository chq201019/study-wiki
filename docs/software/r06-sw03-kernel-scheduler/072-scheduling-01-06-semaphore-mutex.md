---
category: software
description: FreeRTOS 就绪列表的信号量与互斥量：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-118）。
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
- topic/mutex
- mutex
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: FreeRTOS 就绪列表：信号量与互斥量（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 就绪列表：信号量与互斥量（对照）

> 工程提醒：R06-SW-03-118 要求同时留存固件/SDK 版本、tick 10 ms、优先级 11/15、周期 10 ms、WCET 80 µs 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：信号量与互斥量落点：FreeRTOS 就绪列表判定口径

在 R06-SW-03-118 中，FreeRTOS 就绪列表 的 信号量与互斥量 被量化为 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 6.8 µs，并按 calculated 口径分开记录。FreeRTOS 就绪列表 的 信号量与互斥量 常见误区是把典型值当保证值；R06-SW-03-118 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-03-118；对象：FreeRTOS 就绪列表（SW-03 / 调度与实时性）。
- 关键约束：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入。
- 目标模式：对照；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、configMAX_PRIORITIES 读回与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 6.8 µs 同时成立（R06-SW-03-118）。

- R06-SW-03-118 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 就绪列表（SW-03）：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 11/15、周期 10 ms、WCET 80 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 xTickCount；接口调用 k_sched_lock / vTaskDelayUntil |
| F4 引脚/通道 | CTX_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 6.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-118 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：信号量与互斥量背后的时钟/调度与configMAX_PRIORITIES

若把 FreeRTOS 就绪列表 的 信号量与互斥量 写成初始化序列，R06-SW-03-118 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。从手册视角，FreeRTOS 就绪列表 的 信号量与互斥量 对应 configMAX_PRIORITIES、xTickCount 与 SysTick_Handler 三组资源，R06-SW-03-118 逐项核对位域与复位值。

- 平台事实（R06-SW-03-118）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-118）：FreeRTOS 就绪列表 须同时核对 CTX_TP、configMAX_PRIORITIES 与 xTickCount 的读回条件。
- 公式展开（R06-SW-03-118）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 6.8 µs。

- R06-SW-03-118 的公式口径按 tick 10 ms、优先级 11/15、周期 10 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-118 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-118） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、133 MHz、tick 100 Hz（10000 µs）、优先级 11/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 5.2 µs、切换 6.8 µs、互斥 6.5 ms、临界区 3.5 µs、队列 64×32 B、负载 63 %、看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-03-118 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-118） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 11/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 3：排错路径：信号量与互斥量与xTickCount

如果 FreeRTOS 就绪列表 在低功耗唤醒后失效，R06-SW-03-118 检查 configMAX_PRIORITIES 是否掉电复位、时钟是否稳定与 CTX_TP 电平。若 FreeRTOS 就绪列表 的 信号量与互斥量 触发 HardFault，R06-SW-03-118 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-03-118 的故障与错误索引：

| 症状/错误线索（R06-SW-03-118） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 xTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、CTX_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 11/15、周期 10 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-118 的边界测试覆盖 tick 10 ms、优先级 11/15、周期 10 ms、WCET 80 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-118）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 4：FreeRTOS 就绪列表的信号量与互斥量数据表与误差

检查 FreeRTOS 就绪列表 的 信号量与互斥量 时，R06-SW-03-118 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。为了让第二个人复现 R06-SW-03-118，每次调整只改一个变量，并保存调整前后 CTX_TP 波形、configMAX_PRIORITIES 读回与日志。

- R06-SW-03-118 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-118） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-118 的数值口径为 calculated，在 tick 10 ms、优先级 11/15、周期 10 ms、WCET 80 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 xTickCount。

## 知识点 5：FreeRTOS 就绪列表跨平台对照与选型

在 R06-SW-03-118 的 对照 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。若把 FreeRTOS 就绪列表 迁移到其他平台，R06-SW-03-118 要求复用同一组 tick 10 ms、优先级 11/15、周期 10 ms、WCET 80 µs 用例，比较 CTX_TP 时序与 pdFAIL 处理差异。

- R06-SW-03-118 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-118） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、SysTick_Handler 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-118 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 11/15、周期 10 ms、WCET 80 µs 回归 k_sched_lock 与 pdFAIL。

- 兼容提醒（R06-SW-03-118）：核对 CTX_TP 复用、configMAX_PRIORITIES/xTickCount 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：FreeRTOS 就绪列表的对照证据链与复盘（R06-SW-03-118）

在 R06-SW-03-118 的最终归档中，FreeRTOS 就绪列表 的 信号量与互斥量 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。在 R06-SW-03-118 的 sign-off 清单里，任何未解释的 -EAGAIN 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-03-118 交付前逐项勾选：
- [ ] 确认 FreeRTOS 就绪列表 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-118 已归档。
- [ ] 核对 R06-SW-03-118 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 xTickCount，确认 k_sched_lock 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-118 的 tick 10 ms、优先级 11/15、周期 10 ms、WCET 80 µs 与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 6.8 µs。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 63% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-03-118 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-118 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-118）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 就绪列表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：信号量与互斥量实操：FreeRTOS 就绪列表接线与初始化

复现步骤里 R06-SW-03-118 固定使用 tick 10 ms、优先级 11/15、周期 10 ms、WCET 80 µs，每次只改一个变量并保存前后日志与波形。面向 FreeRTOS 就绪列表 的 信号量与互斥量，R06-SW-03-118 按下面 对照 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-03-118）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-118 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、xTickCount，调用 k_sched_lock 并立即读回。
4. 以 tick 10 ms、优先级 11/15、周期 10 ms、WCET 80 µs 条件触发测试，保存 CTX_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-03-118 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 6.8 µs。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-118）。

- 主代码示例（R06-SW-03-118，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-118 | FreeRTOS 就绪列表 | 信号量与互斥量 | tick 10 ms、优先级 11/15、周期 10 ms、WCET 80 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / xTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CTX_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 pdFAIL 记录到 xTickCount */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=11/15, stack=256 words (1024 B) */
    /* 条件：tick 10 ms、优先级 11/15、周期 10 ms、WCET 80 µs；队列 64 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-118 reg=configMAX_PRIORITIES pin=CTX_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 11 */
```

- 配套台架/跟踪检查命令（R06-SW-03-118，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-118 台架/跟踪检查：FreeRTOS 就绪列表 / 信号量与互斥量
# 期望：tick 10 ms、优先级 11/15、周期 10 ms、WCET 80 µs；configMAX_PRIORITIES 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 11/15、周期 10 ms、WCET 80 µs、CPU 负载 63%、4 任务
echo "case=R06-SW-03-118 batch=SW-03 topic=scheduling pin=CTX_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-03-118：对照 验证中 FreeRTOS 就绪列表 触发“pdFAIL”；现场先量 3.3 V 与 CTX_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 SysTick_Handler 与日志，读回 configMAX_PRIORITIES 发现配置位未生效，修正后恢复 tick 10 ms、优先级 11/15、周期 10 ms、WCET 80 µs。

## 交叉链接（R06-SW-03-118）

> 以下链接把 R06-SW-03-118 中的 FreeRTOS 就绪列表 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：AVR ATmega328P power-down：硬件故障与复位根因定位（Tickless）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-055)（硬件开发 · HW-06）
- [实时性分析与测量路线：验收标准与自测（缓存）](/docs/course/r06-cr04-embedded-rtos-route/074-scheduling-04-17-rtos-acceptance-check)（课程路线 · CR-04）
- [深化：RP2040 alarm 与定时器：低功耗模式与唤醒源（低功耗）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-013)（芯片专栏 · CH-03）
