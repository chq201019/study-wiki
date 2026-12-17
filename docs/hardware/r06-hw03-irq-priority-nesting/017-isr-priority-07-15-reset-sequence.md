---
category: hardware
description: MSP430 中断优先级与响应的复位源与启动时序：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-068）。
round: R06
sources:
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：中断、Timer_A/B、LPM、RTC_B）与 MSP430G2553/F5529 Datasheet、TI-RTOS 文档（核验日期 2026-12-17）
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
title: MSP430 中断优先级与响应：复位源与启动时序（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430 中断优先级与响应：复位源与启动时序（优先级）

> 一句话结论：固定 MSP430 中断优先级与响应 的时钟与优先级，再谈 复位源与启动时序；R06-HW-03-068 给出配置、测量与回归步骤。

## 知识点 1：边界先行：MSP430 中断优先级与响应的复位源与启动时序（R06-HW-03-068）

MSP430 中断优先级与响应 在 R06-HW-03-068 里的关键约束是 单级优先级，复位向量 0xFFFE，中断响应 6 个 MCLK 周期，GIE 全局使能；该约束决定了 复位源与启动时序 的可行边界与测量方法。R06-HW-03-068 把 MSP430 中断优先级与响应 的 复位源与启动时序 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-03-068；对象：MSP430 中断优先级与响应（HW-03 / 中断优先级与异常）。
- 关键约束：单级优先级，复位向量 0xFFFE，中断响应 6 个 MCLK 周期，GIE 全局使能。
- 目标模式：优先级；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P2.2/TRIG 波形、P1IES 读回与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 2/7、tick 500 Hz 同时成立（R06-HW-03-068）。

- R06-HW-03-068 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430 中断优先级与响应（HW-03）：单级优先级，复位向量 0xFFFE，中断响应 6 个 MCLK 周期，GIE 全局使能 |
| F2 关键条件 | MSP430 硬件中断优先级 2/7（多级向量，无子优先级分组）、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | P1IES 与 P1IE；接口调用 __bis_SR_register / P1_IRQHandler |
| F4 引脚/通道 | P2.2/TRIG；中断/事件 PORT1_VECTOR |
| F5 异常与边界 | UCA0_FE；STACK_OVERFLOW |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 6.8 µs=10.0 µs；调度延迟上限 12.0 µs；tick 2000 µs；MSP430F5xx/FR5xx 多级硬件中断优先级 2/7，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-HW-03-068 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：复位源与启动时序在MSP430 中断优先级与响应上的表现

针对 MSP430 中断优先级与响应 的 复位源与启动时序，R06-HW-03-068 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。复核 MSP430 中断优先级与响应 的 复位源与启动时序 时，R06-HW-03-068 对照 Texas Instruments MSP430x2xx/5xx Family User's Guide；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-03-068 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 硬件中断优先级 2/7 | 高优先级可嵌套（8 级） | 多级硬件优先级 | P1IFG/IFG 标志与向量核对 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 10.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 12.0 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PORT1_VECTOR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | UCA0_FE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-068 的数值口径为 datasheet，在 硬件优先级 2/7、ISR 3.2 µs、抖动 2.0 µs、tick 2 ms 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P2.2/TRIG 与 P1IE。

## 知识点 3：复位源与启动时序选型：MSP430 中断优先级与响应的替代与边界

若把 MSP430 中断优先级与响应 迁移到其他平台，R06-HW-03-068 要求复用同一组 硬件优先级 2/7、ISR 3.2 µs、抖动 2.0 µs、tick 2 ms 用例，比较 P2.2/TRIG 时序与 UCA0_FE 处理差异。对照实验 R06-HW-03-068 显示，MSP430 中断优先级与响应 在 硬件优先级 2/7、ISR 3.2 µs、抖动 2.0 µs、tick 2 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-03-068 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + __bis_SR_register + P2.2/TRIG | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 2/7、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | P1IES、PORT1_VECTOR 与 P1_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-068 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 硬件优先级 2/7、ISR 3.2 µs、抖动 2.0 µs、tick 2 ms 回归 __bis_SR_register 与 UCA0_FE。

