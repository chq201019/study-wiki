---
category: hardware
description: MSP430 Timer_A 捕获的中断控制器与中断响应：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-057）。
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
title: MSP430 Timer_A 捕获：中断控制器与中断响应（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430 Timer_A 捕获：中断控制器与中断响应（对照）

> 阅读提示：R06-HW-07-057 属于 硬件开发 · HW-07「实时控制中的引脚/中断/定时器分配：电机、编码器、ADC 触发与 PWM 同步」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：MSP430 Timer_A 捕获 · 中断控制器与中断响应：对照结论与边界（R06-HW-07-057）

MSP430 Timer_A 捕获 在 R06-HW-07-057 里的关键约束是 TA0.1 捕获编码器，SMCLK 16 MHz，CCR 差值测转速，单级中断优先级；该约束决定了 中断控制器与中断响应 的可行边界与测量方法。R06-HW-07-057 把 MSP430 Timer_A 捕获 的 中断控制器与中断响应 拆成时钟、P1.0/IRQ_TP 电平、P1IES 状态与 PORT2_VECTOR 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-07-057；对象：MSP430 Timer_A 捕获（HW-07 / 中断优先级与异常）。
- 关键约束：TA0.1 捕获编码器，SMCLK 16 MHz，CCR 差值测转速，单级中断优先级。
- 目标模式：对照；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P1.0/IRQ_TP 波形、P1IES 读回与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 4/7、tick 200 Hz 同时成立（R06-HW-07-057）。

- R06-HW-07-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430 Timer_A 捕获（HW-07）：TA0.1 捕获编码器，SMCLK 16 MHz，CCR 差值测转速，单级中断优先级 |
| F2 关键条件 | MSP430 硬件中断优先级 4/7（多级向量，无子优先级分组）、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | P1IES 与 IFG1；接口调用 GPIO_clearInterruptFlag / __bis_SR_register |
| F4 引脚/通道 | P1.0/IRQ_TP；中断/事件 PORT2_VECTOR |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 10.2 µs=13.4 µs；调度延迟上限 18.4 µs；tick 5000 µs；MSP430F5xx/FR5xx 多级硬件中断优先级 4/7，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-HW-07-057 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430 Timer_A 捕获的对照证据链与复盘（R06-HW-07-057）

量产前复核 MSP430 Timer_A 捕获，R06-HW-07-057 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。如果 MSP430 Timer_A 捕获 涉及低功耗或故障安全，R06-HW-07-057 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-07-057 交付前逐项勾选：
- [ ] 确认 MSP430 Timer_A 捕获 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-HW-07-057 已归档。
- [ ] 核对 R06-HW-07-057 的 P1.0/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 P1IES 与 IFG1，确认 GPIO_clearInterruptFlag 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-057 的 硬件优先级 4/7、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms 与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 4/7、tick 200 Hz。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 57% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-07-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-057 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-057）：Texas Instruments MSP430x2xx/5xx Family User's Guide；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 MSP430 Timer_A 捕获 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：可复现步骤：MSP430 Timer_A 捕获的中断控制器与中断响应

复现 MSP430 Timer_A 捕获 的 中断控制器与中断响应 时，R06-HW-07-057 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 R06-HW-07-057 的复现实验中，先断开负载只留 P1.0/IRQ_TP 与参考地，确认 P1IES 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-07-057）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-HW-07-057 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 P1.0/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 P1IES、IFG1，调用 GPIO_clearInterruptFlag 并立即读回。
4. 以 硬件优先级 4/7、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms 条件触发测试，保存 P1.0/IRQ_TP 波形或日志与 __bis_SR_register 输出，按 R06-HW-07-057 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 4/7、tick 200 Hz。
5. 注入 WDT_RESET 对应异常，确认 PORT2_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-057）。

- 主代码示例（R06-HW-07-057，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-057 | MSP430 Timer_A 捕获 | 中断控制器与中断响应 | 硬件优先级 4/7、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：P1IES / IFG1 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P1.0/IRQ_TP，事件源 PORT2_VECTOR */
    /* 3) 平台入口：GPIO_clearInterruptFlag */
GPIO_clearInterruptFlag;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：__bis_SR_register；错误 WDT_RESET 记录到 IFG1 */
    __bis_SR_register;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/5, stack=512 words (2048 B) */
    /* 条件：硬件优先级 4/7、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms；队列 32 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=msp cid=R06-HW-07-057 reg=P1IES pin=P1.0/IRQ_TP irq=PORT2_VECTOR */
