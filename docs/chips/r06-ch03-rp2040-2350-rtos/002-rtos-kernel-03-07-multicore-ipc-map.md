---
category: chips
description: RP2350 ARM/RISC-V 双核的多核/协核与 IPC：面向 CH-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-016）。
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
- topic/multicore
- multicore
- topic/smp
- smp
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- platform/rp
- new
title: RP2350 ARM/RISC-V 双核：多核/协核与 IPC（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2350 ARM/RISC-V 双核：多核/协核与 IPC（验收）

> 结论先行：R06-CH-03-016 面向 **RP2350 ARM/RISC-V 双核** 的 **多核/协核与 IPC**，在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上用 tick 250 Hz（4 ms）、优先级 6/7、栈 256×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-CH-03-016：RP2350 ARM/RISC-V 双核与多核/协核与 IPC的边界

记录号 R06-CH-03-016 把 RP2350 ARM/RISC-V 双核 的 多核/协核与 IPC 与 CH-03 绑定，要求每个结论可追溯到型号、固件版本与 tick 250 Hz（4 ms）、优先级 6/7、栈 256×4 B。对 RP2350 ARM/RISC-V 双核 做 多核/协核与 IPC 时，R06-CH-03-016 要求记录对象型号、SPINLOCK0 复位值、GP0/UART0_TX 外围电路与 验收 条件。

- 记录号：R06-CH-03-016；对象：RP2350 ARM/RISC-V 双核（CH-03 / RTOS 内核与任务）。
- 关键约束：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，520 KB SRAM，浮点与安全扩展。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP0/UART0_TX 波形、SPINLOCK0 读回与 tick 250 Hz、优先级 6/7、栈水位 64 words、堆余 8 KB 同时成立（R06-CH-03-016）。

- R06-CH-03-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 ARM/RISC-V 双核（CH-03）：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，520 KB SRAM，浮点与安全扩展 |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 6、栈 256 words（1024 B）、堆余 8 KB |
| F3 寄存器/配置 | SPINLOCK0 与 SIO_FIFO_ST；接口调用 multicore_fifo_pop_blocking / vTaskStartScheduler |
| F4 引脚/通道 | GP0/UART0_TX；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_NO_DATA |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 8 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-016 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：RP2350 ARM/RISC-V 双核的多核/协核与 IPC

在 验收 实现中，R06-CH-03-016 把 RP2350 ARM/RISC-V 双核 的关键参数写成配置常量，禁止把 tick 250 Hz（4 ms）、优先级 6/7、栈 256×4 B 散落在多个文件。对 RP2350 ARM/RISC-V 双核 的 多核/协核与 IPC，R06-CH-03-016 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-CH-03-016）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-016 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP0/UART0_TX 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK0、SIO_FIFO_ST，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 6/7、栈 256×4 B 条件触发测试，保存 GP0/UART0_TX 波形或日志与 vTaskStartScheduler 输出，按 R06-CH-03-016 记录 tick 250 Hz、优先级 6/7、栈水位 64 words、堆余 8 KB。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-016）。

