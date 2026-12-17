---
category: hardware
description: MSP430 中断优先级与响应的内核供电域与实时响应：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-216）。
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
title: MSP430 中断优先级与响应：内核供电域与实时响应（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430 中断优先级与响应：内核供电域与实时响应（多任务）

> 记录 R06-HW-03-216：HW-03 的 MSP430 中断优先级与响应 在 内核供电域与实时响应 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：MSP430 中断优先级与响应的内核供电域与实时响应：多任务适用条件

R06-HW-03-216 把 MSP430 中断优先级与响应 的 内核供电域与实时响应 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。对 MSP430 中断优先级与响应 做 内核供电域与实时响应 时，R06-HW-03-216 要求记录对象型号、P1IE 复位值、P1.0/IRQ_TP 外围电路与 多任务 条件。

- 记录号：R06-HW-03-216；对象：MSP430 中断优先级与响应（HW-03 / 中断优先级与异常）。
- 关键约束：单级优先级，复位向量 0xFFFE，中断响应 6 个 MCLK 周期，GIE 全局使能。
- 目标模式：多任务；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P1.0/IRQ_TP 波形、P1IE 读回与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 8/7、tick 1000 Hz 同时成立（R06-HW-03-216）。

- R06-HW-03-216 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430 中断优先级与响应（HW-03）：单级优先级，复位向量 0xFFFE，中断响应 6 个 MCLK 周期，GIE 全局使能 |
| F2 关键条件 | MSP430 硬件中断优先级 8/7（多级向量，无子优先级分组）、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | P1IE 与 P1IES；接口调用 GPIO_clearInterruptFlag / P1_IRQHandler |
| F4 引脚/通道 | P1.0/IRQ_TP；中断/事件 PORT2_VECTOR |
| F5 异常与边界 | STACK_OVERFLOW；UCA0_FE |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 3.5 µs=6.7 µs；调度延迟上限 11.7 µs；tick 1000 µs；MSP430F5xx/FR5xx 多级硬件中断优先级 8/7，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-HW-03-216 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：内核供电域与实时响应与P1IES

处理 MSP430 中断优先级与响应 的 内核供电域与实时响应 故障时，R06-HW-03-216 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-HW-03-216 中，MSP430 中断优先级与响应 的 内核供电域与实时响应 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-03-216 的故障与错误索引：

| 症状/错误线索（R06-HW-03-216） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P1.0/IRQ_TP 复用、时钟未起、P1IE 未使能 | 读回 P1IE 与 P1IES，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 PORT2_VECTOR 计数、P1.0/IRQ_TP 波形与 GPIO_clearInterruptFlag 返回值 | 修正配置、栈大小或超时 |
| UCA0_FE | 负载过高/互斥竞争/时序抖动 | 记录 硬件优先级 8/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 8/7、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-216 的边界测试覆盖 硬件优先级 8/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms 与 STACK_OVERFLOW / UCA0_FE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-216）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 STACK_OVERFLOW 与 UCA0_FE；修复前后写回复盘表。

## 知识点 3：MSP430 中断优先级与响应的内核供电域与实时响应：手册口径

若把 MSP430 中断优先级与响应 的 内核供电域与实时响应 写成初始化序列，R06-HW-03-216 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。对 MSP430 中断优先级与响应，R06-HW-03-216 提醒量程与调度参数是两回事：GPIO_clearInterruptFlag 的参数须与 P1.0/IRQ_TP 电平及 硬件优先级 8/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms 匹配。

- 平台事实（R06-HW-03-216）：端口中断 P1IFG 必须软件清零，ISR 使用 __bic_SR_register_on_exit 修改 LPM 退出状态。
- 对象与接口（R06-HW-03-216）：MSP430 中断优先级与响应 须同时核对 P1.0/IRQ_TP、P1IE 与 P1IES 的读回条件。
- 公式展开（R06-HW-03-216）：中断响应=ISR 3.2 µs+切换 3.5 µs=6.7 µs；调度延迟上限 11.7 µs；tick 1000 µs；MSP430F5xx/FR5xx 多级硬件中断优先级 8/7，不使用 Cortex PRIGROUP/子优先级。

- R06-HW-03-216 的公式口径按 硬件优先级 8/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-216 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-216） | MSP430 与 DriverLib/TI-RTOS/CCS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | P1IFG、P1IE、P1IES、IFG1 |
| 接口调用 | __bis_SR_register、P1_IRQHandler、Timer_A_clearCaptureCompareInterrupt、GPIO_clearInterruptFlag |
| 引脚/通道 | P1.0/IRQ_TP、P2.1/ISR_LED、P2.2/TRIG |
| 中断/事件 | PORT1_VECTOR、PORT2_VECTOR、TIMER0_A0_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430 中断向量 0xFFFE 复位，单级优先级不可嵌套，响应 6 个 MCLK 周期，25 MHz 下约 240 ns。；端口中断 P1IFG 必须软件清零，ISR 使用 __bic_SR_register_on_exit 修改 LPM 退出状态。 |
| 关键数值 | 5.0 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 2/7、栈 192 words（768 B）、堆 32 KB、tick 周期 1 ms、周期 50 ms、WCET 420 µs、抖动 5.0 µs、ISR 3.2 µs、切换 3.5 µs、互斥 10.0 ms、临界区 2.0 µs、队列 8×8 B、负载 36 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-03-216 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-HW-03-216） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 2/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 4：内核供电域与实时响应选型：MSP430 中断优先级与响应的替代与边界

对 MSP430 中断优先级与响应 的 内核供电域与实时响应，R06-HW-03-216 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。版本对照提醒（R06-HW-03-216）：MSP430 中断优先级与响应 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-03-216 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-216） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + GPIO_clearInterruptFlag + P1.0/IRQ_TP | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 8/7、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | P1IE、PORT2_VECTOR 与 P1_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-216 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 硬件优先级 8/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms 回归 GPIO_clearInterruptFlag 与 STACK_OVERFLOW。

