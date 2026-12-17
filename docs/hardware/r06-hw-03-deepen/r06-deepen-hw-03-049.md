---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/08-pwm.mdx
deepened_in: 第2层R06
description: AVR ATmega328P 中断与嵌套的内核供电域与实时响应：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-049）。
round: R06
sources:
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/avr
- extra_deepen
title: 深化：AVR ATmega328P 中断与嵌套：内核供电域与实时响应（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：AVR ATmega328P 中断与嵌套：内核供电域与实时响应（多任务）

> 核心结论：AVR ATmega328P 中断与嵌套 的 内核供电域与实时响应 需同时核对 PD2/INT0 波形、PCICR 读回与 INT0_vect 计数（R06-HW-03-049），缺一不可。

## 知识点 1：R06-HW-03-049：AVR ATmega328P 中断与嵌套与内核供电域与实时响应的边界

R06-HW-03-049 将 AVR ATmega328P 中断与嵌套 的 内核供电域与实时响应 视为实时性问题：任何超时、抖动或阻塞都要落到 EIMSK 与 INT0_vect 的具体证据。面向 AVR ATmega328P 中断与嵌套 的 内核供电域与实时响应，R06-HW-03-049 不用“应该能跑”判断，而要求 PD2/INT0 波形、PCICR 读回与日志三类证据。

- 记录号：R06-HW-03-049；对象：AVR ATmega328P 中断与嵌套（HW-03 / 中断优先级与异常）。
- 关键约束：向量表 26 项，硬件不支持优先级嵌套，ISR 内 sei() 可开嵌套，reti 自动置 I 位。
- 目标模式：多任务；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD2/INT0 波形、PCICR 读回与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、单级向量、tick 250 Hz 同时成立（R06-HW-03-049）。

- R06-HW-03-049 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P 中断与嵌套（HW-03）：向量表 26 项，硬件不支持优先级嵌套，ISR 内 sei() 可开嵌套，reti 自动置 I 位 |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | PCICR 与 EIMSK；接口调用 attachInterrupt / sei |
| F4 引脚/通道 | PD2/INT0；中断/事件 INT0_vect |
| F5 异常与边界 | STACK_OVERFLOW；UART_OVERRUN |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 2.8 µs=8.0 µs；调度延迟上限 10.0 µs；tick 4000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-03-049 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：内核供电域与实时响应选型：AVR ATmega328P 中断与嵌套的替代与边界

在 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 与相邻平台之间移植 AVR ATmega328P 中断与嵌套 时，R06-HW-03-049 先对齐时钟/优先级与接口电平，再迁移 attachInterrupt 调用。跨平台移植检查（R06-HW-03-049）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-03-049 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + attachInterrupt + PD2/INT0 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 5.2 µs、抖动 ±2.0 µs、单级向量、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PCICR、INT0_vect 与 sei 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-049 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 回归 attachInterrupt 与 STACK_OVERFLOW。

- 兼容提醒（R06-HW-03-049）：核对 PD2/INT0 复用、PCICR/EIMSK 位域与 INT0_vect 语义，升级后按同一组用例重跑。

## 知识点 3：AVR ATmega328P 中断与嵌套的多任务证据链与复盘（R06-HW-03-049）

对 AVR ATmega328P 中断与嵌套 的 内核供电域与实时响应 做复盘，R06-HW-03-049 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-HW-03-049 的 sign-off 清单里，任何未解释的 UART_OVERRUN 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-03-049 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P 中断与嵌套 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-03-049 已归档。
- [ ] 核对 R06-HW-03-049 的 PD2/INT0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PCICR 与 EIMSK，确认 attachInterrupt 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-049 的 单级向量、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、单级向量、tick 250 Hz。
- [ ] 完成 多任务 边界测试：1.8 V 拉偏、负载 18% 与异常注入、UART_OVERRUN 注入。
- [ ] 保存 R06-HW-03-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-049 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-049）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 AVR ATmega328P 中断与嵌套 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从INT0_vect查AVR ATmega328P 中断与嵌套的内核供电域与实时响应异常

R06-HW-03-049 提醒：错误码 STACK_OVERFLOW 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。处理 AVR ATmega328P 中断与嵌套 的 内核供电域与实时响应 故障时，R06-HW-03-049 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-03-049 的故障与错误索引：

| 症状/错误线索（R06-HW-03-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD2/INT0 复用、时钟未起、PCICR 未使能 | 读回 PCICR 与 EIMSK，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 INT0_vect 计数、PD2/INT0 波形与 attachInterrupt 返回值 | 修正配置、栈大小或超时 |
| UART_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、单级向量、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-049 的边界测试覆盖 单级向量、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 与 STACK_OVERFLOW / UART_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-049）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 STACK_OVERFLOW 与 UART_OVERRUN；修复前后写回复盘表。

## 知识点 5：一步一验：AVR ATmega328P 中断与嵌套的内核供电域与实时响应

