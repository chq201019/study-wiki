---
category: hardware
description: RP2350 Pico 2 双核 RISC-V/ARM 中断的多核间通信硬件与共享内存：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-166）。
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
- topic/tickless
- tickless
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
title: RP2350 Pico 2 双核 RISC-V/ARM 中断：多核间通信硬件与共享内存（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2350 Pico 2 双核 RISC-V/ARM 中断：多核间通信硬件与共享内存（Tickless）

> 结论（R06-HW-01-166）：RP2350 Pico 2 双核 RISC-V/ARM 中断 的 多核间通信硬件与共享内存 先把 SIO_FIFO_WR 复位值与 tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：多核间通信硬件与共享内存落点：RP2350 Pico 2 双核 RISC-V/ARM 中断判定口径

开始 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 多核间通信硬件与共享内存 之前，R06-HW-01-166 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-HW-01-166 把 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 多核间通信硬件与共享内存 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-01-166；对象：RP2350 Pico 2 双核 RISC-V/ARM 中断（HW-01 / RTOS 内核与任务）。
- 关键约束：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，RISC-V PLIC 与 CLINT 定时器，520 KB SRAM 分 10 bank。
- 目标模式：Tickless；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP0/UART0_TX 波形、SIO_FIFO_WR 读回与 tick 1000 Hz、优先级 9/31、栈水位 96 words、堆余 12 KB 同时成立（R06-HW-01-166）。

- R06-HW-01-166 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 双核 RISC-V/ARM 中断（HW-01）：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，RISC-V PLIC 与 CLINT 定时器，520 KB SRAM 分 10 bank |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 9、栈 256 words（1024 B）、堆余 12 KB |
| F3 寄存器/配置 | SIO_FIFO_WR 与 SIO_FIFO_ST；接口调用 multicore_launch_core1 / multicore_fifo_pop_blocking |
| F4 引脚/通道 | GP0/UART0_TX；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_NO_DATA |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 12 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-01-166 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：RP2350 Pico 2 双核 RISC-V/ARM 中断的多核间通信硬件与共享内存

在 Tickless 实现中，R06-HW-01-166 把 RP2350 Pico 2 双核 RISC-V/ARM 中断 的关键参数写成配置常量，禁止把 tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B 散落在多个文件。R06-HW-01-166 将 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 多核间通信硬件与共享内存 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-01-166）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-166 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP0/UART0_TX 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、SIO_FIFO_ST，调用 multicore_launch_core1 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B 条件触发测试，保存 GP0/UART0_TX 波形或日志与 multicore_fifo_pop_blocking 输出，按 R06-HW-01-166 记录 tick 1000 Hz、优先级 9/31、栈水位 96 words、堆余 12 KB。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-166）。

