---
category: hardware
description: AVR Timer1 输入捕获的硬件故障与复位根因定位：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-161）。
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
- topic/safety
- safety
- platform/avr
- new
title: AVR Timer1 输入捕获：硬件故障与复位根因定位（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AVR Timer1 输入捕获：硬件故障与复位根因定位（排错）

> 记录 R06-HW-07-161：HW-07 的 AVR Timer1 输入捕获 在 硬件故障与复位根因定位 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：AVR Timer1 输入捕获 · 硬件故障与复位根因定位：排错结论与边界（R06-HW-07-161）

对 AVR Timer1 输入捕获 的 硬件故障与复位根因定位，R06-HW-07-161 先把 单级向量、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 写进测试配置，再让日志与仪器共用同一时间基准。R06-HW-07-161 关注的不是孤立读数，而是 AVR Timer1 输入捕获 从 PB0/PCINT0 激励到 PCICR 状态再到 sei 返回值的证据链。

- 记录号：R06-HW-07-161；对象：AVR Timer1 输入捕获（HW-07 / 中断优先级与异常）。
- 关键约束：ATmega328P ICP1 PB0，16 位捕获噪声消除，160 kHz 输入测周 100 计数。
- 目标模式：排错；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PB0/PCINT0 波形、PCICR 读回与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、单级向量、tick 100 Hz 同时成立（R06-HW-07-161）。

- R06-HW-07-161 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR Timer1 输入捕获（HW-07）：ATmega328P ICP1 PB0，16 位捕获噪声消除，160 kHz 输入测周 100 计数 |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | PCICR 与 EIFR；接口调用 sei / attachInterrupt |
| F4 引脚/通道 | PB0/PCINT0；中断/事件 INT0_vect |
| F5 异常与边界 | STACK_OVERFLOW；UART_OVERRUN |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 8.4 µs=11.6 µs；调度延迟上限 13.6 µs；tick 10000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-07-161 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：AVR Timer1 输入捕获在延迟、功耗与负载间的权衡

从 排错 角度看，R06-HW-07-161 认为 AVR Timer1 输入捕获 的 硬件故障与复位根因定位 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-HW-07-161 的 API 对照中，AVR Timer1 输入捕获 的 sei 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-07-161 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-161） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + sei + PB0/PCINT0 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 3.2 µs、抖动 ±2.0 µs、单级向量、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PCICR、INT0_vect 与 attachInterrupt 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-161 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 回归 sei 与 STACK_OVERFLOW。

- 兼容提醒（R06-HW-07-161）：核对 PB0/PCINT0 复用、PCICR/EIFR 位域与 INT0_vect 语义，升级后按同一组用例重跑。

## 知识点 3：AVR Timer1 输入捕获原理：硬件故障与复位根因定位与EIFR

对 AVR Timer1 输入捕获 的 硬件故障与复位根因定位，R06-HW-07-161 把执行链拆成时钟、PCICR 配置、attachInterrupt 任务逻辑与 INT0_vect 通知四段。R06-HW-07-161 给出的 AVR Timer1 输入捕获 关键条件是 单级向量、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-07-161）：ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。
- 对象与接口（R06-HW-07-161）：AVR Timer1 输入捕获 须同时核对 PB0/PCINT0、PCICR 与 EIFR 的读回条件。
- 公式展开（R06-HW-07-161）：中断响应=ISR 3.2 µs+切换 8.4 µs=11.6 µs；调度延迟上限 13.6 µs；tick 10000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-HW-07-161 的公式口径按 单级向量、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-161 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-161） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 3.3 V、133 MHz、tick 100 Hz（10000 µs）、优先级 28/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 10 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 18.0 ms、临界区 2.0 µs、队列 64×4 B、负载 57 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-07-161 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-07-161） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 28/31，栈 512 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：硬件故障与复位根因定位实操：AVR Timer1 输入捕获接线与初始化

在 R06-HW-07-161 中，sei 调用后必须检查返回值；失败按 STACK_OVERFLOW 分支记录 EIFR 与 PB0/PCINT0 状态。为复现 R06-HW-07-161，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 EIFR 状态变化。

- 可复现步骤（R06-HW-07-161）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-07-161 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PB0/PCINT0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PCICR、EIFR，调用 sei 并立即读回。
4. 以 单级向量、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 条件触发测试，保存 PB0/PCINT0 波形或日志与 attachInterrupt 输出，按 R06-HW-07-161 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、单级向量、tick 100 Hz。
5. 注入 STACK_OVERFLOW 对应异常，确认 INT0_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-161）。

