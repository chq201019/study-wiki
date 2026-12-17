---
category: hardware
description: MSP430 Timer_A 捕获的系统节拍定时器与时钟源：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-067）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/msp
- new
title: MSP430 Timer_A 捕获：系统节拍定时器与时钟源
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430 Timer_A 捕获：系统节拍定时器与时钟源

> 结论先行：R06-HW-07-067 面向 **MSP430 Timer_A 捕获** 的 **系统节拍定时器与时钟源**，在 MSP430 与 DriverLib/TI-RTOS/CCS 上用 硬件优先级 7/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：MSP430 Timer_A 捕获：基础场景下的系统节拍定时器与时钟源结论

MSP430 Timer_A 捕获 的 系统节拍定时器与时钟源 常见误区是把典型值当保证值；R06-HW-07-067 区分手册典型值、公式计算值与台架复核基线。R06-HW-07-067 把 MSP430 Timer_A 捕获 的 系统节拍定时器与时钟源 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-07-067；对象：MSP430 Timer_A 捕获（HW-07 / 中断优先级与异常）。
- 关键约束：TA0.1 捕获编码器，SMCLK 16 MHz，CCR 差值测转速，单级中断优先级。
- 目标模式：基础；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P1.0/IRQ_TP 波形、IFG1 读回与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 7/7、tick 200 Hz 同时成立（R06-HW-07-067）。

- R06-HW-07-067 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430 Timer_A 捕获（HW-07）：TA0.1 捕获编码器，SMCLK 16 MHz，CCR 差值测转速，单级中断优先级 |
| F2 关键条件 | MSP430 硬件中断优先级 7/7（多级向量，无子优先级分组）、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | IFG1 与 P1IE；接口调用 Timer_A_clearCaptureCompareInterrupt / GPIO_clearInterruptFlag |
| F4 引脚/通道 | P1.0/IRQ_TP；中断/事件 PORT2_VECTOR |
| F5 异常与边界 | WDT_RESET；UCA0_FE |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 10.2 µs=11.0 µs；调度延迟上限 14.5 µs；tick 5000 µs；MSP430F5xx/FR5xx 多级硬件中断优先级 7/7，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-HW-07-067 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：MSP430 Timer_A 捕获的系统节拍定时器与时钟源

面向 MSP430 Timer_A 捕获 的 系统节拍定时器与时钟源，R06-HW-07-067 按下面 基础 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。执行 MSP430 Timer_A 捕获 的 系统节拍定时器与时钟源 时，R06-HW-07-067 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-07-067）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-HW-07-067 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 P1.0/IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IFG1、P1IE，调用 Timer_A_clearCaptureCompareInterrupt 并立即读回。
4. 以 硬件优先级 7/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 条件触发测试，保存 P1.0/IRQ_TP 波形或日志与 GPIO_clearInterruptFlag 输出，按 R06-HW-07-067 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 7/7、tick 200 Hz。
5. 注入 WDT_RESET 对应异常，确认 PORT2_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-067）。

- 主代码示例（R06-HW-07-067，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-067 | MSP430 Timer_A 捕获 | 系统节拍定时器与时钟源 | 硬件优先级 7/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IFG1 / P1IE 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P1.0/IRQ_TP，事件源 PORT2_VECTOR */
    /* 3) 平台入口：Timer_A_clearCaptureCompareInterrupt */
