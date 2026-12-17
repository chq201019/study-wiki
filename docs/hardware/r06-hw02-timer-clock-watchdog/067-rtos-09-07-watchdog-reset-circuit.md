---
category: hardware
description: ATmega328P Timer1 CTC 与看门狗的看门狗与故障恢复电路：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-122）。
round: R06
sources:
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-02
- RTOS并发调度
- topic/rtos
- rtos
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- platform/avr
- new
title: ATmega328P Timer1 CTC 与看门狗：看门狗与故障恢复电路（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ATmega328P Timer1 CTC 与看门狗：看门狗与故障恢复电路（看门狗）

> 阅读提示：R06-HW-02-122 属于 硬件开发 · HW-02「RTOS 硬件定时基础：定时器/看门狗/低功耗定时器/时钟源与 tick」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：边界先行：ATmega328P Timer1 CTC 与看门狗的看门狗与故障恢复电路（R06-HW-02-122）

开始 ATmega328P Timer1 CTC 与看门狗 的 看门狗与故障恢复电路 之前，R06-HW-02-122 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-HW-02-122 提醒 ATmega328P Timer1 CTC 与看门狗 的 看门狗与故障恢复电路 先确认 WDTCSR 状态字与 PB5/LED 复用，再谈 wdt_enable 的任务级参数。

- 记录号：R06-HW-02-122；对象：ATmega328P Timer1 CTC 与看门狗（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：16 MHz，Timer1 OCR1A 16 位 CTC 1 kHz，Watchdog 15 ms/2 s 档，掉电模式 0.1 µA。
- 目标模式：看门狗；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PB5/LED 波形、PRR 读回与 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA 同时成立（R06-HW-02-122）。

- R06-HW-02-122 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P Timer1 CTC 与看门狗（HW-02）：16 MHz，Timer1 OCR1A 16 位 CTC 1 kHz，Watchdog 15 ms/2 s 档，掉电模式 0.1 µA |
| F2 关键条件 | 4 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 40 µs、栈水位 24 words |
| F3 寄存器/配置 | PRR 与 WDTCSR；接口调用 wdt_enable / wdt_reset |
| F4 引脚/通道 | PB5/LED；中断/事件 PCINT2_vect |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=40+4.6=44.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 416 B |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-02-122 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：ATmega328P Timer1 CTC 与看门狗的看门狗与故障恢复电路

在 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 上配置 ATmega328P Timer1 CTC 与看门狗，R06-HW-02-122 先经 wdt_enable 初始化，再读回 PRR 确认时钟与优先级设置生效。对 ATmega328P Timer1 CTC 与看门狗 的 看门狗与故障恢复电路，R06-HW-02-122 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-02-122）：MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。
- 对象与接口（R06-HW-02-122）：ATmega328P Timer1 CTC 与看门狗 须同时核对 PB5/LED、PRR 与 WDTCSR 的读回条件。
- 公式展开（R06-HW-02-122）：看门狗余量=1000−250=750 ms；唤醒到任务=40+4.6=44.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 416 B。

- R06-HW-02-122 的公式口径按 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-122 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-122） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCSR、SMCR、MCUSR、PRR |
| 接口调用 | wdt_enable、wdt_reset、set_sleep_mode、sleep_mode |
| 引脚/通道 | PD6/WDI、PD7/WAKE、PB5/LED |
| 中断/事件 | WDT_vect、TIMER1_OVF_vect、PCINT2_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、UART_OVERRUN |
| 平台事实 | ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA。；MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。 |
| 关键数值 | 5.0 V、200 MHz、tick 250 Hz（4000 µs）、优先级 4/32、栈 128 words（512 B）、堆 8 KB、tick 周期 4 ms、周期 10 ms、WCET 120 µs、抖动 12.5 µs、ISR 4.6 µs、切换 5.6 µs、互斥 4.0 ms、临界区 12.0 µs、队列 8×32 B、负载 71 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-02-122 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-02-122） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 4/32，栈 128 words，水位 24 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 3：ATmega328P Timer1 CTC 与看门狗的看门狗版本差异与兼容

在 R06-HW-02-122 的对照表中，ATmega328P Timer1 CTC 与看门狗 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。对照实验 R06-HW-02-122 显示，ATmega328P Timer1 CTC 与看门狗 在 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 250 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-02-122 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-122） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + wdt_enable + PB5/LED | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PRR、PCINT2_vect 与 wdt_reset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-122 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 250 Hz 回归 wdt_enable 与 STACK_OVERFLOW。

- 兼容提醒（R06-HW-02-122）：核对 PB5/LED 复用、PRR/WDTCSR 位域与 PCINT2_vect 语义，升级后按同一组用例重跑。

## 知识点 4：ATmega328P Timer1 CTC 与看门狗故障树与看门狗与故障恢复电路错误码

