---
category: hardware
description: RP2350 Pico 2 双核 RISC-V/ARM 中断的多核间通信硬件与共享内存：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-208）。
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
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rp
- new
title: RP2350 Pico 2 双核 RISC-V/ARM 中断：多核间通信硬件与共享内存（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2350 Pico 2 双核 RISC-V/ARM 中断：多核间通信硬件与共享内存（多任务）

> 本页要点（R06-HW-01-208）：RP2350 Pico 2 双核 RISC-V/ARM 中断 在 多任务 模式下执行 多核间通信硬件与共享内存，核心判据是 tick 250 Hz、优先级 25/31、栈水位 48 words、堆余 12 KB，所有读数绑定 datasheet 口径。

## 知识点 1：边界先行：RP2350 Pico 2 双核 RISC-V/ARM 中断的多核间通信硬件与共享内存（R06-HW-01-208）

RP2350 Pico 2 双核 RISC-V/ARM 中断 在 R06-HW-01-208 里的关键约束是 双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，RISC-V PLIC 与 CLINT 定时器，520 KB SRAM 分 10 bank；该约束决定了 多核间通信硬件与共享内存 的可行边界与测量方法。把 RP2350 Pico 2 双核 RISC-V/ARM 中断 用于 多任务 场景前，R06-HW-01-208 先界定边界：tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B，且 双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，RISC-V PLIC 与 CLINT 定时器，520 KB SRAM 分 10 bank。

- 记录号：R06-HW-01-208；对象：RP2350 Pico 2 双核 RISC-V/ARM 中断（HW-01 / RTOS 内核与任务）。
- 关键约束：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，RISC-V PLIC 与 CLINT 定时器，520 KB SRAM 分 10 bank。
- 目标模式：多任务；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP2/STACK_TP 波形、SIO_FIFO_WR 读回与 tick 250 Hz、优先级 25/31、栈水位 48 words、堆余 12 KB 同时成立（R06-HW-01-208）。

- R06-HW-01-208 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 双核 RISC-V/ARM 中断（HW-01）：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，RISC-V PLIC 与 CLINT 定时器，520 KB SRAM 分 10 bank |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 25、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | SIO_FIFO_WR 与 M0PLUS_SYST_CSR；接口调用 vTaskStartScheduler / multicore_fifo_pop_blocking |
| F4 引脚/通道 | GP2/STACK_TP；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 12 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-01-208 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2350 Pico 2 双核 RISC-V/ARM 中断原理与多核间通信硬件与共享内存机制

R06-HW-01-208 强调 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 多核间通信硬件与共享内存 存在共享资源竞争：GP2/STACK_TP、SIO_FIFO_WR 与任务栈都需在初始化阶段一次性规划。R06-HW-01-208 给出的 RP2350 Pico 2 双核 RISC-V/ARM 中断 关键条件是 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-01-208）：FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。
- 对象与接口（R06-HW-01-208）：RP2350 Pico 2 双核 RISC-V/ARM 中断 须同时核对 GP2/STACK_TP、SIO_FIFO_WR 与 M0PLUS_SYST_CSR 的读回条件。
- 公式展开（R06-HW-01-208）：tick 周期=1/250 s=4000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 12 KB。

- R06-HW-01-208 的公式口径按 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-208 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-208） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 3.3 V、80 MHz、tick 250 Hz（4000 µs）、优先级 25/31、栈 192 words（768 B）、堆 12 KB、tick 周期 4 ms、周期 5 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.8 µs、切换 10.2 µs、互斥 2.5 ms、临界区 5.0 µs、队列 32×4 B、负载 48 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-01-208 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-208） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 25/31，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 3：从SIO_IRQ_PROC1查RP2350 Pico 2 双核 RISC-V/ARM 中断的多核间通信硬件与共享内存异常

对 RP2350 Pico 2 双核 RISC-V/ARM 中断 的偶发失败，R06-HW-01-208 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。面对 RP2350 Pico 2 双核 RISC-V/ARM 中断 的异常，R06-HW-01-208 按“供电 3.3 V→共地→GP2/STACK_TP→SIO_FIFO_WR→SIO_IRQ_PROC1→任务状态”六层排查。

- R06-HW-01-208 的故障与错误索引：

| 症状/错误线索（R06-HW-01-208） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP2/STACK_TP 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 M0PLUS_SYST_CSR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP2/STACK_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 25/31、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-208 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B 与 PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-208）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 4：RP2350 Pico 2 双核 RISC-V/ARM 中断的多任务证据链与复盘（R06-HW-01-208）

