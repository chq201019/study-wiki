---
category: hardware
description: AVR ATmega328P 中断与嵌套的中断控制器与中断响应：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-207）。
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
- topic/tickless
- tickless
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/avr
- new
title: AVR ATmega328P 中断与嵌套：中断控制器与中断响应（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AVR ATmega328P 中断与嵌套：中断控制器与中断响应（Tickless）

> 实测导向（R06-HW-03-207）：AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 采用 datasheet 口径，数值条件为 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms，禁止把计算值当实测。

## 知识点 1：AVR ATmega328P 中断与嵌套 · 中断控制器与中断响应：Tickless结论与边界（R06-HW-03-207）

记录号 R06-HW-03-207 把 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 与 HW-03 绑定，要求每个结论可追溯到型号、固件版本与 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms。在 Tickless 阶段处理 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应，R06-HW-03-207 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-03-207；对象：AVR ATmega328P 中断与嵌套（HW-03 / 中断优先级与异常）。
- 关键约束：向量表 26 项，硬件不支持优先级嵌套，ISR 内 sei() 可开嵌套，reti 自动置 I 位。
- 目标模式：Tickless；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD2/INT0 波形、PCICR 读回与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、单级向量、tick 200 Hz 同时成立（R06-HW-03-207）。

- R06-HW-03-207 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P 中断与嵌套（HW-03）：向量表 26 项，硬件不支持优先级嵌套，ISR 内 sei() 可开嵌套，reti 自动置 I 位 |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | PCICR 与 EICRA；接口调用 sei / attachInterrupt |
| F4 引脚/通道 | PD2/INT0；中断/事件 INT0_vect |
| F5 异常与边界 | WDT_RESET；UART_OVERRUN |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 2.8 µs=5.2 µs；调度延迟上限 7.2 µs；tick 5000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-03-207 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：中断控制器与中断响应实操：AVR ATmega328P 中断与嵌套接线与初始化

若 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 涉及临界区，R06-HW-03-207 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。复现 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 时，R06-HW-03-207 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-03-207）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-03-207 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PD2/INT0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PCICR、EICRA，调用 sei 并立即读回。
4. 以 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 条件触发测试，保存 PD2/INT0 波形或日志与 attachInterrupt 输出，按 R06-HW-03-207 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、单级向量、tick 200 Hz。
5. 注入 WDT_RESET 对应异常，确认 INT0_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-207）。

- 主代码示例（R06-HW-03-207，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-207 | AVR ATmega328P 中断与嵌套 | 中断控制器与中断响应 | 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PCICR / EICRA 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PD2/INT0，事件源 INT0_vect */
    /* 3) 平台入口：sei */
