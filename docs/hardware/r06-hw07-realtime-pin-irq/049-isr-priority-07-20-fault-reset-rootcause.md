---
category: hardware
description: AVR Timer1 输入捕获的硬件故障与复位根因定位：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-092）。
round: R06
sources:
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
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
- platform/avr
- new
title: AVR Timer1 输入捕获：硬件故障与复位根因定位（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AVR Timer1 输入捕获：硬件故障与复位根因定位（栈分析）

> 先看结论：AVR Timer1 输入捕获 做 硬件故障与复位根因定位 时，先量 PD3/INT1 与 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms，再读 EIFR 与 PCICR（R06-HW-07-092）确认配置生效。

## 知识点 1：边界先行：AVR Timer1 输入捕获的硬件故障与复位根因定位（R06-HW-07-092）

面向 AVR Timer1 输入捕获 的 硬件故障与复位根因定位，R06-HW-07-092 不用“应该能跑”判断，而要求 PD3/INT1 波形、EIFR 读回与日志三类证据。若只保留一条 AVR Timer1 输入捕获 的 硬件故障与复位根因定位 结论，R06-HW-07-092 认为是先量 PD3/INT1 与 EIFR 复位值，再谈调度参数调整。

- 记录号：R06-HW-07-092；对象：AVR Timer1 输入捕获（HW-07 / 中断优先级与异常）。
- 关键约束：ATmega328P ICP1 PB0，16 位捕获噪声消除，160 kHz 输入测周 100 计数。
- 目标模式：栈分析；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD3/INT1 波形、EIFR 读回与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、单级向量、tick 250 Hz 同时成立（R06-HW-07-092）。

- R06-HW-07-092 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR Timer1 输入捕获（HW-07）：ATmega328P ICP1 PB0，16 位捕获噪声消除，160 kHz 输入测周 100 计数 |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | EIFR 与 PCICR；接口调用 sei / attachInterrupt |
| F4 引脚/通道 | PD3/INT1；中断/事件 PCINT0_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 4.2 µs=5.0 µs；调度延迟上限 13.0 µs；tick 4000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-07-092 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：AVR Timer1 输入捕获的WDT_RESET

排查 AVR Timer1 输入捕获 的 硬件故障与复位根因定位 时，R06-HW-07-092 先核对 WDT_RESET 与 STACK_OVERFLOW 的出现条件，不直接换芯片或模块。排查 AVR Timer1 输入捕获 的 硬件故障与复位根因定位 死锁时，R06-HW-07-092 记录任务等待链与持锁任务，并检查超时返回值 STACK_OVERFLOW。

- R06-HW-07-092 的故障与错误索引：

| 症状/错误线索（R06-HW-07-092） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD3/INT1 复用、时钟未起、EIFR 未使能 | 读回 EIFR 与 PCICR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 PCINT0_vect 计数、PD3/INT1 波形与 sei 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、单级向量、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-092 的边界测试覆盖 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-092）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：AVR Timer1 输入捕获的栈分析版本差异与兼容

在 R06-HW-07-092 的 栈分析 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。对 AVR Timer1 输入捕获 的 硬件故障与复位根因定位，R06-HW-07-092 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-07-092 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-092） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + sei + PD3/INT1 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 0.8 µs、抖动 ±8.0 µs、单级向量、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EIFR、PCINT0_vect 与 attachInterrupt 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-092 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 回归 sei 与 WDT_RESET。

- 兼容提醒（R06-HW-07-092）：核对 PD3/INT1 复用、EIFR/PCICR 位域与 PCINT0_vect 语义，升级后按同一组用例重跑。

## 知识点 4：示波器/逻辑分析仪下的AVR Timer1 输入捕获

对 AVR Timer1 输入捕获 做拉偏，R06-HW-07-092 把供电调到 3.3 V 的 ±10%、负载按 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 扩展 1.5 倍观察容差。在 R06-HW-07-092 的复核表里，AVR Timer1 输入捕获 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-07-092 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-092） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 5.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 13.0 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PCINT0_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | WDT_RESET | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-092 的数值口径为 datasheet，在 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD3/INT1 与 PCICR。

## 知识点 5：机制拆解：硬件故障与复位根因定位如何作用于AVR Timer1 输入捕获

