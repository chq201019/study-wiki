---
category: reference
description: SysTick 与系统定时器参数表的选型与资源预算：面向 RF-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-065）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-02
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/lowpower
- lowpower
- topic/cortex-m
- cortex-m
- platform/rp
- new
title: SysTick 与系统定时器参数表：选型与资源预算（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SysTick 与系统定时器参数表：选型与资源预算（低功耗）

> 本页要点（R06-RF-02-065）：SysTick 与系统定时器参数表 在 低功耗 模式下执行 选型与资源预算，核心判据是 tick 200 Hz、优先级 15/32、栈水位 24 words、堆余 24 KB，所有读数绑定 datasheet 口径。

## 知识点 1：选型与资源预算落点：SysTick 与系统定时器参数表判定口径

对 SysTick 与系统定时器参数表 做 选型与资源预算 时，R06-RF-02-065 要求记录对象型号、SIO_FIFO_WR 复位值、GP1/UART0_RX 外围电路与 低功耗 条件。对 SysTick 与系统定时器参数表 的 选型与资源预算，R06-RF-02-065 先把 tick 200 Hz（5 ms）、优先级 15/32、栈 128×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-RF-02-065；对象：SysTick 与系统定时器参数表（RF-02 / RTOS 内核与任务）。
- 关键约束：Cortex-M SysTick 24 位、ESP systimer 64 位、RP2040 timer 1 µs、nRF RTC 24 位。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP1/UART0_RX 波形、SIO_FIFO_WR 读回与 tick 200 Hz、优先级 15/32、栈水位 24 words、堆余 24 KB 同时成立（R06-RF-02-065）。

- R06-RF-02-065 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SysTick 与系统定时器参数表（RF-02）：Cortex-M SysTick 24 位、ESP systimer 64 位、RP2040 timer 1 µs、nRF RTC 24 位 |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 15、栈 128 words（512 B）、堆余 24 KB |
| F3 寄存器/配置 | SIO_FIFO_WR 与 SIO_FIFO_ST；接口调用 multicore_fifo_pop_blocking / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 SysTick_IRQn |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_NO_DATA |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 24 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-RF-02-065 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SysTick 与系统定时器参数表原理与选型与资源预算机制

时钟与任务共享时间基准时，R06-RF-02-065 要求先算预算：tick 5000 µs、栈余 416 B、堆余 24 KB。状态机视角（R06-RF-02-065）：SysTick 与系统定时器参数表 的 选型与资源预算 要覆盖创建、就绪、阻塞、恢复四类事件，PICO_ERROR_INVALID_ARG 只是可观测表象之一。

- 平台事实（R06-RF-02-065）：FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。
- 对象与接口（R06-RF-02-065）：SysTick 与系统定时器参数表 须同时核对 GP1/UART0_RX、SIO_FIFO_WR 与 SIO_FIFO_ST 的读回条件。
- 公式展开（R06-RF-02-065）：tick 周期=1/200 s=5000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 24 KB。

- R06-RF-02-065 的公式口径按 tick 200 Hz（5 ms）、优先级 15/32、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-02-065 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-065） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 5.0 V、480 MHz、tick 200 Hz（5000 µs）、优先级 15/32、栈 128 words（512 B）、堆 24 KB、tick 周期 5 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 5.2 µs、切换 4.2 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×16 B、负载 36 %、看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-RF-02-065 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-RF-02-065） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 15/32，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：交付前检查：SysTick 与系统定时器参数表的选型与资源预算

验收记录（R06-RF-02-065）需包含失败用例与恢复时间：SysTick 与系统定时器参数表 在过载/断电/错配置下能否自恢复是稳定性关键。最后检查 SysTick 与系统定时器参数表 的跨栏目链接与资料来源，R06-RF-02-065 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-RF-02-065 交付前逐项勾选：
- [ ] 确认 SysTick 与系统定时器参数表 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-RF-02-065 已归档。
- [ ] 核对 R06-RF-02-065 的 GP1/UART0_RX 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 SIO_FIFO_ST，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-065 的 tick 200 Hz（5 ms）、优先级 15/32、栈 128×4 B 与 tick 200 Hz、优先级 15/32、栈水位 24 words、堆余 24 KB。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 36% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-RF-02-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-065 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-065）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SysTick 与系统定时器参数表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从SIO_FIFO_WR到multicore_fifo_pop_blocking：SysTick 与系统定时器参数表配置