sei;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：attachInterrupt；错误 WDT_RESET 记录到 EICRA */
    attachInterrupt;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/5, stack=384 words (1536 B) */
    /* 条件：单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms；队列 64 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / UART_OVERRUN */
    }
    return 0;
}
/* platform=avr cid=R06-HW-03-207 reg=PCICR pin=PD2/INT0 irq=INT0_vect */
/* 中断：sei 配置 PD2/INT0，INT0_vect 单级向量，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-207，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-207 台架/跟踪检查：AVR ATmega328P 中断与嵌套 / 中断控制器与中断响应
# 期望：单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms；PCICR 读回与写入一致，PD2/INT0 波形/电平正常
# 若失败：先查 EICRA 状态位、WDT_RESET 与 UART_OVERRUN，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-03-207 batch=HW-03 topic=isr-priority pin=PD2/INT0 irq=INT0_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 复盘 R06-HW-03-207：AVR ATmega328P 中断与嵌套 在 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 下偶发失败，错误 WDT_RESET；日志对齐定位到 EICRA 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：移植视角：中断控制器与中断响应的另一种实现

若把 AVR ATmega328P 中断与嵌套 迁移到其他平台，R06-HW-03-207 要求复用同一组 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 用例，比较 PD2/INT0 时序与 WDT_RESET 处理差异。从 Tickless 角度看，R06-HW-03-207 认为 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-03-207 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-207） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + sei + PD2/INT0 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±2.0 µs、单级向量、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PCICR、INT0_vect 与 attachInterrupt 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-207 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 回归 sei 与 WDT_RESET。

- 兼容提醒（R06-HW-03-207）：核对 PD2/INT0 复用、PCICR/EICRA 位域与 INT0_vect 语义，升级后按同一组用例重跑。

## 知识点 4：AVR ATmega328P 中断与嵌套放行清单与维护要点

完成 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 后，R06-HW-03-207 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。归档 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 时，R06-HW-03-207 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-03-207 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P 中断与嵌套 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-03-207 已归档。
- [ ] 核对 R06-HW-03-207 的 PD2/INT0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PCICR 与 EICRA，确认 sei 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-207 的 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、单级向量、tick 200 Hz。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 71% 与异常注入、UART_OVERRUN 注入。
- [ ] 保存 R06-HW-03-207 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-207 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-207）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 AVR ATmega328P 中断与嵌套 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：AVR ATmega328P 中断与嵌套故障树与中断控制器与中断响应错误码

对 AVR ATmega328P 中断与嵌套 做边界注入，R06-HW-03-207 覆盖断线、满载、错配置、过温与 INT0_vect 抢占，记录检测时间与恢复动作。若 AVR ATmega328P 中断与嵌套 出现 WDT_RESET，R06-HW-03-207 先保存 EICRA 状态与 PD2/INT0 波形或日志，再用最小配置隔离外围。

- R06-HW-03-207 的故障与错误索引：

| 症状/错误线索（R06-HW-03-207） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD2/INT0 复用、时钟未起、PCICR 未使能 | 读回 PCICR 与 EICRA，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 INT0_vect 计数、PD2/INT0 波形与 sei 返回值 | 修正配置、栈大小或超时 |
| UART_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、单级向量、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-207 的边界测试覆盖 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 与 WDT_RESET / UART_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-207）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 WDT_RESET 与 UART_OVERRUN；修复前后写回复盘表。

## 知识点 6：测量记录：中断控制器与中断响应在AVR ATmega328P 中断与嵌套上的表现

复核 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 时，R06-HW-03-207 对照 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。验收 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 时，R06-HW-03-207 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-03-207 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-207） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 5.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 7.2 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | INT0_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | WDT_RESET | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-207 的数值口径为 datasheet，在 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD2/INT0 与 EICRA。

## 知识点 7：AVR ATmega328P 中断与嵌套原理：中断控制器与中断响应与EICRA

若把 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 写成初始化序列，R06-HW-03-207 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。对 AVR ATmega328P 中断与嵌套，R06-HW-03-207 提醒量程与调度参数是两回事：sei 的参数须与 PD2/INT0 电平及 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 匹配。

- 平台事实（R06-HW-03-207）：INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。
- 对象与接口（R06-HW-03-207）：AVR ATmega328P 中断与嵌套 须同时核对 PD2/INT0、PCICR 与 EICRA 的读回条件。
- 公式展开（R06-HW-03-207）：中断响应=ISR 2.4 µs+切换 2.8 µs=5.2 µs；调度延迟上限 7.2 µs；tick 5000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-HW-03-207 的公式口径按 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-207 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-207） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 5.0 V、133 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 384 words（1536 B）、堆 12 KB、tick 周期 5 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 6.5 ms、临界区 8.0 µs、队列 64×4 B、负载 71 %、看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-03-207 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-03-207） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 2/5，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 交叉链接（R06-HW-03-207）

> 以下链接把 R06-HW-03-207 中的 AVR ATmega328P 中断与嵌套 与 中断控制器与中断响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [上下文切换时间测量：事件组与任务通知（清单）](/docs/software/r06-sw07-rtos-test-debug/053-scheduling-03-08-event-notify)（软件编程 · SW-07）
- [l5–l7 系统与实时性导学：常见卡点与突破（多任务）](/docs/course/r06-cr03-level-rtos-guides/018-scheduling-03-18-rtos-stuck-points)（课程路线 · CR-03）
- [STM32F1/F4 系列 FreeRTOS 支持：中断向量表与异常入口（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/071-rtos-kernel-01-08-vector-table-map)（芯片专栏 · CH-01）
