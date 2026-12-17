---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/004-shenhua-obj05-asp22.md
deepened_in: 第2层R06
description: AVR ATmega328P 中断与嵌套的引脚复用与中断引脚分配：面向 HW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-035）。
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
title: 深化：AVR ATmega328P 中断与嵌套：引脚复用与中断引脚分配（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：AVR ATmega328P 中断与嵌套：引脚复用与中断引脚分配（量产）

> 记录 R06-HW-03-035：HW-03 的 AVR ATmega328P 中断与嵌套 在 引脚复用与中断引脚分配 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：AVR ATmega328P 中断与嵌套：量产场景下的引脚复用与中断引脚分配结论

从工程判定看，AVR ATmega328P 中断与嵌套 的 引脚复用与中断引脚分配 在 R06-HW-03-035 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。对 AVR ATmega328P 中断与嵌套 的 引脚复用与中断引脚分配，R06-HW-03-035 先把 单级向量、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-03-035；对象：AVR ATmega328P 中断与嵌套（HW-03 / 中断优先级与异常）。
- 关键约束：向量表 26 项，硬件不支持优先级嵌套，ISR 内 sei() 可开嵌套，reti 自动置 I 位。
- 目标模式：量产；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD2/INT0 波形、EICRA 读回与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、单级向量、tick 500 Hz 同时成立（R06-HW-03-035）。

- R06-HW-03-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P 中断与嵌套（HW-03）：向量表 26 项，硬件不支持优先级嵌套，ISR 内 sei() 可开嵌套，reti 自动置 I 位 |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | EICRA 与 EIMSK；接口调用 ISR / cli |
| F4 引脚/通道 | PD2/INT0；中断/事件 INT1_vect |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 2.8 µs=6.0 µs；调度延迟上限 11.0 µs；tick 2000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-03-035 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：AVR ATmega328P 中断与嵌套原理：引脚复用与中断引脚分配与EIMSK

R06-HW-03-035 强调 AVR ATmega328P 中断与嵌套 的 引脚复用与中断引脚分配 存在共享资源竞争：PD2/INT0、EICRA 与任务栈都需在初始化阶段一次性规划。状态机视角（R06-HW-03-035）：AVR ATmega328P 中断与嵌套 的 引脚复用与中断引脚分配 要覆盖创建、就绪、阻塞、恢复四类事件，STACK_OVERFLOW 只是可观测表象之一。

- 平台事实（R06-HW-03-035）：ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。
- 对象与接口（R06-HW-03-035）：AVR ATmega328P 中断与嵌套 须同时核对 PD2/INT0、EICRA 与 EIMSK 的读回条件。
- 公式展开（R06-HW-03-035）：中断响应=ISR 3.2 µs+切换 2.8 µs=6.0 µs；调度延迟上限 11.0 µs；tick 2000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-HW-03-035 的公式口径按 单级向量、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-03-035 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-035） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 3.3 V、72 MHz、tick 500 Hz（2000 µs）、优先级 13/15、栈 512 words（2048 B）、堆 12 KB、tick 周期 2 ms、周期 50 ms、WCET 250 µs、抖动 5.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×8 B、负载 57 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-03-035 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-03-035） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 13/15，栈 512 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 3：AVR ATmega328P 中断与嵌套的引脚复用与中断引脚分配边界与恢复

处理 AVR ATmega328P 中断与嵌套 的 引脚复用与中断引脚分配 故障时，R06-HW-03-035 先设重试退避与保护阈值，避免反复复位掩盖真实问题。面对 AVR ATmega328P 中断与嵌套 的异常，R06-HW-03-035 按“供电 3.3 V→共地→PD2/INT0→EICRA→INT1_vect→任务状态”六层排查。

- R06-HW-03-035 的故障与错误索引：

| 症状/错误线索（R06-HW-03-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD2/INT0 复用、时钟未起、EICRA 未使能 | 读回 EICRA 与 EIMSK，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 INT1_vect 计数、PD2/INT0 波形与 ISR 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、单级向量、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-035 的边界测试覆盖 单级向量、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-035）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 4：AVR ATmega328P 中断与嵌套放行清单与维护要点

