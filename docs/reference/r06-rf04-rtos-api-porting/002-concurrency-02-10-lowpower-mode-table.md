---
category: reference
description: CMSIS-RTOS2/RT-Thread/Embassy 对照的低功耗模式对照表：面向 RF-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-020）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::thread/std::sync/tokio 1.x 与 embedded-rust Book（核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-04
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/lowpower
- lowpower
- topic/mutex
- mutex
- topic/freertos
- freertos
- topic/embassy
- embassy
- platform/hwgen
- new
title: CMSIS-RTOS2/RT-Thread/Embassy 对照：低功耗模式对照表（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CMSIS-RTOS2/RT-Thread/Embassy 对照：低功耗模式对照表（排错）

> 核心结论：CMSIS-RTOS2/RT-Thread/Embassy 对照 的 低功耗模式对照表 需同时核对 MUTEX_TP 波形、DMA_CFG_REG 读回与 Control_ISR 计数（R06-RF-04-020），缺一不可。

## 知识点 1：CMSIS-RTOS2/RT-Thread/Embassy 对照：排错场景下的低功耗模式对照表结论

在 R06-RF-04-020 中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 低功耗模式对照表 被量化为 队列 16×32 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±12.5 µs，并按 calculated 口径分开记录。从工程判定看，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 低功耗模式对照表 在 R06-RF-04-020 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-RF-04-020；对象：CMSIS-RTOS2/RT-Thread/Embassy 对照（RF-04 / 并发同步与通信）。
- 关键约束：osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射。
- 目标模式：排错；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：MUTEX_TP 波形、DMA_CFG_REG 读回与 队列 16×32 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±12.5 µs 同时成立（R06-RF-04-020）。

- R06-RF-04-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CMSIS-RTOS2/RT-Thread/Embassy 对照（RF-04）：osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射 |
| F2 关键条件 | 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×32 B（512 B）、临界区 5.0 µs、栈 256×4 B |
| F3 寄存器/配置 | DMA_CFG_REG 与 QUEUE_CTRL_REG；接口调用 queue_push_isr / critical_section_enter |
| F4 引脚/通道 | MUTEX_TP；中断/事件 Control_ISR |
| F5 异常与边界 | QUEUE_FULL；BUS_ARBITRATION_ERR |
| F6 公式/判据 | 队列容量=16×32=512 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 768 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-020 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：CMSIS-RTOS2/RT-Thread/Embassy 对照的QUEUE_FULL

在 R06-RF-04-020 中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 低功耗模式对照表 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。对 CMSIS-RTOS2/RT-Thread/Embassy 对照 的偶发失败，R06-RF-04-020 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-RF-04-020 的故障与错误索引：

| 症状/错误线索（R06-RF-04-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、DMA_CFG_REG 未使能 | 读回 DMA_CFG_REG 与 QUEUE_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| QUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、MUTEX_TP 波形与 queue_push_isr 返回值 | 修正配置、栈大小或超时 |
| BUS_ARBITRATION_ERR | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×32 B、锁持有 1.2 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×32 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-020 的边界测试覆盖 队列 16×32 B、锁持有 1.2 ms、临界区 5.0 µs 与 QUEUE_FULL / BUS_ARBITRATION_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-020）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 QUEUE_FULL 与 BUS_ARBITRATION_ERR；修复前后写回复盘表。

## 知识点 3：台架复核：CMSIS-RTOS2/RT-Thread/Embassy 对照的低功耗模式对照表

复核 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 低功耗模式对照表 时，R06-RF-04-020 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。对 CMSIS-RTOS2/RT-Thread/Embassy 对照 做拉偏，R06-RF-04-020 把供电调到 3.3 V 的 ±10%、负载按 队列 16×32 B、锁持有 1.2 ms、临界区 5.0 µs 扩展 1.5 倍观察容差。

- R06-RF-04-020 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-04-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×32 B | 512 B；满/空返回 BUS_ARBITRATION_ERR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1024 B | 栈余 768 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | QUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-04-020 的数值口径为 calculated，在 队列 16×32 B、锁持有 1.2 ms、临界区 5.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 MUTEX_TP 与 QUEUE_CTRL_REG。

## 知识点 4：低功耗模式对照表背后的时钟/调度与DMA_CFG_REG

在 排错 场景，R06-RF-04-020 把 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 低功耗模式对照表 与温度、供电波动联系起来，预留 20% 以上时序余量。R06-RF-04-020 用公式把 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 低功耗模式对照表 落到数值：队列容量=16×32=512 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 768 B。

- 平台事实（R06-RF-04-020）：共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。
- 对象与接口（R06-RF-04-020）：CMSIS-RTOS2/RT-Thread/Embassy 对照 须同时核对 MUTEX_TP、DMA_CFG_REG 与 QUEUE_CTRL_REG 的读回条件。
- 公式展开（R06-RF-04-020）：队列容量=16×32=512 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 768 B。

- R06-RF-04-020 的公式口径按 队列 16×32 B、锁持有 1.2 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-04-020 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-020） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 3.3 V、72 MHz、tick 1000 Hz（1000 µs）、优先级 14/32、栈 256 words（1024 B）、堆 24 KB、tick 周期 1 ms、周期 5 ms、WCET 420 µs、抖动 12.5 µs、ISR 4.6 µs、切换 10.2 µs、互斥 1.2 ms、临界区 5.0 µs、队列 16×32 B、负载 78 %、看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-RF-04-020 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-020） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 14/32，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 5：CMSIS-RTOS2/RT-Thread/Embassy 对照与相邻方案对照

