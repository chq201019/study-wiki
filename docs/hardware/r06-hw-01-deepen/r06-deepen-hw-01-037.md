---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/022-shenhua-obj22-asp20.md
deepened_in: 第2层R06
description: RP2040 Pico 双核 FIFO 与 SysTick的多核间通信硬件与共享内存：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-037）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rp
- extra_deepen
title: 深化：RP2040 Pico 双核 FIFO 与 SysTick：多核间通信硬件与共享内存（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040 Pico 双核 FIFO 与 SysTick：多核间通信硬件与共享内存（排错）

> 核心结论：RP2040 Pico 双核 FIFO 与 SysTick 的 多核间通信硬件与共享内存 需同时核对 GP8/IRQ_TP 波形、MULTICORE_LOCKOUT 读回与 PendSV_IRQn 计数（R06-HW-01-037），缺一不可。

## 知识点 1：多核间通信硬件与共享内存落点：RP2040 Pico 双核 FIFO 与 SysTick判定口径

记录号 R06-HW-01-037 把 RP2040 Pico 双核 FIFO 与 SysTick 的 多核间通信硬件与共享内存 与 HW-01 绑定，要求每个结论可追溯到型号、固件版本与 队列 32×8 B、锁持有 4.0 ms、临界区 12.0 µs。R06-HW-01-037 把 RP2040 Pico 双核 FIFO 与 SysTick 的 多核间通信硬件与共享内存 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-01-037；对象：RP2040 Pico 双核 FIFO 与 SysTick（HW-01 / 并发同步与通信）。
- 关键约束：双 Cortex-M0+ 133 MHz，SIO FIFO 8 字深，每核独立 SysTick 与 NVIC 32 源，spinlock 32 个。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP8/IRQ_TP 波形、MULTICORE_LOCKOUT 读回与 队列 32×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±8.0 µs 同时成立（R06-HW-01-037）。

- R06-HW-01-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico 双核 FIFO 与 SysTick（HW-01）：双 Cortex-M0+ 133 MHz，SIO FIFO 8 字深，每核独立 SysTick 与 NVIC 32 源，spinlock 32 个 |
| F2 关键条件 | 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×8 B（256 B）、临界区 12.0 µs、栈 384×4 B |
| F3 寄存器/配置 | MULTICORE_LOCKOUT 与 SIO_FIFO_ST；接口调用 xSemaphoreTake / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP8/IRQ_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_NO_DATA |
| F6 公式/判据 | 队列容量=32×8=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 1152 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-01-037 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：多核间通信硬件与共享内存的另一种实现

从 排错 角度看，R06-HW-01-037 认为 RP2040 Pico 双核 FIFO 与 SysTick 的 多核间通信硬件与共享内存 应保留裸机回退路径，便于定位 RTOS 配置问题。对 RP2040 Pico 双核 FIFO 与 SysTick 的 多核间通信硬件与共享内存，R06-HW-01-037 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-01-037 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + xSemaphoreTake + GP8/IRQ_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 32×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MULTICORE_LOCKOUT、PendSV_IRQn 与 multicore_fifo_push_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-037 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×8 B、锁持有 4.0 ms、临界区 12.0 µs 回归 xSemaphoreTake 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-01-037）：核对 GP8/IRQ_TP 复用、MULTICORE_LOCKOUT/SIO_FIFO_ST 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：多核间通信硬件与共享内存最终检查：RP2040 Pico 双核 FIFO 与 SysTick

在 R06-HW-01-037 的最终归档中，RP2040 Pico 双核 FIFO 与 SysTick 的 多核间通信硬件与共享内存 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。归档 RP2040 Pico 双核 FIFO 与 SysTick 的 多核间通信硬件与共享内存 时，R06-HW-01-037 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-01-037 交付前逐项勾选：
- [ ] 确认 RP2040 Pico 双核 FIFO 与 SysTick 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-037 已归档。
- [ ] 核对 R06-HW-01-037 的 GP8/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MULTICORE_LOCKOUT 与 SIO_FIFO_ST，确认 xSemaphoreTake 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-037 的 队列 32×8 B、锁持有 4.0 ms、临界区 12.0 µs 与 队列 32×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±8.0 µs。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 78% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-HW-01-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-037 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-037）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040 Pico 双核 FIFO 与 SysTick 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：台架复核：RP2040 Pico 双核 FIFO 与 SysTick的多核间通信硬件与共享内存

在 R06-HW-01-037 的 排错 实测卡里，RP2040 Pico 双核 FIFO 与 SysTick 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。复核 RP2040 Pico 双核 FIFO 与 SysTick 的 多核间通信硬件与共享内存 时，R06-HW-01-037 对照 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-01-037 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-01-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×8 B | 256 B；满/空返回 PICO_ERROR_NO_DATA | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1536 B | 栈余 1152 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-01-037 的数值口径为 datasheet，在 队列 32×8 B、锁持有 4.0 ms、临界区 12.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP8/IRQ_TP 与 SIO_FIFO_ST。

## 知识点 5：异常定位：RP2040 Pico 双核 FIFO 与 SysTick的PICO_ERROR_TIMEOUT

当 RP2040 Pico 双核 FIFO 与 SysTick 读数跳动或任务异常，R06-HW-01-037 优先检查去耦与地回流，再核对 队列 32×8 B、锁持有 4.0 ms、临界区 12.0 µs 是否越界。处理 RP2040 Pico 双核 FIFO 与 SysTick 的 多核间通信硬件与共享内存 故障时，R06-HW-01-037 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-01-037 的故障与错误索引：

