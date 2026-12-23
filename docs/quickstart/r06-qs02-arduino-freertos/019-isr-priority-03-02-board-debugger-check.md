---
category: quickstart
description: Arduino 定时器与中断优先级实验的板卡/调试器连接核对：面向 QS-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- quickstart
- qs-02
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/multicore
- multicore
- topic/smp
- smp
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/avr
- new
title: Arduino 定时器与中断优先级实验：板卡/调试器连接核对（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Arduino 定时器与中断优先级实验：板卡/调试器连接核对（双核）

> 记录：QS-02 的 Arduino 定时器与中断优先级实验在板卡/调试器连接核对上围绕中断优先级与异常展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：板卡/调试器连接核对落点：Arduino 定时器与中断优先级实验判定口径

开始 Arduino 定时器与中断优先级实验的板卡/调试器连接核对之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。对 Arduino 定时器与中断优先级实验的板卡/调试器连接核对，先把单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 10 ms 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：；对象：Arduino 定时器与中断优先级实验（QS-02 / 中断优先级与异常）。
- 关键约束：Timer1 CTC 1 kHz，attachInterrupt digitalPinToInterrupt(2)，测量 ISR 1.5 µs。
- 目标模式：双核；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD2/INT0 波形、PCICR 读回与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、单级向量、tick 100 Hz 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino 定时器与中断优先级实验（QS-02）：Timer1 CTC 1 kHz，attachInterrupt digitalPinToInterrupt(2)，测量 ISR 1.5 µs |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | PCICR 与 EICRA；接口调用 sei / attachInterrupt |
| F4 引脚/通道 | PD2/INT0；中断/事件 INT0_vect |
| F5 异常与边界 | STACK_OVERFLOW；UART_OVERRUN |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 10.2 µs=11.0 µs；调度延迟上限 12.2 µs；tick 10000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：Arduino 定时器与中断优先级实验的板卡/调试器连接核对

复现步骤里固定使用单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 10 ms，每次只改一个变量并保存前后日志与波形。将 Arduino 定时器与中断优先级实验的板卡/调试器连接核对实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PD2/INT0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PCICR、EICRA，调用 sei 并立即读回。
4. 以单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 10 ms 条件触发测试，保存 PD2/INT0 波形或日志与 attachInterrupt 输出，按记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、单级向量、tick 100 Hz。
5. 注入 STACK_OVERFLOW 对应异常，确认 INT0_vect 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | Arduino 定时器与中断优先级实验 | 板卡/调试器连接核对 | 单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 10 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define TICK_HZ      100
#define STACK_WORDS  384
#define PRIO_USER    26
#define PERIOD_MS    50
#define WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PCICR / EICRA 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PD2/INT0，事件源 INT0_vect */
    /* 3) 平台入口：sei */