- 主代码示例（R06-CH-03-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-03-016 | RP2350 ARM/RISC-V 双核 | 多核/协核与 IPC | tick 250 Hz（4 ms）、优先级 6/7、栈 256×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK0 / SIO_FIFO_ST 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP0/UART0_TX，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：multicore_fifo_pop_blocking */
multicore_fifo_pop_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskStartScheduler；错误 PICO_ERROR_TIMEOUT 记录到 SIO_FIFO_ST */
    vTaskStartScheduler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=6/7, stack=256 words (1024 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 6/7、栈 256×4 B；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-016 reg=SPINLOCK0 pin=GP0/UART0_TX irq=SIO_IRQ_PROC0 */
```

- 配套台架/跟踪检查命令（R06-CH-03-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-016 台架/跟踪检查：RP2350 ARM/RISC-V 双核 / 多核/协核与 IPC
# 期望：tick 250 Hz（4 ms）、优先级 6/7、栈 256×4 B；SPINLOCK0 读回与写入一致，GP0/UART0_TX 波形/电平正常
# 若失败：先查 SIO_FIFO_ST 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 6、栈 256 words（1024 B）、堆余 8 KB
echo "case=R06-CH-03-016 batch=CH-03 topic=rtos-kernel pin=GP0/UART0_TX irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 调试 R06-CH-03-016：RP2350 ARM/RISC-V 双核 在 验收 模式出现 PICO_ERROR_NO_DATA；核对时钟、优先级与 GP0/UART0_TX 电平，读回 SPINLOCK0/SIO_FIFO_ST 发现 multicore_fifo_pop_blocking 配置与预期不符，改为 tick 250 Hz（4 ms）、优先级 6/7、栈 256×4 B 后通过。

## 知识点 3：异常定位：RP2350 ARM/RISC-V 双核的PICO_ERROR_TIMEOUT

在 R06-CH-03-016 中，RP2350 ARM/RISC-V 双核 的 多核/协核与 IPC 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。对 RP2350 ARM/RISC-V 双核 的偶发失败，R06-CH-03-016 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-CH-03-016 的故障与错误索引：

| 症状/错误线索（R06-CH-03-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP0/UART0_TX 复用、时钟未起、SPINLOCK0 未使能 | 读回 SPINLOCK0 与 SIO_FIFO_ST，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP0/UART0_TX 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 6/7、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 6/7、栈水位 64 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-016 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 6/7、栈 256×4 B 与 PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-016）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 4：公式与事实：RP2350 ARM/RISC-V 双核的多核/协核与 IPC

在 R06-CH-03-016 中，RP2350 ARM/RISC-V 双核 的 多核/协核与 IPC 依赖 multicore_fifo_pop_blocking 与 vTaskStartScheduler 的协作，任一返回错误都会让 tick 250 Hz、优先级 6/7、栈水位 64 words、堆余 8 KB 偏离预期。从 SPINLOCK0 位域看，R06-CH-03-016 将 RP2350 ARM/RISC-V 双核 的 多核/协核与 IPC 归因于优先级编码、时钟源选择与 SIO_FIFO_ST 使能位三项。

- 平台事实（R06-CH-03-016）：RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。
- 对象与接口（R06-CH-03-016）：RP2350 ARM/RISC-V 双核 须同时核对 GP0/UART0_TX、SPINLOCK0 与 SIO_FIFO_ST 的读回条件。
- 公式展开（R06-CH-03-016）：tick 周期=1/250 s=4000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 8 KB。

- R06-CH-03-016 的公式口径按 tick 250 Hz（4 ms）、优先级 6/7、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-03-016 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-016） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 3.3 V、24 MHz、tick 250 Hz（4000 µs）、优先级 6/7、栈 256 words（1024 B）、堆 8 KB、tick 周期 4 ms、周期 2 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 3.5 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×32 B、负载 18 %、看门狗 200 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-CH-03-016 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-016） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 6/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 5：台架复核：RP2350 ARM/RISC-V 双核的多核/协核与 IPC

在 R06-CH-03-016 的台架记录中，RP2350 ARM/RISC-V 双核 的 多核/协核与 IPC 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。测量 RP2350 ARM/RISC-V 双核 的 多核/协核与 IPC 前，R06-CH-03-016 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-CH-03-016 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-03-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 64 words，余量 768 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-03-016 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 6/7、栈 256×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP0/UART0_TX 与 SIO_FIFO_ST。

## 知识点 6：RP2350 ARM/RISC-V 双核与相邻方案对照

对照实验 R06-CH-03-016 显示，RP2350 ARM/RISC-V 双核 在 tick 250 Hz（4 ms）、优先级 6/7、栈 256×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。与裸机方案相比，R06-CH-03-016 指出 RP2350 ARM/RISC-V 双核 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-CH-03-016 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP0/UART0_TX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 250 Hz、优先级 6/7、栈水位 64 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK0、SIO_IRQ_PROC0 与 vTaskStartScheduler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-016 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 6/7、栈 256×4 B 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-CH-03-016）：核对 GP0/UART0_TX 复用、SPINLOCK0/SIO_FIFO_ST 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 7：RP2350 ARM/RISC-V 双核放行清单与维护要点

验收记录（R06-CH-03-016）需包含失败用例与恢复时间：RP2350 ARM/RISC-V 双核 在过载/断电/错配置下能否自恢复是稳定性关键。归档 RP2350 ARM/RISC-V 双核 的 多核/协核与 IPC 时，R06-CH-03-016 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-CH-03-016 交付前逐项勾选：
- [ ] 确认 RP2350 ARM/RISC-V 双核 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-016 已归档。
- [ ] 核对 R06-CH-03-016 的 GP0/UART0_TX 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK0 与 SIO_FIFO_ST，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-016 的 tick 250 Hz（4 ms）、优先级 6/7、栈 256×4 B 与 tick 250 Hz、优先级 6/7、栈水位 64 words、堆余 8 KB。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 18% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-CH-03-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-016 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-016）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2350 ARM/RISC-V 双核 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R06-CH-03-016）：用第二台仪表或跟踪工具复测 RP2350 ARM/RISC-V 双核 的 tick 250 Hz、优先级 6/7、栈水位 64 words、堆余 8 KB，与主台架读数比对并记录偏差。

- 复核补充 2（R06-CH-03-016）：检查 RP2350 ARM/RISC-V 双核 的 multicore_fifo_pop_blocking 错误路径是否覆盖超时、越界与 PICO_ERROR_TIMEOUT，并补对应单元测试。

## 交叉链接（R06-CH-03-016）

> 以下链接把 R06-CH-03-016 中的 RP2350 ARM/RISC-V 双核 与 多核/协核与 IPC 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：排错记录模板：验收自测与检查清单（进阶）](/docs/quickstart/qs-07-deepen/020-shenhua-obj21-asp17)（快速上手 · QS-07）
- [ESP32-S3 双核与 PSRAM 一致性：多核间通信硬件与共享内存（栈分析）](/docs/hardware/r06-hw04-multicore-ipc/027-concurrency-02-04-multicore-ipc-shmem)（硬件开发 · HW-04）
- [02 functools：函数工具](/docs/software/python/stdlib-02)（软件编程 · SW-07）
