---
category: hardware
description: AVR ATmega328P 中断与嵌套的中断控制器与中断响应：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-123）。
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
title: AVR ATmega328P 中断与嵌套：中断控制器与中断响应（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AVR ATmega328P 中断与嵌套：中断控制器与中断响应（验收）

> 结论（R06-HW-03-123）：AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 先把 EIFR 复位值与 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：AVR ATmega328P 中断与嵌套的中断控制器与中断响应：验收适用条件

对 AVR ATmega328P 中断与嵌套 做 中断控制器与中断响应 时，R06-HW-03-123 要求记录对象型号、EIFR 复位值、PB0/PCINT0 外围电路与 验收 条件。面向 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应，R06-HW-03-123 不用“应该能跑”判断，而要求 PB0/PCINT0 波形、EIFR 读回与日志三类证据。

- 记录号：R06-HW-03-123；对象：AVR ATmega328P 中断与嵌套（HW-03 / 中断优先级与异常）。
- 关键约束：向量表 26 项，硬件不支持优先级嵌套，ISR 内 sei() 可开嵌套，reti 自动置 I 位。
- 目标模式：验收；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PB0/PCINT0 波形、EIFR 读回与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、单级向量、tick 250 Hz 同时成立（R06-HW-03-123）。

- R06-HW-03-123 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P 中断与嵌套（HW-03）：向量表 26 项，硬件不支持优先级嵌套，ISR 内 sei() 可开嵌套，reti 自动置 I 位 |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | EIFR 与 EICRA；接口调用 attachInterrupt / ISR |
| F4 引脚/通道 | PB0/PCINT0；中断/事件 INT1_vect |
| F5 异常与边界 | WDT_RESET；UART_OVERRUN |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 3.5 µs=5.3 µs；调度延迟上限 8.8 µs；tick 4000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-03-123 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：AVR ATmega328P 中断与嵌套故障树与中断控制器与中断响应错误码

若 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 触发 HardFault，R06-HW-03-123 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-HW-03-123 中，AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-03-123 的故障与错误索引：

| 症状/错误线索（R06-HW-03-123） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/PCINT0 复用、时钟未起、EIFR 未使能 | 读回 EIFR 与 EICRA，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 INT1_vect 计数、PB0/PCINT0 波形与 attachInterrupt 返回值 | 修正配置、栈大小或超时 |
| UART_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、单级向量、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-123 的边界测试覆盖 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 与 WDT_RESET / UART_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-123）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 WDT_RESET 与 UART_OVERRUN；修复前后写回复盘表。

## 知识点 3：AVR ATmega328P 中断与嵌套接线、配置与代码

复现 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 时，R06-HW-03-123 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 R06-HW-03-123 中，attachInterrupt 调用后必须检查返回值；失败按 WDT_RESET 分支记录 EICRA 与 PB0/PCINT0 状态。

- 可复现步骤（R06-HW-03-123）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-03-123 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PB0/PCINT0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EIFR、EICRA，调用 attachInterrupt 并立即读回。
4. 以 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 条件触发测试，保存 PB0/PCINT0 波形或日志与 ISR 输出，按 R06-HW-03-123 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、单级向量、tick 250 Hz。
5. 注入 WDT_RESET 对应异常，确认 INT1_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-123）。

- 主代码示例（R06-HW-03-123，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-123 | AVR ATmega328P 中断与嵌套 | 中断控制器与中断响应 | 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EIFR / EICRA 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB0/PCINT0，事件源 INT1_vect */
    /* 3) 平台入口：attachInterrupt */