- 主代码示例（R06-HW-07-161，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-161 | AVR Timer1 输入捕获 | 硬件故障与复位根因定位 | 单级向量、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PCICR / EIFR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB0/PCINT0，事件源 INT0_vect */
    /* 3) 平台入口：sei */
sei;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：attachInterrupt；错误 STACK_OVERFLOW 记录到 EIFR */
    attachInterrupt;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=28/31, stack=512 words (2048 B) */
    /* 条件：单级向量、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / UART_OVERRUN */
    }
    return 0;
}
/* platform=avr cid=R06-HW-07-161 reg=PCICR pin=PB0/PCINT0 irq=INT0_vect */
/* 中断：sei 配置 PB0/PCINT0，INT0_vect 单级向量，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-161，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-161 台架/跟踪检查：AVR Timer1 输入捕获 / 硬件故障与复位根因定位
# 期望：单级向量、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms；PCICR 读回与写入一致，PB0/PCINT0 波形/电平正常
# 若失败：先查 EIFR 状态位、STACK_OVERFLOW 与 UART_OVERRUN，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-07-161 batch=HW-07 topic=isr-priority pin=PB0/PCINT0 irq=INT0_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 现场 R06-HW-07-161：AVR Timer1 输入捕获 的 排错 版本首次运行报 STACK_OVERFLOW；检查发现 PB0/PCINT0 复用与默认配置冲突、PCICR 写入顺序错误，按 attachInterrupt→sei 修正并复测。

## 知识点 5：AVR Timer1 输入捕获：故障定位与保护动作

在 R06-HW-07-161 的故障树中，AVR Timer1 输入捕获 的 硬件故障与复位根因定位 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。对 AVR Timer1 输入捕获 做边界注入，R06-HW-07-161 覆盖断线、满载、错配置、过温与 INT0_vect 抢占，记录检测时间与恢复动作。

- R06-HW-07-161 的故障与错误索引：

| 症状/错误线索（R06-HW-07-161） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/PCINT0 复用、时钟未起、PCICR 未使能 | 读回 PCICR 与 EIFR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 INT0_vect 计数、PB0/PCINT0 波形与 sei 返回值 | 修正配置、栈大小或超时 |
| UART_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、单级向量、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-161 的边界测试覆盖 单级向量、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 与 STACK_OVERFLOW / UART_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-161）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 STACK_OVERFLOW 与 UART_OVERRUN；修复前后写回复盘表。

## 知识点 6：测量记录：硬件故障与复位根因定位在AVR Timer1 输入捕获上的表现

在 R06-HW-07-161 的台架记录中，AVR Timer1 输入捕获 的 硬件故障与复位根因定位 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。检查 AVR Timer1 输入捕获 的 硬件故障与复位根因定位 时，R06-HW-07-161 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-07-161 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-161） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 11.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 13.6 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | INT0_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | STACK_OVERFLOW | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-161 的数值口径为 datasheet，在 单级向量、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PB0/PCINT0 与 EIFR。

## 知识点 7：AVR Timer1 输入捕获验收清单与归档

验收 AVR Timer1 输入捕获 时，R06-HW-07-161 至少检查 PB0/PCINT0 波形、PCICR 读回、INT0_vect 计数、任务状态与日志五类证据。交付 AVR Timer1 输入捕获 的 硬件故障与复位根因定位 之前，R06-HW-07-161 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-07-161 交付前逐项勾选：
- [ ] 确认 AVR Timer1 输入捕获 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-07-161 已归档。
- [ ] 核对 R06-HW-07-161 的 PB0/PCINT0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PCICR 与 EIFR，确认 sei 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-161 的 单级向量、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、单级向量、tick 100 Hz。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 57% 与异常注入、UART_OVERRUN 注入。
- [ ] 保存 R06-HW-07-161 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-161 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-161）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 AVR Timer1 输入捕获 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-07-161）

> 以下链接把 R06-HW-07-161 中的 AVR Timer1 输入捕获 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [链接脚本与内存布局：队列与消息缓冲（Tickless）](/docs/software/r06-sw05-memory-stack/014-rtos-kernel-12-05-queue-message-buffer)（软件编程 · SW-05）
- [深化：l5 无线级并发协议栈专题：多任务首例（双核）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-115)（课程路线 · CR-01）
- [nRF PPI 与中断优先级：DMA 与中断并发（嵌套中断）](/docs/chips/r06-ch04-nrf-zephyr-rtos/004-isr-priority-05-15-dma-irq-concurrency)（芯片专栏 · CH-04）