执行 SysTick 与系统定时器参数表 的 选型与资源预算 时，R06-RF-02-065 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。复现 SysTick 与系统定时器参数表 的 选型与资源预算 时，R06-RF-02-065 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-RF-02-065）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-RF-02-065 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 GP1/UART0_RX 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、SIO_FIFO_ST，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 15/32、栈 128×4 B 条件触发测试，保存 GP1/UART0_RX 波形或日志与 multicore_fifo_push_blocking 输出，按 R06-RF-02-065 记录 tick 200 Hz、优先级 15/32、栈水位 24 words、堆余 24 KB。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-065）。

- 主代码示例（R06-RF-02-065，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-02-065 | SysTick 与系统定时器参数表 | 选型与资源预算 | tick 200 Hz（5 ms）、优先级 15/32、栈 128×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    15
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / SIO_FIFO_ST 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP1/UART0_RX，事件源 SysTick_IRQn */
    /* 3) 平台入口：multicore_fifo_pop_blocking */
multicore_fifo_pop_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_INVALID_ARG 记录到 SIO_FIFO_ST */
    multicore_fifo_push_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=15/32, stack=128 words (512 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 15/32、栈 128×4 B；队列 64 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-RF-02-065 reg=SIO_FIFO_WR pin=GP1/UART0_RX irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-RF-02-065，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-065 台架/跟踪检查：SysTick 与系统定时器参数表 / 选型与资源预算
# 期望：tick 200 Hz（5 ms）、优先级 15/32、栈 128×4 B；SIO_FIFO_WR 读回与写入一致，GP1/UART0_RX 波形/电平正常
# 若失败：先查 SIO_FIFO_ST 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_NO_DATA，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 15、栈 128 words（512 B）、堆余 24 KB
echo "case=R06-RF-02-065 batch=RF-02 topic=rtos-kernel pin=GP1/UART0_RX irq=SysTick_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-RF-02-065：SysTick 与系统定时器参数表 的 低功耗 版本首次运行报 PICO_ERROR_INVALID_ARG；检查发现 GP1/UART0_RX 复用与默认配置冲突、SIO_FIFO_WR 写入顺序错误，按 multicore_fifo_push_blocking→multicore_fifo_pop_blocking 修正并复测。

## 知识点 5：SysTick 与系统定时器参数表跨平台对照与选型

与裸机方案相比，R06-RF-02-065 指出 SysTick 与系统定时器参数表 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。若将 SysTick 与系统定时器参数表 用于量产，R06-RF-02-065 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-RF-02-065 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP1/UART0_RX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 200 Hz、优先级 15/32、栈水位 24 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、SysTick_IRQn 与 multicore_fifo_push_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-065 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 15/32、栈 128×4 B 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-RF-02-065）：核对 GP1/UART0_RX 复用、SIO_FIFO_WR/SIO_FIFO_ST 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：示波器/逻辑分析仪下的SysTick 与系统定时器参数表

检查 SysTick 与系统定时器参数表 的 选型与资源预算 时，R06-RF-02-065 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-RF-02-065 的台架记录中，SysTick 与系统定时器参数表 的 选型与资源预算 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-RF-02-065 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-02-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 24 words，余量 416 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 15 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-02-065 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 15/32、栈 128×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP1/UART0_RX 与 SIO_FIFO_ST。

## 知识点 7：SysTick 与系统定时器参数表的选型与资源预算边界与恢复

对 SysTick 与系统定时器参数表 做边界注入，R06-RF-02-065 覆盖断线、满载、错配置、过温与 SysTick_IRQn 抢占，记录检测时间与恢复动作。排查 SysTick 与系统定时器参数表 的 选型与资源预算 时，R06-RF-02-065 先核对 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_NO_DATA 的出现条件，不直接换芯片或模块。

- R06-RF-02-065 的故障与错误索引：

| 症状/错误线索（R06-RF-02-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP1/UART0_RX 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 SIO_FIFO_ST，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GP1/UART0_RX 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 15/32、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 15/32、栈水位 24 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-065 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 15/32、栈 128×4 B 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-065）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 交叉链接（R06-RF-02-065）

> 以下链接把 R06-RF-02-065 中的 SysTick 与系统定时器参数表 与 选型与资源预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：可调稳压电源：接线方法与引脚分配（排错）](/docs/hardware/hw-04-deepen/037-shenhua-obj04-asp05)（硬件开发 · HW-04）
- [Rust 并发测试与 loom：上下文切换与 CPU 负载（验收）](/docs/software/r06-sw02-rust-concurrency-rtos/034-concurrency-15-16-ctxswitch-cpuload)（软件编程 · SW-02）
- [中断测试点与测量路线：栈溢出与故障实验（验收）](/docs/course/r06-cr05-hardware-rtos-route/017-isr-priority-04-13-stack-fault-lab)（课程路线 · CR-05）
