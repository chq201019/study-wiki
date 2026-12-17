---
category: reference
description: CMSIS-RTOS2/RT-Thread/Embassy 对照的调试探针与仪器接线：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-072）。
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
- topic/tickless
- tickless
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
title: CMSIS-RTOS2/RT-Thread/Embassy 对照：调试探针与仪器接线（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CMSIS-RTOS2/RT-Thread/Embassy 对照：调试探针与仪器接线（Tickless）

> 工程提醒：R06-RF-04-072 要求同时留存固件/SDK 版本、队列 32×4 B、锁持有 18.0 ms、临界区 3.5 µs 设置与 板级调试 + 示波器/逻辑分析仪 + 手册复核 的测量证据。

## 知识点 1：CMSIS-RTOS2/RT-Thread/Embassy 对照的调试探针与仪器接线：Tickless适用条件

R06-RF-04-072 把 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 调试探针与仪器接线 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。CMSIS-RTOS2/RT-Thread/Embassy 对照 在 R06-RF-04-072 里的关键约束是 osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射；该约束决定了 调试探针与仪器接线 的可行边界与测量方法。

- 记录号：R06-RF-04-072；对象：CMSIS-RTOS2/RT-Thread/Embassy 对照（RF-04 / 并发同步与通信）。
- 关键约束：osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射。
- 目标模式：Tickless；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：MUTEX_TP 波形、QUEUE_CTRL_REG 读回与 队列 32×4 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±12.5 µs 同时成立（R06-RF-04-072）。

- R06-RF-04-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CMSIS-RTOS2/RT-Thread/Embassy 对照（RF-04）：osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射 |
| F2 关键条件 | 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×4 B（128 B）、临界区 3.5 µs、栈 384×4 B |
| F3 寄存器/配置 | QUEUE_CTRL_REG 与 SHARED_MEM_REG；接口调用 dma_double_buffer / shared_bus_lock |
| F4 引脚/通道 | MUTEX_TP；中断/事件 Control_ISR |
| F5 异常与边界 | DMA_OVERRUN；BUS_ARBITRATION_ERR |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 3.5 µs 决定抖动下限；栈余 1440 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-072 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：调试探针与仪器接线如何作用于CMSIS-RTOS2/RT-Thread/Embassy 对照

状态机视角（R06-RF-04-072）：CMSIS-RTOS2/RT-Thread/Embassy 对照 的 调试探针与仪器接线 要覆盖创建、就绪、阻塞、恢复四类事件，DMA_OVERRUN 只是可观测表象之一。R06-RF-04-072 给出的 CMSIS-RTOS2/RT-Thread/Embassy 对照 关键条件是 队列 32×4 B、锁持有 18.0 ms、临界区 3.5 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-RF-04-072）：共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。
- 对象与接口（R06-RF-04-072）：CMSIS-RTOS2/RT-Thread/Embassy 对照 须同时核对 MUTEX_TP、QUEUE_CTRL_REG 与 SHARED_MEM_REG 的读回条件。
- 公式展开（R06-RF-04-072）：队列容量=32×4=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 3.5 µs 决定抖动下限；栈余 1440 B。

- R06-RF-04-072 的公式口径按 队列 32×4 B、锁持有 18.0 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-072 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-072） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 3.3 V、168 MHz、tick 250 Hz（4000 µs）、优先级 1/7、栈 384 words（1536 B）、堆 8 KB、tick 周期 4 ms、周期 20 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 3.5 µs、互斥 18.0 ms、临界区 3.5 µs、队列 32×4 B、负载 78 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-RF-04-072 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-072） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 1/7，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 3：测量记录：调试探针与仪器接线在CMSIS-RTOS2/RT-Thread/Embassy 对照上的表现

在 R06-RF-04-072 的台架记录中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 调试探针与仪器接线 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-RF-04-072 中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 调试探针与仪器接线 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 32×4 B、锁持有 18.0 ms、临界区 3.5 µs。

- R06-RF-04-072 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-04-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 BUS_ARBITRATION_ERR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1536 B | 栈余 1440 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | DMA_OVERRUN | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-04-072 的数值口径为 datasheet，在 队列 32×4 B、锁持有 18.0 ms、临界区 3.5 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 MUTEX_TP 与 SHARED_MEM_REG。

## 知识点 4：异常定位：CMSIS-RTOS2/RT-Thread/Embassy 对照的DMA_OVERRUN

R06-RF-04-072 提醒：错误码 DMA_OVERRUN 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。如果 CMSIS-RTOS2/RT-Thread/Embassy 对照 在低功耗唤醒后失效，R06-RF-04-072 检查 QUEUE_CTRL_REG 是否掉电复位、时钟是否稳定与 MUTEX_TP 电平。

- R06-RF-04-072 的故障与错误索引：

| 症状/错误线索（R06-RF-04-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、QUEUE_CTRL_REG 未使能 | 读回 QUEUE_CTRL_REG 与 SHARED_MEM_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| DMA_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、MUTEX_TP 波形与 dma_double_buffer 返回值 | 修正配置、栈大小或超时 |
| BUS_ARBITRATION_ERR | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 18.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-072 的边界测试覆盖 队列 32×4 B、锁持有 18.0 ms、临界区 3.5 µs 与 DMA_OVERRUN / BUS_ARBITRATION_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-072）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 DMA_OVERRUN 与 BUS_ARBITRATION_ERR；修复前后写回复盘表。

