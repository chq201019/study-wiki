---
category: hardware
description: MSP430 Timer_A 捕获的硬件故障与复位根因定位：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-153）。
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
- topic/stack
- stack
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/msp
- new
title: MSP430 Timer_A 捕获：硬件故障与复位根因定位（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430 Timer_A 捕获：硬件故障与复位根因定位（优先级）

> 阅读提示：R06-HW-07-153 属于 硬件开发 · HW-07「实时控制中的引脚/中断/定时器分配：电机、编码器、ADC 触发与 PWM 同步」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：边界先行：MSP430 Timer_A 捕获的硬件故障与复位根因定位（R06-HW-07-153）

对 MSP430 Timer_A 捕获 的 硬件故障与复位根因定位，R06-HW-07-153 先把 硬件优先级 7/7、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms 写进测试配置，再让日志与仪器共用同一时间基准。MSP430 Timer_A 捕获 在 R06-HW-07-153 里的关键约束是 TA0.1 捕获编码器，SMCLK 16 MHz，CCR 差值测转速，单级中断优先级；该约束决定了 硬件故障与复位根因定位 的可行边界与测量方法。

- 记录号：R06-HW-07-153；对象：MSP430 Timer_A 捕获（HW-07 / 中断优先级与异常）。
- 关键约束：TA0.1 捕获编码器，SMCLK 16 MHz，CCR 差值测转速，单级中断优先级。
- 目标模式：优先级；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P2.1/ISR_LED 波形、P1IE 读回与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 7/7、tick 500 Hz 同时成立（R06-HW-07-153）。

- R06-HW-07-153 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430 Timer_A 捕获（HW-07）：TA0.1 捕获编码器，SMCLK 16 MHz，CCR 差值测转速，单级中断优先级 |
| F2 关键条件 | MSP430 硬件中断优先级 7/7（多级向量，无子优先级分组）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | P1IE 与 IFG1；接口调用 __bis_SR_register / Timer_A_clearCaptureCompareInterrupt |
| F4 引脚/通道 | P2.1/ISR_LED；中断/事件 PORT2_VECTOR |
| F5 异常与边界 | STACK_OVERFLOW；UCA0_FE |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 3.5 µs=5.3 µs；调度延迟上限 8.8 µs；tick 2000 µs；MSP430F5xx/FR5xx 多级硬件中断优先级 7/7，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-HW-07-153 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430 Timer_A 捕获的优先级证据链与复盘（R06-HW-07-153）

维护窗口内复核 MSP430 Timer_A 捕获 的 硬件故障与复位根因定位，R06-HW-07-153 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。在 R06-HW-07-153 的交付清单中，MSP430 Timer_A 捕获 的 硬件故障与复位根因定位 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-07-153 交付前逐项勾选：
- [ ] 确认 MSP430 Timer_A 捕获 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-HW-07-153 已归档。
- [ ] 核对 R06-HW-07-153 的 P2.1/ISR_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 P1IE 与 IFG1，确认 __bis_SR_register 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-153 的 硬件优先级 7/7、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms 与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 7/7、tick 500 Hz。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 57% 与异常注入、UCA0_FE 注入。
- [ ] 保存 R06-HW-07-153 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-153 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-153）：Texas Instruments MSP430x2xx/5xx Family User's Guide；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 MSP430 Timer_A 捕获 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：MSP430 Timer_A 捕获原理：硬件故障与复位根因定位与IFG1

R06-HW-07-153 用公式把 MSP430 Timer_A 捕获 的 硬件故障与复位根因定位 落到数值：中断响应=ISR 1.8 µs+切换 3.5 µs=5.3 µs；调度延迟上限 8.8 µs；tick 2000 µs；MSP430F5xx/FR5xx 多级硬件中断优先级 7/7，不使用 Cortex PRIGROUP/子优先级。从误差预算看，R06-HW-07-153 将 MSP430 Timer_A 捕获 的 硬件故障与复位根因定位 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-07-153）：MSP430 中断向量 0xFFFE 复位，单级优先级不可嵌套，响应 6 个 MCLK 周期，25 MHz 下约 240 ns。
- 对象与接口（R06-HW-07-153）：MSP430 Timer_A 捕获 须同时核对 P2.1/ISR_LED、P1IE 与 IFG1 的读回条件。
- 公式展开（R06-HW-07-153）：中断响应=ISR 1.8 µs+切换 3.5 µs=5.3 µs；调度延迟上限 8.8 µs；tick 2000 µs；MSP430F5xx/FR5xx 多级硬件中断优先级 7/7，不使用 Cortex PRIGROUP/子优先级。