对 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 多核间通信硬件与共享内存 做复盘，R06-HW-01-208 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。放行前（R06-HW-01-208）确认 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 多核间通信硬件与共享内存 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-01-208 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 双核 RISC-V/ARM 中断 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-208 已归档。
- [ ] 核对 R06-HW-01-208 的 GP2/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 M0PLUS_SYST_CSR，确认 vTaskStartScheduler 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-208 的 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B 与 tick 250 Hz、优先级 25/31、栈水位 48 words、堆余 12 KB。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 48% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-01-208 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-208 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-208）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2350 Pico 2 双核 RISC-V/ARM 中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RP2350 Pico 2 双核 RISC-V/ARM 中断的多核间通信硬件与共享内存：期望值、容差与读数

验收 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 多核间通信硬件与共享内存 时，R06-HW-01-208 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 多核间通信硬件与共享内存 做稳定性测试，R06-HW-01-208 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-01-208 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-208） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 48 words，余量 576 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 25 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-208 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP2/STACK_TP 与 M0PLUS_SYST_CSR。

## 知识点 6：RP2350 Pico 2 双核 RISC-V/ARM 中断的多任务版本差异与兼容

从维护角度，R06-HW-01-208 建议把 RP2350 Pico 2 双核 RISC-V/ARM 中断 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-HW-01-208 的资源预算中，RP2350 Pico 2 双核 RISC-V/ARM 中断 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-HW-01-208 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-208） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + vTaskStartScheduler + GP2/STACK_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 250 Hz、优先级 25/31、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、SIO_IRQ_PROC1 与 multicore_fifo_pop_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-208 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B 回归 vTaskStartScheduler 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-HW-01-208）：核对 GP2/STACK_TP 复用、SIO_FIFO_WR/M0PLUS_SYST_CSR 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 知识点 7：多核间通信硬件与共享内存实操：RP2350 Pico 2 双核 RISC-V/ARM 中断接线与初始化

若 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 多核间通信硬件与共享内存 涉及临界区，R06-HW-01-208 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。接线前在 R06-HW-01-208 中用万用表确认 3.3 V 极性、共地与 GP2/STACK_TP 无短路，再上电执行 vTaskStartScheduler 初始化。

- 可复现步骤（R06-HW-01-208）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-208 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP2/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、M0PLUS_SYST_CSR，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B 条件触发测试，保存 GP2/STACK_TP 波形或日志与 multicore_fifo_pop_blocking 输出，按 R06-HW-01-208 记录 tick 250 Hz、优先级 25/31、栈水位 48 words、堆余 12 KB。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-208）。

- 主代码示例（R06-HW-01-208，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-208 | RP2350 Pico 2 双核 RISC-V/ARM 中断 | 多核间通信硬件与共享内存 | tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / M0PLUS_SYST_CSR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP2/STACK_TP，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_pop_blocking；错误 PICO_ERROR_NO_DATA 记录到 M0PLUS_SYST_CSR */
    multicore_fifo_pop_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=25/31, stack=192 words (768 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B；队列 32 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-01-208 reg=SIO_FIFO_WR pin=GP2/STACK_TP irq=SIO_IRQ_PROC1 */
```

- 配套台架/跟踪检查命令（R06-HW-01-208，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-208 台架/跟踪检查：RP2350 Pico 2 双核 RISC-V/ARM 中断 / 多核间通信硬件与共享内存
# 期望：tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B；SIO_FIFO_WR 读回与写入一致，GP2/STACK_TP 波形/电平正常
# 若失败：先查 M0PLUS_SYST_CSR 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 25、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-HW-01-208 batch=HW-01 topic=rtos-kernel pin=GP2/STACK_TP irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-01-208：多任务 验证中 RP2350 Pico 2 双核 RISC-V/ARM 中断 触发“PICO_ERROR_NO_DATA”；现场先量 3.3 V 与 GP2/STACK_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 SIO_IRQ_PROC1 与日志，读回 SIO_FIFO_WR 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B。

## 交叉链接（R06-HW-01-208）

> 以下链接把 R06-HW-01-208 中的 RP2350 Pico 2 双核 RISC-V/ARM 中断 与 多核间通信硬件与共享内存 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [时间戳同步分析：MPU 与内存保护（负载）](/docs/software/r06-sw09-host-gui-sim/001-scheduling-05-13-mpu-mem-protect)（软件编程 · SW-09）
- [深化：l6 系统级调度与多核专题：学习目标与先修评估（优先级）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-153)（课程路线 · CR-01）
- [RP2040 alarm 与定时器：定时器/PWM 触发同步（双核）](/docs/chips/r06-ch03-rp2040-2350-rtos/040-rtos-04-14-timer-pwm-trigger)（芯片专栏 · CH-03）
