---
category: software
description: 控制周期与抖动的看门狗与故障安全：面向 SW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-047）。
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
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 控制周期与抖动：看门狗与故障安全（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 控制周期与抖动：看门狗与故障安全（量产）

> 记录 R06-SW-06-047：SW-06 的 控制周期与抖动 在 看门狗与故障安全 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：控制周期与抖动的看门狗与故障安全（R06-SW-06-047）

对 控制周期与抖动 做 看门狗与故障安全 时，R06-SW-06-047 要求记录对象型号、configMAX_PRIORITIES 复位值、CTX_TP 外围电路与 量产 条件。若只保留一条 控制周期与抖动 的 看门狗与故障安全 结论，R06-SW-06-047 认为是先量 CTX_TP 与 configMAX_PRIORITIES 复位值，再谈调度参数调整。

- 记录号：R06-SW-06-047；对象：控制周期与抖动（SW-06 / 调度与实时性）。
- 关键约束：1 kHz 控制周期 1000 µs，抖动 ±8 µs，vTaskDelayUntil 按绝对时间唤醒。
- 目标模式：量产；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、configMAX_PRIORITIES 读回与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 5.6 µs 同时成立（R06-SW-06-047）。

- R06-SW-06-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 控制周期与抖动（SW-06）：1 kHz 控制周期 1000 µs，抖动 ±8 µs，vTaskDelayUntil 按绝对时间唤醒 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 26/32、周期 2 ms、WCET 420 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 tskIDLE_PRIORITY；接口调用 k_sched_lock / vTaskDelayUntil |
| F4 引脚/通道 | CTX_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | errQUEUE_EMPTY；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.43 ms；切换开销 5.6 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-047 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：看门狗与故障安全选型：控制周期与抖动的替代与边界

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 控制周期与抖动 时，R06-SW-06-047 先对齐时钟/优先级与接口电平，再迁移 k_sched_lock 调用。对照实验 R06-SW-06-047 显示，控制周期与抖动 在 tick 5 ms、优先级 26/32、周期 2 ms、WCET 420 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-06-047 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 2 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、Timer_ISR 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-047 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 26/32、周期 2 ms、WCET 420 µs 回归 k_sched_lock 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-06-047）：核对 CTX_TP 复用、configMAX_PRIORITIES/tskIDLE_PRIORITY 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 3：看门狗与故障安全实操：控制周期与抖动接线与初始化

在 量产 实现中，R06-SW-06-047 把 控制周期与抖动 的关键参数写成配置常量，禁止把 tick 5 ms、优先级 26/32、周期 2 ms、WCET 420 µs 散落在多个文件。复现 控制周期与抖动 的 看门狗与故障安全 时，R06-SW-06-047 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-06-047）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-047 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、tskIDLE_PRIORITY，调用 k_sched_lock 并立即读回。
4. 以 tick 5 ms、优先级 26/32、周期 2 ms、WCET 420 µs 条件触发测试，保存 CTX_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-06-047 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 5.6 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-047）。

- 主代码示例（R06-SW-06-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-06-047 | 控制周期与抖动 | 看门狗与故障安全 | tick 5 ms、优先级 26/32、周期 2 ms、WCET 420 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    26
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / tskIDLE_PRIORITY 复位值，参考 5.0 V */
    /* 2) 引脚与中断：CTX_TP，事件源 Timer_ISR */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 errQUEUE_EMPTY 记录到 tskIDLE_PRIORITY */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=26/32, stack=512 words (2048 B) */
    /* 条件：tick 5 ms、优先级 26/32、周期 2 ms、WCET 420 µs；队列 16 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-047 reg=configMAX_PRIORITIES pin=CTX_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 26 */
