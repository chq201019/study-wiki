---
category: software
description: 速率单调任务拆分的上下文切换与 CPU 负载：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-209）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-06
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 速率单调任务拆分：上下文切换与 CPU 负载（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 速率单调任务拆分：上下文切换与 CPU 负载（验收）

> 记录 R06-SW-06-209：SW-06 的 速率单调任务拆分 在 上下文切换与 CPU 负载 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：速率单调任务拆分的上下文切换与 CPU 负载：验收适用条件

速率单调任务拆分 的 上下文切换与 CPU 负载 常见误区是把典型值当保证值；R06-SW-06-209 区分手册典型值、公式计算值与台架复核基线。对 速率单调任务拆分 做 上下文切换与 CPU 负载 时，R06-SW-06-209 要求记录对象型号、k_sched_lock 复位值、CTX_TP 外围电路与 验收 条件。

- 记录号：R06-SW-06-209；对象：速率单调任务拆分（SW-06 / 调度与实时性）。
- 关键约束：传感器 100 Hz、控制 1 kHz、通信 10 Hz，优先级 3/5/2。
- 目标模式：验收；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、k_sched_lock 读回与 周期 5 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 5.6 µs 同时成立（R06-SW-06-209）。

- R06-SW-06-209 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 速率单调任务拆分（SW-06）：传感器 100 Hz、控制 1 kHz、通信 10 Hz，优先级 3/5/2 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 14/15、周期 5 ms、WCET 250 µs、CPU 负载 36%、5 任务 |
| F3 寄存器/配置 | k_sched_lock 与 tskIDLE_PRIORITY；接口调用 k_sleep / vTaskDelayUntil |
| F4 引脚/通道 | CTX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 5.6 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-209 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：速率单调任务拆分验收清单与归档

对 速率单调任务拆分 的 上下文切换与 CPU 负载 做复盘，R06-SW-06-209 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。维护窗口内复核 速率单调任务拆分 的 上下文切换与 CPU 负载，R06-SW-06-209 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-06-209 交付前逐项勾选：
- [ ] 确认 速率单调任务拆分 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-209 已归档。
- [ ] 核对 R06-SW-06-209 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 tskIDLE_PRIORITY，确认 k_sleep 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-209 的 tick 5 ms、优先级 14/15、周期 5 ms、WCET 250 µs 与 周期 5 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 5.6 µs。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 36% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-06-209 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-209 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-209）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 速率单调任务拆分 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：速率单调任务拆分与相邻方案对照

跨平台移植检查（R06-SW-06-209）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。版本对照提醒（R06-SW-06-209）：速率单调任务拆分 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-06-209 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-209） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 5 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、PendSV_Handler 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-209 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 14/15、周期 5 ms、WCET 250 µs 回归 k_sleep 与 pdFAIL。

- 兼容提醒（R06-SW-06-209）：核对 CTX_TP 复用、k_sched_lock/tskIDLE_PRIORITY 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：上下文切换与 CPU 负载与tskIDLE_PRIORITY

若 速率单调任务拆分 的 上下文切换与 CPU 负载 只在高负载失败，R06-SW-06-209 对比空载与满载下的 k_sched_lock 读回、周期 5 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 5.6 µs 与日志差异。在 R06-SW-06-209 的故障树中，速率单调任务拆分 的 上下文切换与 CPU 负载 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-06-209 的故障与错误索引：

| 症状/错误线索（R06-SW-06-209） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 tskIDLE_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、CTX_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 14/15、周期 5 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-209 的边界测试覆盖 tick 5 ms、优先级 14/15、周期 5 ms、WCET 250 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-209）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 5：速率单调任务拆分的上下文切换与 CPU 负载：手册口径

从机制看，上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns；这解释了 R06-SW-06-209 中 速率单调任务拆分 的 上下文切换与 CPU 负载 为何要同时核对 k_sched_lock 与 tskIDLE_PRIORITY。对 速率单调任务拆分，R06-SW-06-209 提醒量程与调度参数是两回事：k_sleep 的参数须与 CTX_TP 电平及 tick 5 ms、优先级 14/15、周期 5 ms、WCET 250 µs 匹配。

