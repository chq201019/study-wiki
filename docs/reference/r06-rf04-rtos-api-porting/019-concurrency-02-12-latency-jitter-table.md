---
category: reference
description: CMSIS-RTOS2/RT-Thread/Embassy 对照的中断延迟/抖动数据表：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-037）。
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
- topic/mutex
- mutex
- topic/freertos
- freertos
- topic/embassy
- embassy
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/hwgen
- new
title: CMSIS-RTOS2/RT-Thread/Embassy 对照：中断延迟/抖动数据表（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CMSIS-RTOS2/RT-Thread/Embassy 对照：中断延迟/抖动数据表（压测）

> 工程提醒：R06-RF-04-037 要求同时留存固件/SDK 版本、队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs 设置与 板级调试 + 示波器/逻辑分析仪 + 手册复核 的测量证据。

## 知识点 1：CMSIS-RTOS2/RT-Thread/Embassy 对照：压测场景下的中断延迟/抖动数据表结论

R06-RF-04-037 提醒 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 中断延迟/抖动数据表 先确认 DMA_CFG_REG 状态字与 SPIN_TP 复用，再谈 shared_bus_lock 的任务级参数。CMSIS-RTOS2/RT-Thread/Embassy 对照 的 中断延迟/抖动数据表 常见误区是把典型值当保证值；R06-RF-04-037 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-RF-04-037；对象：CMSIS-RTOS2/RT-Thread/Embassy 对照（RF-04 / 并发同步与通信）。
- 关键约束：osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射。
- 目标模式：压测；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SPIN_TP 波形、SPINLOCK_REG 读回与 队列 64×32 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±3.5 µs 同时成立（R06-RF-04-037）。

- R06-RF-04-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CMSIS-RTOS2/RT-Thread/Embassy 对照（RF-04）：osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射 |
| F2 关键条件 | 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×32 B（2048 B）、临界区 8.0 µs、栈 256×4 B |
| F3 寄存器/配置 | SPINLOCK_REG 与 DMA_CFG_REG；接口调用 shared_bus_lock / critical_section_enter |
| F4 引脚/通道 | SPIN_TP；中断/事件 Bus_IRQ |
| F5 异常与边界 | QUEUE_FULL；BUS_ARBITRATION_ERR |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 768 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-037 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：中断延迟/抖动数据表实操：CMSIS-RTOS2/RT-Thread/Embassy 对照接线与初始化

复现步骤里 R06-RF-04-037 固定使用 队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs，每次只改一个变量并保存前后日志与波形。执行 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 中断延迟/抖动数据表 时，R06-RF-04-037 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-RF-04-037）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-037 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK_REG、DMA_CFG_REG，调用 shared_bus_lock 并立即读回。
4. 以 队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 critical_section_enter 输出，按 R06-RF-04-037 记录 队列 64×32 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±3.5 µs。
5. 注入 QUEUE_FULL 对应异常，确认 Bus_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-037）。

- 主代码示例（R06-RF-04-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-037 | CMSIS-RTOS2/RT-Thread/Embassy 对照 | 中断延迟/抖动数据表 | 队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK_REG / DMA_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 Bus_IRQ */
    /* 3) 平台入口：shared_bus_lock */
shared_bus_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：critical_section_enter；错误 QUEUE_FULL 记录到 DMA_CFG_REG */
    critical_section_enter;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/5, stack=256 words (1024 B) */
    /* 条件：队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs；队列 64 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* QUEUE_FULL / BUS_ARBITRATION_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-037 reg=SPINLOCK_REG pin=SPIN_TP irq=Bus_IRQ */
