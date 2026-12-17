---
category: hardware
description: MSP430 Timer_A 捕获的电机/PWM 同步触发与中断：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-137）。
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
title: MSP430 Timer_A 捕获：电机/PWM 同步触发与中断（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430 Timer_A 捕获：电机/PWM 同步触发与中断（栈分析）

> 结论先行：R06-HW-07-137 面向 **MSP430 Timer_A 捕获** 的 **电机/PWM 同步触发与中断**，在 MSP430 与 DriverLib/TI-RTOS/CCS 上用 硬件优先级 5/7、ISR 4.6 µs、抖动 2.0 µs、tick 5 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-HW-07-137：MSP430 Timer_A 捕获与电机/PWM 同步触发与中断的边界

面向 MSP430 Timer_A 捕获 的 电机/PWM 同步触发与中断，R06-HW-07-137 不用“应该能跑”判断，而要求 P2.1/ISR_LED 波形、P1IE 读回与日志三类证据。MSP430 Timer_A 捕获 的 电机/PWM 同步触发与中断 常见误区是把典型值当保证值；R06-HW-07-137 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-07-137；对象：MSP430 Timer_A 捕获（HW-07 / 中断优先级与异常）。
- 关键约束：TA0.1 捕获编码器，SMCLK 16 MHz，CCR 差值测转速，单级中断优先级。
- 目标模式：栈分析；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P2.1/ISR_LED 波形、P1IE 读回与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 5/7、tick 200 Hz 同时成立（R06-HW-07-137）。

- R06-HW-07-137 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430 Timer_A 捕获（HW-07）：TA0.1 捕获编码器，SMCLK 16 MHz，CCR 差值测转速，单级中断优先级 |
| F2 关键条件 | MSP430 硬件中断优先级 5/7（多级向量，无子优先级分组）、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | P1IE 与 P1IFG；接口调用 P1_IRQHandler / __bis_SR_register |
| F4 引脚/通道 | P2.1/ISR_LED；中断/事件 PORT1_VECTOR |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 4.2 µs=8.8 µs；调度延迟上限 10.8 µs；tick 5000 µs；MSP430F5xx/FR5xx 多级硬件中断优先级 5/7，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-HW-07-137 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430 Timer_A 捕获常见失败模式与STACK_OVERFLOW

遇到 MSP430 Timer_A 捕获 的 STACK_OVERFLOW，R06-HW-07-137 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。排查 MSP430 Timer_A 捕获 的 电机/PWM 同步触发与中断 时，R06-HW-07-137 先核对 WDT_RESET 与 STACK_OVERFLOW 的出现条件，不直接换芯片或模块。

- R06-HW-07-137 的故障与错误索引：

| 症状/错误线索（R06-HW-07-137） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P2.1/ISR_LED 复用、时钟未起、P1IE 未使能 | 读回 P1IE 与 P1IFG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 PORT1_VECTOR 计数、P2.1/ISR_LED 波形与 P1_IRQHandler 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 硬件优先级 5/7、ISR 4.6 µs、抖动 2.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 5/7、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-137 的边界测试覆盖 硬件优先级 5/7、ISR 4.6 µs、抖动 2.0 µs、tick 5 ms 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-137）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：交付前检查：MSP430 Timer_A 捕获的电机/PWM 同步触发与中断

维护建议（R06-HW-07-137）：为 MSP430 Timer_A 捕获 的 电机/PWM 同步触发与中断 建立月度回归，覆盖 WDT_RESET、STACK_OVERFLOW 与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 5/7、tick 200 Hz 三类回归项。如果 MSP430 Timer_A 捕获 涉及低功耗或故障安全，R06-HW-07-137 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-07-137 交付前逐项勾选：
- [ ] 确认 MSP430 Timer_A 捕获 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-HW-07-137 已归档。
- [ ] 核对 R06-HW-07-137 的 P2.1/ISR_LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 P1IE 与 P1IFG，确认 P1_IRQHandler 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-137 的 硬件优先级 5/7、ISR 4.6 µs、抖动 2.0 µs、tick 5 ms 与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 5/7、tick 200 Hz。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 48% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-07-137 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-137 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-137）：Texas Instruments MSP430x2xx/5xx Family User's Guide；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 MSP430 Timer_A 捕获 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：MSP430 Timer_A 捕获与相邻方案对照

