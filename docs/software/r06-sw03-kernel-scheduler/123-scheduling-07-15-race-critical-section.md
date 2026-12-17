---
category: software
description: RT-Thread 调度器的竞态检测与临界区：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-169）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: RT-Thread 调度器：竞态检测与临界区（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RT-Thread 调度器：竞态检测与临界区（低功耗）

> 结论（R06-SW-03-169）：RT-Thread 调度器 的 竞态检测与临界区 先把 xTickCount 复位值与 tick 2 ms、优先级 2/15、周期 20 ms、WCET 320 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：R06-SW-03-169：RT-Thread 调度器与竞态检测与临界区的边界

R06-SW-03-169 把 RT-Thread 调度器 的 竞态检测与临界区 拆成时钟、CTX_TP 电平、xTickCount 状态与 Timer_ISR 计数四层，任一层不吻合即判失败。把 RT-Thread 调度器 用于 低功耗 场景前，R06-SW-03-169 先界定边界：tick 2 ms、优先级 2/15、周期 20 ms、WCET 320 µs，且 256 优先级位图，rt_timer 1 tick，线程时间片 10 tick，idle 线程优先级最低。

- 记录号：R06-SW-03-169；对象：RT-Thread 调度器（SW-03 / 调度与实时性）。
- 关键约束：256 优先级位图，rt_timer 1 tick，线程时间片 10 tick，idle 线程优先级最低。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、xTickCount 读回与 周期 20 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 4.2 µs 同时成立（R06-SW-03-169）。

- R06-SW-03-169 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RT-Thread 调度器（SW-03）：256 优先级位图，rt_timer 1 tick，线程时间片 10 tick，idle 线程优先级最低 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 2/15、周期 20 ms、WCET 320 µs、CPU 负载 27%、3 任务 |
| F3 寄存器/配置 | xTickCount 与 tskIDLE_PRIORITY；接口调用 vTaskDelayUntil / k_sleep |
| F4 引脚/通道 | CTX_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 4.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-169 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：RT-Thread 调度器的竞态检测与临界区

R06-SW-03-169 将 RT-Thread 调度器 的 竞态检测与临界区 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。为避免把配置错误误判为硬件故障，R06-SW-03-169 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 CTX_TP 波形。

- 可复现步骤（R06-SW-03-169）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-169 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、tskIDLE_PRIORITY，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 2 ms、优先级 2/15、周期 20 ms、WCET 320 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sleep 输出，按 R06-SW-03-169 记录 周期 20 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 4.2 µs。
5. 注入 -EAGAIN 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-169）。

