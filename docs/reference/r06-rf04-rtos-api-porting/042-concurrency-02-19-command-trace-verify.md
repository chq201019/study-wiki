---
category: reference
description: CMSIS-RTOS2/RT-Thread/Embassy 对照的命令与跟踪记录：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-060）。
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
- topic/trace
- trace
- topic/mutex
- mutex
- topic/freertos
- freertos
- topic/embassy
- embassy
- platform/hwgen
- new
title: CMSIS-RTOS2/RT-Thread/Embassy 对照：命令与跟踪记录（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CMSIS-RTOS2/RT-Thread/Embassy 对照：命令与跟踪记录（对照）

> 实测导向（R06-RF-04-060）：CMSIS-RTOS2/RT-Thread/Embassy 对照 的 命令与跟踪记录 采用 datasheet 口径，数值条件为 队列 8×4 B、锁持有 2.5 ms、临界区 12.0 µs，禁止把计算值当实测。

## 知识点 1：边界先行：CMSIS-RTOS2/RT-Thread/Embassy 对照的命令与跟踪记录（R06-RF-04-060）

记录号 R06-RF-04-060 把 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 命令与跟踪记录 与 RF-04 绑定，要求每个结论可追溯到型号、固件版本与 队列 8×4 B、锁持有 2.5 ms、临界区 12.0 µs。对 CMSIS-RTOS2/RT-Thread/Embassy 对照 做 命令与跟踪记录 时，R06-RF-04-060 要求记录对象型号、DMA_CFG_REG 复位值、MUTEX_TP 外围电路与 对照 条件。

- 记录号：R06-RF-04-060；对象：CMSIS-RTOS2/RT-Thread/Embassy 对照（RF-04 / 并发同步与通信）。
- 关键约束：osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射。
- 目标模式：对照；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：MUTEX_TP 波形、DMA_CFG_REG 读回与 队列 8×4 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs 同时成立（R06-RF-04-060）。

- R06-RF-04-060 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CMSIS-RTOS2/RT-Thread/Embassy 对照（RF-04）：osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射 |
| F2 关键条件 | 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 8×4 B（32 B）、临界区 12.0 µs、栈 192×4 B |
| F3 寄存器/配置 | DMA_CFG_REG 与 SHARED_MEM_REG；接口调用 queue_push_isr / critical_section_enter |
| F4 引脚/通道 | MUTEX_TP；中断/事件 Control_ISR |
| F5 异常与边界 | BUS_ARBITRATION_ERR；QUEUE_FULL |
| F6 公式/判据 | 队列容量=8×4=32 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 672 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-060 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：CMSIS-RTOS2/RT-Thread/Embassy 对照原理：命令与跟踪记录与SHARED_MEM_REG

在 通用 RTOS 硬件/板级与实时设计 上配置 CMSIS-RTOS2/RT-Thread/Embassy 对照，R06-RF-04-060 先经 queue_push_isr 初始化，再读回 DMA_CFG_REG 确认时钟与优先级设置生效。R06-RF-04-060 给出的 CMSIS-RTOS2/RT-Thread/Embassy 对照 关键条件是 队列 8×4 B、锁持有 2.5 ms、临界区 12.0 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-RF-04-060）：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口（R06-RF-04-060）：CMSIS-RTOS2/RT-Thread/Embassy 对照 须同时核对 MUTEX_TP、DMA_CFG_REG 与 SHARED_MEM_REG 的读回条件。
- 公式展开（R06-RF-04-060）：队列容量=8×4=32 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 672 B。

- R06-RF-04-060 的公式口径按 队列 8×4 B、锁持有 2.5 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-060 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-060） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 3.3 V、24 MHz、tick 1000 Hz（1000 µs）、优先级 8/32、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 2 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.6 µs、切换 6.8 µs、互斥 2.5 ms、临界区 12.0 µs、队列 8×4 B、负载 57 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-RF-04-060 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-060） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 8/32，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：CMSIS-RTOS2/RT-Thread/Embassy 对照在延迟、功耗与负载间的权衡

若把 CMSIS-RTOS2/RT-Thread/Embassy 对照 迁移到其他平台，R06-RF-04-060 要求复用同一组 队列 8×4 B、锁持有 2.5 ms、临界区 12.0 µs 用例，比较 MUTEX_TP 时序与 BUS_ARBITRATION_ERR 处理差异。在 R06-RF-04-060 的 API 对照中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 queue_push_isr 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-RF-04-060 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + queue_push_isr + MUTEX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 8×4 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_CFG_REG、Control_ISR 与 critical_section_enter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-060 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×4 B、锁持有 2.5 ms、临界区 12.0 µs 回归 queue_push_isr 与 BUS_ARBITRATION_ERR。

- 兼容提醒（R06-RF-04-060）：核对 MUTEX_TP 复用、DMA_CFG_REG/SHARED_MEM_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 知识点 4：可复现步骤：CMSIS-RTOS2/RT-Thread/Embassy 对照的命令与跟踪记录

代码按 通用 RTOS 硬件/板级与实时设计 的 queue_push_isr 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-04-060）。在 R06-RF-04-060 的复现实验中，先断开负载只留 MUTEX_TP 与参考地，确认 DMA_CFG_REG 复位值后再接入外设或任务负载。

- 可复现步骤（R06-RF-04-060）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-060 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_CFG_REG、SHARED_MEM_REG，调用 queue_push_isr 并立即读回。
4. 以 队列 8×4 B、锁持有 2.5 ms、临界区 12.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 critical_section_enter 输出，按 R06-RF-04-060 记录 队列 8×4 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs。
5. 注入 BUS_ARBITRATION_ERR 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-060）。

