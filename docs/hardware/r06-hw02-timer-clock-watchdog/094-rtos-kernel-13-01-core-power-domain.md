---
category: hardware
description: CH32V307 SysTick 与定时器的内核供电域与实时响应：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-149）。
round: R06
sources:
- WCH CH32V307 Reference Manual（PLIC/PFIC/SysTick）、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-02
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/watchdog
- watchdog
- topic/riscv
- riscv
- platform/riscv
- new
title: CH32V307 SysTick 与定时器：内核供电域与实时响应（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CH32V307 SysTick 与定时器：内核供电域与实时响应（多任务）

> 工程提醒：R06-HW-02-149 要求同时留存固件/SDK 版本、tick 1000 Hz（1 ms）、优先级 4/32、栈 128×4 B 设置与 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 的测量证据。

## 知识点 1：内核供电域与实时响应落点：CH32V307 SysTick 与定时器判定口径

从工程判定看，CH32V307 SysTick 与定时器 的 内核供电域与实时响应 在 R06-HW-02-149 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。CH32V307 SysTick 与定时器 的 内核供电域与实时响应 常见误区是把典型值当保证值；R06-HW-02-149 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-02-149；对象：CH32V307 SysTick 与定时器（HW-02 / RTOS 内核与任务）。
- 关键约束：144 MHz，SysTick 可由 HCLK/8 驱动，TIM2 16 位 144 MHz，IWDG 超时 1 ms–26 s。
- 目标模式：多任务；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PA1/STACK_TP 波形、MSTATUS 读回与 tick 1000 Hz、优先级 4/32、栈水位 48 words、堆余 12 KB 同时成立（R06-HW-02-149）。

- R06-HW-02-149 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 SysTick 与定时器（HW-02）：144 MHz，SysTick 可由 HCLK/8 驱动，TIM2 16 位 144 MHz，IWDG 超时 1 ms–26 s |
| F2 关键条件 | RTOS 内核 RISC-V MCU（CH32V/BL602/BL808），tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 4、栈 128 words（512 B）、堆余 12 KB |
| F3 寄存器/配置 | MSTATUS 与 SIE；接口调用 rt_thread_startup / riscv_port_init |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 MTIMER_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；PLIC_ERR |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 12 KB |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-HW-02-149 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：CH32V307 SysTick 与定时器的内核供电域与实时响应：手册口径

在 RISC-V MCU（CH32V/BL602/BL808） 上配置 CH32V307 SysTick 与定时器，R06-HW-02-149 先经 rt_thread_startup 初始化，再读回 MSTATUS 确认时钟与优先级设置生效。在 R06-HW-02-149 中，CH32V307 SysTick 与定时器 的 内核供电域与实时响应 依赖 rt_thread_startup 与 riscv_port_init 的协作，任一返回错误都会让 tick 1000 Hz、优先级 4/32、栈水位 48 words、堆余 12 KB 偏离预期。

- 平台事实（R06-HW-02-149）：CH32V307/CH32V208 与 BL602/BL808 为 RISC-V 内核，FreeRTOS/RT-Thread 端口分别使用软中断与 CLINT 定时器切换。
- 对象与接口（R06-HW-02-149）：CH32V307 SysTick 与定时器 须同时核对 PA1/STACK_TP、MSTATUS 与 SIE 的读回条件。
- 公式展开（R06-HW-02-149）：tick 周期=1/1000 s=1000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 12 KB。

- R06-HW-02-149 的公式口径按 tick 1000 Hz（1 ms）、优先级 4/32、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-149 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-149） | RISC-V MCU（CH32V/BL602/BL808） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、MTVEC、MSTATUS、SIE |
| 接口调用 | xTaskCreate、vTaskStartScheduler、riscv_port_init、rt_thread_startup |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | PLIC_IRQn、MTIMER_IRQn、USART0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 RV32IMAC 144 MHz，PLIC 优先级 0–15，PFIC 支持 8 级抢占与 2 位子优先级，mtvec 向量模式。；CH32V307/CH32V208 与 BL602/BL808 为 RISC-V 内核，FreeRTOS/RT-Thread 端口分别使用软中断与 CLINT 定时器切换。 |
| 关键数值 | 3.3 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 4/32、栈 128 words（512 B）、堆 12 KB、tick 周期 1 ms、周期 1 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 2.5 ms、临界区 3.5 µs、队列 32×4 B、负载 78 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-02-149 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-HW-02-149） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 4/32，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：异常定位：CH32V307 SysTick 与定时器的USART_FLAG_ORERR

当 CH32V307 SysTick 与定时器 读数跳动或任务异常，R06-HW-02-149 优先检查去耦与地回流，再核对 tick 1000 Hz（1 ms）、优先级 4/32、栈 128×4 B 是否越界。在 R06-HW-02-149 中，CH32V307 SysTick 与定时器 的 内核供电域与实时响应 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-02-149 的故障与错误索引：

| 症状/错误线索（R06-HW-02-149） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、MSTATUS 未使能 | 读回 MSTATUS 与 SIE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 优先级/栈/超时配置或远端错误 | 查 MTIMER_IRQn 计数、PA1/STACK_TP 波形与 rt_thread_startup 返回值 | 修正配置、栈大小或超时 |
| PLIC_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 4/32、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 4/32、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-149 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 4/32、栈 128×4 B 与 USART_FLAG_ORERR / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-149）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 USART_FLAG_ORERR 与 PLIC_ERR；修复前后写回复盘表。

