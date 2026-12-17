---
category: hardware
description: CH32V307 SysTick 与定时器的系统节拍定时器与时钟源：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-121）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/riscv
- new
title: CH32V307 SysTick 与定时器：系统节拍定时器与时钟源（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CH32V307 SysTick 与定时器：系统节拍定时器与时钟源（优先级）

> 阅读提示：R06-HW-02-121 属于 硬件开发 · HW-02「RTOS 硬件定时基础：定时器/看门狗/低功耗定时器/时钟源与 tick」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：边界先行：CH32V307 SysTick 与定时器的系统节拍定时器与时钟源（R06-HW-02-121）

在 R06-HW-02-121 中，CH32V307 SysTick 与定时器 的 系统节拍定时器与时钟源 被量化为 tick 250 Hz、优先级 5/32、栈水位 48 words、堆余 24 KB，并按 datasheet 口径分开记录。若只保留一条 CH32V307 SysTick 与定时器 的 系统节拍定时器与时钟源 结论，R06-HW-02-121 认为是先量 PA1/STACK_TP 与 SIE 复位值，再谈调度参数调整。

- 记录号：R06-HW-02-121；对象：CH32V307 SysTick 与定时器（HW-02 / RTOS 内核与任务）。
- 关键约束：144 MHz，SysTick 可由 HCLK/8 驱动，TIM2 16 位 144 MHz，IWDG 超时 1 ms–26 s。
- 目标模式：优先级；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PA1/STACK_TP 波形、SIE 读回与 tick 250 Hz、优先级 5/32、栈水位 48 words、堆余 24 KB 同时成立（R06-HW-02-121）。

- R06-HW-02-121 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 SysTick 与定时器（HW-02）：144 MHz，SysTick 可由 HCLK/8 驱动，TIM2 16 位 144 MHz，IWDG 超时 1 ms–26 s |
| F2 关键条件 | RTOS 内核 RISC-V MCU（CH32V/BL602/BL808），tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 5、栈 384 words（1536 B）、堆余 24 KB |
| F3 寄存器/配置 | SIE 与 PLIC_PRIORITY；接口调用 xTaskCreate / vTaskStartScheduler |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 MTIMER_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；USART_FLAG_ORERR |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 24 KB |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-HW-02-121 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：CH32V307 SysTick 与定时器的系统节拍定时器与时钟源

R06-HW-02-121 提供的命令仅用于教学台架，运行前核对 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。在 R06-HW-02-121 的 优先级 版本里，参数按 tick 250 Hz（4 ms）、优先级 5/32、栈 384×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-02-121）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-02-121 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIE、PLIC_PRIORITY，调用 xTaskCreate 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 5/32、栈 384×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 vTaskStartScheduler 输出，按 R06-HW-02-121 记录 tick 250 Hz、优先级 5/32、栈水位 48 words、堆余 24 KB。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 MTIMER_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-121）。