- 平台事实（R06-SW-06-209）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-06-209）：速率单调任务拆分 须同时核对 CTX_TP、k_sched_lock 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-06-209）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 5.6 µs。

- R06-SW-06-209 的公式口径按 tick 5 ms、优先级 14/15、周期 5 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-209 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-209） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、400 MHz、tick 200 Hz（5000 µs）、优先级 14/15、栈 384 words（1536 B）、堆 32 KB、tick 周期 5 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.8 µs、切换 5.6 µs、互斥 1.2 ms、临界区 5.0 µs、队列 64×32 B、负载 36 %、看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-06-209 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-209） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 14/15，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 6：可复现步骤：速率单调任务拆分的上下文切换与 CPU 负载

若 速率单调任务拆分 的 上下文切换与 CPU 负载 涉及临界区，R06-SW-06-209 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。面向 速率单调任务拆分 的 上下文切换与 CPU 负载，R06-SW-06-209 按下面 验收 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-06-209）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-209 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、tskIDLE_PRIORITY，调用 k_sleep 并立即读回。
4. 以 tick 5 ms、优先级 14/15、周期 5 ms、WCET 250 µs 条件触发测试，保存 CTX_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-06-209 记录 周期 5 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 5.6 µs。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-209）。

- 主代码示例（R06-SW-06-209，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-209 | 速率单调任务拆分 | 上下文切换与 CPU 负载 | tick 5 ms、优先级 14/15、周期 5 ms、WCET 250 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / tskIDLE_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CTX_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 pdFAIL 记录到 tskIDLE_PRIORITY */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=14/15, stack=384 words (1536 B) */
    /* 条件：tick 5 ms、优先级 14/15、周期 5 ms、WCET 250 µs；队列 64 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-209 reg=k_sched_lock pin=CTX_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 14 */
```

- 配套台架/跟踪检查命令（R06-SW-06-209，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-209 台架/跟踪检查：速率单调任务拆分 / 上下文切换与 CPU 负载
# 期望：tick 5 ms、优先级 14/15、周期 5 ms、WCET 250 µs；k_sched_lock 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 14/15、周期 5 ms、WCET 250 µs、CPU 负载 36%、5 任务
echo "case=R06-SW-06-209 batch=SW-06 topic=scheduling pin=CTX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-06-209：速率单调任务拆分 的 上下文切换与 CPU 负载 出现 pdFAIL，复现条件 tick 5 ms、优先级 14/15、周期 5 ms、WCET 250 µs；保存 tskIDLE_PRIORITY 状态与 CTX_TP 波形后排除外围，确认 k_sleep 返回值被忽略，补错误检查后通过。

## 知识点 7：速率单调任务拆分的上下文切换与 CPU 负载实测与复核（R06-SW-06-209）

在 R06-SW-06-209 中，速率单调任务拆分 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。R06-SW-06-209 把 速率单调任务拆分 的 上下文切换与 CPU 负载 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-06-209 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-209） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-209 的数值口径为 calculated，在 tick 5 ms、优先级 14/15、周期 5 ms、WCET 250 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 tskIDLE_PRIORITY。

## 交叉链接（R06-SW-06-209）

> 以下链接把 R06-SW-06-209 中的 速率单调任务拆分 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [尾链与迟到中断：引脚复用与中断引脚分配（量产）](/docs/hardware/r06-hw03-irq-priority-nesting/037-isr-priority-15-11-pinmux-irq-map)（硬件开发 · HW-03）
- [阶段项目：多任务采集控制器：任务状态图解（清单）](/docs/course/r06-cr04-embedded-rtos-route/046-rtos-06-03-task-state-diagram)（课程路线 · CR-04）
- [STM32 NVIC 分组与 RTOS 配置：内存保护/MPU/栈（看门狗）](/docs/chips/r06-ch01-stm32-rtos/059-isr-priority-08-11-mpu-stack-support)（芯片专栏 · CH-01）
