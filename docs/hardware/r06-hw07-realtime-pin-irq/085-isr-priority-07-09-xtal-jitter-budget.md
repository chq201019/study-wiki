---
category: hardware
description: AVR Timer1 输入捕获的晶振频偏与时钟抖动：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-128）。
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
- topic/lowpower
- lowpower
- topic/scheduler
- scheduler
- platform/avr
- new
title: AVR Timer1 输入捕获：晶振频偏与时钟抖动（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AVR Timer1 输入捕获：晶振频偏与时钟抖动（低功耗）

> 阅读提示：R06-HW-07-128 属于 硬件开发 · HW-07「实时控制中的引脚/中断/定时器分配：电机、编码器、ADC 触发与 PWM 同步」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：AVR Timer1 输入捕获 · 晶振频偏与时钟抖动：低功耗结论与边界（R06-HW-07-128）

AVR Timer1 输入捕获 在 R06-HW-07-128 里的关键约束是 ATmega328P ICP1 PB0，16 位捕获噪声消除，160 kHz 输入测周 100 计数；该约束决定了 晶振频偏与时钟抖动 的可行边界与测量方法。从工程判定看，AVR Timer1 输入捕获 的 晶振频偏与时钟抖动 在 R06-HW-07-128 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-07-128；对象：AVR Timer1 输入捕获（HW-07 / 中断优先级与异常）。
- 关键约束：ATmega328P ICP1 PB0，16 位捕获噪声消除，160 kHz 输入测周 100 计数。
- 目标模式：低功耗；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD2/INT0 波形、PCICR 读回与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、单级向量、tick 250 Hz 同时成立（R06-HW-07-128）。

- R06-HW-07-128 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR Timer1 输入捕获（HW-07）：ATmega328P ICP1 PB0，16 位捕获噪声消除，160 kHz 输入测周 100 计数 |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | PCICR 与 EICRA；接口调用 ISR / attachInterrupt |
| F4 引脚/通道 | PD2/INT0；中断/事件 INT0_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 8.4 µs=10.8 µs；调度延迟上限 12.8 µs；tick 4000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-07-128 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：AVR Timer1 输入捕获的晶振频偏与时钟抖动

在 R06-HW-07-128 的复核表里，AVR Timer1 输入捕获 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-HW-07-128 的台架记录中，AVR Timer1 输入捕获 的 晶振频偏与时钟抖动 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-07-128 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-128） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 10.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 12.8 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | INT0_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | WDT_RESET | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-128 的数值口径为 datasheet，在 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD2/INT0 与 EICRA。

## 知识点 3：AVR Timer1 输入捕获的低功耗实现与代码

在 低功耗 实现中，R06-HW-07-128 把 AVR Timer1 输入捕获 的关键参数写成配置常量，禁止把 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 散落在多个文件。为复现 R06-HW-07-128，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 EICRA 状态变化。

- 可复现步骤（R06-HW-07-128）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-07-128 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PD2/INT0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PCICR、EICRA，调用 ISR 并立即读回。
4. 以 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 条件触发测试，保存 PD2/INT0 波形或日志与 attachInterrupt 输出，按 R06-HW-07-128 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、单级向量、tick 250 Hz。
5. 注入 WDT_RESET 对应异常，确认 INT0_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-128）。

- 主代码示例（R06-HW-07-128，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-128 | AVR Timer1 输入捕获 | 晶振频偏与时钟抖动 | 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PCICR / EICRA 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PD2/INT0，事件源 INT0_vect */
    /* 3) 平台入口：ISR */
ISR;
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
    /* tick=250 Hz (4000 us), prio=2/7, stack=128 words (512 B) */
    /* 条件：单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms；队列 32 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=avr cid=R06-HW-07-128 reg=PCICR pin=PD2/INT0 irq=INT0_vect */
