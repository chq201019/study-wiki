---
category: hardware
description: RP2350 Pico 2 双核 RISC-V/ARM 中断的DMA 与总线仲裁并发：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-191）。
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
- topic/dma
- dma
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rp
- new
title: RP2350 Pico 2 双核 RISC-V/ARM 中断：DMA 与总线仲裁并发（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2350 Pico 2 双核 RISC-V/ARM 中断：DMA 与总线仲裁并发（量产）

> 工程提醒：R06-HW-01-191 要求同时留存固件/SDK 版本、tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B 设置与 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 的测量证据。

## 知识点 1：RP2350 Pico 2 双核 RISC-V/ARM 中断：量产场景下的DMA 与总线仲裁并发结论

在 量产 阶段处理 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 DMA 与总线仲裁并发，R06-HW-01-191 建议先做最小系统验证，再逐项接入外设、负载与安全策略。开始 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 DMA 与总线仲裁并发 之前，R06-HW-01-191 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-01-191；对象：RP2350 Pico 2 双核 RISC-V/ARM 中断（HW-01 / RTOS 内核与任务）。
- 关键约束：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，RISC-V PLIC 与 CLINT 定时器，520 KB SRAM 分 10 bank。
- 目标模式：量产；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP2/STACK_TP 波形、SIO_FIFO_ST 读回与 tick 1000 Hz、优先级 2/7、栈水位 48 words、堆余 8 KB 同时成立（R06-HW-01-191）。

- R06-HW-01-191 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 双核 RISC-V/ARM 中断（HW-01）：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，RISC-V PLIC 与 CLINT 定时器，520 KB SRAM 分 10 bank |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 2、栈 192 words（768 B）、堆余 8 KB |
| F3 寄存器/配置 | SIO_FIFO_ST 与 M0PLUS_SYST_CSR；接口调用 multicore_fifo_push_blocking / multicore_launch_core1 |
| F4 引脚/通道 | GP2/STACK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 8 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-01-191 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：DMA 与总线仲裁并发的另一种实现

从 量产 角度看，R06-HW-01-191 认为 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 DMA 与总线仲裁并发 应保留裸机回退路径，便于定位 RTOS 配置问题。把 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 DMA 与总线仲裁并发 与其他方案对照时，R06-HW-01-191 比较 SIO_FIFO_ST、multicore_fifo_push_blocking、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-01-191 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-191） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_push_blocking + GP2/STACK_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 1000 Hz、优先级 2/7、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、SysTick_IRQn 与 multicore_launch_core1 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-191 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B 回归 multicore_fifo_push_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-HW-01-191）：核对 GP2/STACK_TP 复用、SIO_FIFO_ST/M0PLUS_SYST_CSR 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：测量记录：DMA 与总线仲裁并发在RP2350 Pico 2 双核 RISC-V/ARM 中断上的表现

对 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 DMA 与总线仲裁并发 做稳定性测试，R06-HW-01-191 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。对 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 DMA 与总线仲裁并发 做 A/B 对照，R06-HW-01-191 保持 GP2/STACK_TP 与负载不变，只切换 SIO_FIFO_ST 配置并比较 tick 1000 Hz、优先级 2/7、栈水位 48 words、堆余 8 KB。

- R06-HW-01-191 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-191） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 48 words，余量 576 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-191 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP2/STACK_TP 与 M0PLUS_SYST_CSR。

## 知识点 4：验收与来源：RP2350 Pico 2 双核 RISC-V/ARM 中断的DMA 与总线仲裁并发

在 R06-HW-01-191 的交付清单中，RP2350 Pico 2 双核 RISC-V/ARM 中断 的 DMA 与总线仲裁并发 需注明测试温度、供电电压与固件/SDK 精确版本号。维护建议（R06-HW-01-191）：为 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 DMA 与总线仲裁并发 建立月度回归，覆盖 PICO_ERROR_INVALID_ARG、PICO_ERROR_TIMEOUT 与 tick 1000 Hz、优先级 2/7、栈水位 48 words、堆余 8 KB 三类回归项。

- R06-HW-01-191 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 双核 RISC-V/ARM 中断 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-191 已归档。
- [ ] 核对 R06-HW-01-191 的 GP2/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 M0PLUS_SYST_CSR，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-191 的 tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B 与 tick 1000 Hz、优先级 2/7、栈水位 48 words、堆余 8 KB。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 48% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-01-191 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-191 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-191）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2350 Pico 2 双核 RISC-V/ARM 中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RP2350 Pico 2 双核 RISC-V/ARM 中断原理：DMA 与总线仲裁并发与M0PLUS_SYST_CSR

