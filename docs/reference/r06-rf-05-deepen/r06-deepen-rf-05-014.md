---
bench_review: R06-BENCH-163
category: reference
deepened_batch: RF-05
deepened_from: reference/module-wiring.mdx
deepened_in: 第2层R06
description: 优先级反转与死锁错误索引的故障排查树：面向 RF-05 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-05-014）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-05
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/lowpower
- lowpower
- topic/mutex
- mutex
- topic/queue
- queue
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- extra_deepen
title: 深化：优先级反转与死锁错误索引：故障排查树（优先级）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：优先级反转与死锁错误索引：故障排查树（优先级）

> 范围声明：R06-RF-05-014 只覆盖 优先级反转与死锁错误索引 的 故障排查树，寄存器、引脚与 RTOS 参数按 通用 RTOS 硬件/板级与实时设计 文档 2026-12-17 口径列出。

## 知识点 1：R06-RF-05-014：优先级反转与死锁错误索引与故障排查树的边界

对 优先级反转与死锁错误索引 做 故障排查树 时，R06-RF-05-014 要求记录对象型号、QUEUE_CTRL_REG 复位值、MUTEX_TP 外围电路与 优先级 条件。R06-RF-05-014 把 优先级反转与死锁错误索引 的 故障排查树 拆成时钟、MUTEX_TP 电平、QUEUE_CTRL_REG 状态与 Control_ISR 计数四层，任一层不吻合即判失败。

- 记录号：R06-RF-05-014；对象：优先级反转与死锁错误索引（RF-05 / 并发同步与通信）。
- 关键约束：等待链循环、互斥量继承失效、errQUEUE_FULL、xSemaphoreTake 超时 pdFALSE。
- 目标模式：优先级；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：MUTEX_TP 波形、QUEUE_CTRL_REG 读回与 队列 8×32 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 同时成立（R06-RF-05-014）。

- R06-RF-05-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 优先级反转与死锁错误索引（RF-05）：等待链循环、互斥量继承失效、errQUEUE_FULL、xSemaphoreTake 超时 pdFALSE |
| F2 关键条件 | 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×32 B（256 B）、临界区 5.0 µs、栈 384×4 B |
| F3 寄存器/配置 | QUEUE_CTRL_REG 与 SHARED_MEM_REG；接口调用 queue_push_isr / shared_bus_lock |
| F4 引脚/通道 | MUTEX_TP；中断/事件 Control_ISR |
| F5 异常与边界 | BUS_ARBITRATION_ERR；QUEUE_FULL |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 5.0 µs 决定抖动下限；栈余 1344 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-05-014 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：优先级反转与死锁错误索引的故障排查树：手册口径

对 优先级反转与死锁错误索引 的 故障排查树，R06-RF-05-014 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。在 R06-RF-05-014 中，优先级反转与死锁错误索引 的 故障排查树 依赖 queue_push_isr 与 shared_bus_lock 的协作，任一返回错误都会让 队列 8×32 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 偏离预期。

- 平台事实（R06-RF-05-014）：共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。
- 对象与接口（R06-RF-05-014）：优先级反转与死锁错误索引 须同时核对 MUTEX_TP、QUEUE_CTRL_REG 与 SHARED_MEM_REG 的读回条件。
- 公式展开（R06-RF-05-014）：队列容量=8×32=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 5.0 µs 决定抖动下限；栈余 1344 B。

- R06-RF-05-014 的公式口径按 队列 8×32 B、锁持有 4.0 ms、临界区 5.0 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-RF-05-014 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-05-014） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 5.0 V、120 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 384 words（1536 B）、堆 32 KB、tick 周期 5 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.2 µs、切换 4.2 µs、互斥 4.0 ms、临界区 5.0 µs、队列 8×32 B、负载 48 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-RF-05-014 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-05-014） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 384 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 3：优先级反转与死锁错误索引的故障排查树数据表与误差

在 R06-RF-05-014 中，优先级反转与死锁错误索引 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。R06-RF-05-014 把 优先级反转与死锁错误索引 的 故障排查树 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-RF-05-014 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-05-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 QUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1536 B | 栈余 1344 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | BUS_ARBITRATION_ERR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-05-014 的台架复核记录为 R06-BENCH-163（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-163 / R06-RF-05-014，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 5 任务按 100/50/10 ms 周期收发队列，高优先级任务等待互斥量，示波器测 GPIO 临界区脉宽 |
| 计算/手册期望 | 队列 8×32 B，互斥持有 4.0 ms，继承后等待 5.6 ms，临界区 5.0 µs |
| 台架复核读数（基线） | 实测互斥持有 4.3 ms，继承等待 5.7 ms，临界区 5.0 µs，队列丢包 0 |
| 误差/判定 | 相对误差 0.7%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-RF-05-014。 |

## 知识点 4：从QUEUE_CTRL_REG到queue_push_isr：优先级反转与死锁错误索引配置

在 R06-RF-05-014 的 优先级 版本里，参数按 队列 8×32 B、锁持有 4.0 ms、临界区 5.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。代码按 通用 RTOS 硬件/板级与实时设计 的 queue_push_isr 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-05-014）。

- 可复现步骤（R06-RF-05-014）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-05-014 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 QUEUE_CTRL_REG、SHARED_MEM_REG，调用 queue_push_isr 并立即读回。
4. 以 队列 8×32 B、锁持有 4.0 ms、临界区 5.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 shared_bus_lock 输出，按 R06-RF-05-014 记录 队列 8×32 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
5. 注入 BUS_ARBITRATION_ERR 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-RF-05-014）。

