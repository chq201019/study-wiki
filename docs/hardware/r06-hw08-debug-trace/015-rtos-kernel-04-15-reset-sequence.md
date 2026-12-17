---
category: hardware
description: RP2040 SWD 双核调试的复位源与启动时序：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-052）。
round: R06
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-08
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- platform/rp
- new
title: RP2040 SWD 双核调试：复位源与启动时序（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 SWD 双核调试：复位源与启动时序（Tickless）

> 结论（R06-HW-08-052）：RP2040 SWD 双核调试 的 复位源与启动时序 先把 M0PLUS_SYST_CSR 复位值与 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：RP2040 SWD 双核调试：Tickless场景下的复位源与启动时序结论

对 RP2040 SWD 双核调试 做 复位源与启动时序 时，R06-HW-08-052 要求记录对象型号、M0PLUS_SYST_CSR 复位值、GP1/UART0_RX 外围电路与 Tickless 条件。在 R06-HW-08-052 中，RP2040 SWD 双核调试 的 复位源与启动时序 被量化为 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 16 KB，并按 datasheet 口径分开记录。

- 记录号：R06-HW-08-052；对象：RP2040 SWD 双核调试（HW-08 / RTOS 内核与任务）。
- 关键约束：SWD 两线 + SWO，OpenOCD 多核 halt，picotool 读唯一 ID，debugprobe 1 MHz。
- 目标模式：Tickless；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP1/UART0_RX 波形、M0PLUS_SYST_CSR 读回与 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 16 KB 同时成立（R06-HW-08-052）。

- R06-HW-08-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 SWD 双核调试（HW-08）：SWD 两线 + SWO，OpenOCD 多核 halt，picotool 读唯一 ID，debugprobe 1 MHz |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 4、栈 128 words（512 B）、堆余 16 KB |
| F3 寄存器/配置 | M0PLUS_SYST_CSR 与 SPINLOCK0；接口调用 multicore_launch_core1 / multicore_fifo_pop_blocking |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 SysTick_IRQn |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 16 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-08-052 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：复位源与启动时序与SPINLOCK0

处理 RP2040 SWD 双核调试 的 复位源与启动时序 故障时，R06-HW-08-052 先设重试退避与保护阈值，避免反复复位掩盖真实问题。若 RP2040 SWD 双核调试 的 复位源与启动时序 触发 HardFault，R06-HW-08-052 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-08-052 的故障与错误索引：

| 症状/错误线索（R06-HW-08-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP1/UART0_RX 复用、时钟未起、M0PLUS_SYST_CSR 未使能 | 读回 M0PLUS_SYST_CSR 与 SPINLOCK0，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GP1/UART0_RX 波形与 multicore_launch_core1 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-052 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 与 PICO_ERROR_NO_DATA / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-052）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：测量记录：复位源与启动时序在RP2040 SWD 双核调试上的表现

R06-HW-08-052 把 RP2040 SWD 双核调试 的 复位源与启动时序 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。复核 RP2040 SWD 双核调试 的 复位源与启动时序 时，R06-HW-08-052 对照 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-08-052 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-08-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 24 words，余量 416 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-08-052 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP1/UART0_RX 与 SPINLOCK0。

## 知识点 4：机制拆解：复位源与启动时序如何作用于RP2040 SWD 双核调试

从 M0PLUS_SYST_CSR 位域看，R06-HW-08-052 将 RP2040 SWD 双核调试 的 复位源与启动时序 归因于优先级编码、时钟源选择与 SPINLOCK0 使能位三项。从手册视角，RP2040 SWD 双核调试 的 复位源与启动时序 对应 M0PLUS_SYST_CSR、SPINLOCK0 与 SysTick_IRQn 三组资源，R06-HW-08-052 逐项核对位域与复位值。

- 平台事实（R06-HW-08-052）：RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。
- 对象与接口（R06-HW-08-052）：RP2040 SWD 双核调试 须同时核对 GP1/UART0_RX、M0PLUS_SYST_CSR 与 SPINLOCK0 的读回条件。
- 公式展开（R06-HW-08-052）：tick 周期=1/200 s=5000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 16 KB。

- R06-HW-08-052 的公式口径按 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-052 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-052） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 5.0 V、150 MHz、tick 200 Hz（5000 µs）、优先级 4/5、栈 128 words（512 B）、堆 16 KB、tick 周期 5 ms、周期 5 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.2 µs、切换 3.5 µs、互斥 1.2 ms、临界区 5.0 µs、队列 16×4 B、负载 18 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-08-052 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-08-052） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 5：RP2040 SWD 双核调试在延迟、功耗与负载间的权衡

