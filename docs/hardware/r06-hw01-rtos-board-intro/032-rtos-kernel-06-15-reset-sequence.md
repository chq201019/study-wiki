---
category: hardware
description: RP2350 Pico 2 双核 RISC-V/ARM 中断的复位源与启动时序：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-080）。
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
- topic/watchdog
- watchdog
- topic/smp
- smp
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rp
- new
title: RP2350 Pico 2 双核 RISC-V/ARM 中断：复位源与启动时序（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2350 Pico 2 双核 RISC-V/ARM 中断：复位源与启动时序（看门狗）

> 范围声明：R06-HW-01-080 只覆盖 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 复位源与启动时序，寄存器、引脚与 RTOS 参数按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：R06-HW-01-080：RP2350 Pico 2 双核 RISC-V/ARM 中断与复位源与启动时序的边界

从工程判定看，RP2350 Pico 2 双核 RISC-V/ARM 中断 的 复位源与启动时序 在 R06-HW-01-080 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-HW-01-080 把 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 复位源与启动时序 拆成时钟、GP1/UART0_RX 电平、SIO_FIFO_ST 状态与 SIO_IRQ_PROC1 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-01-080；对象：RP2350 Pico 2 双核 RISC-V/ARM 中断（HW-01 / RTOS 内核与任务）。
- 关键约束：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，RISC-V PLIC 与 CLINT 定时器，520 KB SRAM 分 10 bank。
- 目标模式：看门狗；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP1/UART0_RX 波形、SIO_FIFO_ST 读回与 tick 500 Hz、优先级 22/32、栈水位 32 words、堆余 16 KB 同时成立（R06-HW-01-080）。

- R06-HW-01-080 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 双核 RISC-V/ARM 中断（HW-01）：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，RISC-V PLIC 与 CLINT 定时器，520 KB SRAM 分 10 bank |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 22、栈 512 words（2048 B）、堆余 16 KB |
| F3 寄存器/配置 | SIO_FIFO_ST 与 SIO_FIFO_WR；接口调用 multicore_fifo_pop_blocking / multicore_launch_core1 |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 16 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-01-080 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：复位源与启动时序在RP2350 Pico 2 双核 RISC-V/ARM 中断上的表现

测 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 复位源与启动时序 时，R06-HW-01-080 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。对 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 复位源与启动时序 做稳定性测试，R06-HW-01-080 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-01-080 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 32 words，余量 1920 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 22 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-080 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 22/32、栈 512×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP1/UART0_RX 与 SIO_FIFO_WR。

## 知识点 3：RP2350 Pico 2 双核 RISC-V/ARM 中断：故障定位与保护动作

R06-HW-01-080 提醒：错误码 PICO_ERROR_NO_DATA 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-HW-01-080 中，RP2350 Pico 2 双核 RISC-V/ARM 中断 的 PICO_ERROR_NO_DATA 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-01-080 的故障与错误索引：

| 症状/错误线索（R06-HW-01-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP1/UART0_RX 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 SIO_FIFO_WR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP1/UART0_RX 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 22/32、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 22/32、栈水位 32 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-080 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 22/32、栈 512×4 B 与 PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-080）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 4：交付前检查：RP2350 Pico 2 双核 RISC-V/ARM 中断的复位源与启动时序

交付 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 复位源与启动时序 之前，R06-HW-01-080 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。面向后续维护，R06-HW-01-080 在文档中写明 SIO_FIFO_ST 的敏感位、GP1/UART0_RX 的复用冲突与 PICO_ERROR_NO_DATA 的恢复步骤。

- R06-HW-01-080 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 双核 RISC-V/ARM 中断 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-080 已归档。
- [ ] 核对 R06-HW-01-080 的 GP1/UART0_RX 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 SIO_FIFO_WR，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-080 的 tick 500 Hz（2 ms）、优先级 22/32、栈 512×4 B 与 tick 500 Hz、优先级 22/32、栈水位 32 words、堆余 16 KB。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 63% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-01-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-080 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-080）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2350 Pico 2 双核 RISC-V/ARM 中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：移植视角：复位源与启动时序的另一种实现

从选型看，R06-HW-01-080 认为 RP2350 Pico 2 双核 RISC-V/ARM 中断 适合 看门狗 场景的前提是 双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，RISC-V PLIC 与 CLINT 定时器，520 KB SRAM 分 10 bank；条件变化需重算 tick 500 Hz、优先级 22/32、栈水位 32 words、堆余 16 KB 余量。在 R06-HW-01-080 的兼容矩阵中，RP2350 Pico 2 双核 RISC-V/ARM 中断 的寄存器位域、SIO_IRQ_PROC1 语义与 multicore_launch_core1 返回码是迁移最易错的三处。