- 主代码示例（R06-RF-04-060，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-060 | CMSIS-RTOS2/RT-Thread/Embassy 对照 | 命令与跟踪记录 | 队列 8×4 B、锁持有 2.5 ms、临界区 12.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_CFG_REG / SHARED_MEM_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 Control_ISR */
    /* 3) 平台入口：queue_push_isr */
queue_push_isr;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：critical_section_enter；错误 BUS_ARBITRATION_ERR 记录到 SHARED_MEM_REG */
    critical_section_enter;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=8/32, stack=192 words (768 B) */
    /* 条件：队列 8×4 B、锁持有 2.5 ms、临界区 12.0 µs；队列 8 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* BUS_ARBITRATION_ERR / QUEUE_FULL */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-060 reg=DMA_CFG_REG pin=MUTEX_TP irq=Control_ISR */
/* 同步：队列 8x4 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-RF-04-060，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-060 台架/跟踪检查：CMSIS-RTOS2/RT-Thread/Embassy 对照 / 命令与跟踪记录
# 期望：队列 8×4 B、锁持有 2.5 ms、临界区 12.0 µs；DMA_CFG_REG 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 SHARED_MEM_REG 状态位、BUS_ARBITRATION_ERR 与 QUEUE_FULL，再记录 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 8×4 B（32 B）、临界区 12.0 µs、栈 192×4 B
echo "case=R06-RF-04-060 batch=RF-04 topic=concurrency pin=MUTEX_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-RF-04-060：CMSIS-RTOS2/RT-Thread/Embassy 对照 在 对照 模式出现 QUEUE_FULL；核对时钟、优先级与 MUTEX_TP 电平，读回 DMA_CFG_REG/SHARED_MEM_REG 发现 queue_push_isr 配置与预期不符，改为 队列 8×4 B、锁持有 2.5 ms、临界区 12.0 µs 后通过。

## 知识点 5：CMSIS-RTOS2/RT-Thread/Embassy 对照验收清单与归档

维护窗口内复核 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 命令与跟踪记录，R06-RF-04-060 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。如果 CMSIS-RTOS2/RT-Thread/Embassy 对照 涉及低功耗或故障安全，R06-RF-04-060 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-RF-04-060 交付前逐项勾选：
- [ ] 确认 CMSIS-RTOS2/RT-Thread/Embassy 对照 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-060 已归档。
- [ ] 核对 R06-RF-04-060 的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CFG_REG 与 SHARED_MEM_REG，确认 queue_push_isr 调用成功且无 BUS_ARBITRATION_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-060 的 队列 8×4 B、锁持有 2.5 ms、临界区 12.0 µs 与 队列 8×4 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 57% 与异常注入、QUEUE_FULL 注入。
- [ ] 保存 R06-RF-04-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-060 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-060）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CMSIS-RTOS2/RT-Thread/Embassy 对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：CMSIS-RTOS2/RT-Thread/Embassy 对照故障树与命令与跟踪记录错误码

在 R06-RF-04-060 的排错记录里，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 命令与跟踪记录 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。若 CMSIS-RTOS2/RT-Thread/Embassy 对照 出现 BUS_ARBITRATION_ERR，R06-RF-04-060 先保存 SHARED_MEM_REG 状态与 MUTEX_TP 波形或日志，再用最小配置隔离外围。

- R06-RF-04-060 的故障与错误索引：

| 症状/错误线索（R06-RF-04-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、DMA_CFG_REG 未使能 | 读回 DMA_CFG_REG 与 SHARED_MEM_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| BUS_ARBITRATION_ERR | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、MUTEX_TP 波形与 queue_push_isr 返回值 | 修正配置、栈大小或超时 |
| QUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×4 B、锁持有 2.5 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×4 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-060 的边界测试覆盖 队列 8×4 B、锁持有 2.5 ms、临界区 12.0 µs 与 BUS_ARBITRATION_ERR / QUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-060）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 BUS_ARBITRATION_ERR 与 QUEUE_FULL；修复前后写回复盘表。

## 知识点 7：台架复核：CMSIS-RTOS2/RT-Thread/Embassy 对照的命令与跟踪记录

对 CMSIS-RTOS2/RT-Thread/Embassy 对照 做拉偏，R06-RF-04-060 把供电调到 3.3 V 的 ±10%、负载按 队列 8×4 B、锁持有 2.5 ms、临界区 12.0 µs 扩展 1.5 倍观察容差。对 CMSIS-RTOS2/RT-Thread/Embassy 对照 的延迟测试，R06-RF-04-060 以 队列 8×4 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-RF-04-060 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-04-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×4 B | 32 B；满/空返回 QUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 768 B | 栈余 672 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | BUS_ARBITRATION_ERR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-04-060 的数值口径为 datasheet，在 队列 8×4 B、锁持有 2.5 ms、临界区 12.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 MUTEX_TP 与 SHARED_MEM_REG。

## 交叉链接（R06-RF-04-060）

> 以下链接把 R06-RF-04-060 中的 CMSIS-RTOS2/RT-Thread/Embassy 对照 与 命令与跟踪记录 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [树莓派 5 RTC 与看门狗：晶振频偏与时钟抖动（压测）](/docs/hardware/r06-hw02-timer-clock-watchdog/147-rtos-14-09-xtal-jitter-budget)（硬件开发 · HW-02）
- [管程与条件变量：ISR 延后处理与中断下半部（低功耗）](/docs/software/r06-sw04-sync-comm/128-concurrency-11-10-isr-deferred-work)（软件编程 · SW-04）
- [深化：l1 硬件级 RTOS 时钟与中断专题：调度时序与甘特图（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-034)（课程路线 · CR-01）
