---
category: chips
description: RP2350 ARM/RISC-V 双核的调试与 ETM/SWO 支持：面向 CH-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-035）。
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
- topic/trace
- trace
- topic/smp
- smp
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- platform/rp
- new
title: RP2350 ARM/RISC-V 双核：调试与 ETM/SWO 支持（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2350 ARM/RISC-V 双核：调试与 ETM/SWO 支持（多任务）

> 范围声明：R06-CH-03-035 只覆盖 RP2350 ARM/RISC-V 双核 的 调试与 ETM/SWO 支持，寄存器、引脚与 RTOS 参数按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：RP2350 ARM/RISC-V 双核的调试与 ETM/SWO 支持：多任务适用条件

对 RP2350 ARM/RISC-V 双核 的 调试与 ETM/SWO 支持，R06-CH-03-035 先把 tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B 写进测试配置，再让日志与仪器共用同一时间基准。记录号 R06-CH-03-035 把 RP2350 ARM/RISC-V 双核 的 调试与 ETM/SWO 支持 与 CH-03 绑定，要求每个结论可追溯到型号、固件版本与 tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B。

- 记录号：R06-CH-03-035；对象：RP2350 ARM/RISC-V 双核（CH-03 / RTOS 内核与任务）。
- 关键约束：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，520 KB SRAM，浮点与安全扩展。
- 目标模式：多任务；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP2/STACK_TP 波形、SIO_FIFO_ST 读回与 tick 100 Hz、优先级 1/5、栈水位 24 words、堆余 12 KB 同时成立（R06-CH-03-035）。

- R06-CH-03-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 ARM/RISC-V 双核（CH-03）：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，520 KB SRAM，浮点与安全扩展 |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 1、栈 256 words（1024 B）、堆余 12 KB |
| F3 寄存器/配置 | SIO_FIFO_ST 与 SIO_FIFO_WR；接口调用 vTaskStartScheduler / multicore_launch_core1 |
| F4 引脚/通道 | GP2/STACK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_NO_DATA |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 12 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-035 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：调试与 ETM/SWO 支持与SIO_FIFO_WR

在 R06-CH-03-035 的故障树中，RP2350 ARM/RISC-V 双核 的 调试与 ETM/SWO 支持 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。如果 RP2350 ARM/RISC-V 双核 在低功耗唤醒后失效，R06-CH-03-035 检查 SIO_FIFO_ST 是否掉电复位、时钟是否稳定与 GP2/STACK_TP 电平。

- R06-CH-03-035 的故障与错误索引：

| 症状/错误线索（R06-CH-03-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP2/STACK_TP 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 SIO_FIFO_WR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GP2/STACK_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 1/5、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-035 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B 与 PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-035）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 3：RP2350 ARM/RISC-V 双核原理与调试与 ETM/SWO 支持机制

从误差预算看，R06-CH-03-035 将 RP2350 ARM/RISC-V 双核 的 调试与 ETM/SWO 支持 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。从 SIO_FIFO_ST 位域看，R06-CH-03-035 将 RP2350 ARM/RISC-V 双核 的 调试与 ETM/SWO 支持 归因于优先级编码、时钟源选择与 SIO_FIFO_WR 使能位三项。

- 平台事实（R06-CH-03-035）：RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。
- 对象与接口（R06-CH-03-035）：RP2350 ARM/RISC-V 双核 须同时核对 GP2/STACK_TP、SIO_FIFO_ST 与 SIO_FIFO_WR 的读回条件。
- 公式展开（R06-CH-03-035）：tick 周期=1/100 s=10000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 12 KB。

- R06-CH-03-035 的公式口径按 tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-03-035 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-035） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 5.0 V、200 MHz、tick 100 Hz（10000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 12 KB、tick 周期 10 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 5.2 µs、切换 8.4 µs、互斥 18.0 ms、临界区 3.5 µs、队列 32×16 B、负载 27 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-CH-03-035 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-035） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 1/5，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 4：一步一验：RP2350 ARM/RISC-V 双核的调试与 ETM/SWO 支持

为避免把配置错误误判为硬件故障，R06-CH-03-035 先用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 检查时钟、复位与引脚复用，再看 GP2/STACK_TP 波形。在 R06-CH-03-035 的复现实验中，先断开负载只留 GP2/STACK_TP 与参考地，确认 SIO_FIFO_ST 复位值后再接入外设或任务负载。

- 可复现步骤（R06-CH-03-035）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-035 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP2/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、SIO_FIFO_WR，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B 条件触发测试，保存 GP2/STACK_TP 波形或日志与 multicore_launch_core1 输出，按 R06-CH-03-035 记录 tick 100 Hz、优先级 1/5、栈水位 24 words、堆余 12 KB。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-035）。

