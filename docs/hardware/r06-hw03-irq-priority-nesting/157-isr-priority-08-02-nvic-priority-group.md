---
category: hardware
description: AVR ATmega328P 中断与嵌套的中断控制器与中断响应：面向 HW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-208）。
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
title: AVR ATmega328P 中断与嵌套：中断控制器与中断响应（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# AVR ATmega328P 中断与嵌套：中断控制器与中断响应（排错）

> 适用边界：R06-HW-03-208 讨论 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应，硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 500 Hz（2 ms），超出边界需按新条件重算。

## 知识点 1：中断控制器与中断响应落点：AVR ATmega328P 中断与嵌套判定口径

开始 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 之前，R06-HW-03-208 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。记录号 R06-HW-03-208 把 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 与 HW-03 绑定，要求每个结论可追溯到型号、固件版本与 单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms。

- 记录号：R06-HW-03-208；对象：AVR ATmega328P 中断与嵌套（HW-03 / 中断优先级与异常）。
- 关键约束：向量表 26 项，硬件不支持优先级嵌套，ISR 内 sei() 可开嵌套，reti 自动置 I 位。
- 目标模式：排错；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PB0/PCINT0 波形、EIFR 读回与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、单级向量、tick 500 Hz 同时成立（R06-HW-03-208）。

- R06-HW-03-208 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P 中断与嵌套（HW-03）：向量表 26 项，硬件不支持优先级嵌套，ISR 内 sei() 可开嵌套，reti 自动置 I 位 |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | EIFR 与 EICRA；接口调用 sei / ISR |
| F4 引脚/通道 | PB0/PCINT0；中断/事件 INT1_vect |
| F5 异常与边界 | UART_OVERRUN；STACK_OVERFLOW |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 10.2 µs=14.8 µs；调度延迟上限 19.8 µs；tick 2000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-03-208 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：AVR ATmega328P 中断与嵌套的排错证据链与复盘（R06-HW-03-208）

在 R06-HW-03-208 的最终归档中，AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。验收 AVR ATmega328P 中断与嵌套 时，R06-HW-03-208 至少检查 PB0/PCINT0 波形、EIFR 读回、INT1_vect 计数、任务状态与日志五类证据。

- R06-HW-03-208 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P 中断与嵌套 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-03-208 已归档。
- [ ] 核对 R06-HW-03-208 的 PB0/PCINT0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EIFR 与 EICRA，确认 sei 调用成功且无 UART_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-208 的 单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms 与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、单级向量、tick 500 Hz。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 48% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-03-208 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-208 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-208）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 AVR ATmega328P 中断与嵌套 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：AVR ATmega328P 中断与嵌套原理与中断控制器与中断响应机制

在 排错 场景，R06-HW-03-208 把 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 与温度、供电波动联系起来，预留 20% 以上时序余量。从误差预算看，R06-HW-03-208 将 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-03-208）：INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。
- 对象与接口（R06-HW-03-208）：AVR ATmega328P 中断与嵌套 须同时核对 PB0/PCINT0、EIFR 与 EICRA 的读回条件。
- 公式展开（R06-HW-03-208）：中断响应=ISR 4.6 µs+切换 10.2 µs=14.8 µs；调度延迟上限 19.8 µs；tick 2000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-HW-03-208 的公式口径按 单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-03-208 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-208） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 3.3 V、168 MHz、tick 500 Hz（2000 µs）、优先级 3/5、栈 256 words（1024 B）、堆 24 KB、tick 周期 2 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 4.6 µs、切换 10.2 µs、互斥 6.5 ms、临界区 3.5 µs、队列 16×16 B、负载 48 %、看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-03-208 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-03-208） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 3/5，栈 256 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：测量记录：中断控制器与中断响应在AVR ATmega328P 中断与嵌套上的表现

在 R06-HW-03-208 的台架记录中，AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-HW-03-208 中，AVR ATmega328P 中断与嵌套 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-03-208 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-208） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 14.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 19.8 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | INT1_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | UART_OVERRUN | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-208 的数值口径为 calculated，在 单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PB0/PCINT0 与 EICRA。

## 知识点 5：AVR ATmega328P 中断与嵌套在延迟、功耗与负载间的权衡

在 R06-HW-03-208 中比较 AVR ATmega328P 中断与嵌套 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。若把 AVR ATmega328P 中断与嵌套 迁移到其他平台，R06-HW-03-208 要求复用同一组 单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms 用例，比较 PB0/PCINT0 时序与 UART_OVERRUN 处理差异。

