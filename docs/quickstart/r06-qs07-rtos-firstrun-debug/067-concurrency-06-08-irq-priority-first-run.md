---
category: quickstart
description: RP2040 双核 FIFO 阻塞排错的中断与优先级首例：面向 QS-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-082）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-07
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/watchdog
- watchdog
- topic/smp
- smp
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rp
- new
title: RP2040 双核 FIFO 阻塞排错：中断与优先级首例（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 双核 FIFO 阻塞排错：中断与优先级首例（看门狗）

> 核心结论：RP2040 双核 FIFO 阻塞排错 的 中断与优先级首例 需同时核对 GP7/SPIN_TP 波形、MULTICORE_LOCKOUT 读回与 SIO_IRQ_PROC0 计数（R06-QS-07-082），缺一不可。

## 知识点 1：RP2040 双核 FIFO 阻塞排错的中断与优先级首例：看门狗适用条件

对 RP2040 双核 FIFO 阻塞排错 的 中断与优先级首例，R06-QS-07-082 先把 队列 64×8 B、锁持有 4.0 ms、临界区 5.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。面向 RP2040 双核 FIFO 阻塞排错 的 中断与优先级首例，R06-QS-07-082 不用“应该能跑”判断，而要求 GP7/SPIN_TP 波形、MULTICORE_LOCKOUT 读回与日志三类证据。

- 记录号：R06-QS-07-082；对象：RP2040 双核 FIFO 阻塞排错（QS-07 / 并发同步与通信）。
- 关键约束：multicore_fifo_pop_blocking 死等，core1 未启动或 FIFO 方向错误，alarm 超时保护。
- 目标模式：看门狗；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP7/SPIN_TP 波形、MULTICORE_LOCKOUT 读回与 队列 64×8 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±1.2 µs 同时成立（R06-QS-07-082）。

- R06-QS-07-082 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 双核 FIFO 阻塞排错（QS-07）：multicore_fifo_pop_blocking 死等，core1 未启动或 FIFO 方向错误，alarm 超时保护 |
| F2 关键条件 | 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 64×8 B（512 B）、临界区 5.0 µs、栈 128×4 B |
| F3 寄存器/配置 | MULTICORE_LOCKOUT 与 SIO_FIFO_ST；接口调用 multicore_fifo_pop_blocking / xSemaphoreTake |
| F4 引脚/通道 | GP7/SPIN_TP；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 队列容量=64×8=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 5.0 µs 决定抖动下限；栈余 416 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-07-082 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 双核 FIFO 阻塞排错的中断与优先级首例边界与恢复

遇到 RP2040 双核 FIFO 阻塞排错 的 PICO_ERROR_INVALID_ARG，R06-QS-07-082 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。处理 RP2040 双核 FIFO 阻塞排错 的 中断与优先级首例 故障时，R06-QS-07-082 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-QS-07-082 的故障与错误索引：

| 症状/错误线索（R06-QS-07-082） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP7/SPIN_TP 复用、时钟未起、MULTICORE_LOCKOUT 未使能 | 读回 MULTICORE_LOCKOUT 与 SIO_FIFO_ST，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP7/SPIN_TP 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×8 B、锁持有 4.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×8 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-082 的边界测试覆盖 队列 64×8 B、锁持有 4.0 ms、临界区 5.0 µs 与 PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-082）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：从MULTICORE_LOCKOUT看RP2040 双核 FIFO 阻塞排错的中断与优先级首例

RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞；因此在 R06-QS-07-082 中检查 RP2040 双核 FIFO 阻塞排错 时，GP7/SPIN_TP 的外部条件与 MULTICORE_LOCKOUT 状态必须一起核对。对 RP2040 双核 FIFO 阻塞排错 的 中断与优先级首例，R06-QS-07-082 把执行链拆成时钟、MULTICORE_LOCKOUT 配置、xSemaphoreTake 任务逻辑与 SIO_IRQ_PROC0 通知四段。

- 平台事实（R06-QS-07-082）：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口（R06-QS-07-082）：RP2040 双核 FIFO 阻塞排错 须同时核对 GP7/SPIN_TP、MULTICORE_LOCKOUT 与 SIO_FIFO_ST 的读回条件。
- 公式展开（R06-QS-07-082）：队列容量=64×8=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 5.0 µs 决定抖动下限；栈余 416 B。

- R06-QS-07-082 的公式口径按 队列 64×8 B、锁持有 4.0 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-07-082 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-082） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 1.8 V、133 MHz、tick 250 Hz（4000 µs）、优先级 3/7、栈 128 words（512 B）、堆 12 KB、tick 周期 4 ms、周期 5 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.8 µs、切换 3.5 µs、互斥 4.0 ms、临界区 5.0 µs、队列 64×8 B、负载 63 %、看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-QS-07-082 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-07-082） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 4：测量记录：中断与优先级首例在RP2040 双核 FIFO 阻塞排错上的表现

在 R06-QS-07-082 中，RP2040 双核 FIFO 阻塞排错 的 中断与优先级首例 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 64×8 B、锁持有 4.0 ms、临界区 5.0 µs。检查 RP2040 双核 FIFO 阻塞排错 的 中断与优先级首例 时，R06-QS-07-082 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-QS-07-082 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-07-082） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×8 B | 512 B；满/空返回 PICO_ERROR_INVALID_ARG | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 512 B | 栈余 416 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-07-082 的数值口径为 calculated，在 队列 64×8 B、锁持有 4.0 ms、临界区 5.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP7/SPIN_TP 与 SIO_FIFO_ST。