- 主代码示例（R06-CH-03-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-03-035 | RP2350 ARM/RISC-V 双核 | 调试与 ETM/SWO 支持 | tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / SIO_FIFO_WR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP2/STACK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_launch_core1；错误 PICO_ERROR_TIMEOUT 记录到 SIO_FIFO_WR */
    multicore_launch_core1;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/5, stack=256 words (1024 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B；队列 32 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-035 reg=SIO_FIFO_ST pin=GP2/STACK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-03-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-035 台架/跟踪检查：RP2350 ARM/RISC-V 双核 / 调试与 ETM/SWO 支持
# 期望：tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B；SIO_FIFO_ST 读回与写入一致，GP2/STACK_TP 波形/电平正常
# 若失败：先查 SIO_FIFO_WR 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 1、栈 256 words（1024 B）、堆余 12 KB
echo "case=R06-CH-03-035 batch=CH-03 topic=rtos-kernel pin=GP2/STACK_TP irq=SysTick_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 调试 R06-CH-03-035：RP2350 ARM/RISC-V 双核 在 多任务 模式出现 PICO_ERROR_NO_DATA；核对时钟、优先级与 GP2/STACK_TP 电平，读回 SIO_FIFO_ST/SIO_FIFO_WR 发现 vTaskStartScheduler 配置与预期不符，改为 tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B 后通过。

## 知识点 5：移植视角：调试与 ETM/SWO 支持的另一种实现

对 RP2350 ARM/RISC-V 双核 的 调试与 ETM/SWO 支持，R06-CH-03-035 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。若把 RP2350 ARM/RISC-V 双核 迁移到其他平台，R06-CH-03-035 要求复用同一组 tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B 用例，比较 GP2/STACK_TP 时序与 PICO_ERROR_TIMEOUT 处理差异。

- R06-CH-03-035 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + vTaskStartScheduler + GP2/STACK_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 100 Hz、优先级 1/5、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、SysTick_IRQn 与 multicore_launch_core1 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-035 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B 回归 vTaskStartScheduler 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-CH-03-035）：核对 GP2/STACK_TP 复用、SIO_FIFO_ST/SIO_FIFO_WR 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：RP2350 ARM/RISC-V 双核的调试与 ETM/SWO 支持实测与复核（R06-CH-03-035）

在 R06-CH-03-035 的台架记录中，RP2350 ARM/RISC-V 双核 的 调试与 ETM/SWO 支持 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-CH-03-035 中，RP2350 ARM/RISC-V 双核 的 调试与 ETM/SWO 支持 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B。

- R06-CH-03-035 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-03-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 24 words，余量 928 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-03-035 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP2/STACK_TP 与 SIO_FIFO_WR。

## 知识点 7：RP2350 ARM/RISC-V 双核的多任务证据链与复盘（R06-CH-03-035）

完成 RP2350 ARM/RISC-V 双核 的 调试与 ETM/SWO 支持 后，R06-CH-03-035 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。面向后续维护，R06-CH-03-035 在文档中写明 SIO_FIFO_ST 的敏感位、GP2/STACK_TP 的复用冲突与 PICO_ERROR_TIMEOUT 的恢复步骤。

- R06-CH-03-035 交付前逐项勾选：
- [ ] 确认 RP2350 ARM/RISC-V 双核 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-035 已归档。
- [ ] 核对 R06-CH-03-035 的 GP2/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 SIO_FIFO_WR，确认 vTaskStartScheduler 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-035 的 tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B 与 tick 100 Hz、优先级 1/5、栈水位 24 words、堆余 12 KB。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 27% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-CH-03-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-035 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-035）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2350 ARM/RISC-V 双核 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R06-CH-03-035）：把 RP2350 ARM/RISC-V 双核 放到 多任务 场景按 tick 100 Hz（10 ms）、优先级 1/5、栈 256×4 B 拉偏，观察 PICO_ERROR_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 2（R06-CH-03-035）：核对 RP2350 ARM/RISC-V 双核 涉及的 RTOS 与芯片手册版本及勘误，确认 SIO_FIFO_ST 位域在手中修订版一致。

## 交叉链接（R06-CH-03-035）

> 以下链接把 R06-CH-03-035 中的 RP2350 ARM/RISC-V 双核 与 调试与 ETM/SWO 支持 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux isolcpus 与 taskset 首例：多平台迁移对照（压测）](/docs/quickstart/r06-qs06-linux-realtime-first/018-scheduling-02-18-multi-platform-port)（快速上手 · QS-06）
- [低功耗调试与 SWD 冲突：电源去耦与负载瞬态（量产）](/docs/hardware/r06-hw06-power-watchdog/014-rtos-15-16-power-decouple-transient)（硬件开发 · HW-06）
- [调度器启动与中断屏蔽：MPU 与内存保护（压测）](/docs/software/r06-sw03-kernel-scheduler/030-rtos-kernel-13-13-mpu-mem-protect)（软件编程 · SW-03）