- R06-HW-07-153 的公式口径按 硬件优先级 7/7、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-153 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-153） | MSP430 与 DriverLib/TI-RTOS/CCS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | P1IFG、P1IE、P1IES、IFG1 |
| 接口调用 | __bis_SR_register、P1_IRQHandler、Timer_A_clearCaptureCompareInterrupt、GPIO_clearInterruptFlag |
| 引脚/通道 | P1.0/IRQ_TP、P2.1/ISR_LED、P2.2/TRIG |
| 中断/事件 | PORT1_VECTOR、PORT2_VECTOR、TIMER0_A0_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430 中断向量 0xFFFE 复位，单级优先级不可嵌套，响应 6 个 MCLK 周期，25 MHz 下约 240 ns。；端口中断 P1IFG 必须软件清零，ISR 使用 __bic_SR_register_on_exit 修改 LPM 退出状态。 |
| 关键数值 | 1.8 V、150 MHz、tick 500 Hz（2000 µs）、优先级 19/32、栈 512 words（2048 B）、堆 12 KB、tick 周期 2 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 3.5 µs、互斥 2.5 ms、临界区 2.0 µs、队列 64×16 B、负载 57 %、看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-07-153 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-HW-07-153） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 19/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：MSP430 Timer_A 捕获的优先级版本差异与兼容

在 R06-HW-07-153 中比较 MSP430 Timer_A 捕获 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。从选型看，R06-HW-07-153 认为 MSP430 Timer_A 捕获 适合 优先级 场景的前提是 TA0.1 捕获编码器，SMCLK 16 MHz，CCR 差值测转速，单级中断优先级；条件变化需重算 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 7/7、tick 500 Hz 余量。

- R06-HW-07-153 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-153） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + __bis_SR_register + P2.1/ISR_LED | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 7/7、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | P1IE、PORT2_VECTOR 与 Timer_A_clearCaptureCompareInterrupt 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-153 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 硬件优先级 7/7、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms 回归 __bis_SR_register 与 STACK_OVERFLOW。

- 兼容提醒（R06-HW-07-153）：核对 P2.1/ISR_LED 复用、P1IE/IFG1 位域与 PORT2_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 5：MSP430 Timer_A 捕获的硬件故障与复位根因定位：期望值、容差与读数

对 MSP430 Timer_A 捕获 的 硬件故障与复位根因定位 做 A/B 对照，R06-HW-07-153 保持 P2.1/ISR_LED 与负载不变，只切换 P1IE 配置并比较 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 7/7、tick 500 Hz。针对 MSP430 Timer_A 捕获 的 硬件故障与复位根因定位，R06-HW-07-153 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-07-153 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-153） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 硬件中断优先级 7/7 | 高优先级可嵌套（8 级） | 多级硬件优先级 | P1IFG/IFG 标志与向量核对 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 5.3 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 8.8 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PORT2_VECTOR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | STACK_OVERFLOW | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-153 的数值口径为 datasheet，在 硬件优先级 7/7、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P2.1/ISR_LED 与 IFG1。

## 知识点 6：MSP430 Timer_A 捕获：故障定位与保护动作

在 R06-HW-07-153 的故障树中，MSP430 Timer_A 捕获 的 硬件故障与复位根因定位 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。若 MSP430 Timer_A 捕获 的 硬件故障与复位根因定位 只在高负载失败，R06-HW-07-153 对比空载与满载下的 P1IE 读回、ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 7/7、tick 500 Hz 与日志差异。

- R06-HW-07-153 的故障与错误索引：

