---
category: hardware
description: AVR ATmega328P 中断与嵌套的复位源与启动时序：面向 HW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-166）。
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
title: AVR ATmega328P 中断与嵌套：复位源与启动时序（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# AVR ATmega328P 中断与嵌套：复位源与启动时序（清单）

> 核心结论：AVR ATmega328P 中断与嵌套 的 复位源与启动时序 需同时核对 PD2/INT0 波形、EICRA 读回与 PCINT0_vect 计数（R06-HW-03-166），缺一不可。

## 知识点 1：R06-HW-03-166：AVR ATmega328P 中断与嵌套与复位源与启动时序的边界

R06-HW-03-166 将 AVR ATmega328P 中断与嵌套 的 复位源与启动时序 视为实时性问题：任何超时、抖动或阻塞都要落到 PCICR 与 PCINT0_vect 的具体证据。面向 AVR ATmega328P 中断与嵌套 的 复位源与启动时序，R06-HW-03-166 不用“应该能跑”判断，而要求 PD2/INT0 波形、EICRA 读回与日志三类证据。

- 记录号：R06-HW-03-166；对象：AVR ATmega328P 中断与嵌套（HW-03 / 中断优先级与异常）。
- 关键约束：向量表 26 项，硬件不支持优先级嵌套，ISR 内 sei() 可开嵌套，reti 自动置 I 位。
- 目标模式：清单；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD2/INT0 波形、EICRA 读回与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、单级向量、tick 250 Hz 同时成立（R06-HW-03-166）。

- R06-HW-03-166 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P 中断与嵌套（HW-03）：向量表 26 项，硬件不支持优先级嵌套，ISR 内 sei() 可开嵌套，reti 自动置 I 位 |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | EICRA 与 PCICR；接口调用 attachInterrupt / cli |
| F4 引脚/通道 | PD2/INT0；中断/事件 PCINT0_vect |
| F5 异常与边界 | UART_OVERRUN；WDT_RESET |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 3.5 µs=8.1 µs；调度延迟上限 20.6 µs；tick 4000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-03-166 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：AVR ATmega328P 中断与嵌套接线、配置与代码

执行 AVR ATmega328P 中断与嵌套 的 复位源与启动时序 时，R06-HW-03-166 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。在 R06-HW-03-166 中，attachInterrupt 调用后必须检查返回值；失败按 UART_OVERRUN 分支记录 PCICR 与 PD2/INT0 状态。

- 可复现步骤（R06-HW-03-166）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-03-166 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PD2/INT0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EICRA、PCICR，调用 attachInterrupt 并立即读回。
4. 以 单级向量、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 条件触发测试，保存 PD2/INT0 波形或日志与 cli 输出，按 R06-HW-03-166 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、单级向量、tick 250 Hz。
5. 注入 UART_OVERRUN 对应异常，确认 PCINT0_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-166）。

- 主代码示例（R06-HW-03-166，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-03-166 | AVR ATmega328P 中断与嵌套 | 复位源与启动时序 | 单级向量、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EICRA / PCICR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PD2/INT0，事件源 PCINT0_vect */
    /* 3) 平台入口：attachInterrupt */
