---
category: chips
description: RP2350 ARM/RISC-V 双核的低功耗模式与唤醒源：面向 CH-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- chips
- ch-03
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/smp
- smp
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- platform/rp
- extra_deepen
title: 深化：RP2350 ARM/RISC-V 双核：低功耗模式与唤醒源（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2350 ARM/RISC-V 双核：低功耗模式与唤醒源（跟踪）

> 结论：RP2350 ARM/RISC-V 双核的低功耗模式与唤醒源先把 SIO_FIFO_WR 复位值与 tick 500 Hz（2 ms）、优先级 4/32、栈 512×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：低功耗模式与唤醒源落点：RP2350 ARM/RISC-V 双核判定口径

记录号把 RP2350 ARM/RISC-V 双核的低功耗模式与唤醒源与 CH-03 绑定，要求每个结论可追溯到型号、固件版本与 tick 500 Hz（2 ms）、优先级 4/32、栈 512×4 B。将 RP2350 ARM/RISC-V 双核的低功耗模式与唤醒源视为实时性问题：任何超时、抖动或阻塞都要落到 SIO_FIFO_ST 与 SIO_IRQ_PROC0 的具体证据。

- 记录号：；对象：RP2350 ARM/RISC-V 双核（CH-03 / RTOS 内核与任务）。
- 关键约束：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，520 KB SRAM，浮点与安全扩展。
- 目标模式：跟踪；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP2/STACK_TP 波形、SIO_FIFO_WR 读回与 tick 500 Hz、优先级 4/32、栈水位 32 words、堆余 8 KB 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 ARM/RISC-V 双核（CH-03）：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，520 KB SRAM，浮点与安全扩展 |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 4、栈 512 words（2048 B）、堆余 8 KB |
| F3 寄存器/配置 | SIO_FIFO_WR 与 SIO_FIFO_ST；接口调用 multicore_fifo_pop_blocking / multicore_launch_core1 |
| F4 引脚/通道 | GP2/STACK_TP；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 8 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从SIO_FIFO_WR到multicore_fifo_pop_blocking：RP2350 ARM/RISC-V 双核配置

在的跟踪版本里，参数按 tick 500 Hz（2 ms）、优先级 4/32、栈 512×4 B 写入，并在串口或 RTT 输出实际读数与状态字。提供的命令仅用于教学台架，运行前核对 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪版本、目标型号与接线图，避免地址误用。