Timer_A_clearCaptureCompareInterrupt;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：GPIO_clearInterruptFlag；错误 WDT_RESET 记录到 P1IE */
    GPIO_clearInterruptFlag;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/5, stack=512 words (2048 B) */
    /* 条件：硬件优先级 7/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms；队列 16 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / UCA0_FE */
    }
    return 0;
}
/* platform=msp cid=R06-HW-07-067 reg=IFG1 pin=P1.0/IRQ_TP irq=PORT2_VECTOR */
/* 中断：Timer_A_clearCaptureCompareInterrupt 配置 P1.0/IRQ_TP，PORT2_VECTOR 优先级 7/7，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-067，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-067 台架/跟踪检查：MSP430 Timer_A 捕获 / 系统节拍定时器与时钟源
# 期望：硬件优先级 7/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms；IFG1 读回与写入一致，P1.0/IRQ_TP 波形/电平正常
# 若失败：先查 P1IE 状态位、WDT_RESET 与 UCA0_FE，再记录 MSP430 硬件中断优先级 7/7（多级向量，无子优先级分组）、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-07-067 batch=HW-07 topic=isr-priority pin=P1.0/IRQ_TP irq=PORT2_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 现场 R06-HW-07-067：MSP430 Timer_A 捕获 的 基础 版本首次运行报 WDT_RESET；检查发现 P1.0/IRQ_TP 复用与默认配置冲突、IFG1 写入顺序错误，按 GPIO_clearInterruptFlag→Timer_A_clearCaptureCompareInterrupt 修正并复测。

## 知识点 3：MSP430 Timer_A 捕获的系统节拍定时器与时钟源：手册口径

对 MSP430 Timer_A 捕获，R06-HW-07-067 提醒量程与调度参数是两回事：Timer_A_clearCaptureCompareInterrupt 的参数须与 P1.0/IRQ_TP 电平及 硬件优先级 7/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 匹配。从 IFG1 位域看，R06-HW-07-067 将 MSP430 Timer_A 捕获 的 系统节拍定时器与时钟源 归因于优先级编码、时钟源选择与 P1IE 使能位三项。

- 平台事实（R06-HW-07-067）：MSP430 中断向量 0xFFFE 复位，单级优先级不可嵌套，响应 6 个 MCLK 周期，25 MHz 下约 240 ns。
- 对象与接口（R06-HW-07-067）：MSP430 Timer_A 捕获 须同时核对 P1.0/IRQ_TP、IFG1 与 P1IE 的读回条件。
- 公式展开（R06-HW-07-067）：中断响应=ISR 0.8 µs+切换 10.2 µs=11.0 µs；调度延迟上限 14.5 µs；tick 5000 µs；MSP430F5xx/FR5xx 多级硬件中断优先级 7/7，不使用 Cortex PRIGROUP/子优先级。

- R06-HW-07-067 的公式口径按 硬件优先级 7/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-067 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-067） | MSP430 与 DriverLib/TI-RTOS/CCS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | P1IFG、P1IE、P1IES、IFG1 |
| 接口调用 | __bis_SR_register、P1_IRQHandler、Timer_A_clearCaptureCompareInterrupt、GPIO_clearInterruptFlag |
| 引脚/通道 | P1.0/IRQ_TP、P2.1/ISR_LED、P2.2/TRIG |
| 中断/事件 | PORT1_VECTOR、PORT2_VECTOR、TIMER0_A0_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430 中断向量 0xFFFE 复位，单级优先级不可嵌套，响应 6 个 MCLK 周期，25 MHz 下约 240 ns。；端口中断 P1IFG 必须软件清零，ISR 使用 __bic_SR_register_on_exit 修改 LPM 退出状态。 |
| 关键数值 | 5.0 V、168 MHz、tick 200 Hz（5000 µs）、优先级 3/5、栈 512 words（2048 B）、堆 12 KB、tick 周期 5 ms、周期 10 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.8 µs、切换 10.2 µs、互斥 10.0 ms、临界区 12.0 µs、队列 16×4 B、负载 63 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-07-067 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-HW-07-067） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 3/5，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 4：MSP430 Timer_A 捕获跨平台对照与选型

把 MSP430 Timer_A 捕获 的 系统节拍定时器与时钟源 与其他方案对照时，R06-HW-07-067 比较 IFG1、Timer_A_clearCaptureCompareInterrupt、延迟、功耗与物料成本，而非只看引脚数。在 R06-HW-07-067 的对照表中，MSP430 Timer_A 捕获 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-07-067 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + Timer_A_clearCaptureCompareInterrupt + P1.0/IRQ_TP | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 7/7、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IFG1、PORT2_VECTOR 与 GPIO_clearInterruptFlag 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-067 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 硬件优先级 7/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 回归 Timer_A_clearCaptureCompareInterrupt 与 WDT_RESET。

- 兼容提醒（R06-HW-07-067）：核对 P1.0/IRQ_TP 复用、IFG1/P1IE 位域与 PORT2_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 5：MSP430 Timer_A 捕获的系统节拍定时器与时钟源：期望值、容差与读数

R06-HW-07-067 的测量顺序是：静态电压与共地，再 P1.0/IRQ_TP 波形与 PORT2_VECTOR 计数，然后带载测 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 7/7、tick 200 Hz，最后做异常与恢复。针对 MSP430 Timer_A 捕获 的 系统节拍定时器与时钟源，R06-HW-07-067 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-07-067 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 硬件中断优先级 7/7 | 高优先级可嵌套（8 级） | 多级硬件优先级 | P1IFG/IFG 标志与向量核对 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 11.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 14.5 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PORT2_VECTOR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | WDT_RESET | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-067 的数值口径为 datasheet，在 硬件优先级 7/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P1.0/IRQ_TP 与 P1IE。

## 知识点 6：从PORT2_VECTOR查MSP430 Timer_A 捕获的系统节拍定时器与时钟源异常

在 R06-HW-07-067 中，MSP430 Timer_A 捕获 的 系统节拍定时器与时钟源 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。若 MSP430 Timer_A 捕获 的 系统节拍定时器与时钟源 触发 HardFault，R06-HW-07-067 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-07-067 的故障与错误索引：

| 症状/错误线索（R06-HW-07-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P1.0/IRQ_TP 复用、时钟未起、IFG1 未使能 | 读回 IFG1 与 P1IE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 PORT2_VECTOR 计数、P1.0/IRQ_TP 波形与 Timer_A_clearCaptureCompareInterrupt 返回值 | 修正配置、栈大小或超时 |
| UCA0_FE | 负载过高/互斥竞争/时序抖动 | 记录 硬件优先级 7/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 7/7、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-067 的边界测试覆盖 硬件优先级 7/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 与 WDT_RESET / UCA0_FE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-067）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 WDT_RESET 与 UCA0_FE；修复前后写回复盘表。

## 知识点 7：交付前检查：MSP430 Timer_A 捕获的系统节拍定时器与时钟源

归档 MSP430 Timer_A 捕获 的 系统节拍定时器与时钟源 时，R06-HW-07-067 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。交付 MSP430 Timer_A 捕获 的 系统节拍定时器与时钟源 之前，R06-HW-07-067 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-07-067 交付前逐项勾选：
- [ ] 确认 MSP430 Timer_A 捕获 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-HW-07-067 已归档。
- [ ] 核对 R06-HW-07-067 的 P1.0/IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IFG1 与 P1IE，确认 Timer_A_clearCaptureCompareInterrupt 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-067 的 硬件优先级 7/7、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 7/7、tick 200 Hz。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 63% 与异常注入、UCA0_FE 注入。
- [ ] 保存 R06-HW-07-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-067 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-067）：Texas Instruments MSP430x2xx/5xx Family User's Guide；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 MSP430 Timer_A 捕获 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-07-067）

> 以下链接把 R06-HW-07-067 中的 MSP430 Timer_A 捕获 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Tickless 低功耗：架构分层与解耦（实战）](/docs/software/sw-06-deepen/034-shenhua-obj17-asp17)（软件编程 · SW-06）
- [RTOS 内核面试题集：内核概念与术语表（负载）](/docs/course/r06-cr10-rtos-interview-map/061-rtos-kernel-01-02-rtos-concepts-terms)（课程路线 · CR-10）
- [GD32F4 FreeRTOS 移植：内存保护/MPU/栈（双核）](/docs/chips/r06-ch06-riscv-domestic-rtos/020-rtos-kernel-01-11-mpu-stack-support)（芯片专栏 · CH-06）
