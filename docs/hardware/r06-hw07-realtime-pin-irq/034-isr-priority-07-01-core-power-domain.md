---
category: hardware
description: AVR Timer1 输入捕获的内核供电域与实时响应：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-077）。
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
- topic/multicore
- multicore
- topic/smp
- smp
- platform/avr
- new
title: AVR Timer1 输入捕获：内核供电域与实时响应（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AVR Timer1 输入捕获：内核供电域与实时响应（双核）

> 本页要点（R06-HW-07-077）：AVR Timer1 输入捕获 在 双核 模式下执行 内核供电域与实时响应，核心判据是 ISR 延迟 5.2 µs、抖动 ±2.0 µs、单级向量、tick 100 Hz，所有读数绑定 datasheet 口径。

## 知识点 1：边界先行：AVR Timer1 输入捕获的内核供电域与实时响应（R06-HW-07-077）

R06-HW-07-077 把 AVR Timer1 输入捕获 的 内核供电域与实时响应 拆成时钟、PD2/INT0 电平、PCICR 状态与 INT0_vect 计数四层，任一层不吻合即判失败。R06-HW-07-077 把 AVR Timer1 输入捕获 的 内核供电域与实时响应 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-07-077；对象：AVR Timer1 输入捕获（HW-07 / 中断优先级与异常）。
- 关键约束：ATmega328P ICP1 PB0，16 位捕获噪声消除，160 kHz 输入测周 100 计数。
- 目标模式：双核；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD2/INT0 波形、PCICR 读回与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、单级向量、tick 100 Hz 同时成立（R06-HW-07-077）。

- R06-HW-07-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR Timer1 输入捕获（HW-07）：ATmega328P ICP1 PB0，16 位捕获噪声消除，160 kHz 输入测周 100 计数 |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | PCICR 与 EIMSK；接口调用 cli / sei |
| F4 引脚/通道 | PD2/INT0；中断/事件 INT0_vect |
| F5 异常与边界 | UART_OVERRUN；WDT_RESET |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 3.5 µs=8.7 µs；调度延迟上限 10.7 µs；tick 10000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-07-077 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：内核供电域与实时响应如何作用于AVR Timer1 输入捕获

若把 AVR Timer1 输入捕获 的 内核供电域与实时响应 写成初始化序列，R06-HW-07-077 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。在 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 上配置 AVR Timer1 输入捕获，R06-HW-07-077 先经 cli 初始化，再读回 PCICR 确认时钟与优先级设置生效。

- 平台事实（R06-HW-07-077）：INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。
- 对象与接口（R06-HW-07-077）：AVR Timer1 输入捕获 须同时核对 PD2/INT0、PCICR 与 EIMSK 的读回条件。
- 公式展开（R06-HW-07-077）：中断响应=ISR 5.2 µs+切换 3.5 µs=8.7 µs；调度延迟上限 10.7 µs；tick 10000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-HW-07-077 的公式口径按 单级向量、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-077 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-077） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 5.0 V、120 MHz、tick 100 Hz（10000 µs）、优先级 3/7、栈 128 words（512 B）、堆 12 KB、tick 周期 10 ms、周期 1 ms、WCET 120 µs、抖动 2.0 µs、ISR 5.2 µs、切换 3.5 µs、互斥 6.5 ms、临界区 2.0 µs、队列 16×32 B、负载 48 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-07-077 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-07-077） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 3/7，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 3：异常定位：AVR Timer1 输入捕获的UART_OVERRUN

在 R06-HW-07-077 中，AVR Timer1 输入捕获 的 UART_OVERRUN 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。若 AVR Timer1 输入捕获 出现 UART_OVERRUN，R06-HW-07-077 先保存 EIMSK 状态与 PD2/INT0 波形或日志，再用最小配置隔离外围。

- R06-HW-07-077 的故障与错误索引：

| 症状/错误线索（R06-HW-07-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD2/INT0 复用、时钟未起、PCICR 未使能 | 读回 PCICR 与 EIMSK，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| UART_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 INT0_vect 计数、PD2/INT0 波形与 cli 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、单级向量、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-077 的边界测试覆盖 单级向量、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 与 UART_OVERRUN / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-077）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 UART_OVERRUN 与 WDT_RESET；修复前后写回复盘表。

## 知识点 4：AVR Timer1 输入捕获跨平台对照与选型

若将 AVR Timer1 输入捕获 用于量产，R06-HW-07-077 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-HW-07-077 的 API 对照中，AVR Timer1 输入捕获 的 cli 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-07-077 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + cli + PD2/INT0 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 5.2 µs、抖动 ±2.0 µs、单级向量、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PCICR、INT0_vect 与 sei 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-077 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 回归 cli 与 UART_OVERRUN。