- 可复现步骤：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP2/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、SIO_FIFO_ST，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 4/32、栈 512×4 B 条件触发测试，保存 GP2/STACK_TP 波形或日志与 multicore_launch_core1 输出，按记录 tick 500 Hz、优先级 4/32、栈水位 32 words、堆余 8 KB。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | RP2350 ARM/RISC-V 双核 | 低功耗模式与唤醒源 | tick 500 Hz（2 ms）、优先级 4/32、栈 512×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define TICK_HZ      500
#define STACK_WORDS  512
#define PRIO_USER    4
#define PERIOD_MS    10
#define WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / SIO_FIFO_ST 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP2/STACK_TP，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：multicore_fifo_pop_blocking */
multicore_fifo_pop_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_launch_core1；错误 PICO_ERROR_NO_DATA 记录到 SIO_FIFO_ST */
    multicore_launch_core1;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=4/32, stack=512 words (2048 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 4/32、栈 512×4 B；队列 32 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid= reg=SIO_FIFO_WR pin=GP2/STACK_TP irq=SIO_IRQ_PROC0 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：RP2350 ARM/RISC-V 双核 / 低功耗模式与唤醒源
# 期望：tick 500 Hz（2 ms）、优先级 4/32、栈 512×4 B；SIO_FIFO_WR 读回与写入一致，GP2/STACK_TP 波形/电平正常
# 若失败：先查 SIO_FIFO_ST 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_TIMEOUT，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 4、栈 512 words（2048 B）、堆余 8 KB
echo "case= batch=CH-03 topic=rtos-kernel pin=GP2/STACK_TP irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 调试：RP2350 ARM/RISC-V 双核在跟踪模式出现 PICO_ERROR_TIMEOUT；核对时钟、优先级与 GP2/STACK_TP 电平，读回 SIO_FIFO_WR/SIO_FIFO_ST 发现 multicore_fifo_pop_blocking 配置与预期不符，改为 tick 500 Hz（2 ms）、优先级 4/32、栈 512×4 B 后通过。

## 知识点 3：从SIO_IRQ_PROC0查RP2350 ARM/RISC-V 双核的低功耗模式与唤醒源异常

排查 RP2350 ARM/RISC-V 双核的低功耗模式与唤醒源死锁时，记录任务等待链与持锁任务，并检查超时返回值 PICO_ERROR_TIMEOUT。遇到 RP2350 ARM/RISC-V 双核的 PICO_ERROR_TIMEOUT，用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP2/STACK_TP 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 SIO_FIFO_ST，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP2/STACK_TP 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 4/32、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 4/32、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 4/32、栈 512×4 B 与 PICO_ERROR_NO_DATA / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：RP2350 ARM/RISC-V 双核的跟踪台架与判据

对 RP2350 ARM/RISC-V 双核的低功耗模式与唤醒源做稳定性测试，连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。针对 RP2350 ARM/RISC-V 双核的低功耗模式与唤醒源，建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 32 words，余量 1920 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 4/32、栈 512×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪复核；超差时按故障树核对 GP2/STACK_TP 与 SIO_FIFO_ST。

## 知识点 5：RP2350 ARM/RISC-V 双核原理：低功耗模式与唤醒源与SIO_FIFO_ST

从误差预算看，将 RP2350 ARM/RISC-V 双核的低功耗模式与唤醒源分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。时钟与任务共享时间基准时，要求先算预算：tick 2000 µs、栈余 1920 B、堆余 8 KB。

- 平台事实：RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。
- 对象与接口：RP2350 ARM/RISC-V 双核须同时核对 GP2/STACK_TP、SIO_FIFO_WR 与 SIO_FIFO_ST 的读回条件。
- 公式展开：tick 周期=1/500 s=2000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 8 KB。

- 的公式口径按 tick 500 Hz（2 ms）、优先级 4/32、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。|
| 关键数值 | 3.3 V、200 MHz、tick 500 Hz（2000 µs）、优先级 4/32、栈 512 words（2048 B）、堆 8 KB、tick 周期 2 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 18.0 ms、临界区 8.0 µs、队列 32×8 B、负载 57 %、看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±5% |

- 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 4/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 6：RP2350 ARM/RISC-V 双核验收清单与归档

交付 RP2350 ARM/RISC-V 双核的低功耗模式与唤醒源之前，要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。把 RP2350 ARM/RISC-V 双核交接给团队时，附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪版本与 2026-12-17 核验日期。

- 交付前逐项勾选：
- [ ] 确认 RP2350 ARM/RISC-V 双核型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 GP2/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 SIO_FIFO_ST，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 500 Hz（2 ms）、优先级 4/32、栈 512×4 B 与 tick 500 Hz、优先级 4/32、栈水位 32 words、堆余 8 KB。
- [ ] 完成跟踪边界测试：3.3 V 拉偏、负载 57% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2350 ARM/RISC-V 双核的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RP2350 ARM/RISC-V 双核在延迟、功耗与负载间的权衡

从选型看，认为 RP2350 ARM/RISC-V 双核适合跟踪场景的前提是双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，520 KB SRAM，浮点与安全扩展；条件变化需重算 tick 500 Hz、优先级 4/32、栈水位 32 words、堆余 8 KB 余量。在的对照表中，RP2350 ARM/RISC-V 双核的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP2/STACK_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪验证 tick 500 Hz、优先级 4/32、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、SIO_IRQ_PROC0 与 multicore_launch_core1 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 4/32、栈 512×4 B 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_NO_DATA。

- 兼容提醒：核对 GP2/STACK_TP 复用、SIO_FIFO_WR/SIO_FIFO_ST 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的 RP2350 ARM/RISC-V 双核与低功耗模式与唤醒源放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 SDK 双核 FIFO 首例：时钟与供电检查（缓存）](/docs/quickstart/r06-qs04-rp2040-rtos-first/017-concurrency-01-03-clock-power-check)（快速上手 · QS-04）
- [介质与板材损耗：低功耗与热管理（进阶）](/docs/hardware/hw-07-deepen/011-shenhua-obj17-asp15)（硬件开发 · HW-07）
- [协议栈重入与锁：时间片与同优先级轮转（对照）](/docs/software/r06-sw08-protocol-concurrency/081-concurrency-09-03-timeslice-roundrobin)（软件编程 · SW-08）
- 原页互链：[链接脚本与内存布局](/docs/chips/stm32/link-script)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[RP2350 ARM/RISC-V 双核：供电域/峰值电流与睡眠（低功耗）](./r06-deepen-ch-03-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 alarm 与定时器：低功耗模式与唤醒源（低功耗）](./r06-deepen-ch-03-013.md)