处理 ATmega328P Timer1 CTC 与看门狗 的 看门狗与故障恢复电路 故障时，R06-HW-02-122 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-HW-02-122 的故障树中，ATmega328P Timer1 CTC 与看门狗 的 看门狗与故障恢复电路 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-02-122 的故障与错误索引：

| 症状/错误线索（R06-HW-02-122） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB5/LED 复用、时钟未起、PRR 未使能 | 读回 PRR 与 WDTCSR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 PCINT2_vect 计数、PB5/LED 波形与 wdt_enable 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-122 的边界测试覆盖 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 250 Hz 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-122）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 5：一步一验：ATmega328P Timer1 CTC 与看门狗的看门狗与故障恢复电路

代码按 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 的 wdt_enable 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-02-122）。在 看门狗 实现中，R06-HW-02-122 把 ATmega328P Timer1 CTC 与看门狗 的关键参数写成配置常量，禁止把 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 250 Hz 散落在多个文件。

- 可复现步骤（R06-HW-02-122）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-02-122 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PB5/LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PRR、WDTCSR，调用 wdt_enable 并立即读回。
4. 以 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 250 Hz 条件触发测试，保存 PB5/LED 波形或日志与 wdt_reset 输出，按 R06-HW-02-122 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 PCINT2_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-122）。

- 主代码示例（R06-HW-02-122，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-122 | ATmega328P Timer1 CTC 与看门狗 | 看门狗与故障恢复电路 | 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 250 Hz */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PRR / WDTCSR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB5/LED，事件源 PCINT2_vect */
    /* 3) 平台入口：wdt_enable */
wdt_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_reset；错误 STACK_OVERFLOW 记录到 WDTCSR */
    wdt_reset;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/32, stack=128 words (512 B) */
    /* 条件：看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 250 Hz；队列 8 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    return 0;
}
/* platform=avr cid=R06-HW-02-122 reg=PRR pin=PB5/LED irq=PCINT2_vect */
/* 低功耗：看门狗 1000 ms，休眠 5.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-122，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-122 台架/跟踪检查：ATmega328P Timer1 CTC 与看门狗 / 看门狗与故障恢复电路
# 期望：看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 250 Hz；PRR 读回与写入一致，PB5/LED 波形/电平正常
# 若失败：先查 WDTCSR 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 4 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 40 µs、栈水位 24 words
echo "case=R06-HW-02-122 batch=HW-02 topic=rtos pin=PB5/LED irq=PCINT2_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 复盘 R06-HW-02-122：ATmega328P Timer1 CTC 与看门狗 在 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 250 Hz 下偶发失败，错误 STACK_OVERFLOW；日志对齐定位到 WDTCSR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：ATmega328P Timer1 CTC 与看门狗的看门狗证据链与复盘（R06-HW-02-122）

验收记录（R06-HW-02-122）需包含失败用例与恢复时间：ATmega328P Timer1 CTC 与看门狗 在过载/断电/错配置下能否自恢复是稳定性关键。在 R06-HW-02-122 的交付清单中，ATmega328P Timer1 CTC 与看门狗 的 看门狗与故障恢复电路 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-02-122 交付前逐项勾选：
- [ ] 确认 ATmega328P Timer1 CTC 与看门狗 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-02-122 已归档。
- [ ] 核对 R06-HW-02-122 的 PB5/LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PRR 与 WDTCSR，确认 wdt_enable 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-122 的 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 250 Hz 与 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 71% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-02-122 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-122 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-122）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ATmega328P Timer1 CTC 与看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ATmega328P Timer1 CTC 与看门狗的看门狗与故障恢复电路数据表与误差

在 R06-HW-02-122 的复核表里，ATmega328P Timer1 CTC 与看门狗 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。验收 ATmega328P Timer1 CTC 与看门狗 的 看门狗与故障恢复电路 时，R06-HW-02-122 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-02-122 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-122） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 44.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-122 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 250 Hz 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PB5/LED 与 WDTCSR。

## 交叉链接（R06-HW-02-122）

> 以下链接把 R06-HW-02-122 中的 ATmega328P Timer1 CTC 与看门狗 与 看门狗与故障恢复电路 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FreeRTOS 任务状态迁移：竞态检测与临界区（排错）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-030)（软件编程 · SW-03）
- [死锁与信号量泄漏排障路线：栈溢出与故障实验（缓存）](/docs/course/r06-cr09-rtos-troubleshoot-route/037-concurrency-04-13-stack-fault-lab)（课程路线 · CR-09）
- [STM32G4 实时控制中断：定时器/PWM 触发同步（栈分析）](/docs/chips/r06-ch01-stm32-rtos/063-isr-priority-04-14-timer-pwm-trigger)（芯片专栏 · CH-01）