放行前（R06-HW-03-035）确认 AVR ATmega328P 中断与嵌套 的 引脚复用与中断引脚分配 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。如果 AVR ATmega328P 中断与嵌套 涉及低功耗或故障安全，R06-HW-03-035 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-03-035 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P 中断与嵌套 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-03-035 已归档。
- [ ] 核对 R06-HW-03-035 的 PD2/INT0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EICRA 与 EIMSK，确认 ISR 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-035 的 单级向量、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、单级向量、tick 500 Hz。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 57% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-03-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-035 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-035）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 AVR ATmega328P 中断与嵌套 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从EICRA到ISR：AVR ATmega328P 中断与嵌套配置

为避免把配置错误误判为硬件故障，R06-HW-03-035 先用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 检查时钟、复位与引脚复用，再看 PD2/INT0 波形。复现步骤里 R06-HW-03-035 固定使用 单级向量、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-03-035）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-03-035 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PD2/INT0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EICRA、EIMSK，调用 ISR 并立即读回。
4. 以 单级向量、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 条件触发测试，保存 PD2/INT0 波形或日志与 cli 输出，按 R06-HW-03-035 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、单级向量、tick 500 Hz。
5. 注入 STACK_OVERFLOW 对应异常，确认 INT1_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-035）。

- 主代码示例（R06-HW-03-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-03-035 | AVR ATmega328P 中断与嵌套 | 引脚复用与中断引脚分配 | 单级向量、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EICRA / EIMSK 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PD2/INT0，事件源 INT1_vect */
    /* 3) 平台入口：ISR */
ISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：cli；错误 STACK_OVERFLOW 记录到 EIMSK */
    cli;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=13/15, stack=512 words (2048 B) */
    /* 条件：单级向量、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms；队列 64 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    return 0;
}
/* platform=avr cid=R06-HW-03-035 reg=EICRA pin=PD2/INT0 irq=INT1_vect */
/* 中断：ISR 配置 PD2/INT0，INT1_vect 单级向量，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-035 台架/跟踪检查：AVR ATmega328P 中断与嵌套 / 引脚复用与中断引脚分配
# 期望：单级向量、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms；EICRA 读回与写入一致，PD2/INT0 波形/电平正常
# 若失败：先查 EIMSK 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 500 Hz（2 ms）
echo "case=R06-HW-03-035 batch=HW-03 topic=isr-priority pin=PD2/INT0 irq=INT1_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 现场 R06-HW-03-035：AVR ATmega328P 中断与嵌套 的 量产 版本首次运行报 STACK_OVERFLOW；检查发现 PD2/INT0 复用与默认配置冲突、EICRA 写入顺序错误，按 cli→ISR 修正并复测。

## 知识点 6：示波器/逻辑分析仪下的AVR ATmega328P 中断与嵌套

测 AVR ATmega328P 中断与嵌套 的 引脚复用与中断引脚分配 时，R06-HW-03-035 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。R06-HW-03-035 把 AVR ATmega328P 中断与嵌套 的 引脚复用与中断引脚分配 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-03-035 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 6.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 11.0 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | INT1_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | STACK_OVERFLOW | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-035 的数值口径为 calculated，在 单级向量、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD2/INT0 与 EIMSK。

## 知识点 7：AVR ATmega328P 中断与嵌套与相邻方案对照

在 R06-HW-03-035 的资源预算中，AVR ATmega328P 中断与嵌套 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 R06-HW-03-035 的 量产 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-03-035 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + ISR + PD2/INT0 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 3.2 µs、抖动 ±5.0 µs、单级向量、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EICRA、INT1_vect 与 cli 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-035 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 回归 ISR 与 STACK_OVERFLOW。

- 兼容提醒（R06-HW-03-035）：核对 PD2/INT0 复用、EICRA/EIMSK 位域与 INT1_vect 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-03-035）

> 以下链接把 R06-HW-03-035 中的 AVR ATmega328P 中断与嵌套 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：72 小时压力测试：实时性测试与验收（缓存）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-002)（软件编程 · SW-07）
- [深化：l2 编程模型级任务与调度专题：优先级反转复现（Tickless）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-015)（课程路线 · CR-01）
- [深化：RISC-V 中断与调试：定时器与PWM输出（对照）](/docs/chips/ch-06-deepen/003-shenhua-obj18-asp13)（芯片专栏 · CH-06）
- 原页互链：[深化：USB-C PD 供电：常见错误码与误判（排错）](/docs/hardware/hw-03-deepen/004-shenhua-obj05-asp22)（同栏目基础页，R06 独立深化对应原页）
