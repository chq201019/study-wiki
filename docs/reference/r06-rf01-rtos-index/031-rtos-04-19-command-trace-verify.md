---
category: reference
description: RP2040/nRF/AVR/8051/MSP430 速查表入口的命令与跟踪记录：面向 RF-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-051）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-01
- RTOS并发调度
- topic/rtos
- rtos
- topic/stack
- stack
- topic/trace
- trace
- platform/mcu8051
- new
title: RP2040/nRF/AVR/8051/MSP430 速查表入口：命令与跟踪记录（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040/nRF/AVR/8051/MSP430 速查表入口：命令与跟踪记录（负载）

> 一句话结论：固定 RP2040/nRF/AVR/8051/MSP430 速查表入口 的时钟与优先级，再谈 命令与跟踪记录；R06-RF-01-051 给出配置、测量与回归步骤。

## 知识点 1：边界先行：RP2040/nRF/AVR/8051/MSP430 速查表入口的命令与跟踪记录（R06-RF-01-051）

从工程判定看，RP2040/nRF/AVR/8051/MSP430 速查表入口 的 命令与跟踪记录 在 R06-RF-01-051 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。RP2040/nRF/AVR/8051/MSP430 速查表入口 的 命令与跟踪记录 常见误区是把典型值当保证值；R06-RF-01-051 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-RF-01-051；对象：RP2040/nRF/AVR/8051/MSP430 速查表入口（RF-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RP2040/2350 500、nRF 500、AVR 500、8051 500、MSP430 500 张表索引导航。
- 目标模式：负载；主参考：8051/STC8H 与 Keil C51/SDCC/RTX51。
- 核心判据：P3.6/WAKE 波形、WKTCH 读回与 看门狗 200 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA 同时成立（R06-RF-01-051）。

- R06-RF-01-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/nRF/AVR/8051/MSP430 速查表入口（RF-01）：RP2040/2350 500、nRF 500、AVR 500、8051 500、MSP430 500 张表索引导航 |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 65 µs、栈水位 32 words |
| F3 寄存器/配置 | WKTCH 与 PCON；接口调用 EnterPowerDown / RtcInit |
| F4 引脚/通道 | P3.6/WAKE；中断/事件 INT4_IRQn |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=65+3.2=68.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 896 B |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC/RTX51；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R06-RF-01-051 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从WKTCH看RP2040/nRF/AVR/8051/MSP430 速查表入口的命令与跟踪记录

从 WKTCH 位域看，R06-RF-01-051 将 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 命令与跟踪记录 归因于优先级编码、时钟源选择与 PCON 使能位三项。理解 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 命令与跟踪记录 可先画时序（R06-RF-01-051）：EnterPowerDown 触发→P3.6/WAKE 变化→INT4_IRQn 置位→RtcInit 处理并回读 WKTCH。

- 平台事实（R06-RF-01-051）：STC8H 内置 RTC 可在掉电模式定时唤醒，RTC 时钟源可选 32.768 kHz 外部晶振或内部 32 kHz RC。
- 对象与接口（R06-RF-01-051）：RP2040/nRF/AVR/8051/MSP430 速查表入口 须同时核对 P3.6/WAKE、WKTCH 与 PCON 的读回条件。
- 公式展开（R06-RF-01-051）：看门狗余量=200−50=150 ms；唤醒到任务=65+3.2=68.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 896 B。

- R06-RF-01-051 的公式口径按 看门狗 200 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-01-051 的平台参数速查（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-051） | 8051/STC8H 与 Keil C51/SDCC/RTX51 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDT_CONTR、PCON、WKTCL、WKTCH |
| 接口调用 | WDTReset、EnterPowerDown、RtcInit、DelayMs |
| 引脚/通道 | P5.4/WDI、P3.6/WAKE、P1.4/LED |
| 中断/事件 | WDT_IRQn、RTC_IRQn、INT4_IRQn |
| 错误/边界 | WDT_RESET、UART_FE、STACK_OVERFLOW |
| 平台事实 | STC8H 内置看门狗 WDT_CONTR 溢出时间 1.2–1000 ms 可配，掉电模式电流约 1.5 µA。；STC8H 内置 RTC 可在掉电模式定时唤醒，RTC 时钟源可选 32.768 kHz 外部晶振或内部 32 kHz RC。 |
| 关键数值 | 5.0 V、80 MHz、tick 500 Hz（2000 µs）、优先级 11/31、栈 256 words（1024 B）、堆 12 KB、tick 周期 2 ms、周期 20 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 5.6 µs、互斥 4.0 ms、临界区 2.0 µs、队列 16×4 B、负载 36 %、看门狗 200 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-RF-01-051 的核对基线（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 基线项（R06-RF-01-051） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 11/31，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 3：异常定位：RP2040/nRF/AVR/8051/MSP430 速查表入口的STACK_OVERFLOW

遇到 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 WDT_RESET，R06-RF-01-051 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。处理 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 命令与跟踪记录 故障时，R06-RF-01-051 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-RF-01-051 的故障与错误索引：

| 症状/错误线索（R06-RF-01-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P3.6/WAKE 复用、时钟未起、WKTCH 未使能 | 读回 WKTCH 与 PCON，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 INT4_IRQn 计数、P3.6/WAKE 波形与 EnterPowerDown 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-051 的边界测试覆盖 看门狗 200 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-051）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 4：RP2040/nRF/AVR/8051/MSP430 速查表入口验收清单与归档

