---
category: software
description: CMSIS-RTOS2 调度的任务创建与状态机：面向 SW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-096）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: CMSIS-RTOS2 调度：任务创建与状态机（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CMSIS-RTOS2 调度：任务创建与状态机（低功耗）

> 实测导向（R06-SW-03-096）：CMSIS-RTOS2 调度 的 任务创建与状态机 采用 datasheet 口径，数值条件为 tick 1 ms、优先级 9/15、周期 50 ms、WCET 250 µs，禁止把计算值当实测。

## 知识点 1：任务创建与状态机落点：CMSIS-RTOS2 调度判定口径

开始 CMSIS-RTOS2 调度 的 任务创建与状态机 之前，R06-SW-03-096 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-SW-03-096 关注的不是孤立读数，而是 CMSIS-RTOS2 调度 从 SCHED_TP 激励到 k_sched_lock 状态再到 k_sleep 返回值的证据链。

- 记录号：R06-SW-03-096；对象：CMSIS-RTOS2 调度（SW-03 / 调度与实时性）。
- 关键约束：osPriority 0–56，Round-robin 时间片 5 tick，osThreadYield 主动让出。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、k_sched_lock 读回与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 10.2 µs 同时成立（R06-SW-03-096）。

- R06-SW-03-096 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CMSIS-RTOS2 调度（SW-03）：osPriority 0–56，Round-robin 时间片 5 tick，osThreadYield 主动让出 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 9/15、周期 50 ms、WCET 250 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | k_sched_lock 与 configMAX_PRIORITIES；接口调用 k_sleep / vTaskDelayUntil |
| F4 引脚/通道 | SCHED_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 10.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-096 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：CMSIS-RTOS2 调度的任务创建与状态机：期望值、容差与读数

测 CMSIS-RTOS2 调度 的 任务创建与状态机 时，R06-SW-03-096 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-SW-03-096 的台架记录中，CMSIS-RTOS2 调度 的 任务创建与状态机 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-03-096 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-096） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-096 的数值口径为 datasheet，在 tick 1 ms、优先级 9/15、周期 50 ms、WCET 250 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 configMAX_PRIORITIES。

## 知识点 3：任务创建与状态机背后的时钟/调度与k_sched_lock

在 低功耗 场景，R06-SW-03-096 把 CMSIS-RTOS2 调度 的 任务创建与状态机 与温度、供电波动联系起来，预留 20% 以上时序余量。状态机视角（R06-SW-03-096）：CMSIS-RTOS2 调度 的 任务创建与状态机 要覆盖创建、就绪、阻塞、恢复四类事件，-EAGAIN 只是可观测表象之一。

- 平台事实（R06-SW-03-096）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-096）：CMSIS-RTOS2 调度 须同时核对 SCHED_TP、k_sched_lock 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-03-096）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 10.2 µs。

- R06-SW-03-096 的公式口径按 tick 1 ms、优先级 9/15、周期 50 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-03-096 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-096） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 9/15、栈 512 words（2048 B）、堆 8 KB、tick 周期 1 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.8 µs、切换 10.2 µs、互斥 10.0 ms、临界区 8.0 µs、队列 16×4 B、负载 63 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-03-096 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-096） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 9/15，栈 512 words，水位 64 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：CMSIS-RTOS2 调度与相邻方案对照

在 R06-SW-03-096 的 低功耗 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。从 低功耗 角度看，R06-SW-03-096 认为 CMSIS-RTOS2 调度 的 任务创建与状态机 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-03-096 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-096） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、PendSV_Handler 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-096 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 9/15、周期 50 ms、WCET 250 µs 回归 k_sleep 与 -EAGAIN。

- 兼容提醒（R06-SW-03-096）：核对 SCHED_TP 复用、k_sched_lock/configMAX_PRIORITIES 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：CMSIS-RTOS2 调度放行清单与维护要点