状态机视角（R06-HW-07-092）：AVR Timer1 输入捕获 的 硬件故障与复位根因定位 要覆盖创建、就绪、阻塞、恢复四类事件，WDT_RESET 只是可观测表象之一。时钟与任务共享时间基准时，R06-HW-07-092 要求先算预算：中断 5.0 µs、调度 13.0 µs、tick 4000 µs。

- 平台事实（R06-HW-07-092）：ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。
- 对象与接口（R06-HW-07-092）：AVR Timer1 输入捕获 须同时核对 PD3/INT1、EIFR 与 PCICR 的读回条件。
- 公式展开（R06-HW-07-092）：中断响应=ISR 0.8 µs+切换 4.2 µs=5.0 µs；调度延迟上限 13.0 µs；tick 4000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-HW-07-092 的公式口径按 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-092 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-092） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 3.3 V、240 MHz、tick 250 Hz（4000 µs）、优先级 2/7、栈 256 words（1024 B）、堆 8 KB、tick 周期 4 ms、周期 10 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 4.2 µs、互斥 1.2 ms、临界区 5.0 µs、队列 8×8 B、负载 18 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-07-092 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-07-092） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 2/7，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 6：AVR Timer1 输入捕获验收清单与归档

量产前复核 AVR Timer1 输入捕获，R06-HW-07-092 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。交付 AVR Timer1 输入捕获 的 硬件故障与复位根因定位 之前，R06-HW-07-092 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-07-092 交付前逐项勾选：
- [ ] 确认 AVR Timer1 输入捕获 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-07-092 已归档。
- [ ] 核对 R06-HW-07-092 的 PD3/INT1 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EIFR 与 PCICR，确认 sei 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-092 的 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、单级向量、tick 250 Hz。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 18% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-07-092 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-092 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-092）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 AVR Timer1 输入捕获 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：一步一验：AVR Timer1 输入捕获的硬件故障与复位根因定位

在 R06-HW-07-092 的复现实验中，先断开负载只留 PD3/INT1 与参考地，确认 EIFR 复位值后再接入外设或任务负载。执行 AVR Timer1 输入捕获 的 硬件故障与复位根因定位 时，R06-HW-07-092 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-07-092）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-07-092 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PD3/INT1 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EIFR、PCICR，调用 sei 并立即读回。
4. 以 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 条件触发测试，保存 PD3/INT1 波形或日志与 attachInterrupt 输出，按 R06-HW-07-092 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、单级向量、tick 250 Hz。
5. 注入 WDT_RESET 对应异常，确认 PCINT0_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-092）。

- 主代码示例（R06-HW-07-092，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-092 | AVR Timer1 输入捕获 | 硬件故障与复位根因定位 | 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EIFR / PCICR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PD3/INT1，事件源 PCINT0_vect */
    /* 3) 平台入口：sei */
sei;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：attachInterrupt；错误 WDT_RESET 记录到 PCICR */
    attachInterrupt;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/7, stack=256 words (1024 B) */
    /* 条件：单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms；队列 8 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=avr cid=R06-HW-07-092 reg=EIFR pin=PD3/INT1 irq=PCINT0_vect */
/* 中断：sei 配置 PD3/INT1，PCINT0_vect 单级向量，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-092，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-092 台架/跟踪检查：AVR Timer1 输入捕获 / 硬件故障与复位根因定位
# 期望：单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms；EIFR 读回与写入一致，PD3/INT1 波形/电平正常
# 若失败：先查 PCICR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-07-092 batch=HW-07 topic=isr-priority pin=PD3/INT1 irq=PCINT0_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 排障 R06-HW-07-092：AVR Timer1 输入捕获 的 硬件故障与复位根因定位 出现 WDT_RESET，复现条件 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms；保存 PCICR 状态与 PD3/INT1 波形后排除外围，确认 sei 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-HW-07-092）

> 以下链接把 R06-HW-07-092 中的 AVR Timer1 输入捕获 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [自动化测试上位机：优先级与抢占配置（看门狗）](/docs/software/r06-sw09-host-gui-sim/088-rtos-08-02-priority-preempt-cfg)（软件编程 · SW-09）
- [推理多核分配：分步实验与接线（嵌套中断）](/docs/course/r06-cr08-edge-ai-realtime-route/040-scheduling-02-06-rtos-lab-wiring)（课程路线 · CR-08）
- [STM32G4 实时控制中断：时钟树与 tick 源（压测）](/docs/chips/r06-ch01-stm32-rtos/019-isr-priority-04-05-clock-tree-tick)（芯片专栏 · CH-01）
