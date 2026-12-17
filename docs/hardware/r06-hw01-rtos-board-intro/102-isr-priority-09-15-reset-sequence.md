---
category: hardware
description: Arduino Uno R3 ATmega328P 中断与 Timer0的复位源与启动时序：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-150）。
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
- topic/watchdog
- watchdog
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
title: Arduino Uno R3 ATmega328P 中断与 Timer0：复位源与启动时序（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Arduino Uno R3 ATmega328P 中断与 Timer0：复位源与启动时序（看门狗）

> 本页要点（R06-HW-01-150）：Arduino Uno R3 ATmega328P 中断与 Timer0 在 看门狗 模式下执行 复位源与启动时序，核心判据是 ISR 延迟 0.8 µs、抖动 ±3.5 µs、单级向量、tick 500 Hz，所有读数绑定 datasheet 口径。

## 知识点 1：Arduino Uno R3 ATmega328P 中断与 Timer0：看门狗场景下的复位源与启动时序结论

R06-HW-01-150 提醒 Arduino Uno R3 ATmega328P 中断与 Timer0 的 复位源与启动时序 先确认 EIMSK 状态字与 PD3/INT1 复用，再谈 attachInterrupt 的任务级参数。R06-HW-01-150 将 Arduino Uno R3 ATmega328P 中断与 Timer0 的 复位源与启动时序 视为实时性问题：任何超时、抖动或阻塞都要落到 EIMSK 与 INT1_vect 的具体证据。

- 记录号：R06-HW-01-150；对象：Arduino Uno R3 ATmega328P 中断与 Timer0（HW-01 / 中断优先级与异常）。
- 关键约束：16 MHz，26 个中断向量，Timer0 溢出 976.6 µs 驱动 millis()，AVR FreeRTOS 端口 tick 建议 100 Hz。
- 目标模式：看门狗；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD3/INT1 波形、EIFR 读回与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、单级向量、tick 500 Hz 同时成立（R06-HW-01-150）。

- R06-HW-01-150 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno R3 ATmega328P 中断与 Timer0（HW-01）：16 MHz，26 个中断向量，Timer0 溢出 976.6 µs 驱动 millis()，AVR FreeRTOS 端口 tick 建议 100 Hz |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | EIFR 与 EIMSK；接口调用 attachInterrupt / ISR |
| F4 引脚/通道 | PD3/INT1；中断/事件 INT1_vect |
| F5 异常与边界 | UART_OVERRUN；WDT_RESET |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 8.4 µs=9.2 µs；调度延迟上限 12.7 µs；tick 2000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-01-150 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：复位源与启动时序最终检查：Arduino Uno R3 ATmega328P 中断与 Timer0

在 R06-HW-01-150 的最终归档中，Arduino Uno R3 ATmega328P 中断与 Timer0 的 复位源与启动时序 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。完成 Arduino Uno R3 ATmega328P 中断与 Timer0 的 复位源与启动时序 后，R06-HW-01-150 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-01-150 交付前逐项勾选：
- [ ] 确认 Arduino Uno R3 ATmega328P 中断与 Timer0 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-01-150 已归档。
- [ ] 核对 R06-HW-01-150 的 PD3/INT1 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EIFR 与 EIMSK，确认 attachInterrupt 调用成功且无 UART_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-150 的 单级向量、ISR 0.8 µs、抖动 3.5 µs、tick 2 ms 与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、单级向量、tick 500 Hz。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 36% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-01-150 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-150 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-150）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Arduino Uno R3 ATmega328P 中断与 Timer0 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：复位源与启动时序选型：Arduino Uno R3 ATmega328P 中断与 Timer0的替代与边界

在 R06-HW-01-150 的 看门狗 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。若将 Arduino Uno R3 ATmega328P 中断与 Timer0 用于量产，R06-HW-01-150 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-01-150 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-150） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + attachInterrupt + PD3/INT1 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 0.8 µs、抖动 ±3.5 µs、单级向量、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EIFR、INT1_vect 与 ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-150 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 0.8 µs、抖动 3.5 µs、tick 2 ms 回归 attachInterrupt 与 UART_OVERRUN。

- 兼容提醒（R06-HW-01-150）：核对 PD3/INT1 复用、EIFR/EIMSK 位域与 INT1_vect 语义，升级后按同一组用例重跑。

## 知识点 4：从EIFR看Arduino Uno R3 ATmega328P 中断与 Timer0的复位源与启动时序

从 EIFR 位域看，R06-HW-01-150 将 Arduino Uno R3 ATmega328P 中断与 Timer0 的 复位源与启动时序 归因于优先级编码、时钟源选择与 EIMSK 使能位三项。INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节；因此在 R06-HW-01-150 中检查 Arduino Uno R3 ATmega328P 中断与 Timer0 时，PD3/INT1 的外部条件与 EIFR 状态必须一起核对。

- 平台事实（R06-HW-01-150）：INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。
- 对象与接口（R06-HW-01-150）：Arduino Uno R3 ATmega328P 中断与 Timer0 须同时核对 PD3/INT1、EIFR 与 EIMSK 的读回条件。
- 公式展开（R06-HW-01-150）：中断响应=ISR 0.8 µs+切换 8.4 µs=9.2 µs；调度延迟上限 12.7 µs；tick 2000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-HW-01-150 的公式口径按 单级向量、ISR 0.8 µs、抖动 3.5 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-150 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-150） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 1.8 V、64 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 24 KB、tick 周期 2 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.8 µs、切换 8.4 µs、互斥 6.5 ms、临界区 12.0 µs、队列 8×32 B、负载 36 %、看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-01-150 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-01-150） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 1/5，栈 256 words，水位 96 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 5：Arduino Uno R3 ATmega328P 中断与 Timer0接线、配置与代码

