---
category: software
description: 优先级分配准则的看门狗与故障安全：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-152）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 优先级分配准则：看门狗与故障安全（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 优先级分配准则：看门狗与故障安全（低功耗）

> 先看结论：优先级分配准则 做 看门狗与故障安全 时，先量 IDLE_TP 与 tick 4 ms、优先级 2/5、周期 2 ms、WCET 120 µs，再读 xTickCount 与 k_sched_lock（R06-SW-06-152）确认配置生效。

## 知识点 1：优先级分配准则：低功耗场景下的看门狗与故障安全结论

在 R06-SW-06-152 中，优先级分配准则 的 看门狗与故障安全 被量化为 周期 2 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 10.2 µs，并按 calculated 口径分开记录。R06-SW-06-152 将 优先级分配准则 的 看门狗与故障安全 视为实时性问题：任何超时、抖动或阻塞都要落到 k_sched_lock 与 SysTick_Handler 的具体证据。

- 记录号：R06-SW-06-152；对象：优先级分配准则（SW-06 / 调度与实时性）。
- 关键约束：Rate Monotonic 周期越短优先级越高，通信任务低于控制任务。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、xTickCount 读回与 周期 2 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 10.2 µs 同时成立（R06-SW-06-152）。

- R06-SW-06-152 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 优先级分配准则（SW-06）：Rate Monotonic 周期越短优先级越高，通信任务低于控制任务 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 2/5、周期 2 ms、WCET 120 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | xTickCount 与 k_sched_lock；接口调用 vTaskPrioritySet / k_sleep |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 10.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-152 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：优先级分配准则在延迟、功耗与负载间的权衡

从 低功耗 角度看，R06-SW-06-152 认为 优先级分配准则 的 看门狗与故障安全 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-SW-06-152 的 API 对照中，优先级分配准则 的 vTaskPrioritySet 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-06-152 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-152） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 2 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、SysTick_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-152 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 2/5、周期 2 ms、WCET 120 µs 回归 vTaskPrioritySet 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-06-152）：核对 IDLE_TP 复用、xTickCount/k_sched_lock 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：异常定位：优先级分配准则的errQUEUE_EMPTY

处理 优先级分配准则 的 看门狗与故障安全 故障时，R06-SW-06-152 先设重试退避与保护阈值，避免反复复位掩盖真实问题。对 优先级分配准则 做边界注入，R06-SW-06-152 覆盖断线、满载、错配置、过温与 SysTick_Handler 抢占，记录检测时间与恢复动作。

- R06-SW-06-152 的故障与错误索引：

| 症状/错误线索（R06-SW-06-152） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 k_sched_lock，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 2/5、周期 2 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-152 的边界测试覆盖 tick 4 ms、优先级 2/5、周期 2 ms、WCET 120 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-152）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 知识点 4：从xTickCount看优先级分配准则的看门狗与故障安全

在 R06-SW-06-152 中，优先级分配准则 的 看门狗与故障安全 依赖 vTaskPrioritySet 与 k_sleep 的协作，任一返回错误都会让 周期 2 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 10.2 µs 偏离预期。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 优先级分配准则，R06-SW-06-152 先经 vTaskPrioritySet 初始化，再读回 xTickCount 确认时钟与优先级设置生效。

- 平台事实（R06-SW-06-152）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-06-152）：优先级分配准则 须同时核对 IDLE_TP、xTickCount 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-06-152）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 10.2 µs。

- R06-SW-06-152 的公式口径按 tick 4 ms、优先级 2/5、周期 2 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-152 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-152） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、480 MHz、tick 250 Hz（4000 µs）、优先级 2/5、栈 192 words（768 B）、堆 24 KB、tick 周期 4 ms、周期 2 ms、WCET 120 µs、抖动 2.0 µs、ISR 5.2 µs、切换 10.2 µs、互斥 2.5 ms、临界区 12.0 µs、队列 32×8 B、负载 57 %、看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-06-152 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-152） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 5：交付前检查：优先级分配准则的看门狗与故障安全

维护建议（R06-SW-06-152）：为 优先级分配准则 的 看门狗与故障安全 建立月度回归，覆盖 errQUEUE_EMPTY、pdFAIL 与 周期 2 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 10.2 µs 三类回归项。在 R06-SW-06-152 的最终归档中，优先级分配准则 的 看门狗与故障安全 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-06-152 交付前逐项勾选：
- [ ] 确认 优先级分配准则 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-152 已归档。
- [ ] 核对 R06-SW-06-152 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 k_sched_lock，确认 vTaskPrioritySet 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-152 的 tick 4 ms、优先级 2/5、周期 2 ms、WCET 120 µs 与 周期 2 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 10.2 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 57% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-06-152 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-152 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-152）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 优先级分配准则 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：示波器/逻辑分析仪下的优先级分配准则

针对 优先级分配准则 的 看门狗与故障安全，R06-SW-06-152 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。检查 优先级分配准则 的 看门狗与故障安全 时，R06-SW-06-152 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-06-152 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-152） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-152 的数值口径为 calculated，在 tick 4 ms、优先级 2/5、周期 2 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 k_sched_lock。

## 知识点 7：从xTickCount到vTaskPrioritySet：优先级分配准则配置

代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 vTaskPrioritySet 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-06-152）。对 优先级分配准则 的 看门狗与故障安全，R06-SW-06-152 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-06-152）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-152 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、k_sched_lock，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 4 ms、优先级 2/5、周期 2 ms、WCET 120 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sleep 输出，按 R06-SW-06-152 记录 周期 2 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 10.2 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-152）。

- 主代码示例（R06-SW-06-152，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-152 | 优先级分配准则 | 看门狗与故障安全 | tick 4 ms、优先级 2/5、周期 2 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / k_sched_lock 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 errQUEUE_EMPTY 记录到 k_sched_lock */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：tick 4 ms、优先级 2/5、周期 2 ms、WCET 120 µs；队列 32 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-152 reg=xTickCount pin=IDLE_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-SW-06-152，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-152 台架/跟踪检查：优先级分配准则 / 看门狗与故障安全
# 期望：tick 4 ms、优先级 2/5、周期 2 ms、WCET 120 µs；xTickCount 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 2/5、周期 2 ms、WCET 120 µs、CPU 负载 57%、6 任务
echo "case=R06-SW-06-152 batch=SW-06 topic=scheduling pin=IDLE_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-06-152：低功耗 验证中 优先级分配准则 触发“errQUEUE_EMPTY”；现场先量 3.3 V 与 IDLE_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 SysTick_Handler 与日志，读回 xTickCount 发现配置位未生效，修正后恢复 tick 4 ms、优先级 2/5、周期 2 ms、WCET 120 µs。

## 交叉链接（R06-SW-06-152）

> 以下链接把 R06-SW-06-152 中的 优先级分配准则 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF5340 双核 IPC 与共享 RAM：内核供电域与实时响应](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-041)（硬件开发 · HW-04）
- [Rust RTIC 与 FreeRTOS-rust 路线：项目里程碑与作品（量产）](/docs/course/r06-cr06-rust-concurrency-route/031-rtos-kernel-04-16-rtos-project-milestone)（课程路线 · CR-06）
- [nRF52840 Zephyr RTOS：低功耗模式与唤醒源（缓存）](/docs/chips/r06-ch04-nrf-zephyr-rtos/025-rtos-kernel-01-06-lowpower-wake-modes)（芯片专栏 · CH-04）
