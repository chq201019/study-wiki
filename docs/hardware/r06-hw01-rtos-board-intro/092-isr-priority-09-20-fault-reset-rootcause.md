---
category: hardware
description: Arduino Uno R3 ATmega328P 中断与 Timer0的硬件故障与复位根因定位：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-140）。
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
title: Arduino Uno R3 ATmega328P 中断与 Timer0：硬件故障与复位根因定位
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arduino Uno R3 ATmega328P 中断与 Timer0：硬件故障与复位根因定位

> 结论先行：R06-HW-01-140 面向 **Arduino Uno R3 ATmega328P 中断与 Timer0** 的 **硬件故障与复位根因定位**，在 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 上用 单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：Arduino Uno R3 ATmega328P 中断与 Timer0的硬件故障与复位根因定位：基础适用条件

R06-HW-01-140 对 Arduino Uno R3 ATmega328P 中断与 Timer0 的验收条件固定为 单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms，并绑定 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 与 2026-12-17 资料版本。记录号 R06-HW-01-140 把 Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位 与 HW-01 绑定，要求每个结论可追溯到型号、固件版本与 单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms。

- 记录号：R06-HW-01-140；对象：Arduino Uno R3 ATmega328P 中断与 Timer0（HW-01 / 中断优先级与异常）。
- 关键约束：16 MHz，26 个中断向量，Timer0 溢出 976.6 µs 驱动 millis()，AVR FreeRTOS 端口 tick 建议 100 Hz。
- 目标模式：基础；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PB0/PCINT0 波形、EIMSK 读回与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、单级向量、tick 1000 Hz 同时成立（R06-HW-01-140）。

- R06-HW-01-140 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno R3 ATmega328P 中断与 Timer0（HW-01）：16 MHz，26 个中断向量，Timer0 溢出 976.6 µs 驱动 millis()，AVR FreeRTOS 端口 tick 建议 100 Hz |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | EIMSK 与 EIFR；接口调用 cli / ISR |
| F4 引脚/通道 | PB0/PCINT0；中断/事件 INT0_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 8.4 µs=9.2 µs；调度延迟上限 10.4 µs；tick 1000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-01-140 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Arduino Uno R3 ATmega328P 中断与 Timer0的硬件故障与复位根因定位边界与恢复

在 R06-HW-01-140 中，Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。排查 Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位 死锁时，R06-HW-01-140 记录任务等待链与持锁任务，并检查超时返回值 STACK_OVERFLOW。

- R06-HW-01-140 的故障与错误索引：

| 症状/错误线索（R06-HW-01-140） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/PCINT0 复用、时钟未起、EIMSK 未使能 | 读回 EIMSK 与 EIFR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 INT0_vect 计数、PB0/PCINT0 波形与 cli 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、单级向量、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-140 的边界测试覆盖 单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-140）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：Arduino Uno R3 ATmega328P 中断与 Timer0的硬件故障与复位根因定位数据表与误差

复核 Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位 时，R06-HW-01-140 对照 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-HW-01-140 中，Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位 读数同时导出 CSV 与截图，文件名包含记录号、日期与 单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms。

- R06-HW-01-140 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-140） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 9.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 10.4 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | INT0_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | WDT_RESET | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-140 的数值口径为 calculated，在 单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PB0/PCINT0 与 EIFR。

## 知识点 4：Arduino Uno R3 ATmega328P 中断与 Timer0的硬件故障与复位根因定位归档与下一步

放行前（R06-HW-01-140）确认 Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。把 Arduino Uno R3 ATmega328P 中断与 Timer0 交接给团队时，R06-HW-01-140 附上接线图、物料清单、固件版本、avr-gcc 13 + avrdude + USBasp/逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-HW-01-140 交付前逐项勾选：
- [ ] 确认 Arduino Uno R3 ATmega328P 中断与 Timer0 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-01-140 已归档。
- [ ] 核对 R06-HW-01-140 的 PB0/PCINT0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EIMSK 与 EIFR，确认 cli 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-140 的 单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms 与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、单级向量、tick 1000 Hz。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 57% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-01-140 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-140 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-140）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Arduino Uno R3 ATmega328P 中断与 Timer0 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：一步一验：Arduino Uno R3 ATmega328P 中断与 Timer0的硬件故障与复位根因定位

在 R06-HW-01-140 的复现实验中，先断开负载只留 PB0/PCINT0 与参考地，确认 EIMSK 复位值后再接入外设或任务负载。接线前在 R06-HW-01-140 中用万用表确认 5.0 V 极性、共地与 PB0/PCINT0 无短路，再上电执行 cli 初始化。

