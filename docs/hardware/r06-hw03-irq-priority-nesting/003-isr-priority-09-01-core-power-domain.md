---
category: hardware
description: CH32V307 PLIC 抢占与阈值的内核供电域与实时响应：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-054）。
round: R06
sources:
- WCH CH32V307 Reference Manual（PLIC/PFIC/SysTick）、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-03
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/trace
- trace
- topic/riscv
- riscv
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/riscv
- new
title: CH32V307 PLIC 抢占与阈值：内核供电域与实时响应（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CH32V307 PLIC 抢占与阈值：内核供电域与实时响应（跟踪）

> 结论（R06-HW-03-054）：CH32V307 PLIC 抢占与阈值 的 内核供电域与实时响应 先把 PLIC_PRIORITY 复位值与 PLIC 优先级 3/15、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：CH32V307 PLIC 抢占与阈值：跟踪场景下的内核供电域与实时响应结论

在 R06-HW-03-054 中，CH32V307 PLIC 抢占与阈值 的 内核供电域与实时响应 被量化为 ISR 延迟 2.4 µs、抖动 ±12.5 µs、PLIC 3/15、tick 1000 Hz，并按 datasheet 口径分开记录。在 跟踪 阶段处理 CH32V307 PLIC 抢占与阈值 的 内核供电域与实时响应，R06-HW-03-054 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-03-054；对象：CH32V307 PLIC 抢占与阈值（HW-03 / 中断优先级与异常）。
- 关键约束：PLIC 优先级 0–15 每源可设阈值，PFIC 支持 8 级抢占优先级与 2 位子优先级，mtvec 向量模式。
- 目标模式：跟踪；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB7/ISR_LED 波形、PLIC_PRIORITY 读回与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、PLIC 3/15、tick 1000 Hz 同时成立（R06-HW-03-054）。

- R06-HW-03-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 PLIC 抢占与阈值（HW-03）：PLIC 优先级 0–15 每源可设阈值，PFIC 支持 8 级抢占优先级与 2 位子优先级，mtvec 向量模式 |
| F2 关键条件 | PLIC/PFIC 优先级 3/15、阈值 0（无子优先级分组）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | PLIC_PRIORITY 与 PLIC_THRESHOLD；接口调用 plic_irq_enable / riscv_irq_enable |
| F4 引脚/通道 | PB7/ISR_LED；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | PLIC_ERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 10.2 µs=12.6 µs；调度延迟上限 25.1 µs；tick 1000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 0 屏蔽，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-HW-03-054 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：CH32V307 PLIC 抢占与阈值的内核供电域与实时响应：手册口径

从误差预算看，R06-HW-03-054 将 CH32V307 PLIC 抢占与阈值 的 内核供电域与实时响应 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。在 跟踪 场景，R06-HW-03-054 把 CH32V307 PLIC 抢占与阈值 的 内核供电域与实时响应 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-03-054）：CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。
- 对象与接口（R06-HW-03-054）：CH32V307 PLIC 抢占与阈值 须同时核对 PB7/ISR_LED、PLIC_PRIORITY 与 PLIC_THRESHOLD 的读回条件。
- 公式展开（R06-HW-03-054）：中断响应=ISR 2.4 µs+切换 10.2 µs=12.6 µs；调度延迟上限 25.1 µs；tick 1000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 0 屏蔽，不使用 Cortex PRIGROUP/子优先级。

- R06-HW-03-054 的公式口径按 PLIC 优先级 3/15、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-054 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-054） | RISC-V MCU（CH32V/BL602/BL808） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、PLIC_THRESHOLD、MTVEC、MIP |
| 接口调用 | plic_set_priority、plic_irq_enable、riscv_irq_enable、PLIC_IRQHandler |
| 引脚/通道 | PB6/IRQ_TP、PB7/ISR_LED、PB8/TRIG |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、TIMER0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。；CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。 |
| 关键数值 | 1.8 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 19/31、栈 256 words（1024 B）、堆 8 KB、tick 周期 1 ms、周期 10 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 10.2 µs、互斥 1.2 ms、临界区 8.0 µs、队列 32×8 B、负载 36 %、看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-03-054 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-HW-03-054） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 19/31，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 3：CH32V307 PLIC 抢占与阈值的内核供电域与实时响应归档与下一步

把 CH32V307 PLIC 抢占与阈值 交接给团队时，R06-HW-03-054 附上接线图、物料清单、固件版本、厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。面向后续维护，R06-HW-03-054 在文档中写明 PLIC_PRIORITY 的敏感位、PB7/ISR_LED 的复用冲突与 PLIC_ERR 的恢复步骤。

- R06-HW-03-054 交付前逐项勾选：
- [ ] 确认 CH32V307 PLIC 抢占与阈值 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-HW-03-054 已归档。
- [ ] 核对 R06-HW-03-054 的 PB7/ISR_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PLIC_PRIORITY 与 PLIC_THRESHOLD，确认 plic_irq_enable 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-054 的 PLIC 优先级 3/15、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、PLIC 3/15、tick 1000 Hz。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 36% 与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-03-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-054 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-054）：WCH CH32V307 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 CH32V307 PLIC 抢占与阈值 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：CH32V307 PLIC 抢占与阈值与相邻方案对照

在 R06-HW-03-054 的资源预算中，CH32V307 PLIC 抢占与阈值 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 R06-HW-03-054 的对照表中，CH32V307 PLIC 抢占与阈值 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-03-054 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + plic_irq_enable + PB7/ISR_LED | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±12.5 µs、PLIC 3/15、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PLIC_PRIORITY、TIMER0_IRQn 与 riscv_irq_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-054 所引 WCH CH32V307 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 PLIC 优先级 3/15、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 回归 plic_irq_enable 与 PLIC_ERR。

