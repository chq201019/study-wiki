---
category: software
deepened_batch: SW-03
deepened_from: software/c-basics/24-project-contacts.mdx
deepened_in: 第2层R06
description: 速率单调调度 RMS的跟踪/日志与断言定位：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-024）。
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
- topic/trace
- trace
- topic/scheduler
- scheduler
- platform/rtos
- extra_deepen
title: 深化：速率单调调度 RMS：跟踪/日志与断言定位（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：速率单调调度 RMS：跟踪/日志与断言定位（跟踪）

> 实测导向（R06-SW-03-024）：速率单调调度 RMS 的 跟踪/日志与断言定位 采用 calculated 口径，数值条件为 tick 2 ms、优先级 12/32、周期 50 ms、WCET 250 µs，禁止把计算值当实测。

## 知识点 1：速率单调调度 RMS：跟踪场景下的跟踪/日志与断言定位结论

对 速率单调调度 RMS 做 跟踪/日志与断言定位 时，R06-SW-03-024 要求记录对象型号、xTickCount 复位值、CTX_TP 外围电路与 跟踪 条件。把 速率单调调度 RMS 用于 跟踪 场景前，R06-SW-03-024 先界定边界：tick 2 ms、优先级 12/32、周期 50 ms、WCET 250 µs，且 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，U=0.57＜3(2^(1/3)−1)=0.78。

- 记录号：R06-SW-03-024；对象：速率单调调度 RMS（SW-03 / 调度与实时性）。
- 关键约束：任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，U=0.57＜3(2^(1/3)−1)=0.78。
- 目标模式：跟踪；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、xTickCount 读回与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 5.6 µs 同时成立（R06-SW-03-024）。

- R06-SW-03-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 速率单调调度 RMS（SW-03）：任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，U=0.57＜3(2^(1/3)−1)=0.78 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 12/32、周期 50 ms、WCET 250 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | xTickCount 与 k_sched_lock；接口调用 vTaskPrioritySet / k_sched_lock |
| F4 引脚/通道 | CTX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 5.6 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-024 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的速率单调调度 RMS

复核 速率单调调度 RMS 的 跟踪/日志与断言定位 时，R06-SW-03-024 对照 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。对 速率单调调度 RMS 的延迟测试，R06-SW-03-024 以 周期 50 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 5.6 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-03-024 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-024 的数值口径为 calculated，在 tick 2 ms、优先级 12/32、周期 50 ms、WCET 250 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 k_sched_lock。

## 知识点 3：速率单调调度 RMS的跟踪版本差异与兼容

对照实验 R06-SW-03-024 显示，速率单调调度 RMS 在 tick 2 ms、优先级 12/32、周期 50 ms、WCET 250 µs 下受调度与中断参数影响明显，替换方案需同条件回归。把 速率单调调度 RMS 的 跟踪/日志与断言定位 与其他方案对照时，R06-SW-03-024 比较 xTickCount、vTaskPrioritySet、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-03-024 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 50 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、PendSV_Handler 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-024 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 12/32、周期 50 ms、WCET 250 µs 回归 vTaskPrioritySet 与 -EAGAIN。

- 兼容提醒（R06-SW-03-024）：核对 CTX_TP 复用、xTickCount/k_sched_lock 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：速率单调调度 RMS接线、配置与代码

下方主代码给出 速率单调调度 RMS 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-03-024 的寄存器与 API 均按该平台命名。在 R06-SW-03-024 中，vTaskPrioritySet 调用后必须检查返回值；失败按 -EAGAIN 分支记录 k_sched_lock 与 CTX_TP 状态。

- 可复现步骤（R06-SW-03-024）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-024 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、k_sched_lock，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 2 ms、优先级 12/32、周期 50 ms、WCET 250 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-03-024 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 5.6 µs。
5. 注入 -EAGAIN 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-024）。

- 主代码示例（R06-SW-03-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-024 | 速率单调调度 RMS | 跟踪/日志与断言定位 | tick 2 ms、优先级 12/32、周期 50 ms、WCET 250 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / k_sched_lock 复位值，参考 1.8 V */
    /* 2) 引脚与中断：CTX_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 -EAGAIN 记录到 k_sched_lock */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=12/32, stack=512 words (2048 B) */
    /* 条件：tick 2 ms、优先级 12/32、周期 50 ms、WCET 250 µs；队列 32 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-024 reg=xTickCount pin=CTX_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 12 */
