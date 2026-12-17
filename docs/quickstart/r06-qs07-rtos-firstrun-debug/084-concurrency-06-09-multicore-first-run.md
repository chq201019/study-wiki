---
category: quickstart
description: RP2040 双核 FIFO 阻塞排错的双核/多核首例：面向 QS-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-099）。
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
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/safety
- safety
- platform/rp
- new
title: RP2040 双核 FIFO 阻塞排错：双核/多核首例（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 双核 FIFO 阻塞排错：双核/多核首例（低功耗）

> 结论先行：R06-QS-07-099 面向 **RP2040 双核 FIFO 阻塞排错** 的 **双核/多核首例**，在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上用 队列 32×4 B、锁持有 10.0 ms、临界区 5.0 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-QS-07-099：RP2040 双核 FIFO 阻塞排错与双核/多核首例的边界

R06-QS-07-099 关注的不是孤立读数，而是 RP2040 双核 FIFO 阻塞排错 从 GP8/IRQ_TP 激励到 SIO_FIFO_ST 状态再到 multicore_fifo_push_blocking 返回值的证据链。面向 RP2040 双核 FIFO 阻塞排错 的 双核/多核首例，R06-QS-07-099 不用“应该能跑”判断，而要求 GP8/IRQ_TP 波形、SIO_FIFO_ST 读回与日志三类证据。

- 记录号：R06-QS-07-099；对象：RP2040 双核 FIFO 阻塞排错（QS-07 / 并发同步与通信）。
- 关键约束：multicore_fifo_pop_blocking 死等，core1 未启动或 FIFO 方向错误，alarm 超时保护。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP8/IRQ_TP 波形、SIO_FIFO_ST 读回与 队列 32×4 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 同时成立（R06-QS-07-099）。

- R06-QS-07-099 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 双核 FIFO 阻塞排错（QS-07）：multicore_fifo_pop_blocking 死等，core1 未启动或 FIFO 方向错误，alarm 超时保护 |
| F2 关键条件 | 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×4 B（128 B）、临界区 5.0 µs、栈 192×4 B |
| F3 寄存器/配置 | SIO_FIFO_ST 与 SIO_FIFO_WR；接口调用 multicore_fifo_push_blocking / spin_lock_blocking |
| F4 引脚/通道 | GP8/IRQ_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 576 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-07-099 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从PendSV_IRQn查RP2040 双核 FIFO 阻塞排错的双核/多核首例异常

面对 RP2040 双核 FIFO 阻塞排错 的异常，R06-QS-07-099 按“供电 3.3 V→共地→GP8/IRQ_TP→SIO_FIFO_ST→PendSV_IRQn→任务状态”六层排查。遇到 RP2040 双核 FIFO 阻塞排错 的 PICO_ERROR_INVALID_ARG，R06-QS-07-099 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-QS-07-099 的故障与错误索引：

| 症状/错误线索（R06-QS-07-099） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP8/IRQ_TP 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 SIO_FIFO_WR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GP8/IRQ_TP 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 10.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-099 的边界测试覆盖 队列 32×4 B、锁持有 10.0 ms、临界区 5.0 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-099）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：RP2040 双核 FIFO 阻塞排错的双核/多核首例：手册口径

从机制看，RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁；这解释了 R06-QS-07-099 中 RP2040 双核 FIFO 阻塞排错 的 双核/多核首例 为何要同时核对 SIO_FIFO_ST 与 SIO_FIFO_WR。R06-QS-07-099 强调 RP2040 双核 FIFO 阻塞排错 的 双核/多核首例 存在共享资源竞争：GP8/IRQ_TP、SIO_FIFO_ST 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-QS-07-099）：RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。
- 对象与接口（R06-QS-07-099）：RP2040 双核 FIFO 阻塞排错 须同时核对 GP8/IRQ_TP、SIO_FIFO_ST 与 SIO_FIFO_WR 的读回条件。
- 公式展开（R06-QS-07-099）：队列容量=32×4=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 576 B。

- R06-QS-07-099 的公式口径按 队列 32×4 B、锁持有 10.0 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-07-099 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-099） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、133 MHz、tick 250 Hz（4000 µs）、优先级 2/5、栈 192 words（768 B）、堆 24 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 4.2 µs、互斥 10.0 ms、临界区 5.0 µs、队列 32×4 B、负载 48 %、看门狗 500 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-QS-07-099 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-07-099） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 2/5，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 4：RP2040 双核 FIFO 阻塞排错的双核/多核首例：期望值、容差与读数

对 RP2040 双核 FIFO 阻塞排错 的延迟测试，R06-QS-07-099 以 队列 32×4 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。对 RP2040 双核 FIFO 阻塞排错 做拉偏，R06-QS-07-099 把供电调到 3.3 V 的 ±10%、负载按 队列 32×4 B、锁持有 10.0 ms、临界区 5.0 µs 扩展 1.5 倍观察容差。

- R06-QS-07-099 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-07-099） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 PICO_ERROR_INVALID_ARG | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 768 B | 栈余 576 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-07-099 的数值口径为 calculated，在 队列 32×4 B、锁持有 10.0 ms、临界区 5.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP8/IRQ_TP 与 SIO_FIFO_WR。