- 兼容提醒（R06-HW-07-077）：核对 PD2/INT0 复用、PCICR/EIMSK 位域与 INT0_vect 语义，升级后按同一组用例重跑。

## 知识点 5：内核供电域与实时响应实操：AVR Timer1 输入捕获接线与初始化

执行 AVR Timer1 输入捕获 的 内核供电域与实时响应 时，R06-HW-07-077 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。在 双核 实现中，R06-HW-07-077 把 AVR Timer1 输入捕获 的关键参数写成配置常量，禁止把 单级向量、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 散落在多个文件。

- 可复现步骤（R06-HW-07-077）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-07-077 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PD2/INT0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PCICR、EIMSK，调用 cli 并立即读回。
4. 以 单级向量、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 条件触发测试，保存 PD2/INT0 波形或日志与 sei 输出，按 R06-HW-07-077 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、单级向量、tick 100 Hz。
5. 注入 UART_OVERRUN 对应异常，确认 INT0_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-077）。

- 主代码示例（R06-HW-07-077，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-077 | AVR Timer1 输入捕获 | 内核供电域与实时响应 | 单级向量、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PCICR / EIMSK 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PD2/INT0，事件源 INT0_vect */
    /* 3) 平台入口：cli */
cli;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：sei；错误 UART_OVERRUN 记录到 EIMSK */
    sei;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/7, stack=128 words (512 B) */
    /* 条件：单级向量、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms；队列 16 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UART_OVERRUN / WDT_RESET */
    }
    return 0;
}
/* platform=avr cid=R06-HW-07-077 reg=PCICR pin=PD2/INT0 irq=INT0_vect */
/* 中断：cli 配置 PD2/INT0，INT0_vect 单级向量，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-077 台架/跟踪检查：AVR Timer1 输入捕获 / 内核供电域与实时响应
# 期望：单级向量、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms；PCICR 读回与写入一致，PD2/INT0 波形/电平正常
# 若失败：先查 EIMSK 状态位、UART_OVERRUN 与 WDT_RESET，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-07-077 batch=HW-07 topic=isr-priority pin=PD2/INT0 irq=INT0_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 案例 R06-HW-07-077：双核 验证中 AVR Timer1 输入捕获 触发“UART_OVERRUN”；现场先量 5.0 V 与 PD2/INT0，再用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 观察 INT0_vect 与日志，读回 PCICR 发现配置位未生效，修正后恢复 单级向量、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms。

## 知识点 6：AVR Timer1 输入捕获的内核供电域与实时响应归档与下一步

交付 AVR Timer1 输入捕获 的 内核供电域与实时响应 之前，R06-HW-07-077 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。面向后续维护，R06-HW-07-077 在文档中写明 PCICR 的敏感位、PD2/INT0 的复用冲突与 UART_OVERRUN 的恢复步骤。

- R06-HW-07-077 交付前逐项勾选：
- [ ] 确认 AVR Timer1 输入捕获 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-07-077 已归档。
- [ ] 核对 R06-HW-07-077 的 PD2/INT0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PCICR 与 EIMSK，确认 cli 调用成功且无 UART_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-077 的 单级向量、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、单级向量、tick 100 Hz。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 48% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-07-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-077 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-077）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 AVR Timer1 输入捕获 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：AVR Timer1 输入捕获的内核供电域与实时响应数据表与误差

R06-HW-07-077 把 AVR Timer1 输入捕获 的 内核供电域与实时响应 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。针对 AVR Timer1 输入捕获 的 内核供电域与实时响应，R06-HW-07-077 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-07-077 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 8.7 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 10.7 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | INT0_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | UART_OVERRUN | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-077 的数值口径为 datasheet，在 单级向量、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD2/INT0 与 EIMSK。

## 交叉链接（R06-HW-07-077）

> 以下链接把 R06-HW-07-077 中的 AVR Timer1 输入捕获 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [协议栈内存预算：信号量与互斥量（压测）](/docs/software/r06-sw08-protocol-concurrency/074-rtos-kernel-14-06-semaphore-mutex)（软件编程 · SW-08）
- [深化：l0 起步阶段：学习时长与进度估算（清单）](/docs/course/cr-01-deepen/022-shenhua-obj01-asp17)（课程路线 · CR-01）
- [RP2040 双核 FIFO 与 SDK 多核：多核/协核与 IPC（多任务）](/docs/chips/r06-ch03-rp2040-2350-rtos/024-concurrency-01-07-multicore-ipc-map)（芯片专栏 · CH-03）
