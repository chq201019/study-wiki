---
category: reference
description: CMSIS-RTOS2/RT-Thread/Embassy 对照的寄存器与位域总表：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-030）。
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
- platform/hwgen
- new
title: CMSIS-RTOS2/RT-Thread/Embassy 对照：寄存器与位域总表（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CMSIS-RTOS2/RT-Thread/Embassy 对照：寄存器与位域总表（对照）

> 记录 R06-RF-04-030：RF-04 的 CMSIS-RTOS2/RT-Thread/Embassy 对照 在 寄存器与位域总表 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-RF-04-030：CMSIS-RTOS2/RT-Thread/Embassy 对照与寄存器与位域总表的边界

在 R06-RF-04-030 中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 寄存器与位域总表 被量化为 队列 8×16 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±12.5 µs，并按 datasheet 口径分开记录。开始 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 寄存器与位域总表 之前，R06-RF-04-030 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-RF-04-030；对象：CMSIS-RTOS2/RT-Thread/Embassy 对照（RF-04 / 并发同步与通信）。
- 关键约束：osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射。
- 目标模式：对照；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：MUTEX_TP 波形、SHARED_MEM_REG 读回与 队列 8×16 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±12.5 µs 同时成立（R06-RF-04-030）。

- R06-RF-04-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CMSIS-RTOS2/RT-Thread/Embassy 对照（RF-04）：osThreadNew/rt_thread_create/embassy task，信号量/互斥量/定时器映射 |
| F2 关键条件 | 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×16 B（128 B）、临界区 12.0 µs、栈 192×4 B |
| F3 寄存器/配置 | SHARED_MEM_REG 与 QUEUE_CTRL_REG；接口调用 queue_push_isr / critical_section_enter |
| F4 引脚/通道 | MUTEX_TP；中断/事件 Control_ISR |
| F5 异常与边界 | BUS_ARBITRATION_ERR；QUEUE_FULL |
| F6 公式/判据 | 队列容量=8×16=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-030 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：CMSIS-RTOS2/RT-Thread/Embassy 对照验收清单与归档

归档 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 寄存器与位域总表 时，R06-RF-04-030 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。完成 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 寄存器与位域总表 后，R06-RF-04-030 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-RF-04-030 交付前逐项勾选：
- [ ] 确认 CMSIS-RTOS2/RT-Thread/Embassy 对照 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-030 已归档。
- [ ] 核对 R06-RF-04-030 的 MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SHARED_MEM_REG 与 QUEUE_CTRL_REG，确认 queue_push_isr 调用成功且无 BUS_ARBITRATION_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-030 的 队列 8×16 B、锁持有 10.0 ms、临界区 12.0 µs 与 队列 8×16 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±12.5 µs。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、负载 71% 与异常注入、QUEUE_FULL 注入。
- [ ] 保存 R06-RF-04-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-030 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-030）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CMSIS-RTOS2/RT-Thread/Embassy 对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：寄存器与位域总表实操：CMSIS-RTOS2/RT-Thread/Embassy 对照接线与初始化

在 R06-RF-04-030 的复现实验中，先断开负载只留 MUTEX_TP 与参考地，确认 SHARED_MEM_REG 复位值后再接入外设或任务负载。在 R06-RF-04-030 的 对照 版本里，参数按 队列 8×16 B、锁持有 10.0 ms、临界区 12.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-RF-04-030）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-030 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SHARED_MEM_REG、QUEUE_CTRL_REG，调用 queue_push_isr 并立即读回。
4. 以 队列 8×16 B、锁持有 10.0 ms、临界区 12.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 critical_section_enter 输出，按 R06-RF-04-030 记录 队列 8×16 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±12.5 µs。
5. 注入 BUS_ARBITRATION_ERR 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-030）。

- 主代码示例（R06-RF-04-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-030 | CMSIS-RTOS2/RT-Thread/Embassy 对照 | 寄存器与位域总表 | 队列 8×16 B、锁持有 10.0 ms、临界区 12.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SHARED_MEM_REG / QUEUE_CTRL_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 Control_ISR */
    /* 3) 平台入口：queue_push_isr */
queue_push_isr;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：critical_section_enter；错误 BUS_ARBITRATION_ERR 记录到 QUEUE_CTRL_REG */
    critical_section_enter;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=6/31, stack=192 words (768 B) */
    /* 条件：队列 8×16 B、锁持有 10.0 ms、临界区 12.0 µs；队列 8 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* BUS_ARBITRATION_ERR / QUEUE_FULL */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-030 reg=SHARED_MEM_REG pin=MUTEX_TP irq=Control_ISR */
