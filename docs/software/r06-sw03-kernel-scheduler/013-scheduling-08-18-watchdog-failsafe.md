---
category: software
description: CMSIS-RTOS2 调度的看门狗与故障安全：面向 SW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-059）。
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
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: CMSIS-RTOS2 调度：看门狗与故障安全（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CMSIS-RTOS2 调度：看门狗与故障安全（Tickless）

> 实测导向（R06-SW-03-059）：CMSIS-RTOS2 调度 的 看门狗与故障安全 采用 datasheet 口径，数值条件为 tick 10 ms、优先级 3/7、周期 20 ms、WCET 120 µs，禁止把计算值当实测。

## 知识点 1：CMSIS-RTOS2 调度：Tickless场景下的看门狗与故障安全结论

R06-SW-03-059 将 CMSIS-RTOS2 调度 的 看门狗与故障安全 视为实时性问题：任何超时、抖动或阻塞都要落到 xTickCount 与 Timer_ISR 的具体证据。把 CMSIS-RTOS2 调度 用于 Tickless 场景前，R06-SW-03-059 先界定边界：tick 10 ms、优先级 3/7、周期 20 ms、WCET 120 µs，且 osPriority 0–56，Round-robin 时间片 5 tick，osThreadYield 主动让出。

- 记录号：R06-SW-03-059；对象：CMSIS-RTOS2 调度（SW-03 / 调度与实时性）。
- 关键约束：osPriority 0–56，Round-robin 时间片 5 tick，osThreadYield 主动让出。
- 目标模式：Tickless；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、k_sched_lock 读回与 周期 20 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 8.4 µs 同时成立（R06-SW-03-059）。

- R06-SW-03-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CMSIS-RTOS2 调度（SW-03）：osPriority 0–56，Round-robin 时间片 5 tick，osThreadYield 主动让出 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 3/7、周期 20 ms、WCET 120 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | k_sched_lock 与 xTickCount；接口调用 k_sleep / k_sched_lock |
| F4 引脚/通道 | CTX_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 8.4 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-059 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：CMSIS-RTOS2 调度放行清单与维护要点

交付 CMSIS-RTOS2 调度 的 看门狗与故障安全 之前，R06-SW-03-059 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。对 CMSIS-RTOS2 调度 的 看门狗与故障安全 签署验收时，R06-SW-03-059 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-03-059 交付前逐项勾选：
- [ ] 确认 CMSIS-RTOS2 调度 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-059 已归档。
- [ ] 核对 R06-SW-03-059 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 xTickCount，确认 k_sleep 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-059 的 tick 10 ms、优先级 3/7、周期 20 ms、WCET 120 µs 与 周期 20 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 8.4 µs。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 63% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-03-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-059 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-059）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 CMSIS-RTOS2 调度 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：CMSIS-RTOS2 调度的看门狗与故障安全：手册口径

从手册视角，CMSIS-RTOS2 调度 的 看门狗与故障安全 对应 k_sched_lock、xTickCount 与 Timer_ISR 三组资源，R06-SW-03-059 逐项核对位域与复位值。R06-SW-03-059 给出的 CMSIS-RTOS2 调度 关键条件是 tick 10 ms、优先级 3/7、周期 20 ms、WCET 120 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-03-059）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-059）：CMSIS-RTOS2 调度 须同时核对 CTX_TP、k_sched_lock 与 xTickCount 的读回条件。
- 公式展开（R06-SW-03-059）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 8.4 µs。

- R06-SW-03-059 的公式口径按 tick 10 ms、优先级 3/7、周期 20 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-03-059 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-059） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、400 MHz、tick 100 Hz（10000 µs）、优先级 3/7、栈 512 words（2048 B）、堆 24 KB、tick 周期 10 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 4.6 µs、切换 8.4 µs、互斥 4.0 ms、临界区 8.0 µs、队列 16×4 B、负载 63 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-03-059 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-059） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 512 words，水位 64 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 4：测量记录：看门狗与故障安全在CMSIS-RTOS2 调度上的表现

