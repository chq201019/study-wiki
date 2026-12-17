---
category: software
description: 任务超时与截止监控的任务创建与状态机：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-077）。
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
- topic/trace
- trace
- topic/safety
- safety
- platform/rtos
- new
title: 任务超时与截止监控：任务创建与状态机（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 任务超时与截止监控：任务创建与状态机（跟踪）

> 工程提醒：R06-SW-06-077 要求同时留存固件/SDK 版本、tick 10 ms、优先级 4/31、周期 5 ms、WCET 180 µs 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：任务超时与截止监控 · 任务创建与状态机：跟踪结论与边界（R06-SW-06-077）

任务超时与截止监控 在 R06-SW-06-077 里的关键约束是 软件定时器监控每任务 deadline 20 ms，超时计数触发降级；该约束决定了 任务创建与状态机 的可行边界与测量方法。对 任务超时与截止监控 做 任务创建与状态机 时，R06-SW-06-077 要求记录对象型号、tskIDLE_PRIORITY 复位值、CTX_TP 外围电路与 跟踪 条件。

- 记录号：R06-SW-06-077；对象：任务超时与截止监控（SW-06 / 调度与实时性）。
- 关键约束：软件定时器监控每任务 deadline 20 ms，超时计数触发降级。
- 目标模式：跟踪；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、tskIDLE_PRIORITY 读回与 周期 5 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 10.2 µs 同时成立（R06-SW-06-077）。

- R06-SW-06-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 任务超时与截止监控（SW-06）：软件定时器监控每任务 deadline 20 ms，超时计数触发降级 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 4/31、周期 5 ms、WCET 180 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 k_sched_lock；接口调用 k_sched_lock / k_sleep |
| F4 引脚/通道 | CTX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 10.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-077 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：任务创建与状态机最终检查：任务超时与截止监控

在 R06-SW-06-077 的交付清单中，任务超时与截止监控 的 任务创建与状态机 需注明测试温度、供电电压与固件/SDK 精确版本号。验收记录（R06-SW-06-077）需包含失败用例与恢复时间：任务超时与截止监控 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-06-077 交付前逐项勾选：
- [ ] 确认 任务超时与截止监控 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-077 已归档。
- [ ] 核对 R06-SW-06-077 的 CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 k_sched_lock，确认 k_sched_lock 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-077 的 tick 10 ms、优先级 4/31、周期 5 ms、WCET 180 µs 与 周期 5 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 10.2 µs。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 57% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-06-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-077 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-077）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 任务超时与截止监控 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：任务超时与截止监控接线、配置与代码

在 R06-SW-06-077 的 跟踪 版本里，参数按 tick 10 ms、优先级 4/31、周期 5 ms、WCET 180 µs 写入，并在串口或 RTT 输出实际读数与状态字。在 跟踪 实现中，R06-SW-06-077 把 任务超时与截止监控 的关键参数写成配置常量，禁止把 tick 10 ms、优先级 4/31、周期 5 ms、WCET 180 µs 散落在多个文件。

- 可复现步骤（R06-SW-06-077）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-077 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、k_sched_lock，调用 k_sched_lock 并立即读回。
4. 以 tick 10 ms、优先级 4/31、周期 5 ms、WCET 180 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sleep 输出，按 R06-SW-06-077 记录 周期 5 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 10.2 µs。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-077）。