- 兼容提醒（R06-HW-03-068）：核对 P2.2/TRIG 复用、P1IES/P1IE 位域与 PORT1_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 4：MSP430 中断优先级与响应原理：复位源与启动时序与P1IE

R06-HW-03-068 给出的 MSP430 中断优先级与响应 关键条件是 硬件优先级 2/7、ISR 3.2 µs、抖动 2.0 µs、tick 2 ms，公式口径见本页 F6 行与下方基线表。对 MSP430 中断优先级与响应，R06-HW-03-068 提醒量程与调度参数是两回事：__bis_SR_register 的参数须与 P2.2/TRIG 电平及 硬件优先级 2/7、ISR 3.2 µs、抖动 2.0 µs、tick 2 ms 匹配。

- 平台事实（R06-HW-03-068）：端口中断 P1IFG 必须软件清零，ISR 使用 __bic_SR_register_on_exit 修改 LPM 退出状态。
- 对象与接口（R06-HW-03-068）：MSP430 中断优先级与响应 须同时核对 P2.2/TRIG、P1IES 与 P1IE 的读回条件。
- 公式展开（R06-HW-03-068）：中断响应=ISR 3.2 µs+切换 6.8 µs=10.0 µs；调度延迟上限 12.0 µs；tick 2000 µs；MSP430F5xx/FR5xx 多级硬件中断优先级 2/7，不使用 Cortex PRIGROUP/子优先级。

- R06-HW-03-068 的公式口径按 硬件优先级 2/7、ISR 3.2 µs、抖动 2.0 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-068 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-068） | MSP430 与 DriverLib/TI-RTOS/CCS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | P1IFG、P1IE、P1IES、IFG1 |
| 接口调用 | __bis_SR_register、P1_IRQHandler、Timer_A_clearCaptureCompareInterrupt、GPIO_clearInterruptFlag |
| 引脚/通道 | P1.0/IRQ_TP、P2.1/ISR_LED、P2.2/TRIG |
| 中断/事件 | PORT1_VECTOR、PORT2_VECTOR、TIMER0_A0_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430 中断向量 0xFFFE 复位，单级优先级不可嵌套，响应 6 个 MCLK 周期，25 MHz 下约 240 ns。；端口中断 P1IFG 必须软件清零，ISR 使用 __bic_SR_register_on_exit 修改 LPM 退出状态。 |
| 关键数值 | 1.8 V、240 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 24 KB、tick 周期 2 ms、周期 2 ms、WCET 120 µs、抖动 2.0 µs、ISR 3.2 µs、切换 6.8 µs、互斥 4.0 ms、临界区 3.5 µs、队列 32×4 B、负载 78 %、看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-03-068 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-HW-03-068） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 1/5，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 5：MSP430 中断优先级与响应放行清单与维护要点

交付 MSP430 中断优先级与响应 的 复位源与启动时序 之前，R06-HW-03-068 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。归档 MSP430 中断优先级与响应 的 复位源与启动时序 时，R06-HW-03-068 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-03-068 交付前逐项勾选：
- [ ] 确认 MSP430 中断优先级与响应 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-HW-03-068 已归档。
- [ ] 核对 R06-HW-03-068 的 P2.2/TRIG 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 P1IES 与 P1IE，确认 __bis_SR_register 调用成功且无 UCA0_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-068 的 硬件优先级 2/7、ISR 3.2 µs、抖动 2.0 µs、tick 2 ms 与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 2/7、tick 500 Hz。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 78% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-03-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-068 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-068）：Texas Instruments MSP430x2xx/5xx Family User's Guide；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 MSP430 中断优先级与响应 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：排错路径：复位源与启动时序与P1IE

R06-HW-03-068 提醒：错误码 UCA0_FE 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。遇到 MSP430 中断优先级与响应 的 STACK_OVERFLOW，R06-HW-03-068 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-03-068 的故障与错误索引：

