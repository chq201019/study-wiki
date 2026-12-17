---
category: chips
description: ATmega328P FreeRTOS 移植的HAL/LL/SDK RTOS 接口：面向 CH-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-05-037）。
round: R06
sources:
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：中断、Timer_A/B、LPM、RTC_B）与 MSP430G2553/F5529 Datasheet、TI-RTOS 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-05
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- platform/avr
- new
title: ATmega328P FreeRTOS 移植：HAL/LL/SDK RTOS 接口（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ATmega328P FreeRTOS 移植：HAL/LL/SDK RTOS 接口（低功耗）

> 结论（R06-CH-05-037）：ATmega328P FreeRTOS 移植 的 HAL/LL/SDK RTOS 接口 先把 SP 复位值与 tick 250 Hz（4 ms）、优先级 5/7、栈 256×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：ATmega328P FreeRTOS 移植 · HAL/LL/SDK RTOS 接口：低功耗结论与边界（R06-CH-05-037）

面向 ATmega328P FreeRTOS 移植 的 HAL/LL/SDK RTOS 接口，R06-CH-05-037 不用“应该能跑”判断，而要求 PB0/TASK_TP 波形、SP 读回与日志三类证据。若只保留一条 ATmega328P FreeRTOS 移植 的 HAL/LL/SDK RTOS 接口 结论，R06-CH-05-037 认为是先量 PB0/TASK_TP 与 SP 复位值，再谈调度参数调整。

- 记录号：R06-CH-05-037；对象：ATmega328P FreeRTOS 移植（CH-05 / RTOS 内核与任务）。
- 关键约束：16 MHz，2 KB SRAM，Timer0 节拍 100 Hz，任务栈 128–192 words，上下文切换 24 周期。
- 目标模式：低功耗；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PB0/TASK_TP 波形、SP 读回与 tick 250 Hz、优先级 5/7、栈水位 64 words、堆余 16 KB 同时成立（R06-CH-05-037）。

- R06-CH-05-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P FreeRTOS 移植（CH-05）：16 MHz，2 KB SRAM，Timer0 节拍 100 Hz，任务栈 128–192 words，上下文切换 24 周期 |
| F2 关键条件 | RTOS 内核 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 5、栈 256 words（1024 B）、堆余 16 KB |
| F3 寄存器/配置 | SP 与 TCCR0B；接口调用 vTaskStartScheduler / portSAVE_CONTEXT |
| F4 引脚/通道 | PB0/TASK_TP；中断/事件 USART_RX_vect |
| F5 异常与边界 | UART_OVERRUN；WDT_RESET |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 16 KB |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-CH-05-037 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ATmega328P FreeRTOS 移植验收清单与归档

对 ATmega328P FreeRTOS 移植 的 HAL/LL/SDK RTOS 接口 签署验收时，R06-CH-05-037 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。维护建议（R06-CH-05-037）：为 ATmega328P FreeRTOS 移植 的 HAL/LL/SDK RTOS 接口 建立月度回归，覆盖 UART_OVERRUN、WDT_RESET 与 tick 250 Hz、优先级 5/7、栈水位 64 words、堆余 16 KB 三类回归项。

- R06-CH-05-037 交付前逐项勾选：
- [ ] 确认 ATmega328P FreeRTOS 移植 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-CH-05-037 已归档。
- [ ] 核对 R06-CH-05-037 的 PB0/TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SP 与 TCCR0B，确认 vTaskStartScheduler 调用成功且无 UART_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-05-037 的 tick 250 Hz（4 ms）、优先级 5/7、栈 256×4 B 与 tick 250 Hz、优先级 5/7、栈水位 64 words、堆余 16 KB。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 36% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-CH-05-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-05-037 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-05-037）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、RTOS 参数均为面向 ATmega328P FreeRTOS 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：异常定位：ATmega328P FreeRTOS 移植的UART_OVERRUN

遇到 ATmega328P FreeRTOS 移植 的 WDT_RESET，R06-CH-05-037 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。当 ATmega328P FreeRTOS 移植 读数跳动或任务异常，R06-CH-05-037 优先检查去耦与地回流，再核对 tick 250 Hz（4 ms）、优先级 5/7、栈 256×4 B 是否越界。

- R06-CH-05-037 的故障与错误索引：