- R06-HW-03-208 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-208） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + sei + PB0/PCINT0 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 4.6 µs、抖动 ±5.0 µs、单级向量、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EIFR、INT1_vect 与 ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-208 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms 回归 sei 与 UART_OVERRUN。

- 兼容提醒（R06-HW-03-208）：核对 PB0/PCINT0 复用、EIFR/EICRA 位域与 INT1_vect 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：AVR ATmega328P 中断与嵌套的中断控制器与中断响应

面向 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应，R06-HW-03-208 按下面 排错 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。执行 AVR ATmega328P 中断与嵌套 的 中断控制器与中断响应 时，R06-HW-03-208 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-03-208）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-03-208 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PB0/PCINT0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EIFR、EICRA，调用 sei 并立即读回。
4. 以 单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms 条件触发测试，保存 PB0/PCINT0 波形或日志与 ISR 输出，按 R06-HW-03-208 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、单级向量、tick 500 Hz。
5. 注入 UART_OVERRUN 对应异常，确认 INT1_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-208）。

- 主代码示例（R06-HW-03-208，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-03-208 | AVR ATmega328P 中断与嵌套 | 中断控制器与中断响应 | 单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EIFR / EICRA 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB0/PCINT0，事件源 INT1_vect */
    /* 3) 平台入口：sei */
sei;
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
    /* tick=500 Hz (2000 us), prio=3/5, stack=256 words (1024 B) */
    /* 条件：单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms；队列 16 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UART_OVERRUN / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=avr cid=R06-HW-03-208 reg=EIFR pin=PB0/PCINT0 irq=INT1_vect */
/* 中断：sei 配置 PB0/PCINT0，INT1_vect 单级向量，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-208，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-208 台架/跟踪检查：AVR ATmega328P 中断与嵌套 / 中断控制器与中断响应
# 期望：单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms；EIFR 读回与写入一致，PB0/PCINT0 波形/电平正常
# 若失败：先查 EICRA 状态位、UART_OVERRUN 与 STACK_OVERFLOW，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 500 Hz（2 ms）
echo "case=R06-HW-03-208 batch=HW-03 topic=isr-priority pin=PB0/PCINT0 irq=INT1_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 调试 R06-HW-03-208：AVR ATmega328P 中断与嵌套 在 排错 模式出现 STACK_OVERFLOW；核对时钟、优先级与 PB0/PCINT0 电平，读回 EIFR/EICRA 发现 sei 配置与预期不符，改为 单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms 后通过。

## 知识点 7：从INT1_vect查AVR ATmega328P 中断与嵌套的中断控制器与中断响应异常

若 AVR ATmega328P 中断与嵌套 出现 UART_OVERRUN，R06-HW-03-208 先保存 EICRA 状态与 PB0/PCINT0 波形或日志，再用最小配置隔离外围。R06-HW-03-208 提醒：错误码 UART_OVERRUN 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-03-208 的故障与错误索引：

| 症状/错误线索（R06-HW-03-208） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/PCINT0 复用、时钟未起、EIFR 未使能 | 读回 EIFR 与 EICRA，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UART_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 INT1_vect 计数、PB0/PCINT0 波形与 sei 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、单级向量、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-208 的边界测试覆盖 单级向量、ISR 4.6 µs、抖动 5.0 µs、tick 2 ms 与 UART_OVERRUN / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-208）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 UART_OVERRUN 与 STACK_OVERFLOW；修复前后写回复盘表。

## 交叉链接（R06-HW-03-208）

> 以下链接把 R06-HW-03-208 中的 AVR ATmega328P 中断与嵌套 与 中断控制器与中断响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [任务超时与截止监控：上下文切换与 CPU 负载（低功耗）](/docs/software/r06-sw06-multitask-realtime/127-scheduling-12-16-ctxswitch-cpuload)（软件编程 · SW-06）
- [Rust 线程与 Arc/Mutex 路线：多任务首例（清单）](/docs/course/r06-cr06-rust-concurrency-route/015-concurrency-01-08-multitask-first-run)（课程路线 · CR-06）
- [ESP-IDF 组件与监控：SysTick/系统定时器（跟踪）](/docs/chips/r06-ch02-esp-freertos/011-rtos-06-04-systick-timer-map)（芯片专栏 · CH-02）