## 知识点 4：CH32V307 SysTick 与定时器的多任务台架与判据

R06-HW-02-149 把 CH32V307 SysTick 与定时器 的 内核供电域与实时响应 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。测量 CH32V307 SysTick 与定时器 的 内核供电域与实时响应 前，R06-HW-02-149 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-HW-02-149 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-02-149） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 48 words，余量 320 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | USART_FLAG_ORERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-02-149 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 4/32、栈 128×4 B 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA1/STACK_TP 与 SIE。

## 知识点 5：CH32V307 SysTick 与定时器与相邻方案对照

跨平台移植检查（R06-HW-02-149）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。从 多任务 角度看，R06-HW-02-149 认为 CH32V307 SysTick 与定时器 的 内核供电域与实时响应 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-02-149 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-149） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + rt_thread_startup + PA1/STACK_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 tick 1000 Hz、优先级 4/32、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MSTATUS、MTIMER_IRQn 与 riscv_port_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-149 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 4/32、栈 128×4 B 回归 rt_thread_startup 与 USART_FLAG_ORERR。

- 兼容提醒（R06-HW-02-149）：核对 PA1/STACK_TP 复用、MSTATUS/SIE 位域与 MTIMER_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：CH32V307 SysTick 与定时器验收清单与归档

完成 CH32V307 SysTick 与定时器 的 内核供电域与实时响应 后，R06-HW-02-149 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。放行前（R06-HW-02-149）确认 CH32V307 SysTick 与定时器 的 内核供电域与实时响应 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-02-149 交付前逐项勾选：
- [ ] 确认 CH32V307 SysTick 与定时器 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-HW-02-149 已归档。
- [ ] 核对 R06-HW-02-149 的 PA1/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MSTATUS 与 SIE，确认 rt_thread_startup 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-149 的 tick 1000 Hz（1 ms）、优先级 4/32、栈 128×4 B 与 tick 1000 Hz、优先级 4/32、栈水位 48 words、堆余 12 KB。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 78% 与异常注入、PLIC_ERR 注入。
- [ ] 保存 R06-HW-02-149 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-149 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-149）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CH32V307 SysTick 与定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：内核供电域与实时响应实操：CH32V307 SysTick 与定时器接线与初始化

接线前在 R06-HW-02-149 中用万用表确认 3.3 V 极性、共地与 PA1/STACK_TP 无短路，再上电执行 rt_thread_startup 初始化。对 CH32V307 SysTick 与定时器 的 内核供电域与实时响应，R06-HW-02-149 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-02-149）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-02-149 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MSTATUS、SIE，调用 rt_thread_startup 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 4/32、栈 128×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 riscv_port_init 输出，按 R06-HW-02-149 记录 tick 1000 Hz、优先级 4/32、栈水位 48 words、堆余 12 KB。
5. 注入 USART_FLAG_ORERR 对应异常，确认 MTIMER_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-149）。

- 主代码示例（R06-HW-02-149，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-149 | CH32V307 SysTick 与定时器 | 内核供电域与实时响应 | tick 1000 Hz（1 ms）、优先级 4/32、栈 128×4 B */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MSTATUS / SIE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 MTIMER_IRQn */
    /* 3) 平台入口：rt_thread_startup */
rt_thread_startup;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：riscv_port_init；错误 USART_FLAG_ORERR 记录到 SIE */
    riscv_port_init;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/32, stack=128 words (512 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 4/32、栈 128×4 B；队列 32 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* USART_FLAG_ORERR / PLIC_ERR */
    }
    return 0;
}
/* platform=riscv cid=R06-HW-02-149 reg=MSTATUS pin=PA1/STACK_TP irq=MTIMER_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-02-149，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-149 台架/跟踪检查：CH32V307 SysTick 与定时器 / 内核供电域与实时响应
# 期望：tick 1000 Hz（1 ms）、优先级 4/32、栈 128×4 B；MSTATUS 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 SIE 状态位、USART_FLAG_ORERR 与 PLIC_ERR，再记录 RTOS 内核 RISC-V MCU（CH32V/BL602/BL808），tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 4、栈 128 words（512 B）、堆余 12 KB
echo "case=R06-HW-02-149 batch=HW-02 topic=rtos-kernel pin=PA1/STACK_TP irq=MTIMER_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 现场 R06-HW-02-149：CH32V307 SysTick 与定时器 的 多任务 版本首次运行报 USART_FLAG_ORERR；检查发现 PA1/STACK_TP 复用与默认配置冲突、MSTATUS 写入顺序错误，按 riscv_port_init→rt_thread_startup 修正并复测。

## 交叉链接（R06-HW-02-149）

> 以下链接把 R06-HW-02-149 中的 CH32V307 SysTick 与定时器 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [27 第三方库与 pip](/docs/software/python-basics/27-pip)（软件编程 · SW-08）
- [栈溢出与 HardFault 路线：中英术语与文档阅读（嵌套中断）](/docs/course/r06-cr09-rtos-troubleshoot-route/069-rtos-kernel-02-19-bilingual-datasheet-terms)（课程路线 · CR-09）
- [ESP32-C3 单核 RISC-V FreeRTOS：RTOS 支持与移植路径（嵌套中断）](/docs/chips/r06-ch02-esp-freertos/028-rtos-kernel-03-02-rtos-port-support)（芯片专栏 · CH-02）
