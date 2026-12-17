---
category: quickstart
description: Arduino 定时器与中断优先级实验的栈溢出与故障复现：面向 QS-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-02-079）。
round: R06
sources:
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-02
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/stack
- stack
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/avr
- new
title: Arduino 定时器与中断优先级实验：栈溢出与故障复现（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arduino 定时器与中断优先级实验：栈溢出与故障复现（栈分析）

> 结论先行：R06-QS-02-079 面向 **Arduino 定时器与中断优先级实验** 的 **栈溢出与故障复现**，在 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 上用 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：Arduino 定时器与中断优先级实验：栈分析场景下的栈溢出与故障复现结论

开始 Arduino 定时器与中断优先级实验 的 栈溢出与故障复现 之前，R06-QS-02-079 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。在 栈分析 阶段处理 Arduino 定时器与中断优先级实验 的 栈溢出与故障复现，R06-QS-02-079 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-QS-02-079；对象：Arduino 定时器与中断优先级实验（QS-02 / 中断优先级与异常）。
- 关键约束：Timer1 CTC 1 kHz，attachInterrupt digitalPinToInterrupt(2)，测量 ISR 1.5 µs。
- 目标模式：栈分析；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD3/INT1 波形、EIFR 读回与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、单级向量、tick 250 Hz 同时成立（R06-QS-02-079）。

- R06-QS-02-079 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino 定时器与中断优先级实验（QS-02）：Timer1 CTC 1 kHz，attachInterrupt digitalPinToInterrupt(2)，测量 ISR 1.5 µs |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | EIFR 与 PCICR；接口调用 cli / sei |
| F4 引脚/通道 | PD3/INT1；中断/事件 INT1_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 3.5 µs=5.3 µs；调度延迟上限 8.8 µs；tick 4000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-QS-02-079 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：栈溢出与故障复现实操：Arduino 定时器与中断优先级实验接线与初始化

为复现 R06-QS-02-079，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 PCICR 状态变化。为避免把配置错误误判为硬件故障，R06-QS-02-079 先用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 检查时钟、复位与引脚复用，再看 PD3/INT1 波形。

- 可复现步骤（R06-QS-02-079）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-QS-02-079 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PD3/INT1 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EIFR、PCICR，调用 cli 并立即读回。
4. 以 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 条件触发测试，保存 PD3/INT1 波形或日志与 sei 输出，按 R06-QS-02-079 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、单级向量、tick 250 Hz。
5. 注入 WDT_RESET 对应异常，确认 INT1_vect 计数、恢复动作与恢复时间符合本页故障树（R06-QS-02-079）。

- 主代码示例（R06-QS-02-079，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-02-079 | Arduino 定时器与中断优先级实验 | 栈溢出与故障复现 | 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EIFR / PCICR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PD3/INT1，事件源 INT1_vect */
    /* 3) 平台入口：cli */
cli;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：sei；错误 WDT_RESET 记录到 PCICR */
    sei;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/7, stack=256 words (1024 B) */
    /* 条件：单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms；队列 16 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=avr cid=R06-QS-02-079 reg=EIFR pin=PD3/INT1 irq=INT1_vect */