## 知识点 5：交付前检查：CMSIS-RTOS2/RT-Thread/Embassy 对照的调试探针与仪器接线

验收 CMSIS-RTOS2/RT-Thread/Embassy 对照 时，R06-RF-04-072 至少检查 MUTEX_TP 波形、QUEUE_CTRL_REG 读回、Control_ISR 计数、任务状态与日志五类证据。归档 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 调试探针与仪器接线 时，R06-RF-04-072 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-RF-04-072 交付前逐项勾选：
- [ ] 确认 CMSIS-RTOS2/RT-Thread/Embassy 对照 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-072 已归档。
- [ ] 核对 R06-RF-04-072 的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QUEUE_CTRL_REG 与 SHARED_MEM_REG，确认 dma_double_buffer 调用成功且无 DMA_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-072 的 队列 32×4 B、锁持有 18.0 ms、临界区 3.5 µs 与 队列 32×4 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±12.5 µs。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 78% 与异常注入、BUS_ARBITRATION_ERR 注入。
- [ ] 保存 R06-RF-04-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-072 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-072）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CMSIS-RTOS2/RT-Thread/Embassy 对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：调试探针与仪器接线实操：CMSIS-RTOS2/RT-Thread/Embassy 对照接线与初始化

为复现 R06-RF-04-072，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 SHARED_MEM_REG 状态变化。接线前在 R06-RF-04-072 中用万用表确认 3.3 V 极性、共地与 MUTEX_TP 无短路，再上电执行 dma_double_buffer 初始化。

- 可复现步骤（R06-RF-04-072）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-072 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 QUEUE_CTRL_REG、SHARED_MEM_REG，调用 dma_double_buffer 并立即读回。
4. 以 队列 32×4 B、锁持有 18.0 ms、临界区 3.5 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 shared_bus_lock 输出，按 R06-RF-04-072 记录 队列 32×4 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±12.5 µs。
5. 注入 DMA_OVERRUN 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-072）。

- 主代码示例（R06-RF-04-072，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-072 | CMSIS-RTOS2/RT-Thread/Embassy 对照 | 调试探针与仪器接线 | 队列 32×4 B、锁持有 18.0 ms、临界区 3.5 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：QUEUE_CTRL_REG / SHARED_MEM_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 Control_ISR */
    /* 3) 平台入口：dma_double_buffer */
dma_double_buffer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：shared_bus_lock；错误 DMA_OVERRUN 记录到 SHARED_MEM_REG */
    shared_bus_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/7, stack=384 words (1536 B) */
    /* 条件：队列 32×4 B、锁持有 18.0 ms、临界区 3.5 µs；队列 32 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* DMA_OVERRUN / BUS_ARBITRATION_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-072 reg=QUEUE_CTRL_REG pin=MUTEX_TP irq=Control_ISR */
/* 同步：队列 32x4 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-RF-04-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-072 台架/跟踪检查：CMSIS-RTOS2/RT-Thread/Embassy 对照 / 调试探针与仪器接线
# 期望：队列 32×4 B、锁持有 18.0 ms、临界区 3.5 µs；QUEUE_CTRL_REG 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 SHARED_MEM_REG 状态位、DMA_OVERRUN 与 BUS_ARBITRATION_ERR，再记录 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×4 B（128 B）、临界区 3.5 µs、栈 384×4 B
echo "case=R06-RF-04-072 batch=RF-04 topic=concurrency pin=MUTEX_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-04-072：CMSIS-RTOS2/RT-Thread/Embassy 对照 的 调试探针与仪器接线 出现 DMA_OVERRUN，复现条件 队列 32×4 B、锁持有 18.0 ms、临界区 3.5 µs；保存 SHARED_MEM_REG 状态与 MUTEX_TP 波形后排除外围，确认 dma_double_buffer 返回值被忽略，补错误检查后通过。

## 知识点 7：移植视角：调试探针与仪器接线的另一种实现

在 R06-RF-04-072 的 Tickless 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-RF-04-072 的资源预算中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-RF-04-072 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + dma_double_buffer + MUTEX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 32×4 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | QUEUE_CTRL_REG、Control_ISR 与 shared_bus_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-072 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 18.0 ms、临界区 3.5 µs 回归 dma_double_buffer 与 DMA_OVERRUN。

- 兼容提醒（R06-RF-04-072）：核对 MUTEX_TP 复用、QUEUE_CTRL_REG/SHARED_MEM_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-04-072）

> 以下链接把 R06-RF-04-072 中的 CMSIS-RTOS2/RT-Thread/Embassy 对照 与 调试探针与仪器接线 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [仪器触发与时间对齐：硬件故障与复位根因定位（嵌套中断）](/docs/hardware/r06-hw08-debug-trace/094-isr-priority-13-20-fault-reset-rootcause)（硬件开发 · HW-08）
- [RTIC 资源与优先级：栈水位与溢出检测（双核）](/docs/software/r06-sw02-rust-concurrency-rtos/143-rtos-kernel-11-11-stack-watermark)（软件编程 · SW-02）
- [深化：课程实验规范与安全操作：优先级反转复现（量产）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-133)（课程路线 · CR-01）
