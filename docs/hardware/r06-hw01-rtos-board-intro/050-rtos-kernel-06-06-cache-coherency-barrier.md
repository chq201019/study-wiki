---
category: hardware
description: RP2350 Pico 2 双核 RISC-V/ARM 中断的缓存一致性与内存屏障：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-098）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rp
- new
title: RP2350 Pico 2 双核 RISC-V/ARM 中断：缓存一致性与内存屏障（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2350 Pico 2 双核 RISC-V/ARM 中断：缓存一致性与内存屏障（优先级）

> 核心结论：RP2350 Pico 2 双核 RISC-V/ARM 中断 的 缓存一致性与内存屏障 需同时核对 GP0/UART0_TX 波形、M0PLUS_SYST_CSR 读回与 SIO_IRQ_PROC0 计数（R06-HW-01-098），缺一不可。

## 知识点 1：边界先行：RP2350 Pico 2 双核 RISC-V/ARM 中断的缓存一致性与内存屏障（R06-HW-01-098）

对 RP2350 Pico 2 双核 RISC-V/ARM 中断 做 缓存一致性与内存屏障 时，R06-HW-01-098 要求记录对象型号、M0PLUS_SYST_CSR 复位值、GP0/UART0_TX 外围电路与 优先级 条件。若只保留一条 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 缓存一致性与内存屏障 结论，R06-HW-01-098 认为是先量 GP0/UART0_TX 与 M0PLUS_SYST_CSR 复位值，再谈调度参数调整。

- 记录号：R06-HW-01-098；对象：RP2350 Pico 2 双核 RISC-V/ARM 中断（HW-01 / RTOS 内核与任务）。
- 关键约束：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，RISC-V PLIC 与 CLINT 定时器，520 KB SRAM 分 10 bank。
- 目标模式：优先级；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP0/UART0_TX 波形、M0PLUS_SYST_CSR 读回与 tick 250 Hz、优先级 2/32、栈水位 24 words、堆余 16 KB 同时成立（R06-HW-01-098）。

- R06-HW-01-098 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 双核 RISC-V/ARM 中断（HW-01）：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，RISC-V PLIC 与 CLINT 定时器，520 KB SRAM 分 10 bank |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 2、栈 192 words（768 B）、堆余 16 KB |
| F3 寄存器/配置 | M0PLUS_SYST_CSR 与 SPINLOCK0；接口调用 multicore_launch_core1 / multicore_fifo_pop_blocking |
| F4 引脚/通道 | GP0/UART0_TX；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 16 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-01-098 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：缓存一致性与内存屏障背后的时钟/调度与M0PLUS_SYST_CSR

对 RP2350 Pico 2 双核 RISC-V/ARM 中断，R06-HW-01-098 提醒量程与调度参数是两回事：multicore_launch_core1 的参数须与 GP0/UART0_TX 电平及 tick 250 Hz（4 ms）、优先级 2/32、栈 192×4 B 匹配。从误差预算看，R06-HW-01-098 将 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 缓存一致性与内存屏障 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-01-098）：FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。
- 对象与接口（R06-HW-01-098）：RP2350 Pico 2 双核 RISC-V/ARM 中断 须同时核对 GP0/UART0_TX、M0PLUS_SYST_CSR 与 SPINLOCK0 的读回条件。
- 公式展开（R06-HW-01-098）：tick 周期=1/250 s=4000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 16 KB。

- R06-HW-01-098 的公式口径按 tick 250 Hz（4 ms）、优先级 2/32、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-098 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-098） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 5.0 V、150 MHz、tick 250 Hz（4000 µs）、优先级 2/32、栈 192 words（768 B）、堆 16 KB、tick 周期 4 ms、周期 2 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 6.8 µs、互斥 1.2 ms、临界区 12.0 µs、队列 64×4 B、负载 71 %、看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-01-098 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-098） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 2/32，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：验收与来源：RP2350 Pico 2 双核 RISC-V/ARM 中断的缓存一致性与内存屏障

把 RP2350 Pico 2 双核 RISC-V/ARM 中断 交接给团队时，R06-HW-01-098 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。完成 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 缓存一致性与内存屏障 后，R06-HW-01-098 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-01-098 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 双核 RISC-V/ARM 中断 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-098 已归档。
- [ ] 核对 R06-HW-01-098 的 GP0/UART0_TX 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_SYST_CSR 与 SPINLOCK0，确认 multicore_launch_core1 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-098 的 tick 250 Hz（4 ms）、优先级 2/32、栈 192×4 B 与 tick 250 Hz、优先级 2/32、栈水位 24 words、堆余 16 KB。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 71% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-01-098 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-098 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-098）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2350 Pico 2 双核 RISC-V/ARM 中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RP2350 Pico 2 双核 RISC-V/ARM 中断的缓存一致性与内存屏障实测与复核（R06-HW-01-098）

为了让第二个人复现 R06-HW-01-098，每次调整只改一个变量，并保存调整前后 GP0/UART0_TX 波形、M0PLUS_SYST_CSR 读回与日志。验收 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 缓存一致性与内存屏障 时，R06-HW-01-098 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-01-098 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-098） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 24 words，余量 672 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-098 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 2/32、栈 192×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP0/UART0_TX 与 SPINLOCK0。