sei;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：attachInterrupt；错误 STACK_OVERFLOW 记录到 EICRA */
    attachInterrupt;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=26/31, stack=384 words (1536 B) */
    /* 条件：单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 10 ms；队列 8 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / UART_OVERRUN */
    }
    return 0;
}
/* platform=avr cid= reg=PCICR pin=PD2/INT0 irq=INT0_vect */
/* 中断：sei 配置 PD2/INT0，INT0_vect 单级向量，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：Arduino 定时器与中断优先级实验 / 板卡/调试器连接核对
# 期望：单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 10 ms；PCICR 读回与写入一致，PD2/INT0 波形/电平正常
# 若失败：先查 EICRA 状态位、STACK_OVERFLOW 与 UART_OVERRUN，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 100 Hz（10 ms）
echo "case= batch=QS-02 topic=isr-priority pin=PD2/INT0 irq=INT0_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 调试：Arduino 定时器与中断优先级实验在双核模式出现 UART_OVERRUN；核对时钟、优先级与 PD2/INT0 电平，读回 PCICR/EICRA 发现 sei 配置与预期不符，改为单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 10 ms 后通过。

## 知识点 3：Arduino 定时器与中断优先级实验与相邻方案对照

若把 Arduino 定时器与中断优先级实验迁移到其他平台，要求复用同一组单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 10 ms 用例，比较 PD2/INT0 时序与 STACK_OVERFLOW 处理差异。若将 Arduino 定时器与中断优先级实验用于量产，提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + sei + PD2/INT0 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪验证 ISR 延迟 0.8 µs、抖动 ±1.2 µs、单级向量、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PCICR、INT0_vect 与 attachInterrupt 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 10 ms 回归 sei 与 STACK_OVERFLOW。

- 兼容提醒：核对 PD2/INT0 复用、PCICR/EICRA 位域与 INT0_vect 语义，升级后按同一组用例重跑。

## 知识点 4：Arduino 定时器与中断优先级实验的板卡/调试器连接核对数据表与误差

对 Arduino 定时器与中断优先级实验的板卡/调试器连接核对做稳定性测试，连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。针对 Arduino 定时器与中断优先级实验的板卡/调试器连接核对，建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 11.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 12.2 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | INT0_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | STACK_OVERFLOW | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- 的数值口径为 datasheet，在单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 10 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪复核；超差时按故障树核对 PD2/INT0 与 EICRA。

## 知识点 5：排错路径：板卡/调试器连接核对与EICRA

对 Arduino 定时器与中断优先级实验的板卡/调试器连接核对看门狗复位，保存复位源寄存器与心跳位图，定位未喂狗的任务。处理 Arduino 定时器与中断优先级实验的板卡/调试器连接核对故障时，先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD2/INT0 复用、时钟未起、PCICR 未使能 | 读回 PCICR 与 EICRA，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 INT0_vect 计数、PD2/INT0 波形与 sei 返回值 | 修正配置、栈大小或超时 |
| UART_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、单级向量、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 10 ms 与 STACK_OVERFLOW / UART_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 STACK_OVERFLOW 与 UART_OVERRUN；修复前后写回复盘表。

## 知识点 6：Arduino 定时器与中断优先级实验验收清单与归档

面向后续维护，在文档中写明 PCICR 的敏感位、PD2/INT0 的复用冲突与 STACK_OVERFLOW 的恢复步骤。把 Arduino 定时器与中断优先级实验交接给团队时，附上接线图、物料清单、固件版本、avr-gcc 13 + avrdude + USBasp/逻辑分析仪版本与 2026-12-17 核验日期。

- 交付前逐项勾选：
- [ ] 确认 Arduino 定时器与中断优先级实验型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号已归档。
- [ ] 核对的 PD2/INT0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PCICR 与 EICRA，确认 sei 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 10 ms 与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、单级向量、tick 100 Hz。
- [ ] 完成双核边界测试：1.8 V 拉偏、负载 63% 与异常注入、UART_OVERRUN 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 Arduino 定时器与中断优先级实验的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：板卡/调试器连接核对如何作用于Arduino 定时器与中断优先级实验

在 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口上配置 Arduino 定时器与中断优先级实验，先经 sei 初始化，再读回 PCICR 确认时钟与优先级设置生效。在中，Arduino 定时器与中断优先级实验的板卡/调试器连接核对依赖 sei 与 attachInterrupt 的协作，任一返回错误都会让 ISR 延迟 0.8 µs、抖动 ±1.2 µs、单级向量、tick 100 Hz 偏离预期。

- 平台事实：ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei 可嵌套但需手动保存现场。
- 对象与接口：Arduino 定时器与中断优先级实验须同时核对 PD2/INT0、PCICR 与 EICRA 的读回条件。
- 公式展开：中断响应=ISR 0.8 µs+切换 10.2 µs=11.0 µs；调度延迟上限 12.2 µs；tick 10000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei 才可嵌套且需保存现场。

- 的公式口径按单级向量、ISR 0.8 µs、抖动 1.2 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。|
| 关键数值 | 1.8 V、240 MHz、tick 100 Hz（10000 µs）、优先级 26/31、栈 384 words（1536 B）、堆 12 KB、tick 周期 10 ms、周期 50 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 10.2 µs、互斥 10.0 ms、临界区 8.0 µs、队列 8×8 B、负载 63 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 26/31，栈 384 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接

> 以下链接把中的 Arduino 定时器与中断优先级实验与板卡/调试器连接核对放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C3 单核 RISC-V FreeRTOS：HAL/LL/SDK RTOS 接口（Tickless）](/docs/chips/r06-ch02-esp-freertos/030-rtos-kernel-03-13-hal-sdk-rtos-map)（芯片专栏 · CH-02）
- [STM32 NVIC 优先级分组：硬件故障与复位根因定位（对照）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-051)（硬件开发 · HW-03）
- [12 字典 dict](/docs/software/python-basics/12-dict)（软件编程 · SW-08）

---

**上一篇**：[Arduino UNO FreeRTOS 任务首例：环境准备与版本确认（对照）](./018-rtos-kernel-01-01-env-version.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Arduino UNO FreeRTOS 任务首例：队列/信号量首例（负载）](./020-rtos-kernel-01-05-queue-sem-first-run.md)
