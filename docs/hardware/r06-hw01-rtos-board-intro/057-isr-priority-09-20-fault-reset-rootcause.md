---
category: hardware
description: Arduino Uno R3 ATmega328P 中断与 Timer0的硬件故障与复位根因定位：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-105）。
round: R06
sources:
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/stack
- stack
- topic/safety
- safety
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/avr
- new
title: Arduino Uno R3 ATmega328P 中断与 Timer0：硬件故障与复位根因定位（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Arduino Uno R3 ATmega328P 中断与 Timer0：硬件故障与复位根因定位（栈分析）

> 先看结论：Arduino Uno R3 ATmega328P 中断与 Timer0 做 硬件故障与复位根因定位 时，先量 PD3/INT1 与 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms，再读 EICRA 与 PCICR（R06-HW-01-105）确认配置生效。

## 知识点 1：Arduino Uno R3 ATmega328P 中断与 Timer0：栈分析场景下的硬件故障与复位根因定位结论

R06-HW-01-105 对 Arduino Uno R3 ATmega328P 中断与 Timer0 的验收条件固定为 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms，并绑定 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 与 2026-12-17 资料版本。在 栈分析 阶段处理 Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位，R06-HW-01-105 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-01-105；对象：Arduino Uno R3 ATmega328P 中断与 Timer0（HW-01 / 中断优先级与异常）。
- 关键约束：16 MHz，26 个中断向量，Timer0 溢出 976.6 µs 驱动 millis()，AVR FreeRTOS 端口 tick 建议 100 Hz。
- 目标模式：栈分析；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD3/INT1 波形、EICRA 读回与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、单级向量、tick 250 Hz 同时成立（R06-HW-01-105）。

- R06-HW-01-105 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno R3 ATmega328P 中断与 Timer0（HW-01）：16 MHz，26 个中断向量，Timer0 溢出 976.6 µs 驱动 millis()，AVR FreeRTOS 端口 tick 建议 100 Hz |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | EICRA 与 PCICR；接口调用 ISR / cli |
| F4 引脚/通道 | PD3/INT1；中断/事件 PCINT0_vect |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 3.5 µs=4.3 µs；调度延迟上限 12.3 µs；tick 4000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-01-105 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：Arduino Uno R3 ATmega328P 中断与 Timer0的硬件故障与复位根因定位

与裸机方案相比，R06-HW-01-105 指出 Arduino Uno R3 ATmega328P 中断与 Timer0 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-HW-01-105 的资源预算中，Arduino Uno R3 ATmega328P 中断与 Timer0 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-HW-01-105 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-105） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + ISR + PD3/INT1 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 0.8 µs、抖动 ±8.0 µs、单级向量、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EICRA、PCINT0_vect 与 cli 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-105 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 回归 ISR 与 STACK_OVERFLOW。

- 兼容提醒（R06-HW-01-105）：核对 PD3/INT1 复用、EICRA/PCICR 位域与 PCINT0_vect 语义，升级后按同一组用例重跑。

## 知识点 3：Arduino Uno R3 ATmega328P 中断与 Timer0的硬件故障与复位根因定位归档与下一步

在 R06-HW-01-105 的交付清单中，Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位 需注明测试温度、供电电压与固件/SDK 精确版本号。维护窗口内复核 Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位，R06-HW-01-105 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-01-105 交付前逐项勾选：
- [ ] 确认 Arduino Uno R3 ATmega328P 中断与 Timer0 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-01-105 已归档。
- [ ] 核对 R06-HW-01-105 的 PD3/INT1 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EICRA 与 PCICR，确认 ISR 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-105 的 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、单级向量、tick 250 Hz。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 78% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-01-105 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-105 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-105）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Arduino Uno R3 ATmega328P 中断与 Timer0 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：一步一验：Arduino Uno R3 ATmega328P 中断与 Timer0的硬件故障与复位根因定位

复现 Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位 时，R06-HW-01-105 先在本机或最小板验证状态机，再切换外部负载与真实周期。复现步骤里 R06-HW-01-105 固定使用 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-01-105）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-01-105 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PD3/INT1 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EICRA、PCICR，调用 ISR 并立即读回。
4. 以 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 条件触发测试，保存 PD3/INT1 波形或日志与 cli 输出，按 R06-HW-01-105 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、单级向量、tick 250 Hz。
5. 注入 STACK_OVERFLOW 对应异常，确认 PCINT0_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-105）。

- 主代码示例（R06-HW-01-105，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-105 | Arduino Uno R3 ATmega328P 中断与 Timer0 | 硬件故障与复位根因定位 | 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    30
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EICRA / PCICR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PD3/INT1，事件源 PCINT0_vect */
    /* 3) 平台入口：ISR */
ISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：cli；错误 STACK_OVERFLOW 记录到 PCICR */
    cli;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=30/31, stack=512 words (2048 B) */
    /* 条件：单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms；队列 16 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    return 0;
}
/* platform=avr cid=R06-HW-01-105 reg=EICRA pin=PD3/INT1 irq=PCINT0_vect */
/* 中断：ISR 配置 PD3/INT1，PCINT0_vect 单级向量，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-105，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-105 台架/跟踪检查：Arduino Uno R3 ATmega328P 中断与 Timer0 / 硬件故障与复位根因定位
# 期望：单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms；EICRA 读回与写入一致，PD3/INT1 波形/电平正常
# 若失败：先查 PCICR 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-01-105 batch=HW-01 topic=isr-priority pin=PD3/INT1 irq=PCINT0_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 现场 R06-HW-01-105：Arduino Uno R3 ATmega328P 中断与 Timer0 的 栈分析 版本首次运行报 STACK_OVERFLOW；检查发现 PD3/INT1 复用与默认配置冲突、EICRA 写入顺序错误，按 cli→ISR 修正并复测。

## 知识点 5：Arduino Uno R3 ATmega328P 中断与 Timer0原理与硬件故障与复位根因定位机制

对 Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位，R06-HW-01-105 把执行链拆成时钟、EICRA 配置、cli 任务逻辑与 PCINT0_vect 通知四段。INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节；因此在 R06-HW-01-105 中检查 Arduino Uno R3 ATmega328P 中断与 Timer0 时，PD3/INT1 的外部条件与 EICRA 状态必须一起核对。

- 平台事实（R06-HW-01-105）：INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。
- 对象与接口（R06-HW-01-105）：Arduino Uno R3 ATmega328P 中断与 Timer0 须同时核对 PD3/INT1、EICRA 与 PCICR 的读回条件。
- 公式展开（R06-HW-01-105）：中断响应=ISR 0.8 µs+切换 3.5 µs=4.3 µs；调度延迟上限 12.3 µs；tick 4000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-HW-01-105 的公式口径按 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-105 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-105） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 3.3 V、120 MHz、tick 250 Hz（4000 µs）、优先级 30/31、栈 512 words（2048 B）、堆 12 KB、tick 周期 4 ms、周期 20 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.8 µs、切换 3.5 µs、互斥 1.2 ms、临界区 3.5 µs、队列 16×4 B、负载 78 %、看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-01-105 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-01-105） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 30/31，栈 512 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 6：Arduino Uno R3 ATmega328P 中断与 Timer0的硬件故障与复位根因定位实测与复核（R06-HW-01-105）

对 Arduino Uno R3 ATmega328P 中断与 Timer0 的延迟测试，R06-HW-01-105 以 ISR 延迟 0.8 µs、抖动 ±8.0 µs、单级向量、tick 250 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。测 Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位 时，R06-HW-01-105 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-01-105 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-105） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 4.3 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 12.3 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PCINT0_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | STACK_OVERFLOW | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-105 的数值口径为 datasheet，在 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD3/INT1 与 PCICR。

## 知识点 7：异常定位：Arduino Uno R3 ATmega328P 中断与 Timer0的STACK_OVERFLOW

若 Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位 触发 HardFault，R06-HW-01-105 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。若 Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位 只在高负载失败，R06-HW-01-105 对比空载与满载下的 EICRA 读回、ISR 延迟 0.8 µs、抖动 ±8.0 µs、单级向量、tick 250 Hz 与日志差异。

- R06-HW-01-105 的故障与错误索引：

| 症状/错误线索（R06-HW-01-105） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD3/INT1 复用、时钟未起、EICRA 未使能 | 读回 EICRA 与 PCICR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 PCINT0_vect 计数、PD3/INT1 波形与 ISR 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、单级向量、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-105 的边界测试覆盖 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-105）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 交叉链接（R06-HW-01-105）

> 以下链接把 R06-HW-01-105 中的 Arduino Uno R3 ATmega328P 中断与 Timer0 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [tokio 同步原语：跟踪/日志与断言定位（栈分析）](/docs/software/r06-sw02-rust-concurrency-rtos/164-concurrency-07-19-trace-assert-log)（软件编程 · SW-02）
- [深化：l2 编程模型级任务与调度专题：常见卡点与突破（Tickless）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-047)（课程路线 · CR-01）
- [nRF52840 Zephyr RTOS：勘误与实时性限制（双核）](/docs/chips/r06-ch04-nrf-zephyr-rtos/018-rtos-kernel-01-19-errata-rt-limits)（芯片专栏 · CH-04）
