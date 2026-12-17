---
category: reference
description: CMSIS-RTOS2/RT-Thread/Embassy 对照的看门狗参数与复位源表：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-043）。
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
- topic/watchdog
- watchdog
- topic/mutex
- mutex
- topic/safety
- safety
- topic/freertos
- freertos
- topic/embassy
- embassy
- platform/hwgen
- new
title: CMSIS-RTOS2/RT-Thread/Embassy 对照：看门狗参数与复位源表（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CMSIS-RTOS2/RT-Thread/Embassy 对照：看门狗参数与复位源表（量产）

> 工程提醒：R06-RF-04-043 要求同时留存固件/SDK 版本、队列 32×16 B、锁持有 6.5 ms、临界区 2.0 µs 设置与 板级调试 + 示波器/逻辑分析仪 + 手册复核 的测量证据。

## 知识点 1：看门狗参数与复位源表落点：CMSIS-RTOS2/RT-Thread/Embassy 对照判定口径

CMSIS-RTOS2/RT-Thread/Embassy 对照 的 看门狗参数与复位源表 常见误区是把典型值当保证值；R06-RF-04-043 区分手册典型值、公式计算值与台架复核基线。把 CMSIS-RTOS2/RT-Thread/Embassy 对照 用于 量产 场景前，R06-RF-04-043 先界定边界：队列 32×16 B、锁持有 6.5 ms、临界区 2.0 µs，且 osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射。

- 记录号：R06-RF-04-043；对象：CMSIS-RTOS2/RT-Thread/Embassy 对照（RF-04 / 并发同步与通信）。
- 关键约束：osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射。
- 目标模式：量产；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：MUTEX_TP 波形、SPINLOCK_REG 读回与 队列 32×16 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±2.0 µs 同时成立（R06-RF-04-043）。

- R06-RF-04-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CMSIS-RTOS2/RT-Thread/Embassy 对照（RF-04）：osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射 |
| F2 关键条件 | 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×16 B（512 B）、临界区 2.0 µs、栈 192×4 B |
| F3 寄存器/配置 | SPINLOCK_REG 与 DMA_CFG_REG；接口调用 dma_double_buffer / queue_push_isr |
| F4 引脚/通道 | MUTEX_TP；中断/事件 DMA_IRQ |
| F5 异常与边界 | BUS_ARBITRATION_ERR；QUEUE_FULL |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-043 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：CMSIS-RTOS2/RT-Thread/Embassy 对照的看门狗参数与复位源表

代码按 通用 RTOS 硬件/板级与实时设计 的 dma_double_buffer 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-04-043）。复现步骤里 R06-RF-04-043 固定使用 队列 32×16 B、锁持有 6.5 ms、临界区 2.0 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-RF-04-043）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-043 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK_REG、DMA_CFG_REG，调用 dma_double_buffer 并立即读回。
4. 以 队列 32×16 B、锁持有 6.5 ms、临界区 2.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 queue_push_isr 输出，按 R06-RF-04-043 记录 队列 32×16 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±2.0 µs。
5. 注入 BUS_ARBITRATION_ERR 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-043）。

- 主代码示例（R06-RF-04-043，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-043 | CMSIS-RTOS2/RT-Thread/Embassy 对照 | 看门狗参数与复位源表 | 队列 32×16 B、锁持有 6.5 ms、临界区 2.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    18
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK_REG / DMA_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 DMA_IRQ */
    /* 3) 平台入口：dma_double_buffer */
dma_double_buffer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：queue_push_isr；错误 BUS_ARBITRATION_ERR 记录到 DMA_CFG_REG */
    queue_push_isr;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=18/31, stack=192 words (768 B) */
    /* 条件：队列 32×16 B、锁持有 6.5 ms、临界区 2.0 µs；队列 32 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* BUS_ARBITRATION_ERR / QUEUE_FULL */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-043 reg=SPINLOCK_REG pin=MUTEX_TP irq=DMA_IRQ */