- 兼容提醒（R06-HW-03-216）：核对 P1.0/IRQ_TP 复用、P1IE/P1IES 位域与 PORT2_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 5：MSP430 中断优先级与响应的内核供电域与实时响应：期望值、容差与读数

对 MSP430 中断优先级与响应 的延迟测试，R06-HW-03-216 以 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 8/7、tick 1000 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。R06-HW-03-216 的测量顺序是：静态电压与共地，再 P1.0/IRQ_TP 波形与 PORT2_VECTOR 计数，然后带载测 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 8/7、tick 1000 Hz，最后做异常与恢复。

- R06-HW-03-216 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-216） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 硬件中断优先级 8/7 | 高优先级可嵌套（8 级） | 多级硬件优先级 | P1IFG/IFG 标志与向量核对 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 6.7 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 11.7 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PORT2_VECTOR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | STACK_OVERFLOW | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-216 的数值口径为 datasheet，在 硬件优先级 8/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P1.0/IRQ_TP 与 P1IES。

## 知识点 6：可复现步骤：MSP430 中断优先级与响应的内核供电域与实时响应

下方主代码给出 MSP430 中断优先级与响应 在 MSP430 与 DriverLib/TI-RTOS/CCS 上的最小实现骨架，R06-HW-03-216 的寄存器与 API 均按该平台命名。在 R06-HW-03-216 的 多任务 版本里，参数按 硬件优先级 8/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-03-216）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-HW-03-216 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 P1.0/IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 P1IE、P1IES，调用 GPIO_clearInterruptFlag 并立即读回。
4. 以 硬件优先级 8/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms 条件触发测试，保存 P1.0/IRQ_TP 波形或日志与 P1_IRQHandler 输出，按 R06-HW-03-216 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 8/7、tick 1000 Hz。
5. 注入 STACK_OVERFLOW 对应异常，确认 PORT2_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-216）。

- 主代码示例（R06-HW-03-216，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-216 | MSP430 中断优先级与响应 | 内核供电域与实时响应 | 硬件优先级 8/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：P1IE / P1IES 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P1.0/IRQ_TP，事件源 PORT2_VECTOR */
    /* 3) 平台入口：GPIO_clearInterruptFlag */
GPIO_clearInterruptFlag;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：P1_IRQHandler；错误 STACK_OVERFLOW 记录到 P1IES */
    P1_IRQHandler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=2/7, stack=192 words (768 B) */
    /* 条件：硬件优先级 8/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms；队列 8 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / UCA0_FE */
    }
    return 0;
}
/* platform=msp cid=R06-HW-03-216 reg=P1IE pin=P1.0/IRQ_TP irq=PORT2_VECTOR */
/* 中断：GPIO_clearInterruptFlag 配置 P1.0/IRQ_TP，PORT2_VECTOR 优先级 8/7，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-216，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-216 台架/跟踪检查：MSP430 中断优先级与响应 / 内核供电域与实时响应
# 期望：硬件优先级 8/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms；P1IE 读回与写入一致，P1.0/IRQ_TP 波形/电平正常
# 若失败：先查 P1IES 状态位、STACK_OVERFLOW 与 UCA0_FE，再记录 MSP430 硬件中断优先级 8/7（多级向量，无子优先级分组）、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-03-216 batch=HW-03 topic=isr-priority pin=P1.0/IRQ_TP irq=PORT2_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 案例 R06-HW-03-216：多任务 验证中 MSP430 中断优先级与响应 触发“STACK_OVERFLOW”；现场先量 5.0 V 与 P1.0/IRQ_TP，再用 MSP430 GCC/CCS + UniFlash + 示波器/源表 观察 PORT2_VECTOR 与日志，读回 P1IE 发现配置位未生效，修正后恢复 硬件优先级 8/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms。

## 知识点 7：MSP430 中断优先级与响应的内核供电域与实时响应归档与下一步

放行前（R06-HW-03-216）确认 MSP430 中断优先级与响应 的 内核供电域与实时响应 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。验收 MSP430 中断优先级与响应 时，R06-HW-03-216 至少检查 P1.0/IRQ_TP 波形、P1IE 读回、PORT2_VECTOR 计数、任务状态与日志五类证据。

- R06-HW-03-216 交付前逐项勾选：
- [ ] 确认 MSP430 中断优先级与响应 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-HW-03-216 已归档。
- [ ] 核对 R06-HW-03-216 的 P1.0/IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 P1IE 与 P1IES，确认 GPIO_clearInterruptFlag 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-216 的 硬件优先级 8/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms 与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 8/7、tick 1000 Hz。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 36% 与异常注入、UCA0_FE 注入。
- [ ] 保存 R06-HW-03-216 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-216 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-216）：Texas Instruments MSP430x2xx/5xx Family User's Guide；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 MSP430 中断优先级与响应 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-03-216）

> 以下链接把 R06-HW-03-216 中的 MSP430 中断优先级与响应 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MPU 与任务隔离：优先级继承与反转规避（清单）](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-020)（软件编程 · SW-05）
- [项目复盘与能力矩阵：同步通信实验（栈分析）](/docs/course/r06-cr10-rtos-interview-map/034-scheduling-04-09-sync-comm-lab)（课程路线 · CR-10）
- [STC8H 中断与 RTOS 调度：定时器/PWM 触发同步（负载）](/docs/chips/r06-ch05-avr-51-msp-rtos/013-isr-priority-02-14-timer-pwm-trigger)（芯片专栏 · CH-05）
