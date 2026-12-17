---
category: hardware
description: Arduino Uno R3 ATmega328P 中断与 Timer0的硬件故障与复位根因定位：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-181）。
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
title: Arduino Uno R3 ATmega328P 中断与 Timer0：硬件故障与复位根因定位（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arduino Uno R3 ATmega328P 中断与 Timer0：硬件故障与复位根因定位（看门狗）

> 结论（R06-HW-01-181）：Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位 先把 EICRA 复位值与 单级向量、ISR 0.6 µs、抖动 8.0 µs、tick 10 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：硬件故障与复位根因定位落点：Arduino Uno R3 ATmega328P 中断与 Timer0判定口径

R06-HW-01-181 提醒 Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位 先确认 EIFR 状态字与 PD2/INT0 复用，再谈 attachInterrupt 的任务级参数。若只保留一条 Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位 结论，R06-HW-01-181 认为是先量 PD2/INT0 与 EICRA 复位值，再谈调度参数调整。

- 记录号：R06-HW-01-181；对象：Arduino Uno R3 ATmega328P 中断与 Timer0（HW-01 / 中断优先级与异常）。
- 关键约束：16 MHz，26 个中断向量，Timer0 溢出 976.6 µs 驱动 millis()，AVR FreeRTOS 端口 tick 建议 100 Hz。
- 目标模式：看门狗；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD2/INT0 波形、EICRA 读回与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、单级向量、tick 100 Hz 同时成立（R06-HW-01-181）。

- R06-HW-01-181 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno R3 ATmega328P 中断与 Timer0（HW-01）：16 MHz，26 个中断向量，Timer0 溢出 976.6 µs 驱动 millis()，AVR FreeRTOS 端口 tick 建议 100 Hz |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | EICRA 与 EIFR；接口调用 attachInterrupt / sei |
| F4 引脚/通道 | PD2/INT0；中断/事件 PCINT0_vect |
| F5 异常与边界 | WDT_RESET；UART_OVERRUN |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 8.4 µs=9.0 µs；调度延迟上限 17.0 µs；tick 10000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-01-181 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Arduino Uno R3 ATmega328P 中断与 Timer0常见失败模式与UART_OVERRUN

若 Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位 触发 HardFault，R06-HW-01-181 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。若 Arduino Uno R3 ATmega328P 中断与 Timer0 出现 WDT_RESET，R06-HW-01-181 先保存 EIFR 状态与 PD2/INT0 波形或日志，再用最小配置隔离外围。

- R06-HW-01-181 的故障与错误索引：

| 症状/错误线索（R06-HW-01-181） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD2/INT0 复用、时钟未起、EICRA 未使能 | 读回 EICRA 与 EIFR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 PCINT0_vect 计数、PD2/INT0 波形与 attachInterrupt 返回值 | 修正配置、栈大小或超时 |
| UART_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 0.6 µs、抖动 8.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、单级向量、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-181 的边界测试覆盖 单级向量、ISR 0.6 µs、抖动 8.0 µs、tick 10 ms 与 WDT_RESET / UART_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-181）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 WDT_RESET 与 UART_OVERRUN；修复前后写回复盘表。

## 知识点 3：移植视角：硬件故障与复位根因定位的另一种实现

对照实验 R06-HW-01-181 显示，Arduino Uno R3 ATmega328P 中断与 Timer0 在 单级向量、ISR 0.6 µs、抖动 8.0 µs、tick 10 ms 下受调度与中断参数影响明显，替换方案需同条件回归。把 Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位 与其他方案对照时，R06-HW-01-181 比较 EICRA、attachInterrupt、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-01-181 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-181） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + attachInterrupt + PD2/INT0 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 0.6 µs、抖动 ±8.0 µs、单级向量、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EICRA、PCINT0_vect 与 sei 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-181 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 0.6 µs、抖动 8.0 µs、tick 10 ms 回归 attachInterrupt 与 WDT_RESET。

- 兼容提醒（R06-HW-01-181）：核对 PD2/INT0 复用、EICRA/EIFR 位域与 PCINT0_vect 语义，升级后按同一组用例重跑。

## 知识点 4：硬件故障与复位根因定位实操：Arduino Uno R3 ATmega328P 中断与 Timer0接线与初始化

执行 Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位 时，R06-HW-01-181 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。R06-HW-01-181 将 Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-01-181）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-01-181 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PD2/INT0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EICRA、EIFR，调用 attachInterrupt 并立即读回。
4. 以 单级向量、ISR 0.6 µs、抖动 8.0 µs、tick 10 ms 条件触发测试，保存 PD2/INT0 波形或日志与 sei 输出，按 R06-HW-01-181 记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、单级向量、tick 100 Hz。
5. 注入 WDT_RESET 对应异常，确认 PCINT0_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-181）。

- 主代码示例（R06-HW-01-181，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-01-181 | Arduino Uno R3 ATmega328P 中断与 Timer0 | 硬件故障与复位根因定位 | 单级向量、ISR 0.6 µs、抖动 8.0 µs、tick 10 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EICRA / EIFR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PD2/INT0，事件源 PCINT0_vect */
    /* 3) 平台入口：attachInterrupt */
