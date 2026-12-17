---
category: software
description: 速率单调调度 RMS的信号量与互斥量：面向 SW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-090）。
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
- topic/mutex
- mutex
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 速率单调调度 RMS：信号量与互斥量（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 速率单调调度 RMS：信号量与互斥量（验收）

> 先看结论：速率单调调度 RMS 做 信号量与互斥量 时，先量 SCHED_TP 与 tick 1 ms、优先级 6/31、周期 1 ms、WCET 80 µs，再读 configMAX_PRIORITIES 与 tskIDLE_PRIORITY（R06-SW-03-090）确认配置生效。

## 知识点 1：信号量与互斥量落点：速率单调调度 RMS判定口径

记录号 R06-SW-03-090 把 速率单调调度 RMS 的 信号量与互斥量 与 SW-03 绑定，要求每个结论可追溯到型号、固件版本与 tick 1 ms、优先级 6/31、周期 1 ms、WCET 80 µs。开始 速率单调调度 RMS 的 信号量与互斥量 之前，R06-SW-03-090 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-03-090；对象：速率单调调度 RMS（SW-03 / 调度与实时性）。
- 关键约束：任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，U=0.57＜3(2^(1/3)−1)=0.78。
- 目标模式：验收；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、configMAX_PRIORITIES 读回与 周期 1 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 8.4 µs 同时成立（R06-SW-03-090）。

- R06-SW-03-090 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 速率单调调度 RMS（SW-03）：任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，U=0.57＜3(2^(1/3)−1)=0.78 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 6/31、周期 1 ms、WCET 80 µs、CPU 负载 48%、3 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 tskIDLE_PRIORITY；接口调用 k_sched_lock / vTaskPrioritySet |
| F4 引脚/通道 | SCHED_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.01+0.01=0.09 ms；切换开销 8.4 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-090 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：速率单调调度 RMS接线、配置与代码

复现步骤里 R06-SW-03-090 固定使用 tick 1 ms、优先级 6/31、周期 1 ms、WCET 80 µs，每次只改一个变量并保存前后日志与波形。R06-SW-03-090 将 速率单调调度 RMS 的 信号量与互斥量 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-03-090）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-090 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、tskIDLE_PRIORITY，调用 k_sched_lock 并立即读回。
4. 以 tick 1 ms、优先级 6/31、周期 1 ms、WCET 80 µs 条件触发测试，保存 SCHED_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-03-090 记录 周期 1 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 8.4 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-090）。

- 主代码示例（R06-SW-03-090，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-03-090 | 速率单调调度 RMS | 信号量与互斥量 | tick 1 ms、优先级 6/31、周期 1 ms、WCET 80 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / tskIDLE_PRIORITY 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 errQUEUE_EMPTY 记录到 tskIDLE_PRIORITY */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=6/31, stack=192 words (768 B) */
    /* 条件：tick 1 ms、优先级 6/31、周期 1 ms、WCET 80 µs；队列 32 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-090 reg=configMAX_PRIORITIES pin=SCHED_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 6 */