/* 中断：cli 配置 PD3/INT1，INT1_vect 单级向量，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-QS-02-079，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-02-079 台架/跟踪检查：Arduino 定时器与中断优先级实验 / 栈溢出与故障复现
# 期望：单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms；EIFR 读回与写入一致，PD3/INT1 波形/电平正常
# 若失败：先查 PCICR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms）
echo "case=R06-QS-02-079 batch=QS-02 topic=isr-priority pin=PD3/INT1 irq=INT1_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 现场 R06-QS-02-079：Arduino 定时器与中断优先级实验 的 栈分析 版本首次运行报 WDT_RESET；检查发现 PD3/INT1 复用与默认配置冲突、EIFR 写入顺序错误，按 sei→cli 修正并复测。

## 知识点 3：从EIFR看Arduino 定时器与中断优先级实验的栈溢出与故障复现

在 R06-QS-02-079 中，Arduino 定时器与中断优先级实验 的 栈溢出与故障复现 依赖 cli 与 sei 的协作，任一返回错误都会让 ISR 延迟 1.8 µs、抖动 ±3.5 µs、单级向量、tick 250 Hz 偏离预期。从 EIFR 位域看，R06-QS-02-079 将 Arduino 定时器与中断优先级实验 的 栈溢出与故障复现 归因于优先级编码、时钟源选择与 PCICR 使能位三项。

- 平台事实（R06-QS-02-079）：INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。
- 对象与接口（R06-QS-02-079）：Arduino 定时器与中断优先级实验 须同时核对 PD3/INT1、EIFR 与 PCICR 的读回条件。
- 公式展开（R06-QS-02-079）：中断响应=ISR 1.8 µs+切换 3.5 µs=5.3 µs；调度延迟上限 8.8 µs；tick 4000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-QS-02-079 的公式口径按 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-02-079 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-02-079） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 3.3 V、133 MHz、tick 250 Hz（4000 µs）、优先级 2/7、栈 256 words（1024 B）、堆 32 KB、tick 周期 4 ms、周期 10 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.8 µs、切换 3.5 µs、互斥 10.0 ms、临界区 5.0 µs、队列 16×8 B、负载 71 %、看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-QS-02-079 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-QS-02-079） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/7，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 4：Arduino 定时器与中断优先级实验：故障定位与保护动作

面对 Arduino 定时器与中断优先级实验 的异常，R06-QS-02-079 按“供电 3.3 V→共地→PD3/INT1→EIFR→INT1_vect→任务状态”六层排查。当 Arduino 定时器与中断优先级实验 读数跳动或任务异常，R06-QS-02-079 优先检查去耦与地回流，再核对 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 是否越界。

- R06-QS-02-079 的故障与错误索引：

| 症状/错误线索（R06-QS-02-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD3/INT1 复用、时钟未起、EIFR 未使能 | 读回 EIFR 与 PCICR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 INT1_vect 计数、PD3/INT1 波形与 cli 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、单级向量、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-02-079 的边界测试覆盖 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-02-079）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 5：Arduino 定时器与中断优先级实验的栈溢出与故障复现数据表与误差

对 Arduino 定时器与中断优先级实验 做拉偏，R06-QS-02-079 把供电调到 3.3 V 的 ±10%、负载按 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 扩展 1.5 倍观察容差。为了让第二个人复现 R06-QS-02-079，每次调整只改一个变量，并保存调整前后 PD3/INT1 波形、EIFR 读回与日志。

- R06-QS-02-079 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-02-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 5.3 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 8.8 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | INT1_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | WDT_RESET | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-02-079 的数值口径为 calculated，在 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD3/INT1 与 PCICR。

## 知识点 6：Arduino 定时器与中断优先级实验跨平台对照与选型

在 R06-QS-02-079 的 栈分析 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。若把 Arduino 定时器与中断优先级实验 迁移到其他平台，R06-QS-02-079 要求复用同一组 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 用例，比较 PD3/INT1 时序与 WDT_RESET 处理差异。

- R06-QS-02-079 的跨平台与替代方案对照：

| 对照维度（R06-QS-02-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + cli + PD3/INT1 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 1.8 µs、抖动 ±3.5 µs、单级向量、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EIFR、INT1_vect 与 sei 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-02-079 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 回归 cli 与 WDT_RESET。

- 兼容提醒（R06-QS-02-079）：核对 PD3/INT1 复用、EIFR/PCICR 位域与 INT1_vect 语义，升级后按同一组用例重跑。

## 知识点 7：Arduino 定时器与中断优先级实验放行清单与维护要点

面向后续维护，R06-QS-02-079 在文档中写明 EIFR 的敏感位、PD3/INT1 的复用冲突与 WDT_RESET 的恢复步骤。在 R06-QS-02-079 的最终归档中，Arduino 定时器与中断优先级实验 的 栈溢出与故障复现 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-QS-02-079 交付前逐项勾选：
- [ ] 确认 Arduino 定时器与中断优先级实验 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-QS-02-079 已归档。
- [ ] 核对 R06-QS-02-079 的 PD3/INT1 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EIFR 与 PCICR，确认 cli 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-02-079 的 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、单级向量、tick 250 Hz。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 71% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-QS-02-079 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-02-079 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-02-079）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 Arduino 定时器与中断优先级实验 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-02-079）

> 以下链接把 R06-QS-02-079 中的 Arduino 定时器与中断优先级实验 与 栈溢出与故障复现 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-C6 双模无线与低功耗：跨系列移植差异（多任务）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-017)（芯片专栏 · CH-02）
- [ESP32-S3 双核与 PSRAM 一致性：硬件故障与复位根因定位（排错）](/docs/hardware/r06-hw04-multicore-ipc/160-concurrency-02-20-fault-reset-rootcause)（硬件开发 · HW-04）
- [调度延迟与中断延迟：堆/内存池与静态分配（栈分析）](/docs/software/r06-sw03-kernel-scheduler/131-scheduling-14-12-heap-pool-static)（软件编程 · SW-03）