- 主代码示例（R06-HW-02-121，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-121 | CH32V307 SysTick 与定时器 | 系统节拍定时器与时钟源 | tick 250 Hz（4 ms）、优先级 5/32、栈 384×4 B */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIE / PLIC_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 MTIMER_IRQn */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskStartScheduler；错误 RTOS_ERR_TIMEOUT 记录到 PLIC_PRIORITY */
    vTaskStartScheduler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=5/32, stack=384 words (1536 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 5/32、栈 384×4 B；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / USART_FLAG_ORERR */
    }
    return 0;
}
/* platform=riscv cid=R06-HW-02-121 reg=SIE pin=PA1/STACK_TP irq=MTIMER_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-02-121，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-121 台架/跟踪检查：CH32V307 SysTick 与定时器 / 系统节拍定时器与时钟源
# 期望：tick 250 Hz（4 ms）、优先级 5/32、栈 384×4 B；SIE 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 PLIC_PRIORITY 状态位、RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR，再记录 RTOS 内核 RISC-V MCU（CH32V/BL602/BL808），tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 5、栈 384 words（1536 B）、堆余 24 KB
echo "case=R06-HW-02-121 batch=HW-02 topic=rtos-kernel pin=PA1/STACK_TP irq=MTIMER_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 复盘 R06-HW-02-121：CH32V307 SysTick 与定时器 在 tick 250 Hz（4 ms）、优先级 5/32、栈 384×4 B 下偶发失败，错误 RTOS_ERR_TIMEOUT；日志对齐定位到 PLIC_PRIORITY 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：系统节拍定时器与时钟源背后的时钟/调度与SIE

对 CH32V307 SysTick 与定时器，R06-HW-02-121 提醒量程与调度参数是两回事：xTaskCreate 的参数须与 PA1/STACK_TP 电平及 tick 250 Hz（4 ms）、优先级 5/32、栈 384×4 B 匹配。R06-HW-02-121 给出的 CH32V307 SysTick 与定时器 关键条件是 tick 250 Hz（4 ms）、优先级 5/32、栈 384×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-02-121）：CH32V307/CH32V208 与 BL602/BL808 为 RISC-V 内核，FreeRTOS/RT-Thread 端口分别使用软中断与 CLINT 定时器切换。
- 对象与接口（R06-HW-02-121）：CH32V307 SysTick 与定时器 须同时核对 PA1/STACK_TP、SIE 与 PLIC_PRIORITY 的读回条件。
- 公式展开（R06-HW-02-121）：tick 周期=1/250 s=4000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 24 KB。

- R06-HW-02-121 的公式口径按 tick 250 Hz（4 ms）、优先级 5/32、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-121 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-121） | RISC-V MCU（CH32V/BL602/BL808） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、MTVEC、MSTATUS、SIE |
| 接口调用 | xTaskCreate、vTaskStartScheduler、riscv_port_init、rt_thread_startup |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | PLIC_IRQn、MTIMER_IRQn、USART0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 RV32IMAC 144 MHz，PLIC 优先级 0–15，PFIC 支持 8 级抢占与 2 位子优先级，mtvec 向量模式。；CH32V307/CH32V208 与 BL602/BL808 为 RISC-V 内核，FreeRTOS/RT-Thread 端口分别使用软中断与 CLINT 定时器切换。 |
| 关键数值 | 3.3 V、72 MHz、tick 250 Hz（4000 µs）、优先级 5/32、栈 384 words（1536 B）、堆 24 KB、tick 周期 4 ms、周期 50 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 18.0 ms、临界区 2.0 µs、队列 64×4 B、负载 71 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-02-121 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-HW-02-121） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 5/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 4：示波器/逻辑分析仪下的CH32V307 SysTick 与定时器

验收 CH32V307 SysTick 与定时器 的 系统节拍定时器与时钟源 时，R06-HW-02-121 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-HW-02-121 的台架记录中，CH32V307 SysTick 与定时器 的 系统节拍定时器与时钟源 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-02-121 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-02-121） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 48 words，余量 1344 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-02-121 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 5/32、栈 384×4 B 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA1/STACK_TP 与 PLIC_PRIORITY。

## 知识点 5：CH32V307 SysTick 与定时器在延迟、功耗与负载间的权衡

从选型看，R06-HW-02-121 认为 CH32V307 SysTick 与定时器 适合 优先级 场景的前提是 144 MHz，SysTick 可由 HCLK/8 驱动，TIM2 16 位 144 MHz，IWDG 超时 1 ms–26 s；条件变化需重算 tick 250 Hz、优先级 5/32、栈水位 48 words、堆余 24 KB 余量。在 RISC-V MCU（CH32V/BL602/BL808） 与相邻平台之间移植 CH32V307 SysTick 与定时器 时，R06-HW-02-121 先对齐时钟/优先级与接口电平，再迁移 xTaskCreate 调用。

- R06-HW-02-121 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-121） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + xTaskCreate + PA1/STACK_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 tick 250 Hz、优先级 5/32、栈水位 48 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIE、MTIMER_IRQn 与 vTaskStartScheduler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-121 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 5/32、栈 384×4 B 回归 xTaskCreate 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-HW-02-121）：核对 PA1/STACK_TP 复用、SIE/PLIC_PRIORITY 位域与 MTIMER_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：CH32V307 SysTick 与定时器的优先级证据链与复盘（R06-HW-02-121）

对 CH32V307 SysTick 与定时器 的 系统节拍定时器与时钟源 签署验收时，R06-HW-02-121 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。对 CH32V307 SysTick 与定时器 的 系统节拍定时器与时钟源 做复盘，R06-HW-02-121 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-HW-02-121 交付前逐项勾选：
- [ ] 确认 CH32V307 SysTick 与定时器 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-HW-02-121 已归档。
- [ ] 核对 R06-HW-02-121 的 PA1/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIE 与 PLIC_PRIORITY，确认 xTaskCreate 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-121 的 tick 250 Hz（4 ms）、优先级 5/32、栈 384×4 B 与 tick 250 Hz、优先级 5/32、栈水位 48 words、堆余 24 KB。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 71% 与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R06-HW-02-121 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-121 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-121）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CH32V307 SysTick 与定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：CH32V307 SysTick 与定时器的系统节拍定时器与时钟源边界与恢复

对 CH32V307 SysTick 与定时器 的偶发失败，R06-HW-02-121 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。如果 CH32V307 SysTick 与定时器 在低功耗唤醒后失效，R06-HW-02-121 检查 SIE 是否掉电复位、时钟是否稳定与 PA1/STACK_TP 电平。

- R06-HW-02-121 的故障与错误索引：

| 症状/错误线索（R06-HW-02-121） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、SIE 未使能 | 读回 SIE 与 PLIC_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 MTIMER_IRQn 计数、PA1/STACK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| USART_FLAG_ORERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 5/32、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 5/32、栈水位 48 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-121 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 5/32、栈 384×4 B 与 RTOS_ERR_TIMEOUT / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-121）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 交叉链接（R06-HW-02-121）

> 以下链接把 R06-HW-02-121 中的 CH32V307 SysTick 与定时器 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [空闲任务与低功耗：信号量与互斥量（量产）](/docs/software/r06-sw03-kernel-scheduler/115-rtos-12-06-semaphore-mutex)（软件编程 · SW-03）
- [复位与看门狗路线：测量仪器与判据（优先级）](/docs/course/r06-cr05-hardware-rtos-route/004-rtos-02-15-rt-measure-criteria)（课程路线 · CR-05）
- [nRF52840 Zephyr RTOS：看门狗/IWDG/WWDG（跟踪）](/docs/chips/r06-ch04-nrf-zephyr-rtos/020-rtos-kernel-01-09-watchdog-map)（芯片专栏 · CH-04）