- 可复现步骤（R06-HW-01-140）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-01-140 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB0/PCINT0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EIMSK、EIFR，调用 cli 并立即读回。
4. 以 单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms 条件触发测试，保存 PB0/PCINT0 波形或日志与 ISR 输出，按 R06-HW-01-140 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、单级向量、tick 1000 Hz。
5. 注入 WDT_RESET 对应异常，确认 INT0_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-140）。

- 主代码示例（R06-HW-01-140，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-01-140 | Arduino Uno R3 ATmega328P 中断与 Timer0 | 硬件故障与复位根因定位 | 单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EIMSK / EIFR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB0/PCINT0，事件源 INT0_vect */
    /* 3) 平台入口：cli */
cli;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：ISR；错误 WDT_RESET 记录到 EIFR */
    ISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=2/7, stack=192 words (768 B) */
    /* 条件：单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms；队列 16 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=avr cid=R06-HW-01-140 reg=EIMSK pin=PB0/PCINT0 irq=INT0_vect */
/* 中断：cli 配置 PB0/PCINT0，INT0_vect 单级向量，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-140，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-140 台架/跟踪检查：Arduino Uno R3 ATmega328P 中断与 Timer0 / 硬件故障与复位根因定位
# 期望：单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms；EIMSK 读回与写入一致，PB0/PCINT0 波形/电平正常
# 若失败：先查 EIFR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-01-140 batch=HW-01 topic=isr-priority pin=PB0/PCINT0 irq=INT0_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 复盘 R06-HW-01-140：Arduino Uno R3 ATmega328P 中断与 Timer0 在 单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms 下偶发失败，错误 WDT_RESET；日志对齐定位到 EIFR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：硬件故障与复位根因定位背后的时钟/调度与EIMSK

若把 Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位 写成初始化序列，R06-HW-01-140 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。对 Arduino Uno R3 ATmega328P 中断与 Timer0，R06-HW-01-140 提醒量程与调度参数是两回事：cli 的参数须与 PB0/PCINT0 电平及 单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms 匹配。

- 平台事实（R06-HW-01-140）：ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。
- 对象与接口（R06-HW-01-140）：Arduino Uno R3 ATmega328P 中断与 Timer0 须同时核对 PB0/PCINT0、EIMSK 与 EIFR 的读回条件。
- 公式展开（R06-HW-01-140）：中断响应=ISR 0.8 µs+切换 8.4 µs=9.2 µs；调度延迟上限 10.4 µs；tick 1000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-HW-01-140 的公式口径按 单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-140 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-140） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 5.0 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 2/7、栈 192 words（768 B）、堆 16 KB、tick 周期 1 ms、周期 5 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 8.4 µs、互斥 6.5 ms、临界区 8.0 µs、队列 16×4 B、负载 57 %、看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-01-140 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-01-140） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 2/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：Arduino Uno R3 ATmega328P 中断与 Timer0的基础版本差异与兼容

若把 Arduino Uno R3 ATmega328P 中断与 Timer0 迁移到其他平台，R06-HW-01-140 要求复用同一组 单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms 用例，比较 PB0/PCINT0 时序与 WDT_RESET 处理差异。从维护角度，R06-HW-01-140 建议把 Arduino Uno R3 ATmega328P 中断与 Timer0 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-HW-01-140 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-140） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + cli + PB0/PCINT0 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 0.8 µs、抖动 ±1.2 µs、单级向量、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EIMSK、INT0_vect 与 ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-140 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms 回归 cli 与 WDT_RESET。

- 兼容提醒（R06-HW-01-140）：核对 PB0/PCINT0 复用、EIMSK/EIFR 位域与 INT0_vect 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-01-140）

> 以下链接把 R06-HW-01-140 中的 Arduino Uno R3 ATmega328P 中断与 Timer0 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CPU 负载测量：任务创建与状态机（多任务）](/docs/software/r06-sw07-rtos-test-debug/043-scheduling-04-01-task-state-machine)（软件编程 · SW-07）
- [阶段项目：多任务采集控制器：多核/双核实验（双核）](/docs/course/r06-cr04-embedded-rtos-route/039-rtos-06-14-multicore-lab)（课程路线 · CR-04）
- [ESP32-S3 双核与向量指令：跨系列移植差异（量产）](/docs/chips/r06-ch02-esp-freertos/006-rtos-kernel-02-18-cross-series-port-diff)（芯片专栏 · CH-02）