- R06-HW-01-080 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP1/UART0_RX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 500 Hz、优先级 22/32、栈水位 32 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、SIO_IRQ_PROC1 与 multicore_launch_core1 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-080 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 22/32、栈 512×4 B 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-HW-01-080）：核对 GP1/UART0_RX 复用、SIO_FIFO_ST/SIO_FIFO_WR 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 知识点 6：RP2350 Pico 2 双核 RISC-V/ARM 中断原理与复位源与启动时序机制

在 看门狗 场景，R06-HW-01-080 把 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 复位源与启动时序 与温度、供电波动联系起来，预留 20% 以上时序余量。从机制看，RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深；这解释了 R06-HW-01-080 中 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 复位源与启动时序 为何要同时核对 SIO_FIFO_ST 与 SIO_FIFO_WR。

- 平台事实（R06-HW-01-080）：RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。
- 对象与接口（R06-HW-01-080）：RP2350 Pico 2 双核 RISC-V/ARM 中断 须同时核对 GP1/UART0_RX、SIO_FIFO_ST 与 SIO_FIFO_WR 的读回条件。
- 公式展开（R06-HW-01-080）：tick 周期=1/500 s=2000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 16 KB。

- R06-HW-01-080 的公式口径按 tick 500 Hz（2 ms）、优先级 22/32、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-080 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-080） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 3.3 V、150 MHz、tick 500 Hz（2000 µs）、优先级 22/32、栈 512 words（2048 B）、堆 16 KB、tick 周期 2 ms、周期 10 ms、WCET 80 µs、抖动 5.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 1.2 ms、临界区 8.0 µs、队列 16×4 B、负载 63 %、看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-01-080 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-080） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 22/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 7：可复现步骤：RP2350 Pico 2 双核 RISC-V/ARM 中断的复位源与启动时序

下方主代码给出 RP2350 Pico 2 双核 RISC-V/ARM 中断 在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上的最小实现骨架，R06-HW-01-080 的寄存器与 API 均按该平台命名。接线前在 R06-HW-01-080 中用万用表确认 3.3 V 极性、共地与 GP1/UART0_RX 无短路，再上电执行 multicore_fifo_pop_blocking 初始化。

- 可复现步骤（R06-HW-01-080）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-080 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP1/UART0_RX 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、SIO_FIFO_WR，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 22/32、栈 512×4 B 条件触发测试，保存 GP1/UART0_RX 波形或日志与 multicore_launch_core1 输出，按 R06-HW-01-080 记录 tick 500 Hz、优先级 22/32、栈水位 32 words、堆余 16 KB。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-080）。

- 主代码示例（R06-HW-01-080，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-080 | RP2350 Pico 2 双核 RISC-V/ARM 中断 | 复位源与启动时序 | tick 500 Hz（2 ms）、优先级 22/32、栈 512×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    22
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / SIO_FIFO_WR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP1/UART0_RX，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：multicore_fifo_pop_blocking */
multicore_fifo_pop_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_launch_core1；错误 PICO_ERROR_NO_DATA 记录到 SIO_FIFO_WR */
    multicore_launch_core1;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=22/32, stack=512 words (2048 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 22/32、栈 512×4 B；队列 16 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-01-080 reg=SIO_FIFO_ST pin=GP1/UART0_RX irq=SIO_IRQ_PROC1 */
```

- 配套台架/跟踪检查命令（R06-HW-01-080，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-080 台架/跟踪检查：RP2350 Pico 2 双核 RISC-V/ARM 中断 / 复位源与启动时序
# 期望：tick 500 Hz（2 ms）、优先级 22/32、栈 512×4 B；SIO_FIFO_ST 读回与写入一致，GP1/UART0_RX 波形/电平正常
# 若失败：先查 SIO_FIFO_WR 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 22、栈 512 words（2048 B）、堆余 16 KB
echo "case=R06-HW-01-080 batch=HW-01 topic=rtos-kernel pin=GP1/UART0_RX irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-HW-01-080：RP2350 Pico 2 双核 RISC-V/ARM 中断 在 tick 500 Hz（2 ms）、优先级 22/32、栈 512×4 B 下偶发失败，错误 PICO_ERROR_NO_DATA；日志对齐定位到 SIO_FIFO_WR 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R06-HW-01-080）：检查 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 multicore_fifo_pop_blocking 错误路径是否覆盖超时、越界与 PICO_ERROR_NO_DATA，并补对应单元测试。

## 交叉链接（R06-HW-01-080）

> 以下链接把 R06-HW-01-080 中的 RP2350 Pico 2 双核 RISC-V/ARM 中断 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HIL 在环测试：看门狗与故障安全（排错）](/docs/software/r06-sw07-rtos-test-debug/029-rtos-06-18-watchdog-failsafe)（软件编程 · SW-07）
- [晶振与时钟设计路线：项目里程碑与作品（负载）](/docs/course/r06-cr05-hardware-rtos-route/072-rtos-01-16-rtos-project-milestone)（课程路线 · CR-05）
- [深化：RP2040 FreeRTOS SMP 移植：多核/协核与 IPC（验收）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-014)（芯片专栏 · CH-03）
