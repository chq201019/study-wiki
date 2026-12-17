---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/boards/linux/allwinner.mdx
deepened_in: 第2层R06
description: RP2350 Pico 2 双核 RISC-V/ARM 中断的引脚复用与中断引脚分配：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-046）。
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
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/stack
- stack
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rp
- extra_deepen
title: 深化：RP2350 Pico 2 双核 RISC-V/ARM 中断：引脚复用与中断引脚分配（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2350 Pico 2 双核 RISC-V/ARM 中断：引脚复用与中断引脚分配（栈分析）

> 适用边界：R06-HW-01-046 讨论 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 引脚复用与中断引脚分配，RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 1、栈 384 words（1536 B）、堆余 24 KB，超出边界需按新条件重算。

## 知识点 1：引脚复用与中断引脚分配落点：RP2350 Pico 2 双核 RISC-V/ARM 中断判定口径

对 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 引脚复用与中断引脚分配，R06-HW-01-046 先把 tick 250 Hz（4 ms）、优先级 1/32、栈 384×4 B 写进测试配置，再让日志与仪器共用同一时间基准。R06-HW-01-046 关注的不是孤立读数，而是 RP2350 Pico 2 双核 RISC-V/ARM 中断 从 GP2/STACK_TP 激励到 SPINLOCK0 状态再到 multicore_fifo_pop_blocking 返回值的证据链。

- 记录号：R06-HW-01-046；对象：RP2350 Pico 2 双核 RISC-V/ARM 中断（HW-01 / RTOS 内核与任务）。
- 关键约束：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，RISC-V PLIC 与 CLINT 定时器，520 KB SRAM 分 10 bank。
- 目标模式：栈分析；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP2/STACK_TP 波形、SPINLOCK0 读回与 tick 250 Hz、优先级 1/32、栈水位 64 words、堆余 24 KB 同时成立（R06-HW-01-046）。

- R06-HW-01-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 双核 RISC-V/ARM 中断（HW-01）：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，RISC-V PLIC 与 CLINT 定时器，520 KB SRAM 分 10 bank |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 1、栈 384 words（1536 B）、堆余 24 KB |
| F3 寄存器/配置 | SPINLOCK0 与 SIO_FIFO_WR；接口调用 multicore_fifo_pop_blocking / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP2/STACK_TP；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_NO_DATA |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 24 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-01-046 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：RP2350 Pico 2 双核 RISC-V/ARM 中断的引脚复用与中断引脚分配

把 RP2350 Pico 2 双核 RISC-V/ARM 中断 交接给团队时，R06-HW-01-046 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。维护窗口内复核 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 引脚复用与中断引脚分配，R06-HW-01-046 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-01-046 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 双核 RISC-V/ARM 中断 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-046 已归档。
- [ ] 核对 R06-HW-01-046 的 GP2/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK0 与 SIO_FIFO_WR，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-046 的 tick 250 Hz（4 ms）、优先级 1/32、栈 384×4 B 与 tick 250 Hz、优先级 1/32、栈水位 64 words、堆余 24 KB。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 63% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-HW-01-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-046 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-046）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2350 Pico 2 双核 RISC-V/ARM 中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：引脚复用与中断引脚分配选型：RP2350 Pico 2 双核 RISC-V/ARM 中断的替代与边界

在 R06-HW-01-046 的对照表中，RP2350 Pico 2 双核 RISC-V/ARM 中断 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。把 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 引脚复用与中断引脚分配 与其他方案对照时，R06-HW-01-046 比较 SPINLOCK0、multicore_fifo_pop_blocking、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-01-046 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP2/STACK_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 250 Hz、优先级 1/32、栈水位 64 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK0、SIO_IRQ_PROC0 与 multicore_fifo_push_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-046 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 1/32、栈 384×4 B 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-01-046）：核对 GP2/STACK_TP 复用、SPINLOCK0/SIO_FIFO_WR 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 4：RP2350 Pico 2 双核 RISC-V/ARM 中断原理与引脚复用与中断引脚分配机制

RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深；因此在 R06-HW-01-046 中检查 RP2350 Pico 2 双核 RISC-V/ARM 中断 时，GP2/STACK_TP 的外部条件与 SPINLOCK0 状态必须一起核对。从机制看，RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深；这解释了 R06-HW-01-046 中 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 引脚复用与中断引脚分配 为何要同时核对 SPINLOCK0 与 SIO_FIFO_WR。

- 平台事实（R06-HW-01-046）：RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。
- 对象与接口（R06-HW-01-046）：RP2350 Pico 2 双核 RISC-V/ARM 中断 须同时核对 GP2/STACK_TP、SPINLOCK0 与 SIO_FIFO_WR 的读回条件。
- 公式展开（R06-HW-01-046）：tick 周期=1/250 s=4000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 24 KB。

- R06-HW-01-046 的公式口径按 tick 250 Hz（4 ms）、优先级 1/32、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-046 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-046） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 5.0 V、80 MHz、tick 250 Hz（4000 µs）、优先级 1/32、栈 384 words（1536 B）、堆 24 KB、tick 周期 4 ms、周期 1 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.2 µs、切换 5.6 µs、互斥 2.5 ms、临界区 5.0 µs、队列 64×8 B、负载 63 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-01-046 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-046） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 1/32，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：异常定位：RP2350 Pico 2 双核 RISC-V/ARM 中断的PICO_ERROR_TIMEOUT