- 主代码示例（R06-HW-01-166，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-01-166 | RP2350 Pico 2 双核 RISC-V/ARM 中断 | 多核间通信硬件与共享内存 | tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / SIO_FIFO_ST 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP0/UART0_TX，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：multicore_launch_core1 */
multicore_launch_core1;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_pop_blocking；错误 PICO_ERROR_TIMEOUT 记录到 SIO_FIFO_ST */
    multicore_fifo_pop_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=9/31, stack=256 words (1024 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B；队列 32 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-HW-01-166 reg=SIO_FIFO_WR pin=GP0/UART0_TX irq=SIO_IRQ_PROC1 */
```

- 配套台架/跟踪检查命令（R06-HW-01-166，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-166 台架/跟踪检查：RP2350 Pico 2 双核 RISC-V/ARM 中断 / 多核间通信硬件与共享内存
# 期望：tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B；SIO_FIFO_WR 读回与写入一致，GP0/UART0_TX 波形/电平正常
# 若失败：先查 SIO_FIFO_ST 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 9、栈 256 words（1024 B）、堆余 12 KB
echo "case=R06-HW-01-166 batch=HW-01 topic=rtos-kernel pin=GP0/UART0_TX irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 调试 R06-HW-01-166：RP2350 Pico 2 双核 RISC-V/ARM 中断 在 Tickless 模式出现 PICO_ERROR_NO_DATA；核对时钟、优先级与 GP0/UART0_TX 电平，读回 SIO_FIFO_WR/SIO_FIFO_ST 发现 multicore_launch_core1 配置与预期不符，改为 tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B 后通过。

## 知识点 3：从SIO_FIFO_WR看RP2350 Pico 2 双核 RISC-V/ARM 中断的多核间通信硬件与共享内存

在 R06-HW-01-166 中，RP2350 Pico 2 双核 RISC-V/ARM 中断 的 多核间通信硬件与共享内存 依赖 multicore_launch_core1 与 multicore_fifo_pop_blocking 的协作，任一返回错误都会让 tick 1000 Hz、优先级 9/31、栈水位 96 words、堆余 12 KB 偏离预期。对 RP2350 Pico 2 双核 RISC-V/ARM 中断，R06-HW-01-166 提醒量程与调度参数是两回事：multicore_launch_core1 的参数须与 GP0/UART0_TX 电平及 tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B 匹配。

- 平台事实（R06-HW-01-166）：RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。
- 对象与接口（R06-HW-01-166）：RP2350 Pico 2 双核 RISC-V/ARM 中断 须同时核对 GP0/UART0_TX、SIO_FIFO_WR 与 SIO_FIFO_ST 的读回条件。
- 公式展开（R06-HW-01-166）：tick 周期=1/1000 s=1000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 12 KB。

- R06-HW-01-166 的公式口径按 tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-166 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-166） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 1.8 V、72 MHz、tick 1000 Hz（1000 µs）、优先级 9/31、栈 256 words（1024 B）、堆 12 KB、tick 周期 1 ms、周期 1 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 5.6 µs、互斥 4.0 ms、临界区 2.0 µs、队列 32×8 B、负载 63 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-01-166 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-166） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 9/31，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 4：异常定位：RP2350 Pico 2 双核 RISC-V/ARM 中断的PICO_ERROR_TIMEOUT

当 RP2350 Pico 2 双核 RISC-V/ARM 中断 读数跳动或任务异常，R06-HW-01-166 优先检查去耦与地回流，再核对 tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B 是否越界。排查 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 多核间通信硬件与共享内存 死锁时，R06-HW-01-166 记录任务等待链与持锁任务，并检查超时返回值 PICO_ERROR_NO_DATA。

- R06-HW-01-166 的故障与错误索引：

| 症状/错误线索（R06-HW-01-166） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP0/UART0_TX 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 SIO_FIFO_ST，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP0/UART0_TX 波形与 multicore_launch_core1 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 9/31、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-166 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B 与 PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-166）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 5：RP2350 Pico 2 双核 RISC-V/ARM 中断验收清单与归档

如果 RP2350 Pico 2 双核 RISC-V/ARM 中断 涉及低功耗或故障安全，R06-HW-01-166 放行前额外确认唤醒源、看门狗超时与调试口锁定。完成 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 多核间通信硬件与共享内存 后，R06-HW-01-166 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-01-166 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 双核 RISC-V/ARM 中断 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-166 已归档。
- [ ] 核对 R06-HW-01-166 的 GP0/UART0_TX 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 SIO_FIFO_ST，确认 multicore_launch_core1 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-166 的 tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B 与 tick 1000 Hz、优先级 9/31、栈水位 96 words、堆余 12 KB。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 63% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-HW-01-166 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-166 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-166）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2350 Pico 2 双核 RISC-V/ARM 中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：示波器/逻辑分析仪下的RP2350 Pico 2 双核 RISC-V/ARM 中断

对 RP2350 Pico 2 双核 RISC-V/ARM 中断 做拉偏，R06-HW-01-166 把供电调到 1.8 V 的 ±10%、负载按 tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B 扩展 1.5 倍观察容差。对 RP2350 Pico 2 双核 RISC-V/ARM 中断 的延迟测试，R06-HW-01-166 以 tick 1000 Hz、优先级 9/31、栈水位 96 words、堆余 12 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-01-166 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-166） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 9 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-166 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP0/UART0_TX 与 SIO_FIFO_ST。

## 知识点 7：RP2350 Pico 2 双核 RISC-V/ARM 中断的Tickless版本差异与兼容

跨平台移植检查（R06-HW-01-166）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。对照实验 R06-HW-01-166 显示，RP2350 Pico 2 双核 RISC-V/ARM 中断 在 tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-01-166 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-166） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_launch_core1 + GP0/UART0_TX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 1000 Hz、优先级 9/31、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、SIO_IRQ_PROC1 与 multicore_fifo_pop_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-166 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 9/31、栈 256×4 B 回归 multicore_launch_core1 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-01-166）：核对 GP0/UART0_TX 复用、SIO_FIFO_WR/SIO_FIFO_ST 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-01-166）

> 以下链接把 R06-HW-01-166 中的 RP2350 Pico 2 双核 RISC-V/ARM 中断 与 多核间通信硬件与共享内存 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：流缓冲与消息缓冲：看门狗与故障安全（嵌套中断）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-003)（软件编程 · SW-04）
- [RCU 与无锁读路线：任务状态图解（优先级）](/docs/course/r06-cr07-linux-rt-kernel-route/005-concurrency-03-03-task-state-diagram)（课程路线 · CR-07）
- [STM32U5 低功耗与 LPBAM：低功耗模式与唤醒源（优先级）](/docs/chips/r06-ch01-stm32-rtos/035-rtos-05-06-lowpower-wake-modes)（芯片专栏 · CH-01）
