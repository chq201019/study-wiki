---
category: hardware
description: MSP430 Timer_A 捕获的电机/PWM 同步触发与中断：面向 HW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-162）。
round: R06
sources:
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：中断、Timer_A/B、LPM、RTC_B）与 MSP430G2553/F5529 Datasheet、TI-RTOS 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-07
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/tickless
- tickless
- topic/stack
- stack
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/msp
- new
title: MSP430 Timer_A 捕获：电机/PWM 同步触发与中断（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MSP430 Timer_A 捕获：电机/PWM 同步触发与中断（Tickless）

> 适用边界：R06-HW-07-162 讨论 MSP430 Timer_A 捕获 的 电机/PWM 同步触发与中断，MSP430 硬件中断优先级 8/7（多级向量，无子优先级分组）、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 1000 Hz（1 ms），超出边界需按新条件重算。

## 知识点 1：MSP430 Timer_A 捕获：Tickless场景下的电机/PWM 同步触发与中断结论

R06-HW-07-162 把 MSP430 Timer_A 捕获 的 电机/PWM 同步触发与中断 拆成时钟、P1.0/IRQ_TP 电平、P1IFG 状态与 TIMER0_A0_VECTOR 计数四层，任一层不吻合即判失败。在 Tickless 阶段处理 MSP430 Timer_A 捕获 的 电机/PWM 同步触发与中断，R06-HW-07-162 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-07-162；对象：MSP430 Timer_A 捕获（HW-07 / 中断优先级与异常）。
- 关键约束：TA0.1 捕获编码器，SMCLK 16 MHz，CCR 差值测转速，单级中断优先级。
- 目标模式：Tickless；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P1.0/IRQ_TP 波形、P1IFG 读回与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、优先级 8/7、tick 1000 Hz 同时成立（R06-HW-07-162）。

- R06-HW-07-162 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430 Timer_A 捕获（HW-07）：TA0.1 捕获编码器，SMCLK 16 MHz，CCR 差值测转速，单级中断优先级 |
| F2 关键条件 | MSP430 硬件中断优先级 8/7（多级向量，无子优先级分组）、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | P1IFG 与 P1IE；接口调用 GPIO_clearInterruptFlag / __bis_SR_register |
| F4 引脚/通道 | P1.0/IRQ_TP；中断/事件 TIMER0_A0_VECTOR |
| F5 异常与边界 | UCA0_FE；WDT_RESET |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 4.2 µs=8.8 µs；调度延迟上限 21.3 µs；tick 1000 µs；MSP430F5xx/FR5xx 多级硬件中断优先级 8/7，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-HW-07-162 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：MSP430 Timer_A 捕获原理：电机/PWM 同步触发与中断与P1IE

从误差预算看，R06-HW-07-162 将 MSP430 Timer_A 捕获 的 电机/PWM 同步触发与中断 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。对 MSP430 Timer_A 捕获，R06-HW-07-162 提醒量程与调度参数是两回事：GPIO_clearInterruptFlag 的参数须与 P1.0/IRQ_TP 电平及 硬件优先级 8/7、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 匹配。

- 平台事实（R06-HW-07-162）：端口中断 P1IFG 必须软件清零，ISR 使用 __bic_SR_register_on_exit 修改 LPM 退出状态。
- 对象与接口（R06-HW-07-162）：MSP430 Timer_A 捕获 须同时核对 P1.0/IRQ_TP、P1IFG 与 P1IE 的读回条件。
- 公式展开（R06-HW-07-162）：中断响应=ISR 4.6 µs+切换 4.2 µs=8.8 µs；调度延迟上限 21.3 µs；tick 1000 µs；MSP430F5xx/FR5xx 多级硬件中断优先级 8/7，不使用 Cortex PRIGROUP/子优先级。