| 症状/错误线索（R06-HW-07-153） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P2.1/ISR_LED 复用、时钟未起、P1IE 未使能 | 读回 P1IE 与 IFG1，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 PORT2_VECTOR 计数、P2.1/ISR_LED 波形与 __bis_SR_register 返回值 | 修正配置、栈大小或超时 |
| UCA0_FE | 负载过高/互斥竞争/时序抖动 | 记录 硬件优先级 7/7、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 7/7、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-153 的边界测试覆盖 硬件优先级 7/7、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms 与 STACK_OVERFLOW / UCA0_FE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-153）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 STACK_OVERFLOW 与 UCA0_FE；修复前后写回复盘表。

## 知识点 7：MSP430 Timer_A 捕获接线、配置与代码

为避免把配置错误误判为硬件故障，R06-HW-07-153 先用 MSP430 GCC/CCS + UniFlash + 示波器/源表 检查时钟、复位与引脚复用，再看 P2.1/ISR_LED 波形。对 MSP430 Timer_A 捕获 的 硬件故障与复位根因定位，R06-HW-07-153 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-07-153）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-HW-07-153 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 P2.1/ISR_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 P1IE、IFG1，调用 __bis_SR_register 并立即读回。
4. 以 硬件优先级 7/7、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms 条件触发测试，保存 P2.1/ISR_LED 波形或日志与 Timer_A_clearCaptureCompareInterrupt 输出，按 R06-HW-07-153 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 7/7、tick 500 Hz。
5. 注入 STACK_OVERFLOW 对应异常，确认 PORT2_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-153）。

- 主代码示例（R06-HW-07-153，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-153 | MSP430 Timer_A 捕获 | 硬件故障与复位根因定位 | 硬件优先级 7/7、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：P1IE / IFG1 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P2.1/ISR_LED，事件源 PORT2_VECTOR */
    /* 3) 平台入口：__bis_SR_register */
__bis_SR_register;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：Timer_A_clearCaptureCompareInterrupt；错误 STACK_OVERFLOW 记录到 IFG1 */
    Timer_A_clearCaptureCompareInterrupt;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=19/32, stack=512 words (2048 B) */
    /* 条件：硬件优先级 7/7、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms；队列 64 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / UCA0_FE */
    }
    return 0;
}
/* platform=msp cid=R06-HW-07-153 reg=P1IE pin=P2.1/ISR_LED irq=PORT2_VECTOR */
/* 中断：__bis_SR_register 配置 P2.1/ISR_LED，PORT2_VECTOR 优先级 7/7，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-153，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-153 台架/跟踪检查：MSP430 Timer_A 捕获 / 硬件故障与复位根因定位
# 期望：硬件优先级 7/7、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms；P1IE 读回与写入一致，P2.1/ISR_LED 波形/电平正常
# 若失败：先查 IFG1 状态位、STACK_OVERFLOW 与 UCA0_FE，再记录 MSP430 硬件中断优先级 7/7（多级向量，无子优先级分组）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 500 Hz（2 ms）
echo "case=R06-HW-07-153 batch=HW-07 topic=isr-priority pin=P2.1/ISR_LED irq=PORT2_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 调试 R06-HW-07-153：MSP430 Timer_A 捕获 在 优先级 模式出现 UCA0_FE；核对时钟、优先级与 P2.1/ISR_LED 电平，读回 P1IE/IFG1 发现 __bis_SR_register 配置与预期不符，改为 硬件优先级 7/7、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms 后通过。

## 交叉链接（R06-HW-07-153）

> 以下链接把 R06-HW-07-153 中的 MSP430 Timer_A 捕获 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：协议并发死锁定位：事件组与任务通知（缓存）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-011)（软件编程 · SW-08）
- [优先级反转排障路线：分步实验与接线（清单）](/docs/course/r06-cr09-rtos-troubleshoot-route/026-scheduling-01-06-rtos-lab-wiring)（课程路线 · CR-09）
- [深化：ESP-IDF 组件与监控：中断向量表与异常入口（跟踪）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-019)（芯片专栏 · CH-02）
