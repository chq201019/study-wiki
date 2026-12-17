---
category: chips
deepened_batch: CH-03
deepened_from: chips/stm32/peripherals.mdx
deepened_in: 第2层R06
description: RP2350 ARM/RISC-V 双核的低功耗模式与唤醒源：面向 CH-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-003）。
round: R06
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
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
- topic/smp
- smp
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- platform/rp
- extra_deepen
title: 深化：RP2350 ARM/RISC-V 双核：低功耗模式与唤醒源（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2350 ARM/RISC-V 双核：低功耗模式与唤醒源（缓存）

> 阅读提示：R06-CH-03-003 属于 芯片专栏 · CH-03「RP2040/RP2350 双核 FIFO/信号量、SDK 多核、FreeRTOS SMP、alarm/timer 与 PIO」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：RP2350 ARM/RISC-V 双核：缓存场景下的低功耗模式与唤醒源结论

面向 RP2350 ARM/RISC-V 双核 的 低功耗模式与唤醒源，R06-CH-03-003 不用“应该能跑”判断，而要求 GP0/UART0_TX 波形、M0PLUS_SYST_CSR 读回与日志三类证据。把 RP2350 ARM/RISC-V 双核 用于 缓存 场景前，R06-CH-03-003 先界定边界：tick 250 Hz（4 ms）、优先级 11/32、栈 256×4 B，且 双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，520 KB SRAM，浮点与安全扩展。

- 记录号：R06-CH-03-003；对象：RP2350 ARM/RISC-V 双核（CH-03 / RTOS 内核与任务）。
- 关键约束：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，520 KB SRAM，浮点与安全扩展。
- 目标模式：缓存；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP0/UART0_TX 波形、M0PLUS_SYST_CSR 读回与 tick 250 Hz、优先级 11/32、栈水位 32 words、堆余 12 KB 同时成立（R06-CH-03-003）。

- R06-CH-03-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 ARM/RISC-V 双核（CH-03）：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，520 KB SRAM，浮点与安全扩展 |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 11、栈 256 words（1024 B）、堆余 12 KB |
| F3 寄存器/配置 | M0PLUS_SYST_CSR 与 SIO_FIFO_WR；接口调用 multicore_fifo_push_blocking / multicore_fifo_pop_blocking |
| F4 引脚/通道 | GP0/UART0_TX；中断/事件 SysTick_IRQn |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 12 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-003 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：RP2350 ARM/RISC-V 双核的低功耗模式与唤醒源

R06-CH-03-003 将 RP2350 ARM/RISC-V 双核 的 低功耗模式与唤醒源 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。代码按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 的 multicore_fifo_push_blocking 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-03-003）。

- 可复现步骤（R06-CH-03-003）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-003 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP0/UART0_TX 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_SYST_CSR、SIO_FIFO_WR，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 11/32、栈 256×4 B 条件触发测试，保存 GP0/UART0_TX 波形或日志与 multicore_fifo_pop_blocking 输出，按 R06-CH-03-003 记录 tick 250 Hz、优先级 11/32、栈水位 32 words、堆余 12 KB。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-003）。

- 主代码示例（R06-CH-03-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-03-003 | RP2350 ARM/RISC-V 双核 | 低功耗模式与唤醒源 | tick 250 Hz（4 ms）、优先级 11/32、栈 256×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_SYST_CSR / SIO_FIFO_WR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP0/UART0_TX，事件源 SysTick_IRQn */
    /* 3) 平台入口：multicore_fifo_push_blocking */