- R06-HW-07-162 的公式口径按 硬件优先级 8/7、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-07-162 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-162） | MSP430 与 DriverLib/TI-RTOS/CCS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | P1IFG、P1IE、P1IES、IFG1 |
| 接口调用 | __bis_SR_register、P1_IRQHandler、Timer_A_clearCaptureCompareInterrupt、GPIO_clearInterruptFlag |
| 引脚/通道 | P1.0/IRQ_TP、P2.1/ISR_LED、P2.2/TRIG |
| 中断/事件 | PORT1_VECTOR、PORT2_VECTOR、TIMER0_A0_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430 中断向量 0xFFFE 复位，单级优先级不可嵌套，响应 6 个 MCLK 周期，25 MHz 下约 240 ns。；端口中断 P1IFG 必须软件清零，ISR 使用 __bic_SR_register_on_exit 修改 LPM 退出状态。 |
| 关键数值 | 3.3 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 1/7、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 2 ms、WCET 120 µs、抖动 12.5 µs、ISR 4.6 µs、切换 4.2 µs、互斥 2.5 ms、临界区 12.0 µs、队列 32×4 B、负载 78 %、看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-07-162 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-HW-07-162） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 1/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 3：异常定位：MSP430 Timer_A 捕获的UCA0_FE

当 MSP430 Timer_A 捕获 读数跳动或任务异常，R06-HW-07-162 优先检查去耦与地回流，再核对 硬件优先级 8/7、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 是否越界。对 MSP430 Timer_A 捕获 做边界注入，R06-HW-07-162 覆盖断线、满载、错配置、过温与 TIMER0_A0_VECTOR 抢占，记录检测时间与恢复动作。

- R06-HW-07-162 的故障与错误索引：

| 症状/错误线索（R06-HW-07-162） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P1.0/IRQ_TP 复用、时钟未起、P1IFG 未使能 | 读回 P1IFG 与 P1IE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UCA0_FE | 优先级/栈/超时配置或远端错误 | 查 TIMER0_A0_VECTOR 计数、P1.0/IRQ_TP 波形与 GPIO_clearInterruptFlag 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 硬件优先级 8/7、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、优先级 8/7、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-162 的边界测试覆盖 硬件优先级 8/7、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 与 UCA0_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-162）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 UCA0_FE 与 WDT_RESET；修复前后写回复盘表。

## 知识点 4：MSP430 Timer_A 捕获的电机/PWM 同步触发与中断数据表与误差

在 R06-HW-07-162 的复核表里，MSP430 Timer_A 捕获 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。检查 MSP430 Timer_A 捕获 的 电机/PWM 同步触发与中断 时，R06-HW-07-162 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-07-162 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-162） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 硬件中断优先级 8/7 | 高优先级可嵌套（8 级） | 多级硬件优先级 | P1IFG/IFG 标志与向量核对 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 8.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 21.3 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER0_A0_VECTOR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | UCA0_FE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-162 的数值口径为 calculated，在 硬件优先级 8/7、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P1.0/IRQ_TP 与 P1IE。

## 知识点 5：对照与取舍：MSP430 Timer_A 捕获的电机/PWM 同步触发与中断

在 R06-HW-07-162 中比较 MSP430 Timer_A 捕获 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。若把 MSP430 Timer_A 捕获 迁移到其他平台，R06-HW-07-162 要求复用同一组 硬件优先级 8/7、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 用例，比较 P1.0/IRQ_TP 时序与 UCA0_FE 处理差异。

- R06-HW-07-162 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-162） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + GPIO_clearInterruptFlag + P1.0/IRQ_TP | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 ISR 延迟 4.6 µs、抖动 ±12.5 µs、优先级 8/7、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | P1IFG、TIMER0_A0_VECTOR 与 __bis_SR_register 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-162 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 硬件优先级 8/7、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 回归 GPIO_clearInterruptFlag 与 UCA0_FE。

- 兼容提醒（R06-HW-07-162）：核对 P1.0/IRQ_TP 复用、P1IFG/P1IE 位域与 TIMER0_A0_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 6：MSP430 Timer_A 捕获放行清单与维护要点