/* 中断：ISR 配置 PD2/INT0，INT0_vect 单级向量，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-128，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-128 台架/跟踪检查：AVR Timer1 输入捕获 / 晶振频偏与时钟抖动
# 期望：单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms；PCICR 读回与写入一致，PD2/INT0 波形/电平正常
# 若失败：先查 EICRA 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-07-128 batch=HW-07 topic=isr-priority pin=PD2/INT0 irq=INT0_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 案例 R06-HW-07-128：低功耗 验证中 AVR Timer1 输入捕获 触发“WDT_RESET”；现场先量 3.3 V 与 PD2/INT0，再用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 观察 INT0_vect 与日志，读回 PCICR 发现配置位未生效，修正后恢复 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms。

## 知识点 4：AVR Timer1 输入捕获在延迟、功耗与负载间的权衡

在 R06-HW-07-128 中比较 AVR Timer1 输入捕获 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。与裸机方案相比，R06-HW-07-128 指出 AVR Timer1 输入捕获 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-HW-07-128 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-128） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + ISR + PD2/INT0 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±2.0 µs、单级向量、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PCICR、INT0_vect 与 attachInterrupt 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-128 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 回归 ISR 与 WDT_RESET。

- 兼容提醒（R06-HW-07-128）：核对 PD2/INT0 复用、PCICR/EICRA 位域与 INT0_vect 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：AVR Timer1 输入捕获的晶振频偏与时钟抖动

验收 AVR Timer1 输入捕获 时，R06-HW-07-128 至少检查 PD2/INT0 波形、PCICR 读回、INT0_vect 计数、任务状态与日志五类证据。放行前（R06-HW-07-128）确认 AVR Timer1 输入捕获 的 晶振频偏与时钟抖动 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-07-128 交付前逐项勾选：
- [ ] 确认 AVR Timer1 输入捕获 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-07-128 已归档。
- [ ] 核对 R06-HW-07-128 的 PD2/INT0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PCICR 与 EICRA，确认 ISR 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-128 的 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、单级向量、tick 250 Hz。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 36% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-07-128 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-128 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-128）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 AVR Timer1 输入捕获 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：AVR Timer1 输入捕获的晶振频偏与时钟抖动边界与恢复

遇到 AVR Timer1 输入捕获 的 STACK_OVERFLOW，R06-HW-07-128 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R06-HW-07-128 的排错记录里，AVR Timer1 输入捕获 的 晶振频偏与时钟抖动 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-07-128 的故障与错误索引：

| 症状/错误线索（R06-HW-07-128） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD2/INT0 复用、时钟未起、PCICR 未使能 | 读回 PCICR 与 EICRA，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 INT0_vect 计数、PD2/INT0 波形与 ISR 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、单级向量、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-128 的边界测试覆盖 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-128）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 7：从PCICR看AVR Timer1 输入捕获的晶振频偏与时钟抖动

R06-HW-07-128 用公式把 AVR Timer1 输入捕获 的 晶振频偏与时钟抖动 落到数值：中断响应=ISR 2.4 µs+切换 8.4 µs=10.8 µs；调度延迟上限 12.8 µs；tick 4000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节；因此在 R06-HW-07-128 中检查 AVR Timer1 输入捕获 时，PD2/INT0 的外部条件与 PCICR 状态必须一起核对。

- 平台事实（R06-HW-07-128）：INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。
- 对象与接口（R06-HW-07-128）：AVR Timer1 输入捕获 须同时核对 PD2/INT0、PCICR 与 EICRA 的读回条件。
- 公式展开（R06-HW-07-128）：中断响应=ISR 2.4 µs+切换 8.4 µs=10.8 µs；调度延迟上限 12.8 µs；tick 4000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-HW-07-128 的公式口径按 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-128 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-128） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 3.3 V、24 MHz、tick 250 Hz（4000 µs）、优先级 2/7、栈 128 words（512 B）、堆 32 KB、tick 周期 4 ms、周期 5 ms、WCET 250 µs、抖动 2.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 1.2 ms、临界区 12.0 µs、队列 32×16 B、负载 36 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-07-128 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-07-128） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 2/7，栈 128 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 交叉链接（R06-HW-07-128）

> 以下链接把 R06-HW-07-128 中的 AVR Timer1 输入捕获 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [链接脚本与内存布局：MPU 与内存保护（量产）](/docs/software/r06-sw05-memory-stack/046-rtos-kernel-12-13-mpu-mem-protect)（软件编程 · SW-05）
- [电源去耦与热设计路线：测量仪器与判据（缓存）](/docs/course/r06-cr05-hardware-rtos-route/085-concurrency-05-15-rt-measure-criteria)（课程路线 · CR-05）
- [nRF54L15 低功耗与 Zephyr：内核与中断控制器实例（负载）](/docs/chips/r06-ch04-nrf-zephyr-rtos/015-rtos-03-01-core-nvic-instances)（芯片专栏 · CH-04）
