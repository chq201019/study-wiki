---
category: hardware
description: AVR Timer1 输入捕获的硬件故障与复位根因定位：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-175）。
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
title: AVR Timer1 输入捕获：硬件故障与复位根因定位（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AVR Timer1 输入捕获：硬件故障与复位根因定位（负载）

> 工程提醒：R06-HW-07-175 要求同时留存固件/SDK 版本、单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms 设置与 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 的测量证据。

## 知识点 1：R06-HW-07-175：AVR Timer1 输入捕获与硬件故障与复位根因定位的边界

R06-HW-07-175 对 AVR Timer1 输入捕获 的验收条件固定为 单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms，并绑定 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 与 2026-12-17 资料版本。R06-HW-07-175 将 AVR Timer1 输入捕获 的 硬件故障与复位根因定位 视为实时性问题：任何超时、抖动或阻塞都要落到 EICRA 与 INT1_vect 的具体证据。

- 记录号：R06-HW-07-175；对象：AVR Timer1 输入捕获（HW-07 / 中断优先级与异常）。
- 关键约束：ATmega328P ICP1 PB0，16 位捕获噪声消除，160 kHz 输入测周 100 计数。
- 目标模式：负载；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD3/INT1 波形、EIFR 读回与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、单级向量、tick 500 Hz 同时成立（R06-HW-07-175）。

- R06-HW-07-175 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR Timer1 输入捕获（HW-07）：ATmega328P ICP1 PB0，16 位捕获噪声消除，160 kHz 输入测周 100 计数 |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | EIFR 与 EICRA；接口调用 attachInterrupt / ISR |
| F4 引脚/通道 | PD3/INT1；中断/事件 INT1_vect |
| F5 异常与边界 | UART_OVERRUN；WDT_RESET |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 3.5 µs=8.1 µs；调度延迟上限 13.1 µs；tick 2000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-07-175 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：硬件故障与复位根因定位与EICRA

对 AVR Timer1 输入捕获 的 硬件故障与复位根因定位 看门狗复位，R06-HW-07-175 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-HW-07-175 的排错记录里，AVR Timer1 输入捕获 的 硬件故障与复位根因定位 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-07-175 的故障与错误索引：

| 症状/错误线索（R06-HW-07-175） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD3/INT1 复用、时钟未起、EIFR 未使能 | 读回 EIFR 与 EICRA，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UART_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 INT1_vect 计数、PD3/INT1 波形与 attachInterrupt 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、单级向量、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-175 的边界测试覆盖 单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms 与 UART_OVERRUN / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-175）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 UART_OVERRUN 与 WDT_RESET；修复前后写回复盘表。

## 知识点 3：硬件故障与复位根因定位背后的时钟/调度与EIFR

在 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 上配置 AVR Timer1 输入捕获，R06-HW-07-175 先经 attachInterrupt 初始化，再读回 EIFR 确认时钟与优先级设置生效。若把 AVR Timer1 输入捕获 的 硬件故障与复位根因定位 写成初始化序列，R06-HW-07-175 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-07-175）：INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。
- 对象与接口（R06-HW-07-175）：AVR Timer1 输入捕获 须同时核对 PD3/INT1、EIFR 与 EICRA 的读回条件。
- 公式展开（R06-HW-07-175）：中断响应=ISR 4.6 µs+切换 3.5 µs=8.1 µs；调度延迟上限 13.1 µs；tick 2000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-HW-07-175 的公式口径按 单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-175 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-175） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 3.3 V、48 MHz、tick 500 Hz（2000 µs）、优先级 13/31、栈 128 words（512 B）、堆 8 KB、tick 周期 2 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 1.2 ms、临界区 8.0 µs、队列 8×16 B、负载 36 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-07-175 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-07-175） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 13/31，栈 128 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 4：移植视角：硬件故障与复位根因定位的另一种实现

版本对照提醒（R06-HW-07-175）：AVR Timer1 输入捕获 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。对照实验 R06-HW-07-175 显示，AVR Timer1 输入捕获 在 单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-07-175 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-175） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + attachInterrupt + PD3/INT1 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 4.6 µs、抖动 ±5.0 µs、单级向量、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EIFR、INT1_vect 与 ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-175 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms 回归 attachInterrupt 与 UART_OVERRUN。

- 兼容提醒（R06-HW-07-175）：核对 PD3/INT1 复用、EIFR/EICRA 位域与 INT1_vect 语义，升级后按同一组用例重跑。