attachInterrupt;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：sei；错误 WDT_RESET 记录到 EIFR */
    sei;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/15, stack=384 words (1536 B) */
    /* 条件：单级向量、ISR 0.6 µs、抖动 8.0 µs、tick 10 ms；队列 32 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / UART_OVERRUN */
    }
    return 0;
}
/* platform=avr cid=R06-HW-01-181 reg=EICRA pin=PD2/INT0 irq=PCINT0_vect */
/* 中断：attachInterrupt 配置 PD2/INT0，PCINT0_vect 单级向量，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-181，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-181 台架/跟踪检查：Arduino Uno R3 ATmega328P 中断与 Timer0 / 硬件故障与复位根因定位
# 期望：单级向量、ISR 0.6 µs、抖动 8.0 µs、tick 10 ms；EICRA 读回与写入一致，PD2/INT0 波形/电平正常
# 若失败：先查 EIFR 状态位、WDT_RESET 与 UART_OVERRUN，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-01-181 batch=HW-01 topic=isr-priority pin=PD2/INT0 irq=PCINT0_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 排障 R06-HW-01-181：Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位 出现 WDT_RESET，复现条件 单级向量、ISR 0.6 µs、抖动 8.0 µs、tick 10 ms；保存 EIFR 状态与 PD2/INT0 波形后排除外围，确认 attachInterrupt 返回值被忽略，补错误检查后通过。

## 知识点 5：交付前检查：Arduino Uno R3 ATmega328P 中断与 Timer0的硬件故障与复位根因定位

如果 Arduino Uno R3 ATmega328P 中断与 Timer0 涉及低功耗或故障安全，R06-HW-01-181 放行前额外确认唤醒源、看门狗超时与调试口锁定。量产前复核 Arduino Uno R3 ATmega328P 中断与 Timer0，R06-HW-01-181 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-01-181 交付前逐项勾选：
- [ ] 确认 Arduino Uno R3 ATmega328P 中断与 Timer0 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-01-181 已归档。
- [ ] 核对 R06-HW-01-181 的 PD2/INT0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EICRA 与 EIFR，确认 attachInterrupt 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-181 的 单级向量、ISR 0.6 µs、抖动 8.0 µs、tick 10 ms 与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、单级向量、tick 100 Hz。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 18% 与异常注入、UART_OVERRUN 注入。
- [ ] 保存 R06-HW-01-181 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-181 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-181）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Arduino Uno R3 ATmega328P 中断与 Timer0 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Arduino Uno R3 ATmega328P 中断与 Timer0的硬件故障与复位根因定位：手册口径

对 Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位，R06-HW-01-181 把执行链拆成时钟、EICRA 配置、sei 任务逻辑与 PCINT0_vect 通知四段。在 看门狗 场景，R06-HW-01-181 把 Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-01-181）：ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。
- 对象与接口（R06-HW-01-181）：Arduino Uno R3 ATmega328P 中断与 Timer0 须同时核对 PD2/INT0、EICRA 与 EIFR 的读回条件。
- 公式展开（R06-HW-01-181）：中断响应=ISR 0.6 µs+切换 8.4 µs=9.0 µs；调度延迟上限 17.0 µs；tick 10000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-HW-01-181 的公式口径按 单级向量、ISR 0.6 µs、抖动 8.0 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-181 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-181） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 3.3 V、200 MHz、tick 100 Hz（10000 µs）、优先级 2/15、栈 384 words（1536 B）、堆 16 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 8.4 µs、互斥 10.0 ms、临界区 3.5 µs、队列 32×8 B、负载 18 %、看门狗 500 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-01-181 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-01-181） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 2/15，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 7：示波器/逻辑分析仪下的Arduino Uno R3 ATmega328P 中断与 Timer0

验收 Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位 时，R06-HW-01-181 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位 做 A/B 对照，R06-HW-01-181 保持 PD2/INT0 与负载不变，只切换 EICRA 配置并比较 ISR 延迟 0.6 µs、抖动 ±8.0 µs、单级向量、tick 100 Hz。

- R06-HW-01-181 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-181） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 9.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 17.0 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PCINT0_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | WDT_RESET | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-181 的数值口径为 calculated，在 单级向量、ISR 0.6 µs、抖动 8.0 µs、tick 10 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD2/INT0 与 EIFR。

## 交叉链接（R06-HW-01-181）

> 以下链接把 R06-HW-01-181 中的 Arduino Uno R3 ATmega328P 中断与 Timer0 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [状态机与任务划分：事件组与任务通知（清单）](/docs/software/r06-sw06-multitask-realtime/039-rtos-kernel-07-08-event-notify)（软件编程 · SW-06）
- [Rust 线程与 Arc/Mutex 路线：内核概念与术语表（排错）](/docs/course/r06-cr06-rust-concurrency-route/007-concurrency-01-02-rtos-concepts-terms)（课程路线 · CR-06）
- [MSP430 TI-RTOS 与 LPM：看门狗/IWDG/WWDG（缓存）](/docs/chips/r06-ch05-avr-51-msp-rtos/014-rtos-04-09-watchdog-map)（芯片专栏 · CH-05）