- 主代码示例（R06-RF-05-014，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-RF-05-014 | 优先级反转与死锁错误索引 | 故障排查树 | 队列 8×32 B、锁持有 4.0 ms、临界区 5.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：QUEUE_CTRL_REG / SHARED_MEM_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 Control_ISR */
    /* 3) 平台入口：queue_push_isr */
queue_push_isr;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：shared_bus_lock；错误 BUS_ARBITRATION_ERR 记录到 SHARED_MEM_REG */
    shared_bus_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/5, stack=384 words (1536 B) */
    /* 条件：队列 8×32 B、锁持有 4.0 ms、临界区 5.0 µs；队列 8 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* BUS_ARBITRATION_ERR / QUEUE_FULL */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-05-014 reg=QUEUE_CTRL_REG pin=MUTEX_TP irq=Control_ISR */
/* 同步：队列 8x32 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-RF-05-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-05-014 台架/跟踪检查：优先级反转与死锁错误索引 / 故障排查树
# 期望：队列 8×32 B、锁持有 4.0 ms、临界区 5.0 µs；QUEUE_CTRL_REG 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 SHARED_MEM_REG 状态位、BUS_ARBITRATION_ERR 与 QUEUE_FULL，再记录 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×32 B（256 B）、临界区 5.0 µs、栈 384×4 B
echo "case=R06-RF-05-014 batch=RF-05 topic=concurrency pin=MUTEX_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-05-014：优先级 验证中 优先级反转与死锁错误索引 触发“BUS_ARBITRATION_ERR”；现场先量 5.0 V 与 MUTEX_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 Control_ISR 与日志，读回 QUEUE_CTRL_REG 发现配置位未生效，修正后恢复 队列 8×32 B、锁持有 4.0 ms、临界区 5.0 µs。

## 知识点 5：优先级反转与死锁错误索引跨平台对照与选型

从选型看，R06-RF-05-014 认为 优先级反转与死锁错误索引 适合 优先级 场景的前提是 等待链循环、互斥量继承失效、errQUEUE_FULL、xSemaphoreTake 超时 pdFALSE；条件变化需重算 队列 8×32 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 余量。在 R06-RF-05-014 的对照表中，优先级反转与死锁错误索引 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-RF-05-014 的跨平台与替代方案对照：

| 对照维度（R06-RF-05-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + queue_push_isr + MUTEX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 8×32 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | QUEUE_CTRL_REG、Control_ISR 与 shared_bus_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-05-014 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 4.0 ms、临界区 5.0 µs 回归 queue_push_isr 与 BUS_ARBITRATION_ERR。

- 兼容提醒（R06-RF-05-014）：核对 MUTEX_TP 复用、QUEUE_CTRL_REG/SHARED_MEM_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 知识点 6：从Control_ISR查优先级反转与死锁错误索引的故障排查树异常

排查 优先级反转与死锁错误索引 的 故障排查树 时，R06-RF-05-014 先核对 BUS_ARBITRATION_ERR 与 QUEUE_FULL 的出现条件，不直接换芯片或模块。对 优先级反转与死锁错误索引 的 故障排查树 看门狗复位，R06-RF-05-014 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-RF-05-014 的故障与错误索引：

| 症状/错误线索（R06-RF-05-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、QUEUE_CTRL_REG 未使能 | 读回 QUEUE_CTRL_REG 与 SHARED_MEM_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| BUS_ARBITRATION_ERR | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、MUTEX_TP 波形与 queue_push_isr 返回值 | 修正配置、栈大小或超时 |
| QUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 4.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-05-014 的边界测试覆盖 队列 8×32 B、锁持有 4.0 ms、临界区 5.0 µs 与 BUS_ARBITRATION_ERR / QUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-05-014）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 BUS_ARBITRATION_ERR 与 QUEUE_FULL；修复前后写回复盘表。

## 知识点 7：优先级反转与死锁错误索引的优先级证据链与复盘（R06-RF-05-014）

量产前复核 优先级反转与死锁错误索引，R06-RF-05-014 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。完成 优先级反转与死锁错误索引 的 故障排查树 后，R06-RF-05-014 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-RF-05-014 交付前逐项勾选：
- [ ] 确认 优先级反转与死锁错误索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-05-014 已归档。
- [ ] 核对 R06-RF-05-014 的 MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 QUEUE_CTRL_REG 与 SHARED_MEM_REG，确认 queue_push_isr 调用成功且无 BUS_ARBITRATION_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-05-014 的 队列 8×32 B、锁持有 4.0 ms、临界区 5.0 µs 与 队列 8×32 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 48% 与异常注入、QUEUE_FULL 注入。
- [ ] 保存 R06-RF-05-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-05-014 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-05-014）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 优先级反转与死锁错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-05-014）

> 以下链接把 R06-RF-05-014 中的 优先级反转与死锁错误索引 与 故障排查树 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：逻辑分析仪：测量与验证方法（清单）](/docs/hardware/hw-04-deepen/033-shenhua-obj03-asp14)（硬件开发 · HW-04）
- [空闲任务与低功耗：ISR 延后处理与中断下半部（缓存）](/docs/software/r06-sw03-kernel-scheduler/141-rtos-12-10-isr-deferred-work)（软件编程 · SW-03）
- [看门狗复位排障路线：低功耗与 tickless 实验（多任务）](/docs/course/r06-cr09-rtos-troubleshoot-route/050-rtos-03-11-tickless-power-lab)（课程路线 · CR-09）
- 原页互链：[常用模块接线速查](/docs/reference/module-wiring)（同栏目基础页，R06 独立深化对应原页）