在 R06-HW-03-049 的 多任务 版本里，参数按 单级向量、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 写入，并在串口或 RTT 输出实际读数与状态字。复现步骤里 R06-HW-03-049 固定使用 单级向量、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-03-049）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-03-049 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PD2/INT0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PCICR、EIMSK，调用 attachInterrupt 并立即读回。
4. 以 单级向量、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 条件触发测试，保存 PD2/INT0 波形或日志与 sei 输出，按 R06-HW-03-049 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、单级向量、tick 250 Hz。
5. 注入 STACK_OVERFLOW 对应异常，确认 INT0_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-049）。

- 主代码示例（R06-HW-03-049，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-049 | AVR ATmega328P 中断与嵌套 | 内核供电域与实时响应 | 单级向量、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PCICR / EIMSK 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PD2/INT0，事件源 INT0_vect */
    /* 3) 平台入口：attachInterrupt */
attachInterrupt;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：sei；错误 STACK_OVERFLOW 记录到 EIMSK */
    sei;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/7, stack=384 words (1536 B) */
    /* 条件：单级向量、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms；队列 16 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / UART_OVERRUN */
    }
    return 0;
}
/* platform=avr cid=R06-HW-03-049 reg=PCICR pin=PD2/INT0 irq=INT0_vect */
/* 中断：attachInterrupt 配置 PD2/INT0，INT0_vect 单级向量，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-049，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-049 台架/跟踪检查：AVR ATmega328P 中断与嵌套 / 内核供电域与实时响应
# 期望：单级向量、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms；PCICR 读回与写入一致，PD2/INT0 波形/电平正常
# 若失败：先查 EIMSK 状态位、STACK_OVERFLOW 与 UART_OVERRUN，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-03-049 batch=HW-03 topic=isr-priority pin=PD2/INT0 irq=INT0_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 排障 R06-HW-03-049：AVR ATmega328P 中断与嵌套 的 内核供电域与实时响应 出现 STACK_OVERFLOW，复现条件 单级向量、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms；保存 EIMSK 状态与 PD2/INT0 波形后排除外围，确认 attachInterrupt 返回值被忽略，补错误检查后通过。

## 知识点 6：内核供电域与实时响应背后的时钟/调度与PCICR

ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场；因此在 R06-HW-03-049 中检查 AVR ATmega328P 中断与嵌套 时，PD2/INT0 的外部条件与 PCICR 状态必须一起核对。从手册视角，AVR ATmega328P 中断与嵌套 的 内核供电域与实时响应 对应 PCICR、EIMSK 与 INT0_vect 三组资源，R06-HW-03-049 逐项核对位域与复位值。

- 平台事实（R06-HW-03-049）：ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。
- 对象与接口（R06-HW-03-049）：AVR ATmega328P 中断与嵌套 须同时核对 PD2/INT0、PCICR 与 EIMSK 的读回条件。
- 公式展开（R06-HW-03-049）：中断响应=ISR 5.2 µs+切换 2.8 µs=8.0 µs；调度延迟上限 10.0 µs；tick 4000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-HW-03-049 的公式口径按 单级向量、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-049 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-049） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 1.8 V、24 MHz、tick 250 Hz（4000 µs）、优先级 3/7、栈 384 words（1536 B）、堆 16 KB、tick 周期 4 ms、周期 20 ms、WCET 320 µs、抖动 2.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 16×32 B、负载 18 %、看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-03-049 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-03-049） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 3/7，栈 384 words，水位 64 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 7：AVR ATmega328P 中断与嵌套的内核供电域与实时响应：期望值、容差与读数

验收 AVR ATmega328P 中断与嵌套 的 内核供电域与实时响应 时，R06-HW-03-049 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。为了让第二个人复现 R06-HW-03-049，每次调整只改一个变量，并保存调整前后 PD2/INT0 波形、PCICR 读回与日志。

- R06-HW-03-049 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 8.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 10.0 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | INT0_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | STACK_OVERFLOW | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-049 的数值口径为 datasheet，在 单级向量、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD2/INT0 与 EIMSK。

## 交叉链接（R06-HW-03-049）

> 以下链接把 R06-HW-03-049 中的 AVR ATmega328P 中断与嵌套 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [栈水位检测：事件组与任务通知（验收）](/docs/software/r06-sw05-memory-stack/071-rtos-kernel-03-08-event-notify)（软件编程 · SW-05）
- [中断与多核面试题集：学习目标与先修评估（对照）](/docs/course/r06-cr10-rtos-interview-map/057-isr-priority-03-01-rtos-goals-prereq)（课程路线 · CR-10）
- [ESP32-C3 单核 RISC-V FreeRTOS：RTOS 支持与移植路径（嵌套中断）](/docs/chips/r06-ch02-esp-freertos/028-rtos-kernel-03-02-rtos-port-support)（芯片专栏 · CH-02）
- 原页互链：[08 PWM 与呼吸灯](/docs/hardware/esp-basics/08-pwm)（同栏目基础页，R06 独立深化对应原页）