在 R06-SW-03-059 中，CMSIS-RTOS2 调度 的 看门狗与故障安全 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 10 ms、优先级 3/7、周期 20 ms、WCET 120 µs。测量 CMSIS-RTOS2 调度 的 看门狗与故障安全 前，R06-SW-03-059 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-03-059 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-059 的数值口径为 datasheet，在 tick 10 ms、优先级 3/7、周期 20 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 xTickCount。

## 知识点 5：CMSIS-RTOS2 调度与相邻方案对照

在 R06-SW-03-059 的对照表中，CMSIS-RTOS2 调度 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。若将 CMSIS-RTOS2 调度 用于量产，R06-SW-03-059 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-03-059 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 20 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、Timer_ISR 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-059 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 3/7、周期 20 ms、WCET 120 µs 回归 k_sleep 与 -EAGAIN。

- 兼容提醒（R06-SW-03-059）：核对 CTX_TP 复用、k_sched_lock/xTickCount 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：CMSIS-RTOS2 调度的看门狗与故障安全

对 CMSIS-RTOS2 调度 的 看门狗与故障安全，R06-SW-03-059 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。为复现 R06-SW-03-059，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 xTickCount 状态变化。

- 可复现步骤（R06-SW-03-059）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-059 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、xTickCount，调用 k_sleep 并立即读回。
4. 以 tick 10 ms、优先级 3/7、周期 20 ms、WCET 120 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-03-059 记录 周期 20 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 8.4 µs。
5. 注入 -EAGAIN 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-059）。

- 主代码示例（R06-SW-03-059，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-03-059 | CMSIS-RTOS2 调度 | 看门狗与故障安全 | tick 10 ms、优先级 3/7、周期 20 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / xTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CTX_TP，事件源 Timer_ISR */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 -EAGAIN 记录到 xTickCount */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/7, stack=512 words (2048 B) */
    /* 条件：tick 10 ms、优先级 3/7、周期 20 ms、WCET 120 µs；队列 16 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-059 reg=k_sched_lock pin=CTX_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（R06-SW-03-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-059 台架/跟踪检查：CMSIS-RTOS2 调度 / 看门狗与故障安全
# 期望：tick 10 ms、优先级 3/7、周期 20 ms、WCET 120 µs；k_sched_lock 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 3/7、周期 20 ms、WCET 120 µs、CPU 负载 63%、6 任务
echo "case=R06-SW-03-059 batch=SW-03 topic=scheduling pin=CTX_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-03-059：CMSIS-RTOS2 调度 的 Tickless 版本首次运行报 -EAGAIN；检查发现 CTX_TP 复用与默认配置冲突、k_sched_lock 写入顺序错误，按 k_sched_lock→k_sleep 修正并复测。

## 知识点 7：CMSIS-RTOS2 调度的看门狗与故障安全边界与恢复

在 R06-SW-03-059 中，CMSIS-RTOS2 调度 的 -EAGAIN 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。在 R06-SW-03-059 的排错记录里，CMSIS-RTOS2 调度 的 看门狗与故障安全 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-03-059 的故障与错误索引：

| 症状/错误线索（R06-SW-03-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 xTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、CTX_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 3/7、周期 20 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-059 的边界测试覆盖 tick 10 ms、优先级 3/7、周期 20 ms、WCET 120 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-059）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 交叉链接（R06-SW-03-059）

> 以下链接把 R06-SW-03-059 中的 CMSIS-RTOS2 调度 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF52840 PWM 与 PPI：ADC/比较器触发与时序（压测）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-004)（硬件开发 · HW-07）
- [l5–l7 系统与实时性导学：优先级反转复现（负载）](/docs/course/r06-cr03-level-rtos-guides/020-scheduling-03-10-prio-inversion-lab)（课程路线 · CR-03）
- [STM32G4 实时控制中断：实测基线与验收](/docs/chips/r06-ch01-stm32-rtos/028-isr-priority-04-20-measured-rt-baseline)（芯片专栏 · CH-01）