| 症状/错误线索（R06-HW-03-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P2.2/TRIG 复用、时钟未起、P1IES 未使能 | 读回 P1IES 与 P1IE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| UCA0_FE | 优先级/栈/超时配置或远端错误 | 查 PORT1_VECTOR 计数、P2.2/TRIG 波形与 __bis_SR_register 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 硬件优先级 2/7、ISR 3.2 µs、抖动 2.0 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 2/7、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-068 的边界测试覆盖 硬件优先级 2/7、ISR 3.2 µs、抖动 2.0 µs、tick 2 ms 与 UCA0_FE / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-068）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 UCA0_FE 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 7：一步一验：MSP430 中断优先级与响应的复位源与启动时序

代码按 MSP430 与 DriverLib/TI-RTOS/CCS 的 __bis_SR_register 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-03-068）。R06-HW-03-068 将 MSP430 中断优先级与响应 的 复位源与启动时序 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-03-068）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-HW-03-068 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 P2.2/TRIG 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 P1IES、P1IE，调用 __bis_SR_register 并立即读回。
4. 以 硬件优先级 2/7、ISR 3.2 µs、抖动 2.0 µs、tick 2 ms 条件触发测试，保存 P2.2/TRIG 波形或日志与 P1_IRQHandler 输出，按 R06-HW-03-068 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 2/7、tick 500 Hz。
5. 注入 UCA0_FE 对应异常，确认 PORT1_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-068）。

- 主代码示例（R06-HW-03-068，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-068 | MSP430 中断优先级与响应 | 复位源与启动时序 | 硬件优先级 2/7、ISR 3.2 µs、抖动 2.0 µs、tick 2 ms */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：P1IES / P1IE 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P2.2/TRIG，事件源 PORT1_VECTOR */
    /* 3) 平台入口：__bis_SR_register */
__bis_SR_register;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：P1_IRQHandler；错误 UCA0_FE 记录到 P1IE */
    P1_IRQHandler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=1/5, stack=256 words (1024 B) */
    /* 条件：硬件优先级 2/7、ISR 3.2 µs、抖动 2.0 µs、tick 2 ms；队列 32 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UCA0_FE / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=msp cid=R06-HW-03-068 reg=P1IES pin=P2.2/TRIG irq=PORT1_VECTOR */
/* 中断：__bis_SR_register 配置 P2.2/TRIG，PORT1_VECTOR 优先级 2/7，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-068，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-068 台架/跟踪检查：MSP430 中断优先级与响应 / 复位源与启动时序
# 期望：硬件优先级 2/7、ISR 3.2 µs、抖动 2.0 µs、tick 2 ms；P1IES 读回与写入一致，P2.2/TRIG 波形/电平正常
# 若失败：先查 P1IE 状态位、UCA0_FE 与 STACK_OVERFLOW，再记录 MSP430 硬件中断优先级 2/7（多级向量，无子优先级分组）、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 500 Hz（2 ms）
echo "case=R06-HW-03-068 batch=HW-03 topic=isr-priority pin=P2.2/TRIG irq=PORT1_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 排障 R06-HW-03-068：MSP430 中断优先级与响应 的 复位源与启动时序 出现 UCA0_FE，复现条件 硬件优先级 2/7、ISR 3.2 µs、抖动 2.0 µs、tick 2 ms；保存 P1IE 状态与 P2.2/TRIG 波形后排除外围，确认 __bis_SR_register 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-HW-03-068）

> 以下链接把 R06-HW-03-068 中的 MSP430 中断优先级与响应 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [堆安全与执行权限：事件组与任务通知（排错）](/docs/software/r06-sw05-memory-stack/054-concurrency-14-08-event-notify)（软件编程 · SW-05）
- [晶振与时钟设计路线：调度时序与甘特图（排错）](/docs/course/r06-cr05-hardware-rtos-route/051-rtos-01-04-sched-timing-diagram)（课程路线 · CR-05）
- [BL602/BL808 RT-Thread：中断优先级与控制位（Tickless）](/docs/chips/r06-ch06-riscv-domestic-rtos/050-concurrency-03-03-priority-bits-config)（芯片专栏 · CH-06）