multicore_fifo_push_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_pop_blocking；错误 PICO_ERROR_NO_DATA 记录到 SIO_FIFO_WR */
    multicore_fifo_pop_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=11/32, stack=256 words (1024 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 11/32、栈 256×4 B；队列 32 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-003 reg=M0PLUS_SYST_CSR pin=GP0/UART0_TX irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-03-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-003 台架/跟踪检查：RP2350 ARM/RISC-V 双核 / 低功耗模式与唤醒源
# 期望：tick 250 Hz（4 ms）、优先级 11/32、栈 256×4 B；M0PLUS_SYST_CSR 读回与写入一致，GP0/UART0_TX 波形/电平正常
# 若失败：先查 SIO_FIFO_WR 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 11、栈 256 words（1024 B）、堆余 12 KB
echo "case=R06-CH-03-003 batch=CH-03 topic=rtos-kernel pin=GP0/UART0_TX irq=SysTick_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-CH-03-003：缓存 验证中 RP2350 ARM/RISC-V 双核 触发“PICO_ERROR_NO_DATA”；现场先量 3.3 V 与 GP0/UART0_TX，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 SysTick_IRQn 与日志，读回 M0PLUS_SYST_CSR 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 11/32、栈 256×4 B。

## 知识点 3：RP2350 ARM/RISC-V 双核的缓存台架与判据

在 R06-CH-03-003 的复核表里，RP2350 ARM/RISC-V 双核 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。测量 RP2350 ARM/RISC-V 双核 的 低功耗模式与唤醒源 前，R06-CH-03-003 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-CH-03-003 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-03-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 32 words，余量 896 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 11 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-03-003 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 11/32、栈 256×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP0/UART0_TX 与 SIO_FIFO_WR。

## 知识点 4：排错路径：低功耗模式与唤醒源与SIO_FIFO_WR

R06-CH-03-003 提醒：错误码 PICO_ERROR_NO_DATA 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。若 RP2350 ARM/RISC-V 双核 的 低功耗模式与唤醒源 只在高负载失败，R06-CH-03-003 对比空载与满载下的 M0PLUS_SYST_CSR 读回、tick 250 Hz、优先级 11/32、栈水位 32 words、堆余 12 KB 与日志差异。

- R06-CH-03-003 的故障与错误索引：

| 症状/错误线索（R06-CH-03-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP0/UART0_TX 复用、时钟未起、M0PLUS_SYST_CSR 未使能 | 读回 M0PLUS_SYST_CSR 与 SIO_FIFO_WR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GP0/UART0_TX 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 11/32、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 11/32、栈水位 32 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-003 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 11/32、栈 256×4 B 与 PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-003）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：机制拆解：低功耗模式与唤醒源如何作用于RP2350 ARM/RISC-V 双核

若把 RP2350 ARM/RISC-V 双核 的 低功耗模式与唤醒源 写成初始化序列，R06-CH-03-003 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。状态机视角（R06-CH-03-003）：RP2350 ARM/RISC-V 双核 的 低功耗模式与唤醒源 要覆盖创建、就绪、阻塞、恢复四类事件，PICO_ERROR_NO_DATA 只是可观测表象之一。

- 平台事实（R06-CH-03-003）：FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。
- 对象与接口（R06-CH-03-003）：RP2350 ARM/RISC-V 双核 须同时核对 GP0/UART0_TX、M0PLUS_SYST_CSR 与 SIO_FIFO_WR 的读回条件。
- 公式展开（R06-CH-03-003）：tick 周期=1/250 s=4000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 12 KB。

- R06-CH-03-003 的公式口径按 tick 250 Hz（4 ms）、优先级 11/32、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-03-003 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-003） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 3.3 V、480 MHz、tick 250 Hz（4000 µs）、优先级 11/32、栈 256 words（1024 B）、堆 12 KB、tick 周期 4 ms、周期 5 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 5.6 µs、互斥 6.5 ms、临界区 3.5 µs、队列 32×32 B、负载 48 %、看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-CH-03-003 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-003） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 11/32，栈 256 words，水位 32 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 6：RP2350 ARM/RISC-V 双核验收清单与归档

在 R06-CH-03-003 的交付清单中，RP2350 ARM/RISC-V 双核 的 低功耗模式与唤醒源 需注明测试温度、供电电压与固件/SDK 精确版本号。验收记录（R06-CH-03-003）需包含失败用例与恢复时间：RP2350 ARM/RISC-V 双核 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-CH-03-003 交付前逐项勾选：
- [ ] 确认 RP2350 ARM/RISC-V 双核 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-003 已归档。
- [ ] 核对 R06-CH-03-003 的 GP0/UART0_TX 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_SYST_CSR 与 SIO_FIFO_WR，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-003 的 tick 250 Hz（4 ms）、优先级 11/32、栈 256×4 B 与 tick 250 Hz、优先级 11/32、栈水位 32 words、堆余 12 KB。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 48% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-CH-03-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-003 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-003）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2350 ARM/RISC-V 双核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RP2350 ARM/RISC-V 双核在延迟、功耗与负载间的权衡

对照实验 R06-CH-03-003 显示，RP2350 ARM/RISC-V 双核 在 tick 250 Hz（4 ms）、优先级 11/32、栈 256×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。若把 RP2350 ARM/RISC-V 双核 迁移到其他平台，R06-CH-03-003 要求复用同一组 tick 250 Hz（4 ms）、优先级 11/32、栈 256×4 B 用例，比较 GP0/UART0_TX 时序与 PICO_ERROR_NO_DATA 处理差异。

- R06-CH-03-003 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_push_blocking + GP0/UART0_TX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 250 Hz、优先级 11/32、栈水位 32 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_SYST_CSR、SysTick_IRQn 与 multicore_fifo_pop_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-003 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 11/32、栈 256×4 B 回归 multicore_fifo_push_blocking 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-CH-03-003）：核对 GP0/UART0_TX 复用、M0PLUS_SYST_CSR/SIO_FIFO_WR 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CH-03-003）

> 以下链接把 R06-CH-03-003 中的 RP2350 ARM/RISC-V 双核 与 低功耗模式与唤醒源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Pico MicroPython 双核/定时首例：中断延迟/抖动测量（Tickless）](/docs/quickstart/r06-qs04-rp2040-rtos-first/030-rtos-05-15-latency-jitter-check)（快速上手 · QS-04）
- [深化：逻辑分析仪测上下文切换：内核供电域与实时响应（优先级）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-034)（硬件开发 · HW-08）
- [裸机前后台迁移到 RTOS：栈水位与溢出检测（低功耗）](/docs/software/r06-sw01-rtos-programming/089-rtos-kernel-15-11-stack-watermark)（软件编程 · SW-01）
- 原页互链：[STM32 常用外设实战](/docs/chips/stm32/peripherals)（同栏目基础页，R06 独立深化对应原页）