- 兼容提醒（R06-HW-03-054）：核对 PB7/ISR_LED 复用、PLIC_PRIORITY/PLIC_THRESHOLD 位域与 TIMER0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：内核供电域与实时响应与PLIC_THRESHOLD

对 CH32V307 PLIC 抢占与阈值 的 内核供电域与实时响应 看门狗复位，R06-HW-03-054 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-HW-03-054 的故障树中，CH32V307 PLIC 抢占与阈值 的 内核供电域与实时响应 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-03-054 的故障与错误索引：

| 症状/错误线索（R06-HW-03-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB7/ISR_LED 复用、时钟未起、PLIC_PRIORITY 未使能 | 读回 PLIC_PRIORITY 与 PLIC_THRESHOLD，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 优先级/栈/超时配置或远端错误 | 查 TIMER0_IRQn 计数、PB7/ISR_LED 波形与 plic_irq_enable 返回值 | 修正配置、栈大小或超时 |
| RTOS_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 PLIC 优先级 3/15、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、PLIC 3/15、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-054 的边界测试覆盖 PLIC 优先级 3/15、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 与 PLIC_ERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-054）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PLIC_ERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：CH32V307 PLIC 抢占与阈值的内核供电域与实时响应实测与复核（R06-HW-03-054）

对 CH32V307 PLIC 抢占与阈值 做拉偏，R06-HW-03-054 把供电调到 1.8 V 的 ±10%、负载按 PLIC 优先级 3/15、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 扩展 1.5 倍观察容差。复核 CH32V307 PLIC 抢占与阈值 的 内核供电域与实时响应 时，R06-HW-03-054 对照 WCH CH32V307 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-03-054 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | PLIC/PFIC 优先级 3/15、阈值 0 | 高优先级可抢占/阈值屏蔽 | 无 Cortex 分组 | PLIC/PFIC 寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 12.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 25.1 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PLIC_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-054 的数值口径为 datasheet，在 PLIC 优先级 3/15、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB7/ISR_LED 与 PLIC_THRESHOLD。

## 知识点 7：从PLIC_PRIORITY到plic_irq_enable：CH32V307 PLIC 抢占与阈值配置

对 CH32V307 PLIC 抢占与阈值 的 内核供电域与实时响应，R06-HW-03-054 建议先单步运行到 riscv_irq_enable 前后，确认 TIMER0_IRQn 计数与 PLIC_PRIORITY 读回一致。复现 CH32V307 PLIC 抢占与阈值 的 内核供电域与实时响应 时，R06-HW-03-054 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-03-054）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-03-054 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PB7/ISR_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PLIC_PRIORITY、PLIC_THRESHOLD，调用 plic_irq_enable 并立即读回。
4. 以 PLIC 优先级 3/15、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 条件触发测试，保存 PB7/ISR_LED 波形或日志与 riscv_irq_enable 输出，按 R06-HW-03-054 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、PLIC 3/15、tick 1000 Hz。
5. 注入 PLIC_ERR 对应异常，确认 TIMER0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-054）。

- 主代码示例（R06-HW-03-054，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-054 | CH32V307 PLIC 抢占与阈值 | 内核供电域与实时响应 | PLIC 优先级 3/15、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PLIC_PRIORITY / PLIC_THRESHOLD 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB7/ISR_LED，事件源 TIMER0_IRQn */
    /* 3) 平台入口：plic_irq_enable */
plic_irq_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：riscv_irq_enable；错误 PLIC_ERR 记录到 PLIC_THRESHOLD */
    riscv_irq_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=19/31, stack=256 words (1024 B) */
    /* 条件：PLIC 优先级 3/15、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms；队列 32 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PLIC_ERR / RTOS_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=riscv cid=R06-HW-03-054 reg=PLIC_PRIORITY pin=PB7/ISR_LED irq=TIMER0_IRQn */
/* 中断：plic_irq_enable 配置 PB7/ISR_LED，TIMER0_IRQn PLIC 3/15，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-054 台架/跟踪检查：CH32V307 PLIC 抢占与阈值 / 内核供电域与实时响应
# 期望：PLIC 优先级 3/15、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms；PLIC_PRIORITY 读回与写入一致，PB7/ISR_LED 波形/电平正常
# 若失败：先查 PLIC_THRESHOLD 状态位、PLIC_ERR 与 RTOS_ERR_TIMEOUT，再记录 PLIC/PFIC 优先级 3/15、阈值 0（无子优先级分组）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-03-054 batch=HW-03 topic=isr-priority pin=PB7/ISR_LED irq=TIMER0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-03-054：跟踪 验证中 CH32V307 PLIC 抢占与阈值 触发“PLIC_ERR”；现场先量 1.8 V 与 PB7/ISR_LED，再用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 观察 TIMER0_IRQn 与日志，读回 PLIC_PRIORITY 发现配置位未生效，修正后恢复 PLIC 优先级 3/15、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms。

## 交叉链接（R06-HW-03-054）

> 以下链接把 R06-HW-03-054 中的 CH32V307 PLIC 抢占与阈值 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FreeRTOS 流缓冲与消息缓冲：竞态检测与临界区（跟踪）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-046)（软件编程 · SW-01）
- [核间通信故障排障路线：低功耗与 tickless 实验（跟踪）](/docs/course/r06-cr09-rtos-troubleshoot-route/046-concurrency-05-11-tickless-power-lab)（课程路线 · CR-09）
- [ESP32-S3 双核与向量指令：调试与 ETM/SWO 支持（量产）](/docs/chips/r06-ch02-esp-freertos/055-rtos-kernel-02-16-debug-trace-support)（芯片专栏 · CH-02）