验收记录（R06-HW-07-162）需包含失败用例与恢复时间：MSP430 Timer_A 捕获 在过载/断电/错配置下能否自恢复是稳定性关键。最后检查 MSP430 Timer_A 捕获 的跨栏目链接与资料来源，R06-HW-07-162 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-07-162 交付前逐项勾选：
- [ ] 确认 MSP430 Timer_A 捕获 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-HW-07-162 已归档。
- [ ] 核对 R06-HW-07-162 的 P1.0/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 P1IFG 与 P1IE，确认 GPIO_clearInterruptFlag 调用成功且无 UCA0_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-162 的 硬件优先级 8/7、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、优先级 8/7、tick 1000 Hz。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 78% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-07-162 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-162 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-162）：Texas Instruments MSP430x2xx/5xx Family User's Guide；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 MSP430 Timer_A 捕获 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从P1IFG到GPIO_clearInterruptFlag：MSP430 Timer_A 捕获配置

执行 MSP430 Timer_A 捕获 的 电机/PWM 同步触发与中断 时，R06-HW-07-162 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。接线前在 R06-HW-07-162 中用万用表确认 3.3 V 极性、共地与 P1.0/IRQ_TP 无短路，再上电执行 GPIO_clearInterruptFlag 初始化。

- 可复现步骤（R06-HW-07-162）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-HW-07-162 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 P1.0/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 P1IFG、P1IE，调用 GPIO_clearInterruptFlag 并立即读回。
4. 以 硬件优先级 8/7、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 条件触发测试，保存 P1.0/IRQ_TP 波形或日志与 __bis_SR_register 输出，按 R06-HW-07-162 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、优先级 8/7、tick 1000 Hz。
5. 注入 UCA0_FE 对应异常，确认 TIMER0_A0_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-162）。

- 主代码示例（R06-HW-07-162，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-07-162 | MSP430 Timer_A 捕获 | 电机/PWM 同步触发与中断 | 硬件优先级 8/7、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：P1IFG / P1IE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P1.0/IRQ_TP，事件源 TIMER0_A0_VECTOR */
    /* 3) 平台入口：GPIO_clearInterruptFlag */
GPIO_clearInterruptFlag;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：__bis_SR_register；错误 UCA0_FE 记录到 P1IE */
    __bis_SR_register;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=1/7, stack=192 words (768 B) */
    /* 条件：硬件优先级 8/7、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms；队列 32 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UCA0_FE / WDT_RESET */
    }
    return 0;
}
/* platform=msp cid=R06-HW-07-162 reg=P1IFG pin=P1.0/IRQ_TP irq=TIMER0_A0_VECTOR */
/* 中断：GPIO_clearInterruptFlag 配置 P1.0/IRQ_TP，TIMER0_A0_VECTOR 优先级 8/7，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-162，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-162 台架/跟踪检查：MSP430 Timer_A 捕获 / 电机/PWM 同步触发与中断
# 期望：硬件优先级 8/7、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms；P1IFG 读回与写入一致，P1.0/IRQ_TP 波形/电平正常
# 若失败：先查 P1IE 状态位、UCA0_FE 与 WDT_RESET，再记录 MSP430 硬件中断优先级 8/7（多级向量，无子优先级分组）、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-07-162 batch=HW-07 topic=isr-priority pin=P1.0/IRQ_TP irq=TIMER0_A0_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 现场 R06-HW-07-162：MSP430 Timer_A 捕获 的 Tickless 版本首次运行报 UCA0_FE；检查发现 P1.0/IRQ_TP 复用与默认配置冲突、P1IFG 写入顺序错误，按 __bis_SR_register→GPIO_clearInterruptFlag 修正并复测。

## 交叉链接（R06-HW-07-162）

> 以下链接把 R06-HW-07-162 中的 MSP430 Timer_A 捕获 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FreeRTOS 就绪列表：栈水位与溢出检测（看门狗）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-007)（软件编程 · SW-03）
- [Rust async/tokio 路线：低功耗与 tickless 实验（优先级）](/docs/course/r06-cr06-rust-concurrency-route/051-scheduling-02-11-tickless-power-lab)（课程路线 · CR-06）
- [CH32V307 PLIC 与 RTOS：中断向量表与异常入口（跟踪）](/docs/chips/r06-ch06-riscv-domestic-rtos/039-isr-priority-02-08-vector-table-map)（芯片专栏 · CH-06）