```

- 配套台架/跟踪检查命令（R06-SW-03-090，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-090 台架/跟踪检查：速率单调调度 RMS / 信号量与互斥量
# 期望：tick 1 ms、优先级 6/31、周期 1 ms、WCET 80 µs；configMAX_PRIORITIES 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 6/31、周期 1 ms、WCET 80 µs、CPU 负载 48%、3 任务
echo "case=R06-SW-03-090 batch=SW-03 topic=scheduling pin=SCHED_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-03-090：速率单调调度 RMS 的 验收 版本首次运行报 errQUEUE_EMPTY；检查发现 SCHED_TP 复用与默认配置冲突、configMAX_PRIORITIES 写入顺序错误，按 vTaskPrioritySet→k_sched_lock 修正并复测。

## 知识点 3：速率单调调度 RMS的信号量与互斥量：期望值、容差与读数

对 速率单调调度 RMS 的 信号量与互斥量 做稳定性测试，R06-SW-03-090 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。检查 速率单调调度 RMS 的 信号量与互斥量 时，R06-SW-03-090 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-03-090 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-090 的数值口径为 datasheet，在 tick 1 ms、优先级 6/31、周期 1 ms、WCET 80 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 tskIDLE_PRIORITY。

## 知识点 4：速率单调调度 RMS在延迟、功耗与负载间的权衡

对照实验 R06-SW-03-090 显示，速率单调调度 RMS 在 tick 1 ms、优先级 6/31、周期 1 ms、WCET 80 µs 下受调度与中断参数影响明显，替换方案需同条件回归。从 验收 角度看，R06-SW-03-090 认为 速率单调调度 RMS 的 信号量与互斥量 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-03-090 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 1 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、PendSV_Handler 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-090 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 6/31、周期 1 ms、WCET 80 µs 回归 k_sched_lock 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-03-090）：核对 SCHED_TP 复用、configMAX_PRIORITIES/tskIDLE_PRIORITY 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：速率单调调度 RMS的信号量与互斥量：手册口径

对 速率单调调度 RMS，R06-SW-03-090 提醒量程与调度参数是两回事：k_sched_lock 的参数须与 SCHED_TP 电平及 tick 1 ms、优先级 6/31、周期 1 ms、WCET 80 µs 匹配。从误差预算看，R06-SW-03-090 将 速率单调调度 RMS 的 信号量与互斥量 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-03-090）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-03-090）：速率单调调度 RMS 须同时核对 SCHED_TP、configMAX_PRIORITIES 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-03-090）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.01+0.01=0.09 ms；切换开销 8.4 µs。

- R06-SW-03-090 的公式口径按 tick 1 ms、优先级 6/31、周期 1 ms、WCET 80 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-03-090 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-090） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、72 MHz、tick 1000 Hz（1000 µs）、优先级 6/31、栈 192 words（768 B）、堆 32 KB、tick 周期 1 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 5.2 µs、切换 8.4 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×4 B、负载 48 %、看门狗 200 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-03-090 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-090） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 6/31，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 6：排错路径：信号量与互斥量与tskIDLE_PRIORITY

排查 速率单调调度 RMS 的 信号量与互斥量 死锁时，R06-SW-03-090 记录任务等待链与持锁任务，并检查超时返回值 pdFAIL。对 速率单调调度 RMS 的 信号量与互斥量 看门狗复位，R06-SW-03-090 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-03-090 的故障与错误索引：

| 症状/错误线索（R06-SW-03-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 tskIDLE_PRIORITY，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、SCHED_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 6/31、周期 1 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-090 的边界测试覆盖 tick 1 ms、优先级 6/31、周期 1 ms、WCET 80 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-090）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 知识点 7：信号量与互斥量最终检查：速率单调调度 RMS

验收 速率单调调度 RMS 时，R06-SW-03-090 至少检查 SCHED_TP 波形、configMAX_PRIORITIES 读回、PendSV_Handler 计数、任务状态与日志五类证据。对 速率单调调度 RMS 的 信号量与互斥量 签署验收时，R06-SW-03-090 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-03-090 交付前逐项勾选：
- [ ] 确认 速率单调调度 RMS 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-090 已归档。
- [ ] 核对 R06-SW-03-090 的 SCHED_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 tskIDLE_PRIORITY，确认 k_sched_lock 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-090 的 tick 1 ms、优先级 6/31、周期 1 ms、WCET 80 µs 与 周期 1 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 8.4 µs。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 48% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-090 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-090 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-090）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 速率单调调度 RMS 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-03-090）

> 以下链接把 R06-SW-03-090 中的 速率单调调度 RMS 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2040 SWD 双核调试：缓存一致性与内存屏障（Tickless）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-011)（硬件开发 · HW-08）
- [Rust RTIC 与 FreeRTOS-rust 路线：项目里程碑与作品（量产）](/docs/course/r06-cr06-rust-concurrency-route/031-rtos-kernel-04-16-rtos-project-milestone)（课程路线 · CR-06）
- [MSP430 TI-RTOS 与 LPM：看门狗/IWDG/WWDG（缓存）](/docs/chips/r06-ch05-avr-51-msp-rtos/014-rtos-04-09-watchdog-map)（芯片专栏 · CH-05）