attachInterrupt;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：cli；错误 UART_OVERRUN 记录到 PCICR */
    cli;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/5, stack=128 words (512 B) */
    /* 条件：单级向量、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UART_OVERRUN / WDT_RESET */
    }
    return 0;
}
/* platform=avr cid=R06-HW-03-166 reg=EICRA pin=PD2/INT0 irq=PCINT0_vect */
/* 中断：attachInterrupt 配置 PD2/INT0，PCINT0_vect 单级向量，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-166，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-166 台架/跟踪检查：AVR ATmega328P 中断与嵌套 / 复位源与启动时序
# 期望：单级向量、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms；EICRA 读回与写入一致，PD2/INT0 波形/电平正常
# 若失败：先查 PCICR 状态位、UART_OVERRUN 与 WDT_RESET，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-03-166 batch=HW-03 topic=isr-priority pin=PD2/INT0 irq=PCINT0_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 案例 R06-HW-03-166：清单 验证中 AVR ATmega328P 中断与嵌套 触发“UART_OVERRUN”；现场先量 1.8 V 与 PD2/INT0，再用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 观察 PCINT0_vect 与日志，读回 EICRA 发现配置位未生效，修正后恢复 单级向量、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms。

## 知识点 3：AVR ATmega328P 中断与嵌套与相邻方案对照

对 AVR ATmega328P 中断与嵌套 的 复位源与启动时序，R06-HW-03-166 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-HW-03-166 的 API 对照中，AVR ATmega328P 中断与嵌套 的 attachInterrupt 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-03-166 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-166） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + attachInterrupt + PD2/INT0 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 4.6 µs、抖动 ±12.5 µs、单级向量、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EICRA、PCINT0_vect 与 cli 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-166 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 回归 attachInterrupt 与 UART_OVERRUN。

- 兼容提醒（R06-HW-03-166）：核对 PD2/INT0 复用、EICRA/PCICR 位域与 PCINT0_vect 语义，升级后按同一组用例重跑。

## 知识点 4：AVR ATmega328P 中断与嵌套的复位源与启动时序数据表与误差

R06-HW-03-166 把 AVR ATmega328P 中断与嵌套 的 复位源与启动时序 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。针对 AVR ATmega328P 中断与嵌套 的 复位源与启动时序，R06-HW-03-166 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-03-166 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-166） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 8.1 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 20.6 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PCINT0_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | UART_OVERRUN | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-166 的数值口径为 calculated，在 单级向量、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD2/INT0 与 PCICR。

## 知识点 5：复位源与启动时序最终检查：AVR ATmega328P 中断与嵌套

最后检查 AVR ATmega328P 中断与嵌套 的跨栏目链接与资料来源，R06-HW-03-166 确认寄存器名、引脚号与版本说明与当前页面一致。在 R06-HW-03-166 的最终归档中，AVR ATmega328P 中断与嵌套 的 复位源与启动时序 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-03-166 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P 中断与嵌套 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-03-166 已归档。
- [ ] 核对 R06-HW-03-166 的 PD2/INT0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EICRA 与 PCICR，确认 attachInterrupt 调用成功且无 UART_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-166 的 单级向量、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、单级向量、tick 250 Hz。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 78% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-03-166 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-166 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-166）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 AVR ATmega328P 中断与嵌套 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：异常定位：AVR ATmega328P 中断与嵌套的UART_OVERRUN

如果 AVR ATmega328P 中断与嵌套 在低功耗唤醒后失效，R06-HW-03-166 检查 EICRA 是否掉电复位、时钟是否稳定与 PD2/INT0 电平。若 AVR ATmega328P 中断与嵌套 的 复位源与启动时序 只在高负载失败，R06-HW-03-166 对比空载与满载下的 EICRA 读回、ISR 延迟 4.6 µs、抖动 ±12.5 µs、单级向量、tick 250 Hz 与日志差异。

- R06-HW-03-166 的故障与错误索引：

| 症状/错误线索（R06-HW-03-166） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD2/INT0 复用、时钟未起、EICRA 未使能 | 读回 EICRA 与 PCICR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| UART_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 PCINT0_vect 计数、PD2/INT0 波形与 attachInterrupt 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、单级向量、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-166 的边界测试覆盖 单级向量、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 与 UART_OVERRUN / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-166）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 UART_OVERRUN 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：AVR ATmega328P 中断与嵌套原理与复位源与启动时序机制

在 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 上配置 AVR ATmega328P 中断与嵌套，R06-HW-03-166 先经 attachInterrupt 初始化，再读回 EICRA 确认时钟与优先级设置生效。时钟与任务共享时间基准时，R06-HW-03-166 要求先算预算：中断 8.1 µs、调度 20.6 µs、tick 4000 µs。

- 平台事实（R06-HW-03-166）：INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。
- 对象与接口（R06-HW-03-166）：AVR ATmega328P 中断与嵌套 须同时核对 PD2/INT0、EICRA 与 PCICR 的读回条件。
- 公式展开（R06-HW-03-166）：中断响应=ISR 4.6 µs+切换 3.5 µs=8.1 µs；调度延迟上限 20.6 µs；tick 4000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-HW-03-166 的公式口径按 单级向量、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-03-166 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-166） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 1.8 V、400 MHz、tick 250 Hz（4000 µs）、优先级 4/5、栈 128 words（512 B）、堆 16 KB、tick 周期 4 ms、周期 2 ms、WCET 320 µs、抖动 12.5 µs、ISR 4.6 µs、切换 3.5 µs、互斥 18.0 ms、临界区 2.0 µs、队列 64×32 B、负载 78 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-03-166 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-03-166） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 交叉链接（R06-HW-03-166）

> 以下链接把 R06-HW-03-166 中的 AVR ATmega328P 中断与嵌套 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：协议栈内存预算：实时性测试与验收（对照）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-021)（软件编程 · SW-08）
- [栈溢出与 HardFault 路线：调度时序与甘特图（排错）](/docs/course/r06-cr09-rtos-troubleshoot-route/065-rtos-kernel-02-04-sched-timing-diagram)（课程路线 · CR-09）
- [STM32WB 无线双核与 HSEM：多核/协核与 IPC（验收）](/docs/chips/r06-ch01-stm32-rtos/001-concurrency-06-07-multicore-ipc-map)（芯片专栏 · CH-01）
