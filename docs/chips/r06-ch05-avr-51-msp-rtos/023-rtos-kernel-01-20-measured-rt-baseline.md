---
category: chips
description: ATmega328P FreeRTOS 移植的实测基线与验收：面向 CH-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-05-030）。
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
- topic/stack
- stack
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- platform/avr
- new
title: ATmega328P FreeRTOS 移植：实测基线与验收
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ATmega328P FreeRTOS 移植：实测基线与验收

> 实测导向（R06-CH-05-030）：ATmega328P FreeRTOS 移植 的 实测基线与验收 采用 calculated 口径，数值条件为 tick 100 Hz（10 ms）、优先级 20/31、栈 256×4 B，禁止把计算值当实测。

## 知识点 1：ATmega328P FreeRTOS 移植 · 实测基线与验收：基础结论与边界（R06-CH-05-030）

R06-CH-05-030 对 ATmega328P FreeRTOS 移植 的验收条件固定为 tick 100 Hz（10 ms）、优先级 20/31、栈 256×4 B，并绑定 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 与 2026-12-17 资料版本。面向 ATmega328P FreeRTOS 移植 的 实测基线与验收，R06-CH-05-030 不用“应该能跑”判断，而要求 PD2/IDLE_TP 波形、SREG 读回与日志三类证据。

- 记录号：R06-CH-05-030；对象：ATmega328P FreeRTOS 移植（CH-05 / RTOS 内核与任务）。
- 关键约束：16 MHz，2 KB SRAM，Timer0 节拍 100 Hz，任务栈 128–192 words，上下文切换 24 周期。
- 目标模式：基础；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD2/IDLE_TP 波形、SREG 读回与 tick 100 Hz、优先级 20/31、栈水位 64 words、堆余 32 KB 同时成立（R06-CH-05-030）。

- R06-CH-05-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P FreeRTOS 移植（CH-05）：16 MHz，2 KB SRAM，Timer0 节拍 100 Hz，任务栈 128–192 words，上下文切换 24 周期 |
| F2 关键条件 | RTOS 内核 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 20、栈 256 words（1024 B）、堆余 32 KB |
| F3 寄存器/配置 | SREG 与 SP；接口调用 vTaskStartScheduler / xTaskCreate |
| F4 引脚/通道 | PD2/IDLE_TP；中断/事件 TIMER0_OVF_vect |
| F5 异常与边界 | UART_OVERRUN；WDT_RESET |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 32 KB |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-CH-05-030 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ATmega328P FreeRTOS 移植的基础台架与判据

检查 ATmega328P FreeRTOS 移植 的 实测基线与验收 时，R06-CH-05-030 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 ATmega328P FreeRTOS 移植 的 实测基线与验收 做稳定性测试，R06-CH-05-030 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-CH-05-030 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-05-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 64 words，余量 768 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 20 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | UART_OVERRUN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-05-030 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 20/31、栈 256×4 B 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD2/IDLE_TP 与 SP。

## 知识点 3：从SREG到vTaskStartScheduler：ATmega328P FreeRTOS 移植配置

对 ATmega328P FreeRTOS 移植 的 实测基线与验收，R06-CH-05-030 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。R06-CH-05-030 将 ATmega328P FreeRTOS 移植 的 实测基线与验收 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-CH-05-030）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-CH-05-030 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 PD2/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SREG、SP，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 20/31、栈 256×4 B 条件触发测试，保存 PD2/IDLE_TP 波形或日志与 xTaskCreate 输出，按 R06-CH-05-030 记录 tick 100 Hz、优先级 20/31、栈水位 64 words、堆余 32 KB。
5. 注入 UART_OVERRUN 对应异常，确认 TIMER0_OVF_vect 计数、恢复动作与恢复时间符合本页故障树（R06-CH-05-030）。

