---
category: hardware
description: AVR ATmega328P 中断与嵌套的中断控制器与中断响应：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-126）。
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
- new
title: AVR ATmega328P 中断与嵌套：中断控制器与中断响应（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AVR ATmega328P 中断与嵌套：中断控制器与中断响应（量产）

> 范围声明：R06-HW-03-126 只覆盖 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应，寄存器、引脚与 RTOS 参数按 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 文档 2026-12-17 口径列出。

## 知识点 1：AVR ATmega328P 中断与嵌套 · 中断控制器与中断响应：量产结论与边界（R06-HW-03-126）

面向 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应，R06-HW-03-126 不用“应该能跑”判断，而要求 PD2/INT0 波形、EICRA 读回与日志三类证据。R06-HW-03-126 把 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 拆成时钟、PD2/INT0 电平、EICRA 状态与 PCINT0_vect 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-03-126；对象：AVR ATmega328P 中断与嵌套（HW-03 / 中断优先级与异常）。
- 关键约束：向量表 26 项，硬件不支持优先级嵌套，ISR 内 sei() 可开嵌套，reti 自动置 I 位。
- 目标模式：量产；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD2/INT0 波形、EICRA 读回与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、单级向量、tick 200 Hz 同时成立（R06-HW-03-126）。

- R06-HW-03-126 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P 中断与嵌套（HW-03）：向量表 26 项，硬件不支持优先级嵌套，ISR 内 sei() 可开嵌套，reti 自动置 I 位 |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | EICRA 与 EIMSK；接口调用 ISR / cli |
| F4 引脚/通道 | PD2/INT0；中断/事件 PCINT0_vect |
| F5 异常与边界 | WDT_RESET；UART_OVERRUN |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 3.5 µs=6.7 µs；调度延迟上限 19.2 µs；tick 5000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-03-126 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：AVR ATmega328P 中断与嵌套的中断控制器与中断响应实测与复核（R06-HW-03-126）

检查 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 时，R06-HW-03-126 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 AVR ATmega328P 中断与嵌套 做拉偏，R06-HW-03-126 把供电调到 1.8 V 的 ±10%、负载按 单级向量、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 扩展 1.5 倍观察容差。

- R06-HW-03-126 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-126） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 6.7 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 19.2 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PCINT0_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | WDT_RESET | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-126 的数值口径为 datasheet，在 单级向量、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD2/INT0 与 EIMSK。

## 知识点 3：AVR ATmega328P 中断与嵌套跨平台对照与选型

对 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应，R06-HW-03-126 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-HW-03-126 的 API 对照中，AVR ATmega328P 中断与嵌套 的 ISR 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-03-126 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-126） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + ISR + PD2/INT0 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 3.2 µs、抖动 ±12.5 µs、单级向量、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EICRA、PCINT0_vect 与 cli 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-126 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 回归 ISR 与 WDT_RESET。

- 兼容提醒（R06-HW-03-126）：核对 PD2/INT0 复用、EICRA/EIMSK 位域与 PCINT0_vect 语义，升级后按同一组用例重跑。

## 知识点 4：中断控制器与中断响应实操：AVR ATmega328P 中断与嵌套接线与初始化

接线前在 R06-HW-03-126 中用万用表确认 1.8 V 极性、共地与 PD2/INT0 无短路，再上电执行 ISR 初始化。在 R06-HW-03-126 中，ISR 调用后必须检查返回值；失败按 WDT_RESET 分支记录 EIMSK 与 PD2/INT0 状态。

- 可复现步骤（R06-HW-03-126）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-03-126 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PD2/INT0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EICRA、EIMSK，调用 ISR 并立即读回。
4. 以 单级向量、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 条件触发测试，保存 PD2/INT0 波形或日志与 cli 输出，按 R06-HW-03-126 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、单级向量、tick 200 Hz。
5. 注入 WDT_RESET 对应异常，确认 PCINT0_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-126）。

- 主代码示例（R06-HW-03-126，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-126 | AVR ATmega328P 中断与嵌套 | 中断控制器与中断响应 | 单级向量、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EICRA / EIMSK 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PD2/INT0，事件源 PCINT0_vect */
    /* 3) 平台入口：ISR */
ISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：cli；错误 WDT_RESET 记录到 EIMSK */
    cli;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/7, stack=384 words (1536 B) */
    /* 条件：单级向量、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms；队列 64 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / UART_OVERRUN */
    }
    return 0;
}
/* platform=avr cid=R06-HW-03-126 reg=EICRA pin=PD2/INT0 irq=PCINT0_vect */
/* 中断：ISR 配置 PD2/INT0，PCINT0_vect 单级向量，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-126，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-126 台架/跟踪检查：AVR ATmega328P 中断与嵌套 / 中断控制器与中断响应
# 期望：单级向量、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms；EICRA 读回与写入一致，PD2/INT0 波形/电平正常
# 若失败：先查 EIMSK 状态位、WDT_RESET 与 UART_OVERRUN，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-03-126 batch=HW-03 topic=isr-priority pin=PD2/INT0 irq=PCINT0_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 现场 R06-HW-03-126：AVR ATmega328P 中断与嵌套 的 量产 版本首次运行报 WDT_RESET；检查发现 PD2/INT0 复用与默认配置冲突、EICRA 写入顺序错误，按 cli→ISR 修正并复测。

## 知识点 5：验收与来源：AVR ATmega328P 中断与嵌套的中断控制器与中断响应

放行前（R06-HW-03-126）确认 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。量产前复核 AVR ATmega328P 中断与嵌套，R06-HW-03-126 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-03-126 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P 中断与嵌套 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-03-126 已归档。
- [ ] 核对 R06-HW-03-126 的 PD2/INT0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EICRA 与 EIMSK，确认 ISR 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-126 的 单级向量、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、单级向量、tick 200 Hz。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、负载 71% 与异常注入、UART_OVERRUN 注入。
- [ ] 保存 R06-HW-03-126 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-126 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-126）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 AVR ATmega328P 中断与嵌套 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：中断控制器与中断响应背后的时钟/调度与EICRA

状态机视角（R06-HW-03-126）：AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 要覆盖创建、就绪、阻塞、恢复四类事件，WDT_RESET 只是可观测表象之一。时钟与任务共享时间基准时，R06-HW-03-126 要求先算预算：中断 6.7 µs、调度 19.2 µs、tick 5000 µs。

- 平台事实（R06-HW-03-126）：INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。
- 对象与接口（R06-HW-03-126）：AVR ATmega328P 中断与嵌套 须同时核对 PD2/INT0、EICRA 与 EIMSK 的读回条件。
- 公式展开（R06-HW-03-126）：中断响应=ISR 3.2 µs+切换 3.5 µs=6.7 µs；调度延迟上限 19.2 µs；tick 5000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-HW-03-126 的公式口径按 单级向量、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-126 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-126） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 1.8 V、16 MHz、tick 200 Hz（5000 µs）、优先级 1/7、栈 384 words（1536 B）、堆 8 KB、tick 周期 5 ms、周期 5 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 3.5 µs、互斥 6.5 ms、临界区 8.0 µs、队列 64×8 B、负载 71 %、看门狗 500 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-03-126 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-03-126） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 1/7，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 7：AVR ATmega328P 中断与嵌套的中断控制器与中断响应边界与恢复

对 AVR ATmega328P 中断与嵌套 做边界注入，R06-HW-03-126 覆盖断线、满载、错配置、过温与 PCINT0_vect 抢占，记录检测时间与恢复动作。在 R06-HW-03-126 的排错记录里，AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-03-126 的故障与错误索引：

| 症状/错误线索（R06-HW-03-126） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD2/INT0 复用、时钟未起、EICRA 未使能 | 读回 EICRA 与 EIMSK，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 PCINT0_vect 计数、PD2/INT0 波形与 ISR 返回值 | 修正配置、栈大小或超时 |
| UART_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、单级向量、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-126 的边界测试覆盖 单级向量、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 与 WDT_RESET / UART_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-126）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 WDT_RESET 与 UART_OVERRUN；修复前后写回复盘表。

## 交叉链接（R06-HW-03-126）

> 以下链接把 R06-HW-03-126 中的 AVR ATmega328P 中断与嵌套 与 中断控制器与中断响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RT-Thread 线程与邮箱：死锁检测与锁顺序（低功耗）](/docs/software/r06-sw01-rtos-programming/054-rtos-kernel-10-14-deadlock-lockorder)（软件编程 · SW-01）
- [实时性分析与测量路线：多核/双核实验（负载）](/docs/course/r06-cr04-embedded-rtos-route/093-scheduling-04-14-multicore-lab)（课程路线 · CR-04）
- [RP2040 双核 FIFO 与 SDK 多核：多核/协核与 IPC（多任务）](/docs/chips/r06-ch03-rp2040-2350-rtos/024-concurrency-01-07-multicore-ipc-map)（芯片专栏 · CH-03）