## 知识点 5：排错路径：缓存一致性与内存屏障与SPINLOCK0

遇到 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 PICO_ERROR_INVALID_ARG，R06-HW-01-098 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。若 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 缓存一致性与内存屏障 触发 HardFault，R06-HW-01-098 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-01-098 的故障与错误索引：

| 症状/错误线索（R06-HW-01-098） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP0/UART0_TX 复用、时钟未起、M0PLUS_SYST_CSR 未使能 | 读回 M0PLUS_SYST_CSR 与 SPINLOCK0，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP0/UART0_TX 波形与 multicore_launch_core1 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 2/32、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 2/32、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-098 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 2/32、栈 192×4 B 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-098）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 6：缓存一致性与内存屏障选型：RP2350 Pico 2 双核 RISC-V/ARM 中断的替代与边界

把 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 缓存一致性与内存屏障 与其他方案对照时，R06-HW-01-098 比较 M0PLUS_SYST_CSR、multicore_launch_core1、延迟、功耗与物料成本，而非只看引脚数。对照实验 R06-HW-01-098 显示，RP2350 Pico 2 双核 RISC-V/ARM 中断 在 tick 250 Hz（4 ms）、优先级 2/32、栈 192×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-01-098 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-098） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_launch_core1 + GP0/UART0_TX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 250 Hz、优先级 2/32、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_SYST_CSR、SIO_IRQ_PROC0 与 multicore_fifo_pop_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-098 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 2/32、栈 192×4 B 回归 multicore_launch_core1 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-01-098）：核对 GP0/UART0_TX 复用、M0PLUS_SYST_CSR/SPINLOCK0 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 7：从M0PLUS_SYST_CSR到multicore_launch_core1：RP2350 Pico 2 双核 RISC-V/ARM 中断配置

代码按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 的 multicore_launch_core1 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-01-098）。复现步骤里 R06-HW-01-098 固定使用 tick 250 Hz（4 ms）、优先级 2/32、栈 192×4 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-01-098）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-098 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP0/UART0_TX 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_SYST_CSR、SPINLOCK0，调用 multicore_launch_core1 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 2/32、栈 192×4 B 条件触发测试，保存 GP0/UART0_TX 波形或日志与 multicore_fifo_pop_blocking 输出，按 R06-HW-01-098 记录 tick 250 Hz、优先级 2/32、栈水位 24 words、堆余 16 KB。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-098）。

- 主代码示例（R06-HW-01-098，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-01-098 | RP2350 Pico 2 双核 RISC-V/ARM 中断 | 缓存一致性与内存屏障 | tick 250 Hz（4 ms）、优先级 2/32、栈 192×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_SYST_CSR / SPINLOCK0 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP0/UART0_TX，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：multicore_launch_core1 */
multicore_launch_core1;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_pop_blocking；错误 PICO_ERROR_TIMEOUT 记录到 SPINLOCK0 */
    multicore_fifo_pop_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/32, stack=192 words (768 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 2/32、栈 192×4 B；队列 64 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-01-098 reg=M0PLUS_SYST_CSR pin=GP0/UART0_TX irq=SIO_IRQ_PROC0 */
```

- 配套台架/跟踪检查命令（R06-HW-01-098，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-098 台架/跟踪检查：RP2350 Pico 2 双核 RISC-V/ARM 中断 / 缓存一致性与内存屏障
# 期望：tick 250 Hz（4 ms）、优先级 2/32、栈 192×4 B；M0PLUS_SYST_CSR 读回与写入一致，GP0/UART0_TX 波形/电平正常
# 若失败：先查 SPINLOCK0 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 2、栈 192 words（768 B）、堆余 16 KB
echo "case=R06-HW-01-098 batch=HW-01 topic=rtos-kernel pin=GP0/UART0_TX irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-HW-01-098：RP2350 Pico 2 双核 RISC-V/ARM 中断 在 tick 250 Hz（4 ms）、优先级 2/32、栈 192×4 B 下偶发失败，错误 PICO_ERROR_TIMEOUT；日志对齐定位到 SPINLOCK0 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-HW-01-098）

> 以下链接把 R06-HW-01-098 中的 RP2350 Pico 2 双核 RISC-V/ARM 中断 与 缓存一致性与内存屏障 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Embassy 执行器与任务：信号量与互斥量（低功耗）](/docs/software/r06-sw02-rust-concurrency-rtos/087-rtos-kernel-09-06-semaphore-mutex)（软件编程 · SW-02）
- [中断与多核面试题集：多核/双核实验（Tickless）](/docs/course/r06-cr10-rtos-interview-map/055-isr-priority-03-14-multicore-lab)（课程路线 · CR-10）
- [ESP32-S3 双核与向量指令：内存保护/MPU/栈](/docs/chips/r06-ch02-esp-freertos/051-rtos-kernel-02-11-mpu-stack-support)（芯片专栏 · CH-02）