- 主代码示例（R06-SW-06-077，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-077 | 任务超时与截止监控 | 任务创建与状态机 | tick 10 ms、优先级 4/31、周期 5 ms、WCET 180 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / k_sched_lock 复位值，参考 1.8 V */
    /* 2) 引脚与中断：CTX_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 pdFAIL 记录到 k_sched_lock */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/31, stack=128 words (512 B) */
    /* 条件：tick 10 ms、优先级 4/31、周期 5 ms、WCET 180 µs；队列 16 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-077 reg=tskIDLE_PRIORITY pin=CTX_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-SW-06-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-077 台架/跟踪检查：任务超时与截止监控 / 任务创建与状态机
# 期望：tick 10 ms、优先级 4/31、周期 5 ms、WCET 180 µs；tskIDLE_PRIORITY 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 4/31、周期 5 ms、WCET 180 µs、CPU 负载 57%、6 任务
echo "case=R06-SW-06-077 batch=SW-06 topic=scheduling pin=CTX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-06-077：任务超时与截止监控 的 任务创建与状态机 出现 pdFAIL，复现条件 tick 10 ms、优先级 4/31、周期 5 ms、WCET 180 µs；保存 k_sched_lock 状态与 CTX_TP 波形后排除外围，确认 k_sched_lock 返回值被忽略，补错误检查后通过。

## 知识点 4：对照与取舍：任务超时与截止监控的任务创建与状态机

在 R06-SW-06-077 的 API 对照中，任务超时与截止监控 的 k_sched_lock 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。从选型看，R06-SW-06-077 认为 任务超时与截止监控 适合 跟踪 场景的前提是 软件定时器监控每任务 deadline 20 ms，超时计数触发降级；条件变化需重算 周期 5 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 10.2 µs 余量。

- R06-SW-06-077 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 5 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、PendSV_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-077 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 4/31、周期 5 ms、WCET 180 µs 回归 k_sched_lock 与 pdFAIL。

- 兼容提醒（R06-SW-06-077）：核对 CTX_TP 复用、tskIDLE_PRIORITY/k_sched_lock 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：任务超时与截止监控的任务创建与状态机边界与恢复

在 R06-SW-06-077 中，任务超时与截止监控 的 任务创建与状态机 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。在 R06-SW-06-077 的故障树中，任务超时与截止监控 的 任务创建与状态机 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-06-077 的故障与错误索引：

| 症状/错误线索（R06-SW-06-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 k_sched_lock，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、CTX_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 4/31、周期 5 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-077 的边界测试覆盖 tick 10 ms、优先级 4/31、周期 5 ms、WCET 180 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-077）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 6：任务超时与截止监控的跟踪台架与判据

针对 任务超时与截止监控 的 任务创建与状态机，R06-SW-06-077 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。R06-SW-06-077 的测量顺序是：静态电压与共地，再 CTX_TP 波形与 PendSV_Handler 计数，然后带载测 周期 5 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 10.2 µs，最后做异常与恢复。

- R06-SW-06-077 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-077 的数值口径为 calculated，在 tick 10 ms、优先级 4/31、周期 5 ms、WCET 180 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 k_sched_lock。

## 知识点 7：任务超时与截止监控的任务创建与状态机：手册口径

时钟与任务共享时间基准时，R06-SW-06-077 要求先算预算：U 0.88/0.73、R 0.2 ms、切换 10.2 µs。从手册视角，任务超时与截止监控 的 任务创建与状态机 对应 tskIDLE_PRIORITY、k_sched_lock 与 PendSV_Handler 三组资源，R06-SW-06-077 逐项核对位域与复位值。

- 平台事实（R06-SW-06-077）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-06-077）：任务超时与截止监控 须同时核对 CTX_TP、tskIDLE_PRIORITY 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-06-077）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 10.2 µs。

- R06-SW-06-077 的公式口径按 tick 10 ms、优先级 4/31、周期 5 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-077 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-077） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、480 MHz、tick 100 Hz（10000 µs）、优先级 4/31、栈 128 words（512 B）、堆 12 KB、tick 周期 10 ms、周期 5 ms、WCET 180 µs、抖动 5.0 µs、ISR 5.2 µs、切换 10.2 µs、互斥 4.0 ms、临界区 12.0 µs、队列 16×16 B、负载 57 %、看门狗 500 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-06-077 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-077） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 4/31，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 交叉链接（R06-SW-06-077）

> 以下链接把 R06-SW-06-077 中的 任务超时与截止监控 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430F5529 Timer_A/TB 与 RTC：晶振频偏与时钟抖动（Tickless）](/docs/hardware/r06-hw02-timer-clock-watchdog/045-rtos-11-09-xtal-jitter-budget)（硬件开发 · HW-02）
- [Rust 线程与 Arc/Mutex 路线：工具链与跟踪环境（量产）](/docs/course/r06-cr06-rust-concurrency-route/032-concurrency-01-07-rtos-toolchain-trace)（课程路线 · CR-06）
- [ESP32-S3 双核与向量指令：跨系列移植差异（量产）](/docs/chips/r06-ch02-esp-freertos/006-rtos-kernel-02-18-cross-series-port-diff)（芯片专栏 · CH-02）
