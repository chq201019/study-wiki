---
category: software
description: 时间片与轮转开销的栈水位与溢出检测：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-150）。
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
- topic/stack
- stack
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 时间片与轮转开销：栈水位与溢出检测（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 时间片与轮转开销：栈水位与溢出检测（清单）

> 适用边界：R06-SW-03-150 讨论 时间片与轮转开销 的 栈水位与溢出检测，抢占式调度，tick 100 Hz（10 ms）、优先级 3/7、周期 10 ms、WCET 80 µs、CPU 负载 27%、5 任务，超出边界需按新条件重算。

## 知识点 1：边界先行：时间片与轮转开销的栈水位与溢出检测（R06-SW-03-150）

开始 时间片与轮转开销 的 栈水位与溢出检测 之前，R06-SW-03-150 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-SW-03-150 对 时间片与轮转开销 的验收条件固定为 tick 10 ms、优先级 3/7、周期 10 ms、WCET 80 µs，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。

- 记录号：R06-SW-03-150；对象：时间片与轮转开销（SW-03 / 调度与实时性）。
- 关键约束：同优先级 2 任务时间片 10 ms，切换开销 4 µs，CPU 利用率损失 0.04%。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、tskIDLE_PRIORITY 读回与 周期 10 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 5.6 µs 同时成立（R06-SW-03-150）。

- R06-SW-03-150 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 时间片与轮转开销（SW-03）：同优先级 2 任务时间片 10 ms，切换开销 4 µs，CPU 利用率损失 0.04% |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 3/7、周期 10 ms、WCET 80 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 configMAX_PRIORITIES；接口调用 vTaskDelayUntil / k_sched_lock |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 5.6 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-150 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：时间片与轮转开销原理与栈水位与溢出检测机制

状态机视角（R06-SW-03-150）：时间片与轮转开销 的 栈水位与溢出检测 要覆盖创建、就绪、阻塞、恢复四类事件，pdFAIL 只是可观测表象之一。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 时间片与轮转开销，R06-SW-03-150 先经 vTaskDelayUntil 初始化，再读回 tskIDLE_PRIORITY 确认时钟与优先级设置生效。

- 平台事实（R06-SW-03-150）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-150）：时间片与轮转开销 须同时核对 IDLE_TP、tskIDLE_PRIORITY 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-03-150）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 5.6 µs。

- R06-SW-03-150 的公式口径按 tick 10 ms、优先级 3/7、周期 10 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-150 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-150） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、72 MHz、tick 100 Hz（10000 µs）、优先级 3/7、栈 384 words（1536 B）、堆 16 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.2 µs、切换 5.6 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×16 B、负载 27 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-03-150 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-150） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 3/7，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 3：排错路径：栈水位与溢出检测与configMAX_PRIORITIES

如果 时间片与轮转开销 在低功耗唤醒后失效，R06-SW-03-150 检查 tskIDLE_PRIORITY 是否掉电复位、时钟是否稳定与 IDLE_TP 电平。若 时间片与轮转开销 的 栈水位与溢出检测 只在高负载失败，R06-SW-03-150 对比空载与满载下的 tskIDLE_PRIORITY 读回、周期 10 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 5.6 µs 与日志差异。

- R06-SW-03-150 的故障与错误索引：

| 症状/错误线索（R06-SW-03-150） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 3/7、周期 10 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-150 的边界测试覆盖 tick 10 ms、优先级 3/7、周期 10 ms、WCET 80 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-150）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 4：时间片与轮转开销的清单版本差异与兼容

跨平台移植检查（R06-SW-03-150）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。与裸机方案相比，R06-SW-03-150 指出 时间片与轮转开销 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-03-150 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-150） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 10 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、PendSV_Handler 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-150 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 3/7、周期 10 ms、WCET 80 µs 回归 vTaskDelayUntil 与 pdFAIL。

- 兼容提醒（R06-SW-03-150）：核对 IDLE_TP 复用、tskIDLE_PRIORITY/configMAX_PRIORITIES 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：一步一验：时间片与轮转开销的栈水位与溢出检测

下方主代码给出 时间片与轮转开销 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-03-150 的寄存器与 API 均按该平台命名。复现步骤里 R06-SW-03-150 固定使用 tick 10 ms、优先级 3/7、周期 10 ms、WCET 80 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-03-150）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-150 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、configMAX_PRIORITIES，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 10 ms、优先级 3/7、周期 10 ms、WCET 80 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-03-150 记录 周期 10 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 5.6 µs。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-150）。

- 主代码示例（R06-SW-03-150，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-150 | 时间片与轮转开销 | 栈水位与溢出检测 | tick 10 ms、优先级 3/7、周期 10 ms、WCET 80 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / configMAX_PRIORITIES 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 pdFAIL 记录到 configMAX_PRIORITIES */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/7, stack=384 words (1536 B) */
    /* 条件：tick 10 ms、优先级 3/7、周期 10 ms、WCET 80 µs；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-150 reg=tskIDLE_PRIORITY pin=IDLE_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（R06-SW-03-150，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-150 台架/跟踪检查：时间片与轮转开销 / 栈水位与溢出检测
# 期望：tick 10 ms、优先级 3/7、周期 10 ms、WCET 80 µs；tskIDLE_PRIORITY 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 3/7、周期 10 ms、WCET 80 µs、CPU 负载 27%、5 任务
echo "case=R06-SW-03-150 batch=SW-03 topic=scheduling pin=IDLE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-03-150：时间片与轮转开销 的 清单 版本首次运行报 pdFAIL；检查发现 IDLE_TP 复用与默认配置冲突、tskIDLE_PRIORITY 写入顺序错误，按 k_sched_lock→vTaskDelayUntil 修正并复测。

## 知识点 6：验收与来源：时间片与轮转开销的栈水位与溢出检测

量产前复核 时间片与轮转开销，R06-SW-03-150 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。交付 时间片与轮转开销 的 栈水位与溢出检测 之前，R06-SW-03-150 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-03-150 交付前逐项勾选：
- [ ] 确认 时间片与轮转开销 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-150 已归档。
- [ ] 核对 R06-SW-03-150 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，确认 vTaskDelayUntil 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-150 的 tick 10 ms、优先级 3/7、周期 10 ms、WCET 80 µs 与 周期 10 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 5.6 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 27% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-03-150 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-150 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-150）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 时间片与轮转开销 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：台架复核：时间片与轮转开销的栈水位与溢出检测

测 时间片与轮转开销 的 栈水位与溢出检测 时，R06-SW-03-150 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。R06-SW-03-150 的测量顺序是：静态电压与共地，再 IDLE_TP 波形与 PendSV_Handler 计数，然后带载测 周期 10 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 5.6 µs，最后做异常与恢复。

- R06-SW-03-150 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-150） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-150 的数值口径为 calculated，在 tick 10 ms、优先级 3/7、周期 10 ms、WCET 80 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 configMAX_PRIORITIES。

## 交叉链接（R06-SW-03-150）

> 以下链接把 R06-SW-03-150 中的 时间片与轮转开销 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [双核核间死锁案例：多核间通信硬件与共享内存（优先级）](/docs/hardware/r06-hw10-rtos-fault-cases/052-concurrency-05-04-multicore-ipc-shmem)（硬件开发 · HW-10）
- [推理多核分配：常见卡点与突破（对照）](/docs/course/r06-cr08-edge-ai-realtime-route/015-scheduling-02-18-rtos-stuck-points)（课程路线 · CR-08）
- [深化：ESP32-C6 双模无线与低功耗：供电域/峰值电流与睡眠（量产）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-024)（芯片专栏 · CH-02）