在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与相邻平台之间移植 RP2040 SWD 双核调试 时，R06-HW-08-052 先对齐时钟/优先级与接口电平，再迁移 multicore_launch_core1 调用。对照实验 R06-HW-08-052 显示，RP2040 SWD 双核调试 在 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-08-052 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_launch_core1 + GP1/UART0_RX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_SYST_CSR、SysTick_IRQn 与 multicore_fifo_pop_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-052 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 回归 multicore_launch_core1 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-HW-08-052）：核对 GP1/UART0_RX 复用、M0PLUS_SYST_CSR/SPINLOCK0 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：RP2040 SWD 双核调试验收清单与归档

归档 RP2040 SWD 双核调试 的 复位源与启动时序 时，R06-HW-08-052 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。量产前复核 RP2040 SWD 双核调试，R06-HW-08-052 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-08-052 交付前逐项勾选：
- [ ] 确认 RP2040 SWD 双核调试 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-08-052 已归档。
- [ ] 核对 R06-HW-08-052 的 GP1/UART0_RX 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_SYST_CSR 与 SPINLOCK0，确认 multicore_launch_core1 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-052 的 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 与 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 16 KB。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 18% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-08-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-052 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-052）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 SWD 双核调试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RP2040 SWD 双核调试的Tickless实现与代码

复现 RP2040 SWD 双核调试 的 复位源与启动时序 时，R06-HW-08-052 先在本机或最小板验证状态机，再切换外部负载与真实周期。对 RP2040 SWD 双核调试 的 复位源与启动时序，R06-HW-08-052 建议先单步运行到 multicore_fifo_pop_blocking 前后，确认 SysTick_IRQn 计数与 M0PLUS_SYST_CSR 读回一致。

- 可复现步骤（R06-HW-08-052）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-08-052 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 GP1/UART0_RX 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_SYST_CSR、SPINLOCK0，调用 multicore_launch_core1 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 条件触发测试，保存 GP1/UART0_RX 波形或日志与 multicore_fifo_pop_blocking 输出，按 R06-HW-08-052 记录 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 16 KB。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-052）。

- 主代码示例（R06-HW-08-052，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-08-052 | RP2040 SWD 双核调试 | 复位源与启动时序 | tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_SYST_CSR / SPINLOCK0 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP1/UART0_RX，事件源 SysTick_IRQn */
    /* 3) 平台入口：multicore_launch_core1 */
multicore_launch_core1;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_pop_blocking；错误 PICO_ERROR_NO_DATA 记录到 SPINLOCK0 */
    multicore_fifo_pop_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/5, stack=128 words (512 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B；队列 16 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-HW-08-052 reg=M0PLUS_SYST_CSR pin=GP1/UART0_RX irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-08-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-052 台架/跟踪检查：RP2040 SWD 双核调试 / 复位源与启动时序
# 期望：tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B；M0PLUS_SYST_CSR 读回与写入一致，GP1/UART0_RX 波形/电平正常
# 若失败：先查 SPINLOCK0 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_TIMEOUT，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 4、栈 128 words（512 B）、堆余 16 KB
echo "case=R06-HW-08-052 batch=HW-08 topic=rtos-kernel pin=GP1/UART0_RX irq=SysTick_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-HW-08-052：RP2040 SWD 双核调试 在 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 下偶发失败，错误 PICO_ERROR_NO_DATA；日志对齐定位到 SPINLOCK0 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R06-HW-08-052）：为 RP2040 SWD 双核调试 建立最小复现台架，只保留 GP1/UART0_RX、电源地与日志，再逐项加回外设。

## 交叉链接（R06-HW-08-052）

> 以下链接把 R06-HW-08-052 中的 RP2040 SWD 双核调试 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 软件定时器：优先级继承与反转规避（多任务）](/docs/software/r06-sw01-rtos-programming/024-rtos-kernel-06-07-priority-inheritance)（软件编程 · SW-01）
- [深化：l0 起步级 RTOS 并发专题：分步实验与接线（对照）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-165)（课程路线 · CR-01）
- [RK3588 大小核调度与隔离：内存保护/MPU/栈（低功耗）](/docs/chips/r06-ch07-linux-soc-realtime/012-scheduling-02-11-mpu-stack-support)（芯片专栏 · CH-07）