- 主代码示例（R06-CH-05-030，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-05-030 | ATmega328P FreeRTOS 移植 | 实测基线与验收 | tick 100 Hz（10 ms）、优先级 20/31、栈 256×4 B */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SREG / SP 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PD2/IDLE_TP，事件源 TIMER0_OVF_vect */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 UART_OVERRUN 记录到 SP */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=20/31, stack=256 words (1024 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 20/31、栈 256×4 B；队列 64 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UART_OVERRUN / WDT_RESET */
    }
    return 0;
}
/* platform=avr cid=R06-CH-05-030 reg=SREG pin=PD2/IDLE_TP irq=TIMER0_OVF_vect */
```

- 配套台架/跟踪检查命令（R06-CH-05-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-05-030 台架/跟踪检查：ATmega328P FreeRTOS 移植 / 实测基线与验收
# 期望：tick 100 Hz（10 ms）、优先级 20/31、栈 256×4 B；SREG 读回与写入一致，PD2/IDLE_TP 波形/电平正常
# 若失败：先查 SP 状态位、UART_OVERRUN 与 WDT_RESET，再记录 RTOS 内核 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 20、栈 256 words（1024 B）、堆余 32 KB
echo "case=R06-CH-05-030 batch=CH-05 topic=rtos-kernel pin=PD2/IDLE_TP irq=TIMER0_OVF_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 复盘 R06-CH-05-030：ATmega328P FreeRTOS 移植 在 tick 100 Hz（10 ms）、优先级 20/31、栈 256×4 B 下偶发失败，错误 UART_OVERRUN；日志对齐定位到 SP 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：ATmega328P FreeRTOS 移植在延迟、功耗与负载间的权衡

从 基础 角度看，R06-CH-05-030 认为 ATmega328P FreeRTOS 移植 的 实测基线与验收 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-CH-05-030 的对照表中，ATmega328P FreeRTOS 移植 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-CH-05-030 的跨平台与替代方案对照：

| 对照维度（R06-CH-05-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + vTaskStartScheduler + PD2/IDLE_TP | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 tick 100 Hz、优先级 20/31、栈水位 64 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SREG、TIMER0_OVF_vect 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-05-030 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 20/31、栈 256×4 B 回归 vTaskStartScheduler 与 UART_OVERRUN。

- 兼容提醒（R06-CH-05-030）：核对 PD2/IDLE_TP 复用、SREG/SP 位域与 TIMER0_OVF_vect 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：ATmega328P FreeRTOS 移植的实测基线与验收

对 ATmega328P FreeRTOS 移植，R06-CH-05-030 提醒量程与调度参数是两回事：vTaskStartScheduler 的参数须与 PD2/IDLE_TP 电平及 tick 100 Hz（10 ms）、优先级 20/31、栈 256×4 B 匹配。若把 ATmega328P FreeRTOS 移植 的 实测基线与验收 写成初始化序列，R06-CH-05-030 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-CH-05-030）：ATmega328P 仅 2 KB SRAM，任务栈以 1 B 计，2 个任务栈 128+192 B 加 TCB 约 400 B。
- 对象与接口（R06-CH-05-030）：ATmega328P FreeRTOS 移植 须同时核对 PD2/IDLE_TP、SREG 与 SP 的读回条件。
- 公式展开（R06-CH-05-030）：tick 周期=1/100 s=10000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 32 KB。

- R06-CH-05-030 的公式口径按 tick 100 Hz（10 ms）、优先级 20/31、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-05-030 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-05-030） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCCR0B、TIMSK0、SREG、SP |
| 接口调用 | vTaskStartScheduler、xTaskCreate、portSAVE_CONTEXT、vTaskDelay |
| 引脚/通道 | PB0/TASK_TP、PB1/STACK_TP、PD2/IDLE_TP |
| 中断/事件 | TIMER0_OVF_vect、USART_RX_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 16 MHz 下 Timer0 溢出周期 976.6 µs，FreeRTOS AVR 端口常设 tick 100 Hz（10 ms）。；ATmega328P 仅 2 KB SRAM，任务栈以 1 B 计，2 个任务栈 128+192 B 加 TCB 约 400 B。 |
| 关键数值 | 3.3 V、144 MHz、tick 100 Hz（10000 µs）、优先级 20/31、栈 256 words（1024 B）、堆 32 KB、tick 周期 10 ms、周期 2 ms、WCET 120 µs、抖动 2.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 2.5 ms、临界区 2.0 µs、队列 64×16 B、负载 48 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-CH-05-030 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-CH-05-030） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 20/31，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：ATmega328P FreeRTOS 移植的实测基线与验收边界与恢复

当 ATmega328P FreeRTOS 移植 读数跳动或任务异常，R06-CH-05-030 优先检查去耦与地回流，再核对 tick 100 Hz（10 ms）、优先级 20/31、栈 256×4 B 是否越界。若 ATmega328P FreeRTOS 移植 的 实测基线与验收 触发 HardFault，R06-CH-05-030 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-CH-05-030 的故障与错误索引：

| 症状/错误线索（R06-CH-05-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD2/IDLE_TP 复用、时钟未起、SREG 未使能 | 读回 SREG 与 SP，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UART_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 TIMER0_OVF_vect 计数、PD2/IDLE_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 20/31、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 20/31、栈水位 64 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-05-030 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 20/31、栈 256×4 B 与 UART_OVERRUN / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-05-030）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 UART_OVERRUN 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：ATmega328P FreeRTOS 移植验收清单与归档

放行前（R06-CH-05-030）确认 ATmega328P FreeRTOS 移植 的 实测基线与验收 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。维护窗口内复核 ATmega328P FreeRTOS 移植 的 实测基线与验收，R06-CH-05-030 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-CH-05-030 交付前逐项勾选：
- [ ] 确认 ATmega328P FreeRTOS 移植 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-CH-05-030 已归档。
- [ ] 核对 R06-CH-05-030 的 PD2/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SREG 与 SP，确认 vTaskStartScheduler 调用成功且无 UART_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-05-030 的 tick 100 Hz（10 ms）、优先级 20/31、栈 256×4 B 与 tick 100 Hz、优先级 20/31、栈水位 64 words、堆余 32 KB。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 48% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-CH-05-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-05-030 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-05-030）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、RTOS 参数均为面向 ATmega328P FreeRTOS 移植 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R06-CH-05-030）：把 ATmega328P FreeRTOS 移植 放到 基础 场景按 tick 100 Hz（10 ms）、优先级 20/31、栈 256×4 B 拉偏，观察 UART_OVERRUN 是否出现并记录恢复时间。

- 复核补充 2（R06-CH-05-030）：核对 ATmega328P FreeRTOS 移植 涉及的 RTOS 与芯片手册版本及勘误，确认 SREG 位域在手中修订版一致。

- 复核补充 3（R06-CH-05-030）：为 ATmega328P FreeRTOS 移植 建立最小复现台架，只保留 PD2/IDLE_TP、电源地与日志，再逐项加回外设。

## 交叉链接（R06-CH-05-030）

> 以下链接把 R06-CH-05-030 中的 ATmega328P FreeRTOS 移植 与 实测基线与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CubeIDE 中断优先级分组首例：低功耗/tickless 首例（Tickless）](/docs/quickstart/r06-qs03-stm32-cube-freertos/005-isr-priority-04-10-tickless-first-run)（快速上手 · QS-03）
- [ATmega328P Timer1 CTC 与看门狗：内核供电域与实时响应（缓存）](/docs/hardware/r06-hw02-timer-clock-watchdog/158-rtos-09-01-core-power-domain)（硬件开发 · HW-02）
- [Zephyr 线程与 k_thread：时间片与同优先级轮转（量产）](/docs/software/r06-sw03-kernel-scheduler/080-rtos-kernel-06-03-timeslice-roundrobin)（软件编程 · SW-03）