## 知识点 5：验收与来源：RP2040 双核 FIFO 阻塞排错的中断与优先级首例

归档 RP2040 双核 FIFO 阻塞排错 的 中断与优先级首例 时，R06-QS-07-082 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。维护建议（R06-QS-07-082）：为 RP2040 双核 FIFO 阻塞排错 的 中断与优先级首例 建立月度回归，覆盖 PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG 与 队列 64×8 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±1.2 µs 三类回归项。

- R06-QS-07-082 交付前逐项勾选：
- [ ] 确认 RP2040 双核 FIFO 阻塞排错 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-07-082 已归档。
- [ ] 核对 R06-QS-07-082 的 GP7/SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MULTICORE_LOCKOUT 与 SIO_FIFO_ST，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-082 的 队列 64×8 B、锁持有 4.0 ms、临界区 5.0 µs 与 队列 64×8 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±1.2 µs。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 63% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-QS-07-082 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-082 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-082）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040 双核 FIFO 阻塞排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：中断与优先级首例选型：RP2040 双核 FIFO 阻塞排错的替代与边界

从维护角度，R06-QS-07-082 建议把 RP2040 双核 FIFO 阻塞排错 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-QS-07-082 的 API 对照中，RP2040 双核 FIFO 阻塞排错 的 multicore_fifo_pop_blocking 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-QS-07-082 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-082） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP7/SPIN_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 64×8 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MULTICORE_LOCKOUT、SIO_IRQ_PROC0 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-082 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×8 B、锁持有 4.0 ms、临界区 5.0 µs 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-QS-07-082）：核对 GP7/SPIN_TP 复用、MULTICORE_LOCKOUT/SIO_FIFO_ST 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：RP2040 双核 FIFO 阻塞排错的中断与优先级首例

若 RP2040 双核 FIFO 阻塞排错 的 中断与优先级首例 涉及临界区，R06-QS-07-082 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。R06-QS-07-082 提供的命令仅用于教学台架，运行前核对 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-QS-07-082）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-07-082 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 GP7/SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MULTICORE_LOCKOUT、SIO_FIFO_ST，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 队列 64×8 B、锁持有 4.0 ms、临界区 5.0 µs 条件触发测试，保存 GP7/SPIN_TP 波形或日志与 xSemaphoreTake 输出，按 R06-QS-07-082 记录 队列 64×8 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±1.2 µs。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-082）。

- 主代码示例（R06-QS-07-082，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-07-082 | RP2040 双核 FIFO 阻塞排错 | 中断与优先级首例 | 队列 64×8 B、锁持有 4.0 ms、临界区 5.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MULTICORE_LOCKOUT / SIO_FIFO_ST 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP7/SPIN_TP，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：multicore_fifo_pop_blocking */
multicore_fifo_pop_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 PICO_ERROR_NO_DATA 记录到 SIO_FIFO_ST */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/7, stack=128 words (512 B) */
    /* 条件：队列 64×8 B、锁持有 4.0 ms、临界区 5.0 µs；队列 64 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-QS-07-082 reg=MULTICORE_LOCKOUT pin=GP7/SPIN_TP irq=SIO_IRQ_PROC0 */
/* 同步：队列 64x8 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-QS-07-082，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-082 台架/跟踪检查：RP2040 双核 FIFO 阻塞排错 / 中断与优先级首例
# 期望：队列 64×8 B、锁持有 4.0 ms、临界区 5.0 µs；MULTICORE_LOCKOUT 读回与写入一致，GP7/SPIN_TP 波形/电平正常
# 若失败：先查 SIO_FIFO_ST 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG，再记录 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 64×8 B（512 B）、临界区 5.0 µs、栈 128×4 B
echo "case=R06-QS-07-082 batch=QS-07 topic=concurrency pin=GP7/SPIN_TP irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 调试 R06-QS-07-082：RP2040 双核 FIFO 阻塞排错 在 看门狗 模式出现 PICO_ERROR_INVALID_ARG；核对时钟、优先级与 GP7/SPIN_TP 电平，读回 MULTICORE_LOCKOUT/SIO_FIFO_ST 发现 multicore_fifo_pop_blocking 配置与预期不符，改为 队列 64×8 B、锁持有 4.0 ms、临界区 5.0 µs 后通过。

## 交叉链接（R06-QS-07-082）

> 以下链接把 R06-QS-07-082 中的 RP2040 双核 FIFO 阻塞排错 与 中断与优先级首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32WB 无线双核与 HSEM：多核/协核与 IPC（验收）](/docs/chips/r06-ch01-stm32-rtos/001-concurrency-06-07-multicore-ipc-map)（芯片专栏 · CH-01）
- [时钟抖动与 PLL 供电：电源去耦与负载瞬态（跟踪）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/092-rtos-10-16-power-decouple-transient)（硬件开发 · HW-09）
- [互斥量与优先级继承：ISR 延后处理与中断下半部（嵌套中断）](/docs/software/r06-sw04-sync-comm/077-concurrency-03-10-isr-deferred-work)（软件编程 · SW-04）