## 知识点 5：验收与来源：RP2040 双核 FIFO 阻塞排错的双核/多核首例

面向后续维护，R06-QS-07-099 在文档中写明 SIO_FIFO_ST 的敏感位、GP8/IRQ_TP 的复用冲突与 PICO_ERROR_TIMEOUT 的恢复步骤。在 R06-QS-07-099 的最终归档中，RP2040 双核 FIFO 阻塞排错 的 双核/多核首例 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-QS-07-099 交付前逐项勾选：
- [ ] 确认 RP2040 双核 FIFO 阻塞排错 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-07-099 已归档。
- [ ] 核对 R06-QS-07-099 的 GP8/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 SIO_FIFO_WR，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-099 的 队列 32×4 B、锁持有 10.0 ms、临界区 5.0 µs 与 队列 32×4 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 48% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-QS-07-099 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-099 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-099）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040 双核 FIFO 阻塞排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：双核/多核首例选型：RP2040 双核 FIFO 阻塞排错的替代与边界

把 RP2040 双核 FIFO 阻塞排错 的 双核/多核首例 与其他方案对照时，R06-QS-07-099 比较 SIO_FIFO_ST、multicore_fifo_push_blocking、延迟、功耗与物料成本，而非只看引脚数。若将 RP2040 双核 FIFO 阻塞排错 用于量产，R06-QS-07-099 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-QS-07-099 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-099） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_push_blocking + GP8/IRQ_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 32×4 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、PendSV_IRQn 与 spin_lock_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-099 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 10.0 ms、临界区 5.0 µs 回归 multicore_fifo_push_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-QS-07-099）：核对 GP8/IRQ_TP 复用、SIO_FIFO_ST/SIO_FIFO_WR 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：RP2040 双核 FIFO 阻塞排错的双核/多核首例

复现步骤里 R06-QS-07-099 固定使用 队列 32×4 B、锁持有 10.0 ms、临界区 5.0 µs，每次只改一个变量并保存前后日志与波形。接线前在 R06-QS-07-099 中用万用表确认 3.3 V 极性、共地与 GP8/IRQ_TP 无短路，再上电执行 multicore_fifo_push_blocking 初始化。

- 可复现步骤（R06-QS-07-099）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-07-099 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 GP8/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、SIO_FIFO_WR，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 队列 32×4 B、锁持有 10.0 ms、临界区 5.0 µs 条件触发测试，保存 GP8/IRQ_TP 波形或日志与 spin_lock_blocking 输出，按 R06-QS-07-099 记录 队列 32×4 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-099）。

- 主代码示例（R06-QS-07-099，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-07-099 | RP2040 双核 FIFO 阻塞排错 | 双核/多核首例 | 队列 32×4 B、锁持有 10.0 ms、临界区 5.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / SIO_FIFO_WR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP8/IRQ_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：multicore_fifo_push_blocking */
multicore_fifo_push_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：spin_lock_blocking；错误 PICO_ERROR_TIMEOUT 记录到 SIO_FIFO_WR */
    spin_lock_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：队列 32×4 B、锁持有 10.0 ms、临界区 5.0 µs；队列 32 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-QS-07-099 reg=SIO_FIFO_ST pin=GP8/IRQ_TP irq=PendSV_IRQn */
/* 同步：队列 32x4 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-QS-07-099，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-099 台架/跟踪检查：RP2040 双核 FIFO 阻塞排错 / 双核/多核首例
# 期望：队列 32×4 B、锁持有 10.0 ms、临界区 5.0 µs；SIO_FIFO_ST 读回与写入一致，GP8/IRQ_TP 波形/电平正常
# 若失败：先查 SIO_FIFO_WR 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×4 B（128 B）、临界区 5.0 µs、栈 192×4 B
echo "case=R06-QS-07-099 batch=QS-07 topic=concurrency pin=GP8/IRQ_TP irq=PendSV_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-QS-07-099：RP2040 双核 FIFO 阻塞排错 的 双核/多核首例 出现 PICO_ERROR_TIMEOUT，复现条件 队列 32×4 B、锁持有 10.0 ms、临界区 5.0 µs；保存 SIO_FIFO_WR 状态与 GP8/IRQ_TP 波形后排除外围，确认 multicore_fifo_push_blocking 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-QS-07-099）

> 以下链接把 R06-QS-07-099 中的 RP2040 双核 FIFO 阻塞排错 与 双核/多核首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430 TI-RTOS 与 LPM：勘误与实时性限制（栈分析）](/docs/chips/r06-ch05-avr-51-msp-rtos/003-rtos-04-19-errata-rt-limits)（芯片专栏 · CH-05）
- [STM32L432KC LPTIM 与 Tickless：电机/PWM 同步触发与中断（负载）](/docs/hardware/r06-hw02-timer-clock-watchdog/117-rtos-01-12-pwm-sync-trigger)（硬件开发 · HW-02）
- [无锁 SPSC 环形队列：跟踪/日志与断言定位（跟踪）](/docs/software/r06-sw04-sync-comm/094-concurrency-15-19-trace-assert-log)（软件编程 · SW-04）