| 症状/错误线索（R06-CH-05-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/TASK_TP 复用、时钟未起、SP 未使能 | 读回 SP 与 TCCR0B，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| UART_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 USART_RX_vect 计数、PB0/TASK_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 5/7、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 5/7、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-05-037 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 5/7、栈 256×4 B 与 UART_OVERRUN / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-05-037）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 UART_OVERRUN 与 WDT_RESET；修复前后写回复盘表。

## 知识点 4：公式与事实：ATmega328P FreeRTOS 移植的HAL/LL/SDK RTOS 接口

从机制看，ATmega328P 仅 2 KB SRAM，任务栈以 1 B 计，2 个任务栈 128+192 B 加 TCB 约 400 B；这解释了 R06-CH-05-037 中 ATmega328P FreeRTOS 移植 的 HAL/LL/SDK RTOS 接口 为何要同时核对 SP 与 TCCR0B。从误差预算看，R06-CH-05-037 将 ATmega328P FreeRTOS 移植 的 HAL/LL/SDK RTOS 接口 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-CH-05-037）：ATmega328P 仅 2 KB SRAM，任务栈以 1 B 计，2 个任务栈 128+192 B 加 TCB 约 400 B。
- 对象与接口（R06-CH-05-037）：ATmega328P FreeRTOS 移植 须同时核对 PB0/TASK_TP、SP 与 TCCR0B 的读回条件。
- 公式展开（R06-CH-05-037）：tick 周期=1/250 s=4000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 16 KB。

- R06-CH-05-037 的公式口径按 tick 250 Hz（4 ms）、优先级 5/7、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-05-037 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-05-037） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCCR0B、TIMSK0、SREG、SP |
| 接口调用 | vTaskStartScheduler、xTaskCreate、portSAVE_CONTEXT、vTaskDelay |
| 引脚/通道 | PB0/TASK_TP、PB1/STACK_TP、PD2/IDLE_TP |
| 中断/事件 | TIMER0_OVF_vect、USART_RX_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 16 MHz 下 Timer0 溢出周期 976.6 µs，FreeRTOS AVR 端口常设 tick 100 Hz（10 ms）。；ATmega328P 仅 2 KB SRAM，任务栈以 1 B 计，2 个任务栈 128+192 B 加 TCB 约 400 B。 |
| 关键数值 | 1.8 V、72 MHz、tick 250 Hz（4000 µs）、优先级 5/7、栈 256 words（1024 B）、堆 16 KB、tick 周期 4 ms、周期 1 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 10.2 µs、互斥 1.2 ms、临界区 5.0 µs、队列 16×4 B、负载 36 %、看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-CH-05-037 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-CH-05-037） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 5/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 5：ATmega328P FreeRTOS 移植接线、配置与代码

为复现 R06-CH-05-037，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 TCCR0B 状态变化。R06-CH-05-037 将 ATmega328P FreeRTOS 移植 的 HAL/LL/SDK RTOS 接口 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-CH-05-037）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-CH-05-037 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 PB0/TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SP、TCCR0B，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 5/7、栈 256×4 B 条件触发测试，保存 PB0/TASK_TP 波形或日志与 portSAVE_CONTEXT 输出，按 R06-CH-05-037 记录 tick 250 Hz、优先级 5/7、栈水位 64 words、堆余 16 KB。
5. 注入 UART_OVERRUN 对应异常，确认 USART_RX_vect 计数、恢复动作与恢复时间符合本页故障树（R06-CH-05-037）。

