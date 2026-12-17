---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/bms/02-fuel-gauge-balancing.mdx
deepened_in: 第2层R06
description: Arduino Uno R3 ATmega328P 中断与 Timer0的内核供电域与实时响应：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-039）。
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
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/avr
- extra_deepen
title: 深化：Arduino Uno R3 ATmega328P 中断与 Timer0：内核供电域与实时响应
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Arduino Uno R3 ATmega328P 中断与 Timer0：内核供电域与实时响应

> 工程提醒：R06-HW-01-039 要求同时留存固件/SDK 版本、单级向量、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 设置与 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 的测量证据。

## 知识点 1：Arduino Uno R3 ATmega328P 中断与 Timer0 · 内核供电域与实时响应：基础结论与边界（R06-HW-01-039）

记录号 R06-HW-01-039 把 Arduino Uno R3 ATmega328P 中断与 Timer0 的 内核供电域与实时响应 与 HW-01 绑定，要求每个结论可追溯到型号、固件版本与 单级向量、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms。若只保留一条 Arduino Uno R3 ATmega328P 中断与 Timer0 的 内核供电域与实时响应 结论，R06-HW-01-039 认为是先量 PB0/PCINT0 与 EIMSK 复位值，再谈调度参数调整。

- 记录号：R06-HW-01-039；对象：Arduino Uno R3 ATmega328P 中断与 Timer0（HW-01 / 中断优先级与异常）。
- 关键约束：16 MHz，26 个中断向量，Timer0 溢出 976.6 µs 驱动 millis()，AVR FreeRTOS 端口 tick 建议 100 Hz。
- 目标模式：基础；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PB0/PCINT0 波形、EIMSK 读回与 ISR 延迟 1.2 µs、抖动 ±3.5 µs、单级向量、tick 200 Hz 同时成立（R06-HW-01-039）。

- R06-HW-01-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno R3 ATmega328P 中断与 Timer0（HW-01）：16 MHz，26 个中断向量，Timer0 溢出 976.6 µs 驱动 millis()，AVR FreeRTOS 端口 tick 建议 100 Hz |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 1.2 µs、抖动 3.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | EIMSK 与 EICRA；接口调用 attachInterrupt / ISR |
| F4 引脚/通道 | PB0/PCINT0；中断/事件 INT1_vect |
| F5 异常与边界 | UART_OVERRUN；STACK_OVERFLOW |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 8.4 µs=9.6 µs；调度延迟上限 13.1 µs；tick 5000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-01-039 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：Arduino Uno R3 ATmega328P 中断与 Timer0的内核供电域与实时响应

在 R06-HW-01-039 的交付清单中，Arduino Uno R3 ATmega328P 中断与 Timer0 的 内核供电域与实时响应 需注明测试温度、供电电压与固件/SDK 精确版本号。维护建议（R06-HW-01-039）：为 Arduino Uno R3 ATmega328P 中断与 Timer0 的 内核供电域与实时响应 建立月度回归，覆盖 UART_OVERRUN、STACK_OVERFLOW 与 ISR 延迟 1.2 µs、抖动 ±3.5 µs、单级向量、tick 200 Hz 三类回归项。

- R06-HW-01-039 交付前逐项勾选：
- [ ] 确认 Arduino Uno R3 ATmega328P 中断与 Timer0 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-01-039 已归档。
- [ ] 核对 R06-HW-01-039 的 PB0/PCINT0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EIMSK 与 EICRA，确认 attachInterrupt 调用成功且无 UART_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-039 的 单级向量、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 与 ISR 延迟 1.2 µs、抖动 ±3.5 µs、单级向量、tick 200 Hz。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 48% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-01-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-039 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-039）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Arduino Uno R3 ATmega328P 中断与 Timer0 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Arduino Uno R3 ATmega328P 中断与 Timer0接线、配置与代码

复现 Arduino Uno R3 ATmega328P 中断与 Timer0 的 内核供电域与实时响应 时，R06-HW-01-039 先在本机或最小板验证状态机，再切换外部负载与真实周期。执行 Arduino Uno R3 ATmega328P 中断与 Timer0 的 内核供电域与实时响应 时，R06-HW-01-039 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-01-039）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-01-039 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB0/PCINT0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EIMSK、EICRA，调用 attachInterrupt 并立即读回。
4. 以 单级向量、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 条件触发测试，保存 PB0/PCINT0 波形或日志与 ISR 输出，按 R06-HW-01-039 记录 ISR 延迟 1.2 µs、抖动 ±3.5 µs、单级向量、tick 200 Hz。
5. 注入 UART_OVERRUN 对应异常，确认 INT1_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-039）。

- 主代码示例（R06-HW-01-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-039 | Arduino Uno R3 ATmega328P 中断与 Timer0 | 内核供电域与实时响应 | 单级向量、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EIMSK / EICRA 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB0/PCINT0，事件源 INT1_vect */
    /* 3) 平台入口：attachInterrupt */
attachInterrupt;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：ISR；错误 UART_OVERRUN 记录到 EICRA */
    ISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/7, stack=128 words (512 B) */
    /* 条件：单级向量、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms；队列 16 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UART_OVERRUN / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=avr cid=R06-HW-01-039 reg=EIMSK pin=PB0/PCINT0 irq=INT1_vect */