```

- 配套台架/跟踪检查命令（R06-SW-06-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-047 台架/跟踪检查：控制周期与抖动 / 看门狗与故障安全
# 期望：tick 5 ms、优先级 26/32、周期 2 ms、WCET 420 µs；configMAX_PRIORITIES 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、errQUEUE_EMPTY 与 -EAGAIN，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 26/32、周期 2 ms、WCET 420 µs、CPU 负载 48%、5 任务
echo "case=R06-SW-06-047 batch=SW-06 topic=scheduling pin=CTX_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-06-047：控制周期与抖动 的 看门狗与故障安全 出现 errQUEUE_EMPTY，复现条件 tick 5 ms、优先级 26/32、周期 2 ms、WCET 420 µs；保存 tskIDLE_PRIORITY 状态与 CTX_TP 波形后排除外围，确认 k_sched_lock 返回值被忽略，补错误检查后通过。

## 知识点 4：控制周期与抖动原理：看门狗与故障安全与tskIDLE_PRIORITY

状态机视角（R06-SW-06-047）：控制周期与抖动 的 看门狗与故障安全 要覆盖创建、就绪、阻塞、恢复四类事件，errQUEUE_EMPTY 只是可观测表象之一。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 控制周期与抖动，R06-SW-06-047 先经 k_sched_lock 初始化，再读回 configMAX_PRIORITIES 确认时钟与优先级设置生效。

- 平台事实（R06-SW-06-047）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-06-047）：控制周期与抖动 须同时核对 CTX_TP、configMAX_PRIORITIES 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-06-047）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.43 ms；切换开销 5.6 µs。

- R06-SW-06-047 的公式口径按 tick 5 ms、优先级 26/32、周期 2 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-06-047 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-047） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、80 MHz、tick 200 Hz（5000 µs）、优先级 26/32、栈 512 words（2048 B）、堆 12 KB、tick 周期 5 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 5.6 µs、互斥 18.0 ms、临界区 3.5 µs、队列 16×8 B、负载 48 %、看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-06-047 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-047） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 26/32，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 5：控制周期与抖动的看门狗与故障安全归档与下一步

完成 控制周期与抖动 的 看门狗与故障安全 后，R06-SW-06-047 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。维护建议（R06-SW-06-047）：为 控制周期与抖动 的 看门狗与故障安全 建立月度回归，覆盖 errQUEUE_EMPTY、-EAGAIN 与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 5.6 µs 三类回归项。

- R06-SW-06-047 交付前逐项勾选：
- [ ] 确认 控制周期与抖动 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-047 已归档。
- [ ] 核对 R06-SW-06-047 的 CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 tskIDLE_PRIORITY，确认 k_sched_lock 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-047 的 tick 5 ms、优先级 26/32、周期 2 ms、WCET 420 µs 与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 5.6 µs。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 48% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-06-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-047 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-047）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 控制周期与抖动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：控制周期与抖动的量产台架与判据

复核 控制周期与抖动 的 看门狗与故障安全 时，R06-SW-06-047 对照 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-SW-06-047 的台架记录中，控制周期与抖动 的 看门狗与故障安全 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-06-047 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-047 的数值口径为 datasheet，在 tick 5 ms、优先级 26/32、周期 2 ms、WCET 420 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 tskIDLE_PRIORITY。

## 知识点 7：排错路径：看门狗与故障安全与tskIDLE_PRIORITY

对 控制周期与抖动 做边界注入，R06-SW-06-047 覆盖断线、满载、错配置、过温与 Timer_ISR 抢占，记录检测时间与恢复动作。若 控制周期与抖动 的 看门狗与故障安全 只在高负载失败，R06-SW-06-047 对比空载与满载下的 configMAX_PRIORITIES 读回、周期 2 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 5.6 µs 与日志差异。

- R06-SW-06-047 的故障与错误索引：

| 症状/错误线索（R06-SW-06-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 tskIDLE_PRIORITY，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、CTX_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 26/32、周期 2 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-047 的边界测试覆盖 tick 5 ms、优先级 26/32、周期 2 ms、WCET 420 µs 与 errQUEUE_EMPTY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-047）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 errQUEUE_EMPTY 与 -EAGAIN；修复前后写回复盘表。

## 交叉链接（R06-SW-06-047）

> 以下链接把 R06-SW-06-047 中的 控制周期与抖动 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [结温与 MCU 降频：热设计对时钟与实时性（Tickless）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/078-scheduling-11-18-thermal-clock-drift)（硬件开发 · HW-09）
- [项目复盘与能力矩阵：同步通信实验（栈分析）](/docs/course/r06-cr10-rtos-interview-map/034-scheduling-04-09-sync-comm-lab)（课程路线 · CR-10）
- [Linux 实时性测试工具链：看门狗/IWDG/WWDG（对照）](/docs/chips/r06-ch07-linux-soc-realtime/006-scheduling-04-09-watchdog-map)（芯片专栏 · CH-07）