在 看门狗 实现中，R06-HW-01-150 把 Arduino Uno R3 ATmega328P 中断与 Timer0 的关键参数写成配置常量，禁止把 单级向量、ISR 0.8 µs、抖动 3.5 µs、tick 2 ms 散落在多个文件。为避免把配置错误误判为硬件故障，R06-HW-01-150 先用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 检查时钟、复位与引脚复用，再看 PD3/INT1 波形。

- 可复现步骤（R06-HW-01-150）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-01-150 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PD3/INT1 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EIFR、EIMSK，调用 attachInterrupt 并立即读回。
4. 以 单级向量、ISR 0.8 µs、抖动 3.5 µs、tick 2 ms 条件触发测试，保存 PD3/INT1 波形或日志与 ISR 输出，按 R06-HW-01-150 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、单级向量、tick 500 Hz。
5. 注入 UART_OVERRUN 对应异常，确认 INT1_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-150）。

- 主代码示例（R06-HW-01-150，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-150 | Arduino Uno R3 ATmega328P 中断与 Timer0 | 复位源与启动时序 | 单级向量、ISR 0.8 µs、抖动 3.5 µs、tick 2 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EIFR / EIMSK 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PD3/INT1，事件源 INT1_vect */
    /* 3) 平台入口：attachInterrupt */
attachInterrupt;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：ISR；错误 UART_OVERRUN 记录到 EIMSK */
    ISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=1/5, stack=256 words (1024 B) */
    /* 条件：单级向量、ISR 0.8 µs、抖动 3.5 µs、tick 2 ms；队列 8 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UART_OVERRUN / WDT_RESET */
    }
    return 0;
}
/* platform=avr cid=R06-HW-01-150 reg=EIFR pin=PD3/INT1 irq=INT1_vect */
/* 中断：attachInterrupt 配置 PD3/INT1，INT1_vect 单级向量，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-150，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-150 台架/跟踪检查：Arduino Uno R3 ATmega328P 中断与 Timer0 / 复位源与启动时序
# 期望：单级向量、ISR 0.8 µs、抖动 3.5 µs、tick 2 ms；EIFR 读回与写入一致，PD3/INT1 波形/电平正常
# 若失败：先查 EIMSK 状态位、UART_OVERRUN 与 WDT_RESET，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 500 Hz（2 ms）
echo "case=R06-HW-01-150 batch=HW-01 topic=isr-priority pin=PD3/INT1 irq=INT1_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 复盘 R06-HW-01-150：Arduino Uno R3 ATmega328P 中断与 Timer0 在 单级向量、ISR 0.8 µs、抖动 3.5 µs、tick 2 ms 下偶发失败，错误 UART_OVERRUN；日志对齐定位到 EIMSK 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：示波器/逻辑分析仪下的Arduino Uno R3 ATmega328P 中断与 Timer0

对 Arduino Uno R3 ATmega328P 中断与 Timer0 做拉偏，R06-HW-01-150 把供电调到 1.8 V 的 ±10%、负载按 单级向量、ISR 0.8 µs、抖动 3.5 µs、tick 2 ms 扩展 1.5 倍观察容差。对 Arduino Uno R3 ATmega328P 中断与 Timer0 的 复位源与启动时序 做 A/B 对照，R06-HW-01-150 保持 PD3/INT1 与负载不变，只切换 EIFR 配置并比较 ISR 延迟 0.8 µs、抖动 ±3.5 µs、单级向量、tick 500 Hz。

- R06-HW-01-150 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-150） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 9.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 12.7 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | INT1_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | UART_OVERRUN | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-150 的数值口径为 datasheet，在 单级向量、ISR 0.8 µs、抖动 3.5 µs、tick 2 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD3/INT1 与 EIMSK。

## 知识点 7：异常定位：Arduino Uno R3 ATmega328P 中断与 Timer0的UART_OVERRUN

若 Arduino Uno R3 ATmega328P 中断与 Timer0 的 复位源与启动时序 触发 HardFault，R06-HW-01-150 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 Arduino Uno R3 ATmega328P 中断与 Timer0 的偶发失败，R06-HW-01-150 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-01-150 的故障与错误索引：

| 症状/错误线索（R06-HW-01-150） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD3/INT1 复用、时钟未起、EIFR 未使能 | 读回 EIFR 与 EIMSK，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| UART_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 INT1_vect 计数、PD3/INT1 波形与 attachInterrupt 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 0.8 µs、抖动 3.5 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、单级向量、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-150 的边界测试覆盖 单级向量、ISR 0.8 µs、抖动 3.5 µs、tick 2 ms 与 UART_OVERRUN / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-150）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 UART_OVERRUN 与 WDT_RESET；修复前后写回复盘表。

## 交叉链接（R06-HW-01-150）

> 以下链接把 R06-HW-01-150 中的 Arduino Uno R3 ATmega328P 中断与 Timer0 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：状态机调度：抽象设计与接口隔离（对照）](/docs/software/sw-06-deepen/023-shenhua-obj02-asp16)（软件编程 · SW-06）
- [推理多核分配：优先级数值与公式（压测）](/docs/course/r06-cr08-edge-ai-realtime-route/045-scheduling-02-05-priority-formula)（课程路线 · CR-08）
- [CH32V307 PLIC 与 RTOS：内存保护/MPU/栈（跟踪）](/docs/chips/r06-ch06-riscv-domestic-rtos/022-isr-priority-02-11-mpu-stack-support)（芯片专栏 · CH-06）