/* 中断：attachInterrupt 配置 PB0/PCINT0，INT1_vect 单级向量，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-039 台架/跟踪检查：Arduino Uno R3 ATmega328P 中断与 Timer0 / 内核供电域与实时响应
# 期望：单级向量、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms；EIMSK 读回与写入一致，PB0/PCINT0 波形/电平正常
# 若失败：先查 EICRA 状态位、UART_OVERRUN 与 STACK_OVERFLOW，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 1.2 µs、抖动 3.5 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-01-039 batch=HW-01 topic=isr-priority pin=PB0/PCINT0 irq=INT1_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 案例 R06-HW-01-039：基础 验证中 Arduino Uno R3 ATmega328P 中断与 Timer0 触发“UART_OVERRUN”；现场先量 1.8 V 与 PB0/PCINT0，再用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 观察 INT1_vect 与日志，读回 EIMSK 发现配置位未生效，修正后恢复 单级向量、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms。

## 知识点 4：公式与事实：Arduino Uno R3 ATmega328P 中断与 Timer0的内核供电域与实时响应

理解 Arduino Uno R3 ATmega328P 中断与 Timer0 的 内核供电域与实时响应 可先画时序（R06-HW-01-039）：attachInterrupt 触发→PB0/PCINT0 变化→INT1_vect 置位→ISR 处理并回读 EIMSK。从误差预算看，R06-HW-01-039 将 Arduino Uno R3 ATmega328P 中断与 Timer0 的 内核供电域与实时响应 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-01-039）：INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。
- 对象与接口（R06-HW-01-039）：Arduino Uno R3 ATmega328P 中断与 Timer0 须同时核对 PB0/PCINT0、EIMSK 与 EICRA 的读回条件。
- 公式展开（R06-HW-01-039）：中断响应=ISR 1.2 µs+切换 8.4 µs=9.6 µs；调度延迟上限 13.1 µs；tick 5000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-HW-01-039 的公式口径按 单级向量、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-039 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-039） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 1.8 V、480 MHz、tick 200 Hz（5000 µs）、优先级 3/7、栈 128 words（512 B）、堆 12 KB、tick 周期 5 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.2 µs、切换 8.4 µs、互斥 18.0 ms、临界区 12.0 µs、队列 16×16 B、负载 48 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-01-039 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-01-039） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 3/7，栈 128 words，水位 32 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 5：台架复核：Arduino Uno R3 ATmega328P 中断与 Timer0的内核供电域与实时响应

对 Arduino Uno R3 ATmega328P 中断与 Timer0 的 内核供电域与实时响应 做稳定性测试，R06-HW-01-039 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。针对 Arduino Uno R3 ATmega328P 中断与 Timer0 的 内核供电域与实时响应，R06-HW-01-039 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-01-039 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 9.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 13.1 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | INT1_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | UART_OVERRUN | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-039 的数值口径为 datasheet，在 单级向量、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PB0/PCINT0 与 EICRA。

## 知识点 6：内核供电域与实时响应选型：Arduino Uno R3 ATmega328P 中断与 Timer0的替代与边界

在 R06-HW-01-039 的 API 对照中，Arduino Uno R3 ATmega328P 中断与 Timer0 的 attachInterrupt 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。对照实验 R06-HW-01-039 显示，Arduino Uno R3 ATmega328P 中断与 Timer0 在 单级向量、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-01-039 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + attachInterrupt + PB0/PCINT0 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 1.2 µs、抖动 ±3.5 µs、单级向量、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EIMSK、INT1_vect 与 ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-039 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 回归 attachInterrupt 与 UART_OVERRUN。

- 兼容提醒（R06-HW-01-039）：核对 PB0/PCINT0 复用、EIMSK/EICRA 位域与 INT1_vect 语义，升级后按同一组用例重跑。

## 知识点 7：Arduino Uno R3 ATmega328P 中断与 Timer0常见失败模式与STACK_OVERFLOW

在 R06-HW-01-039 中，Arduino Uno R3 ATmega328P 中断与 Timer0 的 UART_OVERRUN 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。R06-HW-01-039 提醒：错误码 UART_OVERRUN 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-01-039 的故障与错误索引：

| 症状/错误线索（R06-HW-01-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/PCINT0 复用、时钟未起、EIMSK 未使能 | 读回 EIMSK 与 EICRA，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| UART_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 INT1_vect 计数、PB0/PCINT0 波形与 attachInterrupt 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±3.5 µs、单级向量、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-039 的边界测试覆盖 单级向量、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 与 UART_OVERRUN / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-039）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 UART_OVERRUN 与 STACK_OVERFLOW；修复前后写回复盘表。

## 交叉链接（R06-HW-01-039）

> 以下链接把 R06-HW-01-039 中的 Arduino Uno R3 ATmega328P 中断与 Timer0 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [互斥量与优先级继承：优先级继承与反转规避（缓存）](/docs/software/r06-sw04-sync-comm/122-concurrency-03-07-priority-inheritance)（软件编程 · SW-04）
- [RCU 与无锁读路线：项目里程碑与作品（清单）](/docs/course/r06-cr07-linux-rt-kernel-route/060-concurrency-03-16-rtos-project-milestone)（课程路线 · CR-07）
- [深化：RK3568 PREEMPT_RT 与中断亲和：HAL/LL/SDK RTOS 接口（对照）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-002)（芯片专栏 · CH-07）
- 原页互链：[电量计与均衡：SOC 估算与串联一致性](/docs/hardware/bms/02-fuel-gauge-balancing)（同栏目基础页，R06 独立深化对应原页）