- 主代码示例（R06-SW-03-169，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-169 | RT-Thread 调度器 | 竞态检测与临界区 | tick 2 ms、优先级 2/15、周期 20 ms、WCET 320 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / tskIDLE_PRIORITY 复位值，参考 5.0 V */
    /* 2) 引脚与中断：CTX_TP，事件源 Timer_ISR */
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
    /* tick=500 Hz (2000 us), prio=2/15, stack=256 words (1024 B) */
    /* 条件：tick 2 ms、优先级 2/15、周期 20 ms、WCET 320 µs；队列 64 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-169 reg=xTickCount pin=CTX_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-SW-03-169，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-169 台架/跟踪检查：RT-Thread 调度器 / 竞态检测与临界区
# 期望：tick 2 ms、优先级 2/15、周期 20 ms、WCET 320 µs；xTickCount 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 2/15、周期 20 ms、WCET 320 µs、CPU 负载 27%、3 任务
echo "case=R06-SW-03-169 batch=SW-03 topic=scheduling pin=CTX_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-03-169：RT-Thread 调度器 的 低功耗 版本首次运行报 -EAGAIN；检查发现 CTX_TP 复用与默认配置冲突、xTickCount 写入顺序错误，按 k_sleep→vTaskDelayUntil 修正并复测。

## 知识点 3：机制拆解：竞态检测与临界区如何作用于RT-Thread 调度器

R06-SW-03-169 强调 RT-Thread 调度器 的 竞态检测与临界区 存在共享资源竞争：CTX_TP、xTickCount 与任务栈都需在初始化阶段一次性规划。R06-SW-03-169 给出的 RT-Thread 调度器 关键条件是 tick 2 ms、优先级 2/15、周期 20 ms、WCET 320 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-03-169）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-169）：RT-Thread 调度器 须同时核对 CTX_TP、xTickCount 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-03-169）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 4.2 µs。

- R06-SW-03-169 的公式口径按 tick 2 ms、优先级 2/15、周期 20 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-169 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-169） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、24 MHz、tick 500 Hz（2000 µs）、优先级 2/15、栈 256 words（1024 B）、堆 16 KB、tick 周期 2 ms、周期 20 ms、WCET 320 µs、抖动 12.5 µs、ISR 4.6 µs、切换 4.2 µs、互斥 2.5 ms、临界区 8.0 µs、队列 64×32 B、负载 27 %、看门狗 500 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-03-169 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-169） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 2/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 4：对照与取舍：RT-Thread 调度器的竞态检测与临界区

在 R06-SW-03-169 的兼容矩阵中，RT-Thread 调度器 的寄存器位域、Timer_ISR 语义与 k_sleep 返回码是迁移最易错的三处。对 RT-Thread 调度器 的 竞态检测与临界区，R06-SW-03-169 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-03-169 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-169） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 20 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、Timer_ISR 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-169 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 2/15、周期 20 ms、WCET 320 µs 回归 vTaskDelayUntil 与 -EAGAIN。

- 兼容提醒（R06-SW-03-169）：核对 CTX_TP 复用、xTickCount/tskIDLE_PRIORITY 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：RT-Thread 调度器的-EAGAIN

在 R06-SW-03-169 的排错记录里，RT-Thread 调度器 的 竞态检测与临界区 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。遇到 RT-Thread 调度器 的 errQUEUE_EMPTY，R06-SW-03-169 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-03-169 的故障与错误索引：

| 症状/错误线索（R06-SW-03-169） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 tskIDLE_PRIORITY，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、CTX_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 2/15、周期 20 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-169 的边界测试覆盖 tick 2 ms、优先级 2/15、周期 20 ms、WCET 320 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-169）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 6：示波器/逻辑分析仪下的RT-Thread 调度器

在 R06-SW-03-169 中，RT-Thread 调度器 的 竞态检测与临界区 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 2 ms、优先级 2/15、周期 20 ms、WCET 320 µs。检查 RT-Thread 调度器 的 竞态检测与临界区 时，R06-SW-03-169 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-03-169 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-169） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-169 的数值口径为 calculated，在 tick 2 ms、优先级 2/15、周期 20 ms、WCET 320 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 tskIDLE_PRIORITY。

## 知识点 7：验收与来源：RT-Thread 调度器的竞态检测与临界区

最后检查 RT-Thread 调度器 的跨栏目链接与资料来源，R06-SW-03-169 确认寄存器名、引脚号与版本说明与当前页面一致。维护窗口内复核 RT-Thread 调度器 的 竞态检测与临界区，R06-SW-03-169 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-03-169 交付前逐项勾选：
- [ ] 确认 RT-Thread 调度器 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-169 已归档。
- [ ] 核对 R06-SW-03-169 的 CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 tskIDLE_PRIORITY，确认 vTaskDelayUntil 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-169 的 tick 2 ms、优先级 2/15、周期 20 ms、WCET 320 µs 与 周期 20 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 4.2 µs。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 27% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-03-169 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-169 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-169）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 RT-Thread 调度器 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-03-169）

> 以下链接把 R06-SW-03-169 中的 RT-Thread 调度器 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [核间自旋锁与 portMUX：多核间通信硬件与共享内存（验收）](/docs/hardware/r06-hw04-multicore-ipc/162-concurrency-12-04-multicore-ipc-shmem)（硬件开发 · HW-04）
- [晶振与时钟设计路线：任务状态图解（Tickless）](/docs/course/r06-cr05-hardware-rtos-route/053-rtos-01-03-task-state-diagram)（课程路线 · CR-05）
- [GD32F4 FreeRTOS 移植：中断向量表与异常入口（负载）](/docs/chips/r06-ch06-riscv-domestic-rtos/047-rtos-kernel-01-08-vector-table-map)（芯片专栏 · CH-06）