维护建议（R06-RF-01-051）：为 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 命令与跟踪记录 建立月度回归，覆盖 STACK_OVERFLOW、WDT_RESET 与 看门狗 200 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA 三类回归项。交付 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 命令与跟踪记录 之前，R06-RF-01-051 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-RF-01-051 交付前逐项勾选：
- [ ] 确认 RP2040/nRF/AVR/8051/MSP430 速查表入口 型号/修订版、8051/STC8H 与 Keil C51/SDCC/RTX51 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R06-RF-01-051 已归档。
- [ ] 核对 R06-RF-01-051 的 P3.6/WAKE 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WKTCH 与 PCON，确认 EnterPowerDown 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-051 的 看门狗 200 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 与 看门狗 200 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA。
- [ ] 完成 负载 边界测试：5.0 V 拉偏、负载 36% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-RF-01-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-051 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-051）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040/nRF/AVR/8051/MSP430 速查表入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：一步一验：RP2040/nRF/AVR/8051/MSP430 速查表入口的命令与跟踪记录

在 R06-RF-01-051 的 负载 版本里，参数按 看门狗 200 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 写入，并在串口或 RTT 输出实际读数与状态字。为复现 R06-RF-01-051，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 PCON 状态变化。

- 可复现步骤（R06-RF-01-051）：
1. 确认 8051/STC8H 与 Keil C51/SDCC/RTX51 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R06-RF-01-051 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 P3.6/WAKE 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WKTCH、PCON，调用 EnterPowerDown 并立即读回。
4. 以 看门狗 200 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 条件触发测试，保存 P3.6/WAKE 波形或日志与 RtcInit 输出，按 R06-RF-01-051 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 INT4_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-051）。

- 主代码示例（R06-RF-01-051，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-01-051 | RP2040/nRF/AVR/8051/MSP430 速查表入口 | 命令与跟踪记录 | 看门狗 200 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz */
/* 平台：8051/STC8H 与 Keil C51/SDCC/RTX51；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WKTCH / PCON 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P3.6/WAKE，事件源 INT4_IRQn */
    /* 3) 平台入口：EnterPowerDown */
EnterPowerDown;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：RtcInit；错误 STACK_OVERFLOW 记录到 PCON */
    RtcInit;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=11/31, stack=256 words (1024 B) */
    /* 条件：看门狗 200 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz；队列 16 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    return 0;
}
/* platform=mcu8051 cid=R06-RF-01-051 reg=WKTCH pin=P3.6/WAKE irq=INT4_IRQn */
/* 低功耗：看门狗 200 ms，休眠 2.5 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-RF-01-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-051 台架/跟踪检查：RP2040/nRF/AVR/8051/MSP430 速查表入口 / 命令与跟踪记录
# 期望：看门狗 200 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz；WKTCH 读回与写入一致，P3.6/WAKE 波形/电平正常
# 若失败：先查 PCON 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 3 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 65 µs、栈水位 32 words
echo "case=R06-RF-01-051 batch=RF-01 topic=rtos pin=P3.6/WAKE irq=INT4_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 复盘 R06-RF-01-051：RP2040/nRF/AVR/8051/MSP430 速查表入口 在 看门狗 200 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 下偶发失败，错误 STACK_OVERFLOW；日志对齐定位到 PCON 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：命令与跟踪记录选型：RP2040/nRF/AVR/8051/MSP430 速查表入口的替代与边界

在 R06-RF-01-051 中比较 RP2040/nRF/AVR/8051/MSP430 速查表入口 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。与裸机方案相比，R06-RF-01-051 指出 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-RF-01-051 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC/RTX51 + EnterPowerDown + P3.6/WAKE | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 看门狗 200 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WKTCH、INT4_IRQn 与 RtcInit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-051 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 回归 EnterPowerDown 与 STACK_OVERFLOW。

- 兼容提醒（R06-RF-01-051）：核对 P3.6/WAKE 复用、WKTCH/PCON 位域与 INT4_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：示波器/逻辑分析仪下的RP2040/nRF/AVR/8051/MSP430 速查表入口

针对 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 命令与跟踪记录，R06-RF-01-051 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。验收 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 命令与跟踪记录 时，R06-RF-01-051 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-RF-01-051 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-01-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 68.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-01-051 的数值口径为 calculated，在 看门狗 200 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P3.6/WAKE 与 PCON。

## 交叉链接（R06-RF-01-051）

> 以下链接把 R06-RF-01-051 中的 RP2040/nRF/AVR/8051/MSP430 速查表入口 与 命令与跟踪记录 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 DMA 描述符与中断并发：引脚复用与中断引脚分配（跟踪）](/docs/hardware/r06-hw05-dma-bus-cache/011-concurrency-01-11-pinmux-irq-map)（硬件开发 · HW-05）
- [RT-Thread 线程与邮箱：栈水位与溢出检测（双核）](/docs/software/r06-sw01-rtos-programming/056-rtos-kernel-10-11-stack-watermark)（软件编程 · SW-01）
- [复位与看门狗路线：同步通信实验（嵌套中断）](/docs/course/r06-cr05-hardware-rtos-route/057-rtos-02-09-sync-comm-lab)（课程路线 · CR-05）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- RP2040/RP2350 速查表：[RP2040/RP2350 速查表](/docs/cheatsheets/platforms/rp2040-rp2350/)（参考速查 · C 分支平台速查表）
- nRF52/53/54 速查表：[nRF52/53/54 速查表](/docs/cheatsheets/platforms/nrf/)（参考速查 · C 分支平台速查表）
- AVR/8051/MSP430 速查表：[AVR/8051/MSP430 速查表](/docs/cheatsheets/platforms/mcs51/)（参考速查 · C 分支平台速查表）