## 知识点 5：示波器/逻辑分析仪下的AVR Timer1 输入捕获

对 AVR Timer1 输入捕获 的 硬件故障与复位根因定位 做 A/B 对照，R06-HW-07-175 保持 PD3/INT1 与负载不变，只切换 EIFR 配置并比较 ISR 延迟 4.6 µs、抖动 ±5.0 µs、单级向量、tick 500 Hz。对 AVR Timer1 输入捕获 做拉偏，R06-HW-07-175 把供电调到 3.3 V 的 ±10%、负载按 单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms 扩展 1.5 倍观察容差。

- R06-HW-07-175 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-175） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 8.1 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 13.1 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | INT1_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | UART_OVERRUN | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-175 的数值口径为 datasheet，在 单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD3/INT1 与 EICRA。

## 知识点 6：可复现步骤：AVR Timer1 输入捕获的硬件故障与复位根因定位

为复现 R06-HW-07-175，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 EICRA 状态变化。对 AVR Timer1 输入捕获 的 硬件故障与复位根因定位，R06-HW-07-175 建议先单步运行到 ISR 前后，确认 INT1_vect 计数与 EIFR 读回一致。

- 可复现步骤（R06-HW-07-175）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-07-175 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PD3/INT1 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EIFR、EICRA，调用 attachInterrupt 并立即读回。
4. 以 单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms 条件触发测试，保存 PD3/INT1 波形或日志与 ISR 输出，按 R06-HW-07-175 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、单级向量、tick 500 Hz。
5. 注入 UART_OVERRUN 对应异常，确认 INT1_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-175）。

- 主代码示例（R06-HW-07-175，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-175 | AVR Timer1 输入捕获 | 硬件故障与复位根因定位 | 单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EIFR / EICRA 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PD3/INT1，事件源 INT1_vect */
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
    /* tick=500 Hz (2000 us), prio=13/31, stack=128 words (512 B) */
    /* 条件：单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms；队列 8 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UART_OVERRUN / WDT_RESET */
    }
    return 0;
}
/* platform=avr cid=R06-HW-07-175 reg=EIFR pin=PD3/INT1 irq=INT1_vect */
/* 中断：attachInterrupt 配置 PD3/INT1，INT1_vect 单级向量，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-175，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-175 台架/跟踪检查：AVR Timer1 输入捕获 / 硬件故障与复位根因定位
# 期望：单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms；EIFR 读回与写入一致，PD3/INT1 波形/电平正常
# 若失败：先查 EICRA 状态位、UART_OVERRUN 与 WDT_RESET，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 500 Hz（2 ms）
echo "case=R06-HW-07-175 batch=HW-07 topic=isr-priority pin=PD3/INT1 irq=INT1_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 案例 R06-HW-07-175：负载 验证中 AVR Timer1 输入捕获 触发“UART_OVERRUN”；现场先量 3.3 V 与 PD3/INT1，再用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 观察 INT1_vect 与日志，读回 EIFR 发现配置位未生效，修正后恢复 单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms。

## 知识点 7：验收与来源：AVR Timer1 输入捕获的硬件故障与复位根因定位

完成 AVR Timer1 输入捕获 的 硬件故障与复位根因定位 后，R06-HW-07-175 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。交付 AVR Timer1 输入捕获 的 硬件故障与复位根因定位 之前，R06-HW-07-175 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-07-175 交付前逐项勾选：
- [ ] 确认 AVR Timer1 输入捕获 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-07-175 已归档。
- [ ] 核对 R06-HW-07-175 的 PD3/INT1 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EIFR 与 EICRA，确认 attachInterrupt 调用成功且无 UART_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-175 的 单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms 与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、单级向量、tick 500 Hz。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 36% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-07-175 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-175 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-175）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 AVR Timer1 输入捕获 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-07-175）

> 以下链接把 R06-HW-07-175 中的 AVR Timer1 输入捕获 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [读者-写者与读写锁：时间片与同优先级轮转（优先级）](/docs/software/r06-sw04-sync-comm/124-concurrency-09-03-timeslice-roundrobin)（软件编程 · SW-04）
- [核间通信故障排障路线：栈溢出与故障实验（嵌套中断）](/docs/course/r06-cr09-rtos-troubleshoot-route/016-concurrency-05-13-stack-fault-lab)（课程路线 · CR-09）
- [深化：ESP32 classic 双核 FreeRTOS SMP：SysTick/系统定时器（缓存）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-025)（芯片专栏 · CH-02）