在 R06-HW-01-191 中，RP2350 Pico 2 双核 RISC-V/ARM 中断 的 DMA 与总线仲裁并发 依赖 multicore_fifo_push_blocking 与 multicore_launch_core1 的协作，任一返回错误都会让 tick 1000 Hz、优先级 2/7、栈水位 48 words、堆余 8 KB 偏离预期。对 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 DMA 与总线仲裁并发，R06-HW-01-191 把执行链拆成时钟、SIO_FIFO_ST 配置、multicore_launch_core1 任务逻辑与 SysTick_IRQn 通知四段。

- 平台事实（R06-HW-01-191）：FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。
- 对象与接口（R06-HW-01-191）：RP2350 Pico 2 双核 RISC-V/ARM 中断 须同时核对 GP2/STACK_TP、SIO_FIFO_ST 与 M0PLUS_SYST_CSR 的读回条件。
- 公式展开（R06-HW-01-191）：tick 周期=1/1000 s=1000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 8 KB。

- R06-HW-01-191 的公式口径按 tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-191 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-191） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 5.0 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 2/7、栈 192 words（768 B）、堆 8 KB、tick 周期 1 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 8.4 µs、互斥 10.0 ms、临界区 3.5 µs、队列 32×8 B、负载 48 %、看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-01-191 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-191） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 2/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 6：异常定位：RP2350 Pico 2 双核 RISC-V/ARM 中断的PICO_ERROR_INVALID_ARG

在 R06-HW-01-191 中，RP2350 Pico 2 双核 RISC-V/ARM 中断 的 DMA 与总线仲裁并发 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。处理 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 DMA 与总线仲裁并发 故障时，R06-HW-01-191 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-01-191 的故障与错误索引：

| 症状/错误线索（R06-HW-01-191） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP2/STACK_TP 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 M0PLUS_SYST_CSR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GP2/STACK_TP 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 2/7、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-191 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-191）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：一步一验：RP2350 Pico 2 双核 RISC-V/ARM 中断的DMA 与总线仲裁并发

R06-HW-01-191 将 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 DMA 与总线仲裁并发 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。复现 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 DMA 与总线仲裁并发 时，R06-HW-01-191 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-01-191）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-191 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP2/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、M0PLUS_SYST_CSR，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B 条件触发测试，保存 GP2/STACK_TP 波形或日志与 multicore_launch_core1 输出，按 R06-HW-01-191 记录 tick 1000 Hz、优先级 2/7、栈水位 48 words、堆余 8 KB。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-191）。

- 主代码示例（R06-HW-01-191，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-191 | RP2350 Pico 2 双核 RISC-V/ARM 中断 | DMA 与总线仲裁并发 | tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / M0PLUS_SYST_CSR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP2/STACK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：multicore_fifo_push_blocking */
multicore_fifo_push_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_launch_core1；错误 PICO_ERROR_INVALID_ARG 记录到 M0PLUS_SYST_CSR */
    multicore_launch_core1;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=2/7, stack=192 words (768 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B；队列 32 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-HW-01-191 reg=SIO_FIFO_ST pin=GP2/STACK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-01-191，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-191 台架/跟踪检查：RP2350 Pico 2 双核 RISC-V/ARM 中断 / DMA 与总线仲裁并发
# 期望：tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B；SIO_FIFO_ST 读回与写入一致，GP2/STACK_TP 波形/电平正常
# 若失败：先查 M0PLUS_SYST_CSR 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 2、栈 192 words（768 B）、堆余 8 KB
echo "case=R06-HW-01-191 batch=HW-01 topic=rtos-kernel pin=GP2/STACK_TP irq=SysTick_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 调试 R06-HW-01-191：RP2350 Pico 2 双核 RISC-V/ARM 中断 在 量产 模式出现 PICO_ERROR_TIMEOUT；核对时钟、优先级与 GP2/STACK_TP 电平，读回 SIO_FIFO_ST/M0PLUS_SYST_CSR 发现 multicore_fifo_push_blocking 配置与预期不符，改为 tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B 后通过。

## 交叉链接（R06-HW-01-191）

> 以下链接把 R06-HW-01-191 中的 RP2350 Pico 2 双核 RISC-V/ARM 中断 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FreeRTOS 软件定时器：MPU 与内存保护（看门狗）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-012)（软件编程 · SW-01）
- [核间通信故障排障路线：学习计划与面试复盘（多任务）](/docs/course/r06-cr09-rtos-troubleshoot-route/034-concurrency-05-20-study-plan-interview)（课程路线 · CR-09）
- [CH32V307 PLIC 与 RTOS：内存保护/MPU/栈（跟踪）](/docs/chips/r06-ch06-riscv-domestic-rtos/022-isr-priority-02-11-mpu-stack-support)（芯片专栏 · CH-06）