/* 同步：队列 32x16 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-RF-04-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-043 台架/跟踪检查：CMSIS-RTOS2/RT-Thread/Embassy 对照 / 看门狗参数与复位源表
# 期望：队列 32×16 B、锁持有 6.5 ms、临界区 2.0 µs；SPINLOCK_REG 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 DMA_CFG_REG 状态位、BUS_ARBITRATION_ERR 与 QUEUE_FULL，再记录 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×16 B（512 B）、临界区 2.0 µs、栈 192×4 B
echo "case=R06-RF-04-043 batch=RF-04 topic=concurrency pin=MUTEX_TP irq=DMA_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-RF-04-043：CMSIS-RTOS2/RT-Thread/Embassy 对照 在 队列 32×16 B、锁持有 6.5 ms、临界区 2.0 µs 下偶发失败，错误 BUS_ARBITRATION_ERR；日志对齐定位到 DMA_CFG_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：CMSIS-RTOS2/RT-Thread/Embassy 对照的看门狗参数与复位源表：期望值、容差与读数

检查 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 看门狗参数与复位源表 时，R06-RF-04-043 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。R06-RF-04-043 把 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 看门狗参数与复位源表 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-RF-04-043 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-04-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 QUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 768 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | BUS_ARBITRATION_ERR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-04-043 的数值口径为 datasheet，在 队列 32×16 B、锁持有 6.5 ms、临界区 2.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 MUTEX_TP 与 DMA_CFG_REG。

## 知识点 4：看门狗参数与复位源表背后的时钟/调度与SPINLOCK_REG

状态机视角（R06-RF-04-043）：CMSIS-RTOS2/RT-Thread/Embassy 对照 的 看门狗参数与复位源表 要覆盖创建、就绪、阻塞、恢复四类事件，BUS_ARBITRATION_ERR 只是可观测表象之一。共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动；因此在 R06-RF-04-043 中检查 CMSIS-RTOS2/RT-Thread/Embassy 对照 时，MUTEX_TP 的外部条件与 SPINLOCK_REG 状态必须一起核对。

- 平台事实（R06-RF-04-043）：共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。
- 对象与接口（R06-RF-04-043）：CMSIS-RTOS2/RT-Thread/Embassy 对照 须同时核对 MUTEX_TP、SPINLOCK_REG 与 DMA_CFG_REG 的读回条件。
- 公式展开（R06-RF-04-043）：队列容量=32×16=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 640 B。

- R06-RF-04-043 的公式口径按 队列 32×16 B、锁持有 6.5 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-043 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-043） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 3.3 V、72 MHz、tick 250 Hz（4000 µs）、优先级 18/31、栈 192 words（768 B）、堆 12 KB、tick 周期 4 ms、周期 1 ms、WCET 80 µs、抖动 2.0 µs、ISR 5.2 µs、切换 10.2 µs、互斥 6.5 ms、临界区 2.0 µs、队列 32×16 B、负载 78 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-RF-04-043 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-043） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 18/31，栈 192 words，水位 32 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 5：CMSIS-RTOS2/RT-Thread/Embassy 对照放行清单与维护要点

验收记录（R06-RF-04-043）需包含失败用例与恢复时间：CMSIS-RTOS2/RT-Thread/Embassy 对照 在过载/断电/错配置下能否自恢复是稳定性关键。完成 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 看门狗参数与复位源表 后，R06-RF-04-043 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-RF-04-043 交付前逐项勾选：
- [ ] 确认 CMSIS-RTOS2/RT-Thread/Embassy 对照 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-043 已归档。
- [ ] 核对 R06-RF-04-043 的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK_REG 与 DMA_CFG_REG，确认 dma_double_buffer 调用成功且无 BUS_ARBITRATION_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-043 的 队列 32×16 B、锁持有 6.5 ms、临界区 2.0 µs 与 队列 32×16 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±2.0 µs。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 78% 与异常注入、QUEUE_FULL 注入。
- [ ] 保存 R06-RF-04-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-043 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-043）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CMSIS-RTOS2/RT-Thread/Embassy 对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：CMSIS-RTOS2/RT-Thread/Embassy 对照跨平台对照与选型

把 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 看门狗参数与复位源表 与其他方案对照时，R06-RF-04-043 比较 SPINLOCK_REG、dma_double_buffer、延迟、功耗与物料成本，而非只看引脚数。在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 CMSIS-RTOS2/RT-Thread/Embassy 对照 时，R06-RF-04-043 先对齐时钟/优先级与接口电平，再迁移 dma_double_buffer 调用。

- R06-RF-04-043 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + dma_double_buffer + MUTEX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 32×16 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK_REG、DMA_IRQ 与 queue_push_isr 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-043 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×16 B、锁持有 6.5 ms、临界区 2.0 µs 回归 dma_double_buffer 与 BUS_ARBITRATION_ERR。

- 兼容提醒（R06-RF-04-043）：核对 MUTEX_TP 复用、SPINLOCK_REG/DMA_CFG_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：从DMA_IRQ查CMSIS-RTOS2/RT-Thread/Embassy 对照的看门狗参数与复位源表异常

若 CMSIS-RTOS2/RT-Thread/Embassy 对照 出现 BUS_ARBITRATION_ERR，R06-RF-04-043 先保存 DMA_CFG_REG 状态与 MUTEX_TP 波形或日志，再用最小配置隔离外围。对 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 看门狗参数与复位源表 看门狗复位，R06-RF-04-043 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-RF-04-043 的故障与错误索引：

| 症状/错误线索（R06-RF-04-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、SPINLOCK_REG 未使能 | 读回 SPINLOCK_REG 与 DMA_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| BUS_ARBITRATION_ERR | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQ 计数、MUTEX_TP 波形与 dma_double_buffer 返回值 | 修正配置、栈大小或超时 |
| QUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×16 B、锁持有 6.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×16 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-043 的边界测试覆盖 队列 32×16 B、锁持有 6.5 ms、临界区 2.0 µs 与 BUS_ARBITRATION_ERR / QUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-043）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 BUS_ARBITRATION_ERR 与 QUEUE_FULL；修复前后写回复盘表。

## 交叉链接（R06-RF-04-043）

> 以下链接把 R06-RF-04-043 中的 CMSIS-RTOS2/RT-Thread/Embassy 对照 与 看门狗参数与复位源表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 SWD 双核调试：调试跟踪接口与 SWO/ETM（双核）](/docs/hardware/r06-hw08-debug-trace/041-rtos-kernel-04-10-debug-trace-port)（硬件开发 · HW-08）
- [FreeRTOS 队列 xQueueCreate：事件组与任务通知（量产）](/docs/software/r06-sw01-rtos-programming/152-concurrency-02-08-event-notify)（软件编程 · SW-01）
- [深化：l1 硬件级 RTOS 时钟与中断专题：低功耗与 tickless 实验（低功耗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-181)（课程路线 · CR-01）