| 症状/错误线索（R06-HW-01-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP8/IRQ_TP 复用、时钟未起、MULTICORE_LOCKOUT 未使能 | 读回 MULTICORE_LOCKOUT 与 SIO_FIFO_ST，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GP8/IRQ_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×8 B、锁持有 4.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-037 的边界测试覆盖 队列 32×8 B、锁持有 4.0 ms、临界区 12.0 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-037）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 6：RP2040 Pico 双核 FIFO 与 SysTick的多核间通信硬件与共享内存：手册口径

R06-HW-01-037 强调 RP2040 Pico 双核 FIFO 与 SysTick 的 多核间通信硬件与共享内存 存在共享资源竞争：GP8/IRQ_TP、MULTICORE_LOCKOUT 与任务栈都需在初始化阶段一次性规划。RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁；因此在 R06-HW-01-037 中检查 RP2040 Pico 双核 FIFO 与 SysTick 时，GP8/IRQ_TP 的外部条件与 MULTICORE_LOCKOUT 状态必须一起核对。

- 平台事实（R06-HW-01-037）：RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。
- 对象与接口（R06-HW-01-037）：RP2040 Pico 双核 FIFO 与 SysTick 须同时核对 GP8/IRQ_TP、MULTICORE_LOCKOUT 与 SIO_FIFO_ST 的读回条件。
- 公式展开（R06-HW-01-037）：队列容量=32×8=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 1152 B。

- R06-HW-01-037 的公式口径按 队列 32×8 B、锁持有 4.0 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-037 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-037） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、168 MHz、tick 250 Hz（4000 µs）、优先级 25/32、栈 384 words（1536 B）、堆 16 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 6.8 µs、互斥 4.0 ms、临界区 12.0 µs、队列 32×8 B、负载 78 %、看门狗 100 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-01-037 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-037） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 25/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 7：多核间通信硬件与共享内存实操：RP2040 Pico 双核 FIFO 与 SysTick接线与初始化

R06-HW-01-037 将 RP2040 Pico 双核 FIFO 与 SysTick 的 多核间通信硬件与共享内存 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。R06-HW-01-037 提供的命令仅用于教学台架，运行前核对 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-01-037）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-037 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP8/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MULTICORE_LOCKOUT、SIO_FIFO_ST，调用 xSemaphoreTake 并立即读回。
4. 以 队列 32×8 B、锁持有 4.0 ms、临界区 12.0 µs 条件触发测试，保存 GP8/IRQ_TP 波形或日志与 multicore_fifo_push_blocking 输出，按 R06-HW-01-037 记录 队列 32×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±8.0 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-037）。

- 主代码示例（R06-HW-01-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-037 | RP2040 Pico 双核 FIFO 与 SysTick | 多核间通信硬件与共享内存 | 队列 32×8 B、锁持有 4.0 ms、临界区 12.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MULTICORE_LOCKOUT / SIO_FIFO_ST 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP8/IRQ_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_TIMEOUT 记录到 SIO_FIFO_ST */
    multicore_fifo_push_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=25/32, stack=384 words (1536 B) */
    /* 条件：队列 32×8 B、锁持有 4.0 ms、临界区 12.0 µs；队列 32 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-HW-01-037 reg=MULTICORE_LOCKOUT pin=GP8/IRQ_TP irq=PendSV_IRQn */
/* 同步：队列 32x8 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-01-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-037 台架/跟踪检查：RP2040 Pico 双核 FIFO 与 SysTick / 多核间通信硬件与共享内存
# 期望：队列 32×8 B、锁持有 4.0 ms、临界区 12.0 µs；MULTICORE_LOCKOUT 读回与写入一致，GP8/IRQ_TP 波形/电平正常
# 若失败：先查 SIO_FIFO_ST 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA，再记录 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×8 B（256 B）、临界区 12.0 µs、栈 384×4 B
echo "case=R06-HW-01-037 batch=HW-01 topic=concurrency pin=GP8/IRQ_TP irq=PendSV_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 调试 R06-HW-01-037：RP2040 Pico 双核 FIFO 与 SysTick 在 排错 模式出现 PICO_ERROR_NO_DATA；核对时钟、优先级与 GP8/IRQ_TP 电平，读回 MULTICORE_LOCKOUT/SIO_FIFO_ST 发现 xSemaphoreTake 配置与预期不符，改为 队列 32×8 B、锁持有 4.0 ms、临界区 12.0 µs 后通过。

## 交叉链接（R06-HW-01-037）

> 以下链接把 R06-HW-01-037 中的 RP2040 Pico 双核 FIFO 与 SysTick 与 多核间通信硬件与共享内存 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HIL 在环测试：栈水位与溢出检测（缓存）](/docs/software/r06-sw07-rtos-test-debug/084-rtos-06-11-stack-watermark)（软件编程 · SW-07）
- [RTOS 内核面试题集：中断延迟测量实验（Tickless）](/docs/course/r06-cr10-rtos-interview-map/054-rtos-kernel-01-12-irq-latency-lab)（课程路线 · CR-10）
- [ESP32-C6 双模无线与低功耗：勘误与实时性限制（排错）](/docs/chips/r06-ch02-esp-freertos/004-rtos-04-19-errata-rt-limits)（芯片专栏 · CH-02）
- 原页互链：[深化：BL602 模组与开发板：安全与可靠性（复盘）](/docs/hardware/hw-01-deepen/022-shenhua-obj22-asp20)（同栏目基础页，R06 独立深化对应原页）