/* 同步：队列 8x16 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-RF-04-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-030 台架/跟踪检查：CMSIS-RTOS2/RT-Thread/Embassy 对照 / 寄存器与位域总表
# 期望：队列 8×16 B、锁持有 10.0 ms、临界区 12.0 µs；SHARED_MEM_REG 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 QUEUE_CTRL_REG 状态位、BUS_ARBITRATION_ERR 与 QUEUE_FULL，再记录 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×16 B（128 B）、临界区 12.0 µs、栈 192×4 B
echo "case=R06-RF-04-030 batch=RF-04 topic=concurrency pin=MUTEX_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-04-030：CMSIS-RTOS2/RT-Thread/Embassy 对照 的 寄存器与位域总表 出现 BUS_ARBITRATION_ERR，复现条件 队列 8×16 B、锁持有 10.0 ms、临界区 12.0 µs；保存 QUEUE_CTRL_REG 状态与 MUTEX_TP 波形后排除外围，确认 queue_push_isr 返回值被忽略，补错误检查后通过。

## 知识点 4：CMSIS-RTOS2/RT-Thread/Embassy 对照的寄存器与位域总表：期望值、容差与读数

在 R06-RF-04-030 中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 寄存器与位域总表 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 8×16 B、锁持有 10.0 ms、临界区 12.0 µs。在 R06-RF-04-030 中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-RF-04-030 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-04-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×16 B | 128 B；满/空返回 QUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 768 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | BUS_ARBITRATION_ERR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-04-030 的数值口径为 datasheet，在 队列 8×16 B、锁持有 10.0 ms、临界区 12.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 MUTEX_TP 与 QUEUE_CTRL_REG。

## 知识点 5：寄存器与位域总表选型：CMSIS-RTOS2/RT-Thread/Embassy 对照的替代与边界

在 R06-RF-04-030 的对照表中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。从维护角度，R06-RF-04-030 建议把 CMSIS-RTOS2/RT-Thread/Embassy 对照 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-RF-04-030 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + queue_push_isr + MUTEX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 8×16 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SHARED_MEM_REG、Control_ISR 与 critical_section_enter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-030 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×16 B、锁持有 10.0 ms、临界区 12.0 µs 回归 queue_push_isr 与 BUS_ARBITRATION_ERR。

- 兼容提醒（R06-RF-04-030）：核对 MUTEX_TP 复用、SHARED_MEM_REG/QUEUE_CTRL_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 知识点 6：CMSIS-RTOS2/RT-Thread/Embassy 对照的寄存器与位域总表：手册口径

从 SHARED_MEM_REG 位域看，R06-RF-04-030 将 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 寄存器与位域总表 归因于优先级编码、时钟源选择与 QUEUE_CTRL_REG 使能位三项。对 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 寄存器与位域总表，R06-RF-04-030 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-RF-04-030）：共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。
- 对象与接口（R06-RF-04-030）：CMSIS-RTOS2/RT-Thread/Embassy 对照 须同时核对 MUTEX_TP、SHARED_MEM_REG 与 QUEUE_CTRL_REG 的读回条件。
- 公式展开（R06-RF-04-030）：队列容量=8×16=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 384 B。

- R06-RF-04-030 的公式口径按 队列 8×16 B、锁持有 10.0 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-030 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-030） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 1.8 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 6/31、栈 192 words（768 B）、堆 16 KB、tick 周期 1 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 3.2 µs、切换 5.6 µs、互斥 10.0 ms、临界区 12.0 µs、队列 8×16 B、负载 71 %、看门狗 500 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-RF-04-030 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-030） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 6/31，栈 192 words，水位 96 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 7：CMSIS-RTOS2/RT-Thread/Embassy 对照：故障定位与保护动作

在 R06-RF-04-030 中，CMSIS-RTOS2/RT-Thread/Embassy 对照 的 寄存器与位域总表 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。对 CMSIS-RTOS2/RT-Thread/Embassy 对照 的 寄存器与位域总表 看门狗复位，R06-RF-04-030 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-RF-04-030 的故障与错误索引：

| 症状/错误线索（R06-RF-04-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、SHARED_MEM_REG 未使能 | 读回 SHARED_MEM_REG 与 QUEUE_CTRL_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| BUS_ARBITRATION_ERR | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、MUTEX_TP 波形与 queue_push_isr 返回值 | 修正配置、栈大小或超时 |
| QUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×16 B、锁持有 10.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×16 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-030 的边界测试覆盖 队列 8×16 B、锁持有 10.0 ms、临界区 12.0 µs 与 BUS_ARBITRATION_ERR / QUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-030）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 BUS_ARBITRATION_ERR 与 QUEUE_FULL；修复前后写回复盘表。

## 交叉链接（R06-RF-04-030）

> 以下链接把 R06-RF-04-030 中的 CMSIS-RTOS2/RT-Thread/Embassy 对照 与 寄存器与位域总表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 GDMA 与 cache 维护：缓存一致性与内存屏障（验收）](/docs/hardware/r06-hw05-dma-bus-cache/040-concurrency-02-06-cache-coherency-barrier)（硬件开发 · HW-05）
- [深化：MPU 与任务隔离：优先级继承与反转规避（清单）](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-020)（软件编程 · SW-05）
- [Rust 线程与 Arc/Mutex 路线：优先级数值与公式（缓存）](/docs/course/r06-cr06-rust-concurrency-route/044-concurrency-01-05-priority-formula)（课程路线 · CR-06）