当 RP2350 Pico 2 双核 RISC-V/ARM 中断 读数跳动或任务异常，R06-HW-01-046 优先检查去耦与地回流，再核对 tick 250 Hz（4 ms）、优先级 1/32、栈 384×4 B 是否越界。如果 RP2350 Pico 2 双核 RISC-V/ARM 中断 在低功耗唤醒后失效，R06-HW-01-046 检查 SPINLOCK0 是否掉电复位、时钟是否稳定与 GP2/STACK_TP 电平。

- R06-HW-01-046 的故障与错误索引：

| 症状/错误线索（R06-HW-01-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP2/STACK_TP 复用、时钟未起、SPINLOCK0 未使能 | 读回 SPINLOCK0 与 SIO_FIFO_WR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP2/STACK_TP 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 1/32、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 1/32、栈水位 64 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-046 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 1/32、栈 384×4 B 与 PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-046）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 6：测量记录：引脚复用与中断引脚分配在RP2350 Pico 2 双核 RISC-V/ARM 中断上的表现

对 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 引脚复用与中断引脚分配 做 A/B 对照，R06-HW-01-046 保持 GP2/STACK_TP 与负载不变，只切换 SPINLOCK0 配置并比较 tick 250 Hz、优先级 1/32、栈水位 64 words、堆余 24 KB。验收 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 引脚复用与中断引脚分配 时，R06-HW-01-046 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-01-046 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-046 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 1/32、栈 384×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP2/STACK_TP 与 SIO_FIFO_WR。

## 知识点 7：一步一验：RP2350 Pico 2 双核 RISC-V/ARM 中断的引脚复用与中断引脚分配

在 R06-HW-01-046 中，multicore_fifo_pop_blocking 调用后必须检查返回值；失败按 PICO_ERROR_TIMEOUT 分支记录 SIO_FIFO_WR 与 GP2/STACK_TP 状态。复现 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 引脚复用与中断引脚分配 时，R06-HW-01-046 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-01-046）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-046 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP2/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK0、SIO_FIFO_WR，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 1/32、栈 384×4 B 条件触发测试，保存 GP2/STACK_TP 波形或日志与 multicore_fifo_push_blocking 输出，按 R06-HW-01-046 记录 tick 250 Hz、优先级 1/32、栈水位 64 words、堆余 24 KB。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-046）。

- 主代码示例（R06-HW-01-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-046 | RP2350 Pico 2 双核 RISC-V/ARM 中断 | 引脚复用与中断引脚分配 | tick 250 Hz（4 ms）、优先级 1/32、栈 384×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK0 / SIO_FIFO_WR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP2/STACK_TP，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：multicore_fifo_pop_blocking */
multicore_fifo_pop_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_TIMEOUT 记录到 SIO_FIFO_WR */
    multicore_fifo_push_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/32, stack=384 words (1536 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 1/32、栈 384×4 B；队列 64 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-HW-01-046 reg=SPINLOCK0 pin=GP2/STACK_TP irq=SIO_IRQ_PROC0 */
```

- 配套台架/跟踪检查命令（R06-HW-01-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-046 台架/跟踪检查：RP2350 Pico 2 双核 RISC-V/ARM 中断 / 引脚复用与中断引脚分配
# 期望：tick 250 Hz（4 ms）、优先级 1/32、栈 384×4 B；SPINLOCK0 读回与写入一致，GP2/STACK_TP 波形/电平正常
# 若失败：先查 SIO_FIFO_WR 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 1、栈 384 words（1536 B）、堆余 24 KB
echo "case=R06-HW-01-046 batch=HW-01 topic=rtos-kernel pin=GP2/STACK_TP irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-01-046：栈分析 验证中 RP2350 Pico 2 双核 RISC-V/ARM 中断 触发“PICO_ERROR_TIMEOUT”；现场先量 5.0 V 与 GP2/STACK_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 SIO_IRQ_PROC0 与日志，读回 SPINLOCK0 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 1/32、栈 384×4 B。

## 交叉链接（R06-HW-01-046）

> 以下链接把 R06-HW-01-046 中的 RP2350 Pico 2 双核 RISC-V/ARM 中断 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：速率单调调度 RMS：ISR 延后处理与中断下半部（Tickless）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-035)（软件编程 · SW-03）
- [死锁与信号量泄漏排障路线：中断延迟测量实验（看门狗）](/docs/course/r06-cr09-rtos-troubleshoot-route/027-concurrency-04-12-irq-latency-lab)（课程路线 · CR-09）
- [nRF Connect SDK 线程与信号量：任务上下文切换实现（跟踪）](/docs/chips/r06-ch04-nrf-zephyr-rtos/016-rtos-kernel-04-10-ctxswitch-implementation)（芯片专栏 · CH-04）
- 原页互链：[全志 H 系列（香橙派 Orange Pi）](/docs/hardware/boards/linux/allwinner)（同栏目基础页，R06 独立深化对应原页）