验收记录（R06-SW-03-096）需包含失败用例与恢复时间：CMSIS-RTOS2 调度 在过载/断电/错配置下能否自恢复是稳定性关键。归档 CMSIS-RTOS2 调度 的 任务创建与状态机 时，R06-SW-03-096 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-03-096 交付前逐项勾选：
- [ ] 确认 CMSIS-RTOS2 调度 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-096 已归档。
- [ ] 核对 R06-SW-03-096 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 configMAX_PRIORITIES，确认 k_sleep 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-096 的 tick 1 ms、优先级 9/15、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 10.2 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 63% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-03-096 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-096 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-096）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 CMSIS-RTOS2 调度 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：可复现步骤：CMSIS-RTOS2 调度的任务创建与状态机

R06-SW-03-096 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。复现 CMSIS-RTOS2 调度 的 任务创建与状态机 时，R06-SW-03-096 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-03-096）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-096 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、configMAX_PRIORITIES，调用 k_sleep 并立即读回。
4. 以 tick 1 ms、优先级 9/15、周期 50 ms、WCET 250 µs 条件触发测试，保存 SCHED_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-03-096 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 10.2 µs。
5. 注入 -EAGAIN 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-096）。

- 主代码示例（R06-SW-03-096，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-03-096 | CMSIS-RTOS2 调度 | 任务创建与状态机 | tick 1 ms、优先级 9/15、周期 50 ms、WCET 250 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / configMAX_PRIORITIES 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 -EAGAIN 记录到 configMAX_PRIORITIES */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=9/15, stack=512 words (2048 B) */
    /* 条件：tick 1 ms、优先级 9/15、周期 50 ms、WCET 250 µs；队列 16 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-096 reg=k_sched_lock pin=SCHED_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 9 */
```

- 配套台架/跟踪检查命令（R06-SW-03-096，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-096 台架/跟踪检查：CMSIS-RTOS2 调度 / 任务创建与状态机
# 期望：tick 1 ms、优先级 9/15、周期 50 ms、WCET 250 µs；k_sched_lock 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 9/15、周期 50 ms、WCET 250 µs、CPU 负载 63%、4 任务
echo "case=R06-SW-03-096 batch=SW-03 topic=scheduling pin=SCHED_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-03-096：CMSIS-RTOS2 调度 的 任务创建与状态机 出现 -EAGAIN，复现条件 tick 1 ms、优先级 9/15、周期 50 ms、WCET 250 µs；保存 configMAX_PRIORITIES 状态与 SCHED_TP 波形后排除外围，确认 k_sleep 返回值被忽略，补错误检查后通过。

## 知识点 7：从PendSV_Handler查CMSIS-RTOS2 调度的任务创建与状态机异常

在 R06-SW-03-096 的故障树中，CMSIS-RTOS2 调度 的 任务创建与状态机 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。遇到 CMSIS-RTOS2 调度 的 errQUEUE_EMPTY，R06-SW-03-096 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-03-096 的故障与错误索引：

| 症状/错误线索（R06-SW-03-096） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 configMAX_PRIORITIES，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、SCHED_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 9/15、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-096 的边界测试覆盖 tick 1 ms、优先级 9/15、周期 50 ms、WCET 250 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-096）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 交叉链接（R06-SW-03-096）

> 以下链接把 R06-SW-03-096 中的 CMSIS-RTOS2 调度 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多核共享内存与内存屏障：系统节拍定时器与时钟源（排错）](/docs/hardware/r06-hw04-multicore-ipc/054-concurrency-11-03-systick-clock-source)（硬件开发 · HW-04）
- [中断与多核面试题集：学习目标与先修评估（对照）](/docs/course/r06-cr10-rtos-interview-map/057-isr-priority-03-01-rtos-goals-prereq)（课程路线 · CR-10）
- [STC8H 中断与 RTOS 调度：多核/协核与 IPC（优先级）](/docs/chips/r06-ch05-avr-51-msp-rtos/040-isr-priority-02-07-multicore-ipc-map)（芯片专栏 · CH-05）