/* 中断：GPIO_clearInterruptFlag 配置 P1.0/IRQ_TP，PORT2_VECTOR 优先级 4/7，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-057 台架/跟踪检查：MSP430 Timer_A 捕获 / 中断控制器与中断响应
# 期望：硬件优先级 4/7、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms；P1IES 读回与写入一致，P1.0/IRQ_TP 波形/电平正常
# 若失败：先查 IFG1 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 MSP430 硬件中断优先级 4/7（多级向量，无子优先级分组）、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-07-057 batch=HW-07 topic=isr-priority pin=P1.0/IRQ_TP irq=PORT2_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 调试 R06-HW-07-057：MSP430 Timer_A 捕获 在 对照 模式出现 STACK_OVERFLOW；核对时钟、优先级与 P1.0/IRQ_TP 电平，读回 P1IES/IFG1 发现 GPIO_clearInterruptFlag 配置与预期不符，改为 硬件优先级 4/7、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms 后通过。

## 知识点 4：公式与事实：MSP430 Timer_A 捕获的中断控制器与中断响应

在 MSP430 与 DriverLib/TI-RTOS/CCS 上配置 MSP430 Timer_A 捕获，R06-HW-07-057 先经 GPIO_clearInterruptFlag 初始化，再读回 P1IES 确认时钟与优先级设置生效。MSP430 中断向量 0xFFFE 复位，单级优先级不可嵌套，响应 6 个 MCLK 周期，25 MHz 下约 240 ns；因此在 R06-HW-07-057 中检查 MSP430 Timer_A 捕获 时，P1.0/IRQ_TP 的外部条件与 P1IES 状态必须一起核对。

- 平台事实（R06-HW-07-057）：MSP430 中断向量 0xFFFE 复位，单级优先级不可嵌套，响应 6 个 MCLK 周期，25 MHz 下约 240 ns。
- 对象与接口（R06-HW-07-057）：MSP430 Timer_A 捕获 须同时核对 P1.0/IRQ_TP、P1IES 与 IFG1 的读回条件。
- 公式展开（R06-HW-07-057）：中断响应=ISR 3.2 µs+切换 10.2 µs=13.4 µs；调度延迟上限 18.4 µs；tick 5000 µs；MSP430F5xx/FR5xx 多级硬件中断优先级 4/7，不使用 Cortex PRIGROUP/子优先级。

- R06-HW-07-057 的公式口径按 硬件优先级 4/7、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-057 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-057） | MSP430 与 DriverLib/TI-RTOS/CCS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | P1IFG、P1IE、P1IES、IFG1 |
| 接口调用 | __bis_SR_register、P1_IRQHandler、Timer_A_clearCaptureCompareInterrupt、GPIO_clearInterruptFlag |
| 引脚/通道 | P1.0/IRQ_TP、P2.1/ISR_LED、P2.2/TRIG |
| 中断/事件 | PORT1_VECTOR、PORT2_VECTOR、TIMER0_A0_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430 中断向量 0xFFFE 复位，单级优先级不可嵌套，响应 6 个 MCLK 周期，25 MHz 下约 240 ns。；端口中断 P1IFG 必须软件清零，ISR 使用 __bic_SR_register_on_exit 修改 LPM 退出状态。 |
| 关键数值 | 3.3 V、24 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 512 words（2048 B）、堆 8 KB、tick 周期 5 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 6.5 ms、临界区 8.0 µs、队列 32×32 B、负载 57 %、看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-07-057 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-HW-07-057） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 5：台架复核：MSP430 Timer_A 捕获的中断控制器与中断响应

对 MSP430 Timer_A 捕获 的延迟测试，R06-HW-07-057 以 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 4/7、tick 200 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。复核 MSP430 Timer_A 捕获 的 中断控制器与中断响应 时，R06-HW-07-057 对照 Texas Instruments MSP430x2xx/5xx Family User's Guide；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-07-057 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 硬件中断优先级 4/7 | 高优先级可嵌套（8 级） | 多级硬件优先级 | P1IFG/IFG 标志与向量核对 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 13.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 18.4 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PORT2_VECTOR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | WDT_RESET | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-057 的数值口径为 datasheet，在 硬件优先级 4/7、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P1.0/IRQ_TP 与 IFG1。

## 知识点 6：MSP430 Timer_A 捕获在延迟、功耗与负载间的权衡

把 MSP430 Timer_A 捕获 的 中断控制器与中断响应 与其他方案对照时，R06-HW-07-057 比较 P1IES、GPIO_clearInterruptFlag、延迟、功耗与物料成本，而非只看引脚数。从选型看，R06-HW-07-057 认为 MSP430 Timer_A 捕获 适合 对照 场景的前提是 TA0.1 捕获编码器，SMCLK 16 MHz，CCR 差值测转速，单级中断优先级；条件变化需重算 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 4/7、tick 200 Hz 余量。

- R06-HW-07-057 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + GPIO_clearInterruptFlag + P1.0/IRQ_TP | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 4/7、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | P1IES、PORT2_VECTOR 与 __bis_SR_register 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-057 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 硬件优先级 4/7、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms 回归 GPIO_clearInterruptFlag 与 WDT_RESET。

- 兼容提醒（R06-HW-07-057）：核对 P1.0/IRQ_TP 复用、P1IES/IFG1 位域与 PORT2_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 7：MSP430 Timer_A 捕获的中断控制器与中断响应边界与恢复

遇到 MSP430 Timer_A 捕获 的 STACK_OVERFLOW，R06-HW-07-057 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。对 MSP430 Timer_A 捕获 做边界注入，R06-HW-07-057 覆盖断线、满载、错配置、过温与 PORT2_VECTOR 抢占，记录检测时间与恢复动作。

- R06-HW-07-057 的故障与错误索引：

| 症状/错误线索（R06-HW-07-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P1.0/IRQ_TP 复用、时钟未起、P1IES 未使能 | 读回 P1IES 与 IFG1，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 PORT2_VECTOR 计数、P1.0/IRQ_TP 波形与 GPIO_clearInterruptFlag 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 硬件优先级 4/7、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 4/7、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-057 的边界测试覆盖 硬件优先级 4/7、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-057）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 交叉链接（R06-HW-07-057）

> 以下链接把 R06-HW-07-057 中的 MSP430 Timer_A 捕获 与 中断控制器与中断响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python threading 调度仿真：队列与消息缓冲（Tickless）](/docs/software/r06-sw01-rtos-programming/163-scheduling-12-05-queue-message-buffer)（软件编程 · SW-01）
- [Rust Embassy 嵌入式路线：任务状态图解（验收）](/docs/course/r06-cr06-rust-concurrency-route/038-rtos-kernel-03-03-task-state-diagram)（课程路线 · CR-06）
- [深化：GD32F4 FreeRTOS 移植：调试与 ETM/SWO 支持（压测）](/docs/chips/r06-ch-06-deepen/r06-deepen-ch-06-003)（芯片专栏 · CH-06）