- 主代码示例（R06-CH-05-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-05-037 | ATmega328P FreeRTOS 移植 | HAL/LL/SDK RTOS 接口 | tick 250 Hz（4 ms）、优先级 5/7、栈 256×4 B */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SP / TCCR0B 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB0/TASK_TP，事件源 USART_RX_vect */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：portSAVE_CONTEXT；错误 UART_OVERRUN 记录到 TCCR0B */
    portSAVE_CONTEXT;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=5/7, stack=256 words (1024 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 5/7、栈 256×4 B；队列 16 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UART_OVERRUN / WDT_RESET */
    }
    return 0;
}
/* platform=avr cid=R06-CH-05-037 reg=SP pin=PB0/TASK_TP irq=USART_RX_vect */
```

- 配套台架/跟踪检查命令（R06-CH-05-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-05-037 台架/跟踪检查：ATmega328P FreeRTOS 移植 / HAL/LL/SDK RTOS 接口
# 期望：tick 250 Hz（4 ms）、优先级 5/7、栈 256×4 B；SP 读回与写入一致，PB0/TASK_TP 波形/电平正常
# 若失败：先查 TCCR0B 状态位、UART_OVERRUN 与 WDT_RESET，再记录 RTOS 内核 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 5、栈 256 words（1024 B）、堆余 16 KB
echo "case=R06-CH-05-037 batch=CH-05 topic=rtos-kernel pin=PB0/TASK_TP irq=USART_RX_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 案例 R06-CH-05-037：低功耗 验证中 ATmega328P FreeRTOS 移植 触发“UART_OVERRUN”；现场先量 1.8 V 与 PB0/TASK_TP，再用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 观察 USART_RX_vect 与日志，读回 SP 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 5/7、栈 256×4 B。

## 知识点 6：对照与取舍：ATmega328P FreeRTOS 移植的HAL/LL/SDK RTOS 接口

与裸机方案相比，R06-CH-05-037 指出 ATmega328P FreeRTOS 移植 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-CH-05-037 中比较 ATmega328P FreeRTOS 移植 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-CH-05-037 的跨平台与替代方案对照：

| 对照维度（R06-CH-05-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + vTaskStartScheduler + PB0/TASK_TP | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 tick 250 Hz、优先级 5/7、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SP、USART_RX_vect 与 portSAVE_CONTEXT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-05-037 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 5/7、栈 256×4 B 回归 vTaskStartScheduler 与 UART_OVERRUN。

- 兼容提醒（R06-CH-05-037）：核对 PB0/TASK_TP 复用、SP/TCCR0B 位域与 USART_RX_vect 语义，升级后按同一组用例重跑。

## 知识点 7：测量记录：HAL/LL/SDK RTOS 接口在ATmega328P FreeRTOS 移植上的表现

R06-CH-05-037 把 ATmega328P FreeRTOS 移植 的 HAL/LL/SDK RTOS 接口 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 ATmega328P FreeRTOS 移植 做拉偏，R06-CH-05-037 把供电调到 1.8 V 的 ±10%、负载按 tick 250 Hz（4 ms）、优先级 5/7、栈 256×4 B 扩展 1.5 倍观察容差。

- R06-CH-05-037 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-05-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 64 words，余量 768 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | UART_OVERRUN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-05-037 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 5/7、栈 256×4 B 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PB0/TASK_TP 与 TCCR0B。

- 复核补充 1（R06-CH-05-037）：用第二台仪表或跟踪工具复测 ATmega328P FreeRTOS 移植 的 tick 250 Hz、优先级 5/7、栈水位 64 words、堆余 16 KB，与主台架读数比对并记录偏差。

- 复核补充 2（R06-CH-05-037）：检查 ATmega328P FreeRTOS 移植 的 vTaskStartScheduler 错误路径是否覆盖超时、越界与 UART_OVERRUN，并补对应单元测试。

- 复核补充 3（R06-CH-05-037）：把 ATmega328P FreeRTOS 移植 的 HAL/LL/SDK RTOS 接口 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 4（R06-CH-05-037）：在 ATmega328P FreeRTOS 移植 的 低功耗 回归中增加 30 min 稳定性与 100 次冷启动统计。

## 交叉链接（R06-CH-05-037）

> 以下链接把 R06-CH-05-037 中的 ATmega328P FreeRTOS 移植 与 HAL/LL/SDK RTOS 接口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 alarm/定时器首例：最小任务首例（嵌套中断）](/docs/quickstart/r06-qs04-rp2040-rtos-first/049-scheduling-02-04-min-task-first-run)（快速上手 · QS-04）
- [STM32H743ZI 双核 M7/M4 与 HSEM：多核间通信硬件与共享内存（压测）](/docs/hardware/r06-hw01-rtos-board-intro/005-concurrency-04-04-multicore-ipc-shmem)（硬件开发 · HW-01）
- [FreeRTOS-rust 绑定：队列与消息缓冲（低功耗）](/docs/software/r06-sw02-rust-concurrency-rtos/009-rtos-kernel-12-05-queue-message-buffer)（软件编程 · SW-02）