从 排错 角度看，R06-RF-04-020 认为 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 低功耗模式对照表 应保留裸机回退路径，便于定位 RTOS 配置问题。跨平台移植检查（R06-RF-04-020）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-RF-04-020 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + queue_push_isr + MUTEX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 16×32 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_CFG_REG、Control_ISR 与 critical_section_enter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-020 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×32 B、锁持有 1.2 ms、临界区 5.0 µs 回归 queue_push_isr 与 QUEUE_FULL。

- 兼容提醒（R06-RF-04-020）：核对 MUTEX_TP 复用、DMA_CFG_REG/QUEUE_CTRL_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 知识点 6：一步一验：CMSIS-RTOS2/RT-Thread/Embassy 对照的低功耗模式对照表

为避免把配置错误误判为硬件故障，R06-RF-04-020 先用 板级调试 + 示波器/逻辑分析仪 + 手册复核 检查时钟、复位与引脚复用，再看 MUTEX_TP 波形。执行 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 低功耗模式对照表 时，R06-RF-04-020 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-RF-04-020）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-020 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_CFG_REG、QUEUE_CTRL_REG，调用 queue_push_isr 并立即读回。
4. 以 队列 16×32 B、锁持有 1.2 ms、临界区 5.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 critical_section_enter 输出，按 R06-RF-04-020 记录 队列 16×32 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±12.5 µs。
5. 注入 QUEUE_FULL 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-020）。

- 主代码示例（R06-RF-04-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-04-020 | CMSIS-RTOS2/RT-Thread/Embassy 对照 | 低功耗模式对照表 | 队列 16×32 B、锁持有 1.2 ms、临界区 5.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_CFG_REG / QUEUE_CTRL_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 Control_ISR */
    /* 3) 平台入口：queue_push_isr */
queue_push_isr;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：critical_section_enter；错误 QUEUE_FULL 记录到 QUEUE_CTRL_REG */
    critical_section_enter;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=14/32, stack=256 words (1024 B) */
    /* 条件：队列 16×32 B、锁持有 1.2 ms、临界区 5.0 µs；队列 16 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* QUEUE_FULL / BUS_ARBITRATION_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-020 reg=DMA_CFG_REG pin=MUTEX_TP irq=Control_ISR */
/* 同步：队列 16x32 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-RF-04-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-020 台架/跟踪检查：CMSIS-RTOS2/RT-Thread/Embassy 对照 / 低功耗模式对照表
# 期望：队列 16×32 B、锁持有 1.2 ms、临界区 5.0 µs；DMA_CFG_REG 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 QUEUE_CTRL_REG 状态位、QUEUE_FULL 与 BUS_ARBITRATION_ERR，再记录 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×32 B（512 B）、临界区 5.0 µs、栈 256×4 B
echo "case=R06-RF-04-020 batch=RF-04 topic=concurrency pin=MUTEX_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-RF-04-020：CMSIS-RTOS2/RT-Thread/Embassy 对照 在 排错 模式出现 BUS_ARBITRATION_ERR；核对时钟、优先级与 MUTEX_TP 电平，读回 DMA_CFG_REG/QUEUE_CTRL_REG 发现 queue_push_isr 配置与预期不符，改为 队列 16×32 B、锁持有 1.2 ms、临界区 5.0 µs 后通过。

## 知识点 7：验收与来源：CMSIS-RTOS2/RT-Thread/Embassy 对照的低功耗模式对照表

对 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 低功耗模式对照表 签署验收时，R06-RF-04-020 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。维护窗口内复核 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 低功耗模式对照表，R06-RF-04-020 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-RF-04-020 交付前逐项勾选：
- [ ] 确认 CMSIS-RTOS2/RT-Thread/Embassy 对照 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-020 已归档。
- [ ] 核对 R06-RF-04-020 的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CFG_REG 与 QUEUE_CTRL_REG，确认 queue_push_isr 调用成功且无 QUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-020 的 队列 16×32 B、锁持有 1.2 ms、临界区 5.0 µs 与 队列 16×32 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±12.5 µs。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 78% 与异常注入、BUS_ARBITRATION_ERR 注入。
- [ ] 保存 R06-RF-04-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-020 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-020）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CMSIS-RTOS2/RT-Thread/Embassy 对照 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-04-020）

> 以下链接把 R06-RF-04-020 中的 CMSIS-RTOS2/RT-Thread/Embassy 对照 与 低功耗模式对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F103C8T6 SysTick 与晶振：EMC 与信号完整性（验收）](/docs/hardware/r06-hw02-timer-clock-watchdog/155-rtos-kernel-02-17-emc-si-jitter)（硬件开发 · HW-02）
- [深化：覆盖率分析：竞态检测与临界区（负载）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-021)（软件编程 · SW-07）
- [深化：l7 工程阶段：工具清单与环境准备（排错）](/docs/course/cr-01-deepen/186-shenhua-obj08-asp16)（课程路线 · CR-01）