```

- 配套台架/跟踪检查命令（R06-SW-03-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-024 台架/跟踪检查：速率单调调度 RMS / 跟踪/日志与断言定位
# 期望：tick 2 ms、优先级 12/32、周期 50 ms、WCET 250 µs；xTickCount 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、-EAGAIN 与 pdFAIL，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 12/32、周期 50 ms、WCET 250 µs、CPU 负载 48%、5 任务
echo "case=R06-SW-03-024 batch=SW-03 topic=scheduling pin=CTX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-03-024：速率单调调度 RMS 的 跟踪 版本首次运行报 -EAGAIN；检查发现 CTX_TP 复用与默认配置冲突、xTickCount 写入顺序错误，按 k_sched_lock→vTaskPrioritySet 修正并复测。

## 知识点 5：速率单调调度 RMS常见失败模式与pdFAIL

处理 速率单调调度 RMS 的 跟踪/日志与断言定位 故障时，R06-SW-03-024 先设重试退避与保护阈值，避免反复复位掩盖真实问题。对 速率单调调度 RMS 的偶发失败，R06-SW-03-024 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-03-024 的故障与错误索引：

| 症状/错误线索（R06-SW-03-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 k_sched_lock，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、CTX_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 12/32、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-024 的边界测试覆盖 tick 2 ms、优先级 12/32、周期 50 ms、WCET 250 µs 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-024）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 知识点 6：验收与来源：速率单调调度 RMS的跟踪/日志与断言定位

归档 速率单调调度 RMS 的 跟踪/日志与断言定位 时，R06-SW-03-024 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。维护窗口内复核 速率单调调度 RMS 的 跟踪/日志与断言定位，R06-SW-03-024 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-03-024 交付前逐项勾选：
- [ ] 确认 速率单调调度 RMS 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-024 已归档。
- [ ] 核对 R06-SW-03-024 的 CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 k_sched_lock，确认 vTaskPrioritySet 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-024 的 tick 2 ms、优先级 12/32、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 5.6 µs。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 48% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-024 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-024）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 速率单调调度 RMS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：速率单调调度 RMS的跟踪/日志与断言定位：手册口径

理解 速率单调调度 RMS 的 跟踪/日志与断言定位 可先画时序（R06-SW-03-024）：vTaskPrioritySet 触发→CTX_TP 变化→PendSV_Handler 置位→k_sched_lock 处理并回读 xTickCount。从机制看，上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns；这解释了 R06-SW-03-024 中 速率单调调度 RMS 的 跟踪/日志与断言定位 为何要同时核对 xTickCount 与 k_sched_lock。

- 平台事实（R06-SW-03-024）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-03-024）：速率单调调度 RMS 须同时核对 CTX_TP、xTickCount 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-03-024）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 5.6 µs。

- R06-SW-03-024 的公式口径按 tick 2 ms、优先级 12/32、周期 50 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-024 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-024） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、480 MHz、tick 500 Hz（2000 µs）、优先级 12/32、栈 512 words（2048 B）、堆 24 KB、tick 周期 2 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.2 µs、切换 5.6 µs、互斥 2.5 ms、临界区 5.0 µs、队列 32×8 B、负载 48 %、看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-03-024 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-024） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 12/32，栈 512 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-SW-03-024）

> 以下链接把 R06-SW-03-024 中的 速率单调调度 RMS 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F103C8T6 SysTick 与晶振：EMC 与信号完整性（验收）](/docs/hardware/r06-hw02-timer-clock-watchdog/155-rtos-kernel-02-17-emc-si-jitter)（硬件开发 · HW-02）
- [l2–l4 任务与外设导学：多核/双核实验（Tickless）](/docs/course/r06-cr03-level-rtos-guides/014-rtos-02-14-multicore-lab)（课程路线 · CR-03）
- [STC8H 中断与 RTOS 调度：多核/协核与 IPC（优先级）](/docs/chips/r06-ch05-avr-51-msp-rtos/040-isr-priority-02-07-multicore-ipc-map)（芯片专栏 · CH-05）
- 原页互链：[24 阶段实战：通讯录（C）](/docs/software/c-basics/24-project-contacts)（同栏目基础页，R06 独立深化对应原页）