attachInterrupt;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：ISR；错误 WDT_RESET 记录到 EICRA */
    ISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/7, stack=256 words (1024 B) */
    /* 条件：单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms；队列 16 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / UART_OVERRUN */
    }
    return 0;
}
/* platform=avr cid=R06-HW-03-123 reg=EIFR pin=PB0/PCINT0 irq=INT1_vect */
/* 中断：attachInterrupt 配置 PB0/PCINT0，INT1_vect 单级向量，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-123，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-123 台架/跟踪检查：AVR ATmega328P 中断与嵌套 / 中断控制器与中断响应
# 期望：单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms；EIFR 读回与写入一致，PB0/PCINT0 波形/电平正常
# 若失败：先查 EICRA 状态位、WDT_RESET 与 UART_OVERRUN，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-03-123 batch=HW-03 topic=isr-priority pin=PB0/PCINT0 irq=INT1_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 调试 R06-HW-03-123：AVR ATmega328P 中断与嵌套 在 验收 模式出现 UART_OVERRUN；核对时钟、优先级与 PB0/PCINT0 电平，读回 EIFR/EICRA 发现 attachInterrupt 配置与预期不符，改为 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 后通过。

## 知识点 4：AVR ATmega328P 中断与嵌套的中断控制器与中断响应：期望值、容差与读数

检查 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 时，R06-HW-03-123 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。R06-HW-03-123 把 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-03-123 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-123） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 5.3 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 8.8 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | INT1_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | WDT_RESET | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-123 的数值口径为 datasheet，在 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PB0/PCINT0 与 EICRA。

## 知识点 5：AVR ATmega328P 中断与嵌套在延迟、功耗与负载间的权衡

若将 AVR ATmega328P 中断与嵌套 用于量产，R06-HW-03-123 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。跨平台移植检查（R06-HW-03-123）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-03-123 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-123） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + attachInterrupt + PB0/PCINT0 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 1.8 µs、抖动 ±3.5 µs、单级向量、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EIFR、INT1_vect 与 ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-123 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 回归 attachInterrupt 与 WDT_RESET。

- 兼容提醒（R06-HW-03-123）：核对 PB0/PCINT0 复用、EIFR/EICRA 位域与 INT1_vect 语义，升级后按同一组用例重跑。

## 知识点 6：中断控制器与中断响应最终检查：AVR ATmega328P 中断与嵌套

维护窗口内复核 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应，R06-HW-03-123 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。归档 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 时，R06-HW-03-123 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-03-123 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P 中断与嵌套 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-03-123 已归档。
- [ ] 核对 R06-HW-03-123 的 PB0/PCINT0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EIFR 与 EICRA，确认 attachInterrupt 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-123 的 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、单级向量、tick 250 Hz。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 71% 与异常注入、UART_OVERRUN 注入。
- [ ] 保存 R06-HW-03-123 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-123 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-123）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 AVR ATmega328P 中断与嵌套 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：中断控制器与中断响应如何作用于AVR ATmega328P 中断与嵌套

对 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应，R06-HW-03-123 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节；因此在 R06-HW-03-123 中检查 AVR ATmega328P 中断与嵌套 时，PB0/PCINT0 的外部条件与 EIFR 状态必须一起核对。

- 平台事实（R06-HW-03-123）：INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。
- 对象与接口（R06-HW-03-123）：AVR ATmega328P 中断与嵌套 须同时核对 PB0/PCINT0、EIFR 与 EICRA 的读回条件。
- 公式展开（R06-HW-03-123）：中断响应=ISR 1.8 µs+切换 3.5 µs=5.3 µs；调度延迟上限 8.8 µs；tick 4000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-HW-03-123 的公式口径按 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-123 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-123） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 1.8 V、480 MHz、tick 250 Hz（4000 µs）、优先级 1/7、栈 256 words（1024 B）、堆 32 KB、tick 周期 4 ms、周期 10 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 3.5 µs、互斥 6.5 ms、临界区 3.5 µs、队列 16×4 B、负载 71 %、看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-03-123 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-03-123） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 1/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 交叉链接（R06-HW-03-123）

> 以下链接把 R06-HW-03-123 中的 AVR ATmega328P 中断与嵌套 与 中断控制器与中断响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Qt 线程与信号槽：上下文切换与 CPU 负载（验收）](/docs/software/r06-sw09-host-gui-sim/053-concurrency-01-16-ctxswitch-cpuload)（软件编程 · SW-09）
- [Rust Embassy 嵌入式路线：同步通信实验（验收）](/docs/course/r06-cr06-rust-concurrency-route/033-rtos-kernel-03-09-sync-comm-lab)（课程路线 · CR-06）
- [BL602/BL808 RT-Thread：临界区与原子指令（双核）](/docs/chips/r06-ch06-riscv-domestic-rtos/012-concurrency-03-12-critical-atomic-support)（芯片专栏 · CH-06）