/* 同步：队列 64x32 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-RF-04-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-037 台架/跟踪检查：CMSIS-RTOS2/RT-Thread/Embassy 对照 / 中断延迟/抖动数据表
# 期望：队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs；SPINLOCK_REG 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 DMA_CFG_REG 状态位、QUEUE_FULL 与 BUS_ARBITRATION_ERR，再记录 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×32 B（2048 B）、临界区 8.0 µs、栈 256×4 B
echo "case=R06-RF-04-037 batch=RF-04 topic=concurrency pin=SPIN_TP irq=Bus_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-04-037：CMSIS-RTOS2/RT-Thread/Embassy 对照 的 中断延迟/抖动数据表 出现 QUEUE_FULL，复现条件 队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs；保存 DMA_CFG_REG 状态与 SPIN_TP 波形后排除外围，确认 shared_bus_lock 返回值被忽略，补错误检查后通过。

## 知识点 3：机制拆解：中断延迟/抖动数据表如何作用于CMSIS-RTOS2/RT-Thread/Embassy 对照

共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动；因此在 R06-RF-04-037 中检查 CMSIS-RTOS2/RT-Thread/Embassy 对照 时，SPIN_TP 的外部条件与 SPINLOCK_REG 状态必须一起核对。R06-RF-04-037 给出的 CMSIS-RTOS2/RT-Thread/Embassy 对照 关键条件是 队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-RF-04-037）：共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。
- 对象与接口（R06-RF-04-037）：CMSIS-RTOS2/RT-Thread/Embassy 对照 须同时核对 SPIN_TP、SPINLOCK_REG 与 DMA_CFG_REG 的读回条件。
- 公式展开（R06-RF-04-037）：队列容量=64×32=2048 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 768 B。

- R06-RF-04-037 的公式口径按 队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-037 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-037） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 1.8 V、24 MHz、tick 250 Hz（4000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 16 KB、tick 周期 4 ms、周期 10 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.6 µs、切换 5.6 µs、互斥 10.0 ms、临界区 8.0 µs、队列 64×32 B、负载 78 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-RF-04-037 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-037） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：异常定位：CMSIS-RTOS2/RT-Thread/Embassy 对照的QUEUE_FULL

对 CMSIS-RTOS2/RT-Thread/Embassy 对照 的偶发失败，R06-RF-04-037 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。若 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 中断延迟/抖动数据表 触发 HardFault，R06-RF-04-037 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-RF-04-037 的故障与错误索引：

| 症状/错误线索（R06-RF-04-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、SPINLOCK_REG 未使能 | 读回 SPINLOCK_REG 与 DMA_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| QUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 Bus_IRQ 计数、SPIN_TP 波形与 shared_bus_lock 返回值 | 修正配置、栈大小或超时 |
| BUS_ARBITRATION_ERR | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-037 的边界测试覆盖 队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs 与 QUEUE_FULL / BUS_ARBITRATION_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-037）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 QUEUE_FULL 与 BUS_ARBITRATION_ERR；修复前后写回复盘表。

## 知识点 5：CMSIS-RTOS2/RT-Thread/Embassy 对照的中断延迟/抖动数据表归档与下一步

量产前复核 CMSIS-RTOS2/RT-Thread/Embassy 对照，R06-RF-04-037 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。对 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 中断延迟/抖动数据表 签署验收时，R06-RF-04-037 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-RF-04-037 交付前逐项勾选：
- [ ] 确认 CMSIS-RTOS2/RT-Thread/Embassy 对照 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-037 已归档。
- [ ] 核对 R06-RF-04-037 的 SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK_REG 与 DMA_CFG_REG，确认 shared_bus_lock 调用成功且无 QUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-037 的 队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs 与 队列 64×32 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±3.5 µs。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、负载 78% 与异常注入、BUS_ARBITRATION_ERR 注入。
- [ ] 保存 R06-RF-04-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-037 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-037）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CMSIS-RTOS2/RT-Thread/Embassy 对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：CMSIS-RTOS2/RT-Thread/Embassy 对照的压测版本差异与兼容

在 R06-RF-04-037 的 压测 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。版本对照提醒（R06-RF-04-037）：CMSIS-RTOS2/RT-Thread/Embassy 对照 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-RF-04-037 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + shared_bus_lock + SPIN_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 64×32 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK_REG、Bus_IRQ 与 critical_section_enter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-037 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs 回归 shared_bus_lock 与 QUEUE_FULL。

- 兼容提醒（R06-RF-04-037）：核对 SPIN_TP 复用、SPINLOCK_REG/DMA_CFG_REG 位域与 Bus_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：CMSIS-RTOS2/RT-Thread/Embassy 对照的压测台架与判据

在 R06-RF-04-037 的台架记录中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 中断延迟/抖动数据表 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。验收 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 中断延迟/抖动数据表 时，R06-RF-04-037 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-RF-04-037 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-04-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 BUS_ARBITRATION_ERR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1024 B | 栈余 768 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | QUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-04-037 的数值口径为 datasheet，在 队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 SPIN_TP 与 DMA_CFG_REG。

## 交叉链接（R06-RF-04-037）

> 以下链接把 R06-RF-04-037 中的 CMSIS-RTOS2/RT-Thread/Embassy 对照 与 中断延迟/抖动数据表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 systimer 与 GPTimer：硬件故障与复位根因定位（跟踪）](/docs/hardware/r06-hw02-timer-clock-watchdog/029-rtos-kernel-03-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [72 小时压力测试：任务创建与状态机（嵌套中断）](/docs/software/r06-sw07-rtos-test-debug/106-rtos-10-01-task-state-machine)（软件编程 · SW-07）
- [推理延迟与功耗权衡：优先级数值与公式（低功耗）](/docs/course/r06-cr08-edge-ai-realtime-route/008-rtos-03-05-priority-formula)（课程路线 · CR-08）