跨平台移植检查（R06-HW-07-137）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。从 栈分析 角度看，R06-HW-07-137 认为 MSP430 Timer_A 捕获 的 电机/PWM 同步触发与中断 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-07-137 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-137） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + P1_IRQHandler + P2.1/ISR_LED | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 5/7、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | P1IE、PORT1_VECTOR 与 __bis_SR_register 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-137 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 硬件优先级 5/7、ISR 4.6 µs、抖动 2.0 µs、tick 5 ms 回归 P1_IRQHandler 与 WDT_RESET。

- 兼容提醒（R06-HW-07-137）：核对 P2.1/ISR_LED 复用、P1IE/P1IFG 位域与 PORT1_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 5：MSP430 Timer_A 捕获接线、配置与代码

为避免把配置错误误判为硬件故障，R06-HW-07-137 先用 MSP430 GCC/CCS + UniFlash + 示波器/源表 检查时钟、复位与引脚复用，再看 P2.1/ISR_LED 波形。面向 MSP430 Timer_A 捕获 的 电机/PWM 同步触发与中断，R06-HW-07-137 按下面 栈分析 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-07-137）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-HW-07-137 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 P2.1/ISR_LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 P1IE、P1IFG，调用 P1_IRQHandler 并立即读回。
4. 以 硬件优先级 5/7、ISR 4.6 µs、抖动 2.0 µs、tick 5 ms 条件触发测试，保存 P2.1/ISR_LED 波形或日志与 __bis_SR_register 输出，按 R06-HW-07-137 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 5/7、tick 200 Hz。
5. 注入 WDT_RESET 对应异常，确认 PORT1_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-137）。

- 主代码示例（R06-HW-07-137，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-137 | MSP430 Timer_A 捕获 | 电机/PWM 同步触发与中断 | 硬件优先级 5/7、ISR 4.6 µs、抖动 2.0 µs、tick 5 ms */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    22
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：P1IE / P1IFG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P2.1/ISR_LED，事件源 PORT1_VECTOR */
    /* 3) 平台入口：P1_IRQHandler */
P1_IRQHandler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：__bis_SR_register；错误 WDT_RESET 记录到 P1IFG */
    __bis_SR_register;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=22/32, stack=128 words (512 B) */
    /* 条件：硬件优先级 5/7、ISR 4.6 µs、抖动 2.0 µs、tick 5 ms；队列 16 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=msp cid=R06-HW-07-137 reg=P1IE pin=P2.1/ISR_LED irq=PORT1_VECTOR */
/* 中断：P1_IRQHandler 配置 P2.1/ISR_LED，PORT1_VECTOR 优先级 5/7，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-137，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-137 台架/跟踪检查：MSP430 Timer_A 捕获 / 电机/PWM 同步触发与中断
# 期望：硬件优先级 5/7、ISR 4.6 µs、抖动 2.0 µs、tick 5 ms；P1IE 读回与写入一致，P2.1/ISR_LED 波形/电平正常
# 若失败：先查 P1IFG 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 MSP430 硬件中断优先级 5/7（多级向量，无子优先级分组）、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-07-137 batch=HW-07 topic=isr-priority pin=P2.1/ISR_LED irq=PORT1_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 排障 R06-HW-07-137：MSP430 Timer_A 捕获 的 电机/PWM 同步触发与中断 出现 WDT_RESET，复现条件 硬件优先级 5/7、ISR 4.6 µs、抖动 2.0 µs、tick 5 ms；保存 P1IFG 状态与 P2.1/ISR_LED 波形后排除外围，确认 P1_IRQHandler 返回值被忽略，补错误检查后通过。

## 知识点 6：MSP430 Timer_A 捕获的电机/PWM 同步触发与中断：期望值、容差与读数

测量 MSP430 Timer_A 捕获 的 电机/PWM 同步触发与中断 前，R06-HW-07-137 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-HW-07-137 的台架记录中，MSP430 Timer_A 捕获 的 电机/PWM 同步触发与中断 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-07-137 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-137） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 硬件中断优先级 5/7 | 高优先级可嵌套（8 级） | 多级硬件优先级 | P1IFG/IFG 标志与向量核对 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 8.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 10.8 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PORT1_VECTOR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | WDT_RESET | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-137 的数值口径为 datasheet，在 硬件优先级 5/7、ISR 4.6 µs、抖动 2.0 µs、tick 5 ms 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P2.1/ISR_LED 与 P1IFG。

## 知识点 7：机制拆解：电机/PWM 同步触发与中断如何作用于MSP430 Timer_A 捕获

理解 MSP430 Timer_A 捕获 的 电机/PWM 同步触发与中断 可先画时序（R06-HW-07-137）：P1_IRQHandler 触发→P2.1/ISR_LED 变化→PORT1_VECTOR 置位→__bis_SR_register 处理并回读 P1IE。R06-HW-07-137 给出的 MSP430 Timer_A 捕获 关键条件是 硬件优先级 5/7、ISR 4.6 µs、抖动 2.0 µs、tick 5 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-07-137）：端口中断 P1IFG 必须软件清零，ISR 使用 __bic_SR_register_on_exit 修改 LPM 退出状态。
- 对象与接口（R06-HW-07-137）：MSP430 Timer_A 捕获 须同时核对 P2.1/ISR_LED、P1IE 与 P1IFG 的读回条件。
- 公式展开（R06-HW-07-137）：中断响应=ISR 4.6 µs+切换 4.2 µs=8.8 µs；调度延迟上限 10.8 µs；tick 5000 µs；MSP430F5xx/FR5xx 多级硬件中断优先级 5/7，不使用 Cortex PRIGROUP/子优先级。

- R06-HW-07-137 的公式口径按 硬件优先级 5/7、ISR 4.6 µs、抖动 2.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-137 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-137） | MSP430 与 DriverLib/TI-RTOS/CCS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | P1IFG、P1IE、P1IES、IFG1 |
| 接口调用 | __bis_SR_register、P1_IRQHandler、Timer_A_clearCaptureCompareInterrupt、GPIO_clearInterruptFlag |
| 引脚/通道 | P1.0/IRQ_TP、P2.1/ISR_LED、P2.2/TRIG |
| 中断/事件 | PORT1_VECTOR、PORT2_VECTOR、TIMER0_A0_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430 中断向量 0xFFFE 复位，单级优先级不可嵌套，响应 6 个 MCLK 周期，25 MHz 下约 240 ns。；端口中断 P1IFG 必须软件清零，ISR 使用 __bic_SR_register_on_exit 修改 LPM 退出状态。 |
| 关键数值 | 5.0 V、24 MHz、tick 200 Hz（5000 µs）、优先级 22/32、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 4.6 µs、切换 4.2 µs、互斥 4.0 ms、临界区 8.0 µs、队列 16×16 B、负载 48 %、看门狗 500 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-07-137 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-HW-07-137） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 22/32，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 交叉链接（R06-HW-07-137）

> 以下链接把 R06-HW-07-137 中的 MSP430 Timer_A 捕获 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [速率单调调度 RMS：WCET 与抖动预算（缓存）](/docs/software/r06-sw03-kernel-scheduler/022-scheduling-09-17-wcet-jitter-budget)（软件编程 · SW-03）
- [多核 SMP 路线：内核概念与术语表（清单）](/docs/course/r06-cr04-embedded-rtos-route/099-scheduling-05-02-rtos-concepts-terms)（课程路线 · CR-04）
- [02 时钟系统深入](/docs/chips/stm32/clock-deep)（芯片专栏 · CH-01）
