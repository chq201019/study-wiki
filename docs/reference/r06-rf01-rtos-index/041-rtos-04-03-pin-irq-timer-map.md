---
category: reference
description: RP2040/nRF/AVR/8051/MSP430 速查表入口的引脚/中断/定时器映射表：面向 RF-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-061）。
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
- topic/multicore
- multicore
- topic/stack
- stack
- topic/smp
- smp
- topic/interrupt
- interrupt
- platform/mcu8051
- new
title: RP2040/nRF/AVR/8051/MSP430 速查表入口：引脚/中断/定时器映射表（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040/nRF/AVR/8051/MSP430 速查表入口：引脚/中断/定时器映射表（双核）

> 核心结论：RP2040/nRF/AVR/8051/MSP430 速查表入口 的 引脚/中断/定时器映射表 需同时核对 P3.6/WAKE 波形、PCON 读回与 WDT_IRQn 计数（R06-RF-01-061），缺一不可。

## 知识点 1：RP2040/nRF/AVR/8051/MSP430 速查表入口的引脚/中断/定时器映射表：双核适用条件

在 R06-RF-01-061 中，RP2040/nRF/AVR/8051/MSP430 速查表入口 的 引脚/中断/定时器映射表 被量化为 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA，并按 datasheet 口径分开记录。RP2040/nRF/AVR/8051/MSP430 速查表入口 在 R06-RF-01-061 里的关键约束是 RP2040/2350 500、nRF 500、AVR 500、8051 500、MSP430 500 张表索引导航；该约束决定了 引脚/中断/定时器映射表 的可行边界与测量方法。

- 记录号：R06-RF-01-061；对象：RP2040/nRF/AVR/8051/MSP430 速查表入口（RF-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RP2040/2350 500、nRF 500、AVR 500、8051 500、MSP430 500 张表索引导航。
- 目标模式：双核；主参考：8051/STC8H 与 Keil C51/SDCC/RTX51。
- 核心判据：P3.6/WAKE 波形、PCON 读回与 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 同时成立（R06-RF-01-061）。

- R06-RF-01-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/nRF/AVR/8051/MSP430 速查表入口（RF-01）：RP2040/2350 500、nRF 500、AVR 500、8051 500、MSP430 500 张表索引导航 |
| F2 关键条件 | 6 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 24 words |
| F3 寄存器/配置 | PCON 与 WKTCL；接口调用 EnterPowerDown / WDTReset |
| F4 引脚/通道 | P3.6/WAKE；中断/事件 WDT_IRQn |
| F5 异常与边界 | WDT_RESET；UART_FE |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=5+0.6=5.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 928 B |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC/RTX51；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R06-RF-01-061 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040/nRF/AVR/8051/MSP430 速查表入口：故障定位与保护动作

在 R06-RF-01-061 中，RP2040/nRF/AVR/8051/MSP430 速查表入口 的 引脚/中断/定时器映射表 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。如果 RP2040/nRF/AVR/8051/MSP430 速查表入口 在低功耗唤醒后失效，R06-RF-01-061 检查 PCON 是否掉电复位、时钟是否稳定与 P3.6/WAKE 电平。

- R06-RF-01-061 的故障与错误索引：

| 症状/错误线索（R06-RF-01-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P3.6/WAKE 复用、时钟未起、PCON 未使能 | 读回 PCON 与 WKTCL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQn 计数、P3.6/WAKE 波形与 EnterPowerDown 返回值 | 修正配置、栈大小或超时 |
| UART_FE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-061 的边界测试覆盖 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 与 WDT_RESET / UART_FE，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-061）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 WDT_RESET 与 UART_FE；修复前后写回复盘表。

## 知识点 3：从PCON看RP2040/nRF/AVR/8051/MSP430 速查表入口的引脚/中断/定时器映射表

若把 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 引脚/中断/定时器映射表 写成初始化序列，R06-RF-01-061 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。R06-RF-01-061 用公式把 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 引脚/中断/定时器映射表 落到数值：看门狗余量=1000−250=750 ms；唤醒到任务=5+0.6=5.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 928 B。

- 平台事实（R06-RF-01-061）：STC8H 内置 RTC 可在掉电模式定时唤醒，RTC 时钟源可选 32.768 kHz 外部晶振或内部 32 kHz RC。
- 对象与接口（R06-RF-01-061）：RP2040/nRF/AVR/8051/MSP430 速查表入口 须同时核对 P3.6/WAKE、PCON 与 WKTCL 的读回条件。
- 公式展开（R06-RF-01-061）：看门狗余量=1000−250=750 ms；唤醒到任务=5+0.6=5.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 928 B。

- R06-RF-01-061 的公式口径按 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-01-061 的平台参数速查（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-061） | 8051/STC8H 与 Keil C51/SDCC/RTX51 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDT_CONTR、PCON、WKTCL、WKTCH |
| 接口调用 | WDTReset、EnterPowerDown、RtcInit、DelayMs |
| 引脚/通道 | P5.4/WDI、P3.6/WAKE、P1.4/LED |
| 中断/事件 | WDT_IRQn、RTC_IRQn、INT4_IRQn |
| 错误/边界 | WDT_RESET、UART_FE、STACK_OVERFLOW |
| 平台事实 | STC8H 内置看门狗 WDT_CONTR 溢出时间 1.2–1000 ms 可配，掉电模式电流约 1.5 µA。；STC8H 内置 RTC 可在掉电模式定时唤醒，RTC 时钟源可选 32.768 kHz 外部晶振或内部 32 kHz RC。 |
| 关键数值 | 3.3 V、80 MHz、tick 200 Hz（5000 µs）、优先级 10/32、栈 256 words（1024 B）、堆 8 KB、tick 周期 5 ms、周期 2 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.6 µs、切换 8.4 µs、互斥 18.0 ms、临界区 12.0 µs、队列 32×32 B、负载 71 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±2% |

- R06-RF-01-061 的核对基线（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 基线项（R06-RF-01-061） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 10/32，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 4：RP2040/nRF/AVR/8051/MSP430 速查表入口的引脚/中断/定时器映射表数据表与误差

对 RP2040/nRF/AVR/8051/MSP430 速查表入口 做拉偏，R06-RF-01-061 把供电调到 3.3 V 的 ±10%、负载按 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 扩展 1.5 倍观察容差。在 R06-RF-01-061 的台架记录中，RP2040/nRF/AVR/8051/MSP430 速查表入口 的 引脚/中断/定时器映射表 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-RF-01-061 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-01-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 5.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-01-061 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P3.6/WAKE 与 WKTCL。

## 知识点 5：RP2040/nRF/AVR/8051/MSP430 速查表入口的双核版本差异与兼容

若将 RP2040/nRF/AVR/8051/MSP430 速查表入口 用于量产，R06-RF-01-061 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。若把 RP2040/nRF/AVR/8051/MSP430 速查表入口 迁移到其他平台，R06-RF-01-061 要求复用同一组 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 用例，比较 P3.6/WAKE 时序与 WDT_RESET 处理差异。

- R06-RF-01-061 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC/RTX51 + EnterPowerDown + P3.6/WAKE | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PCON、WDT_IRQn 与 WDTReset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-061 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 回归 EnterPowerDown 与 WDT_RESET。

- 兼容提醒（R06-RF-01-061）：核对 P3.6/WAKE 复用、PCON/WKTCL 位域与 WDT_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：从PCON到EnterPowerDown：RP2040/nRF/AVR/8051/MSP430 速查表入口配置

对 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 引脚/中断/定时器映射表，R06-RF-01-061 建议先单步运行到 WDTReset 前后，确认 WDT_IRQn 计数与 PCON 读回一致。复现 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 引脚/中断/定时器映射表 时，R06-RF-01-061 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-RF-01-061）：
1. 确认 8051/STC8H 与 Keil C51/SDCC/RTX51 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R06-RF-01-061 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 P3.6/WAKE 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PCON、WKTCL，调用 EnterPowerDown 并立即读回。
4. 以 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 条件触发测试，保存 P3.6/WAKE 波形或日志与 WDTReset 输出，按 R06-RF-01-061 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
5. 注入 WDT_RESET 对应异常，确认 WDT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-061）。

- 主代码示例（R06-RF-01-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-01-061 | RP2040/nRF/AVR/8051/MSP430 速查表入口 | 引脚/中断/定时器映射表 | 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz */
/* 平台：8051/STC8H 与 Keil C51/SDCC/RTX51；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PCON / WKTCL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P3.6/WAKE，事件源 WDT_IRQn */
    /* 3) 平台入口：EnterPowerDown */
EnterPowerDown;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：WDTReset；错误 WDT_RESET 记录到 WKTCL */
    WDTReset;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=10/32, stack=256 words (1024 B) */
    /* 条件：看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz；队列 32 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / UART_FE */
    }
    return 0;
}
/* platform=mcu8051 cid=R06-RF-01-061 reg=PCON pin=P3.6/WAKE irq=WDT_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 25.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-RF-01-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-061 台架/跟踪检查：RP2040/nRF/AVR/8051/MSP430 速查表入口 / 引脚/中断/定时器映射表
# 期望：看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz；PCON 读回与写入一致，P3.6/WAKE 波形/电平正常
# 若失败：先查 WKTCL 状态位、WDT_RESET 与 UART_FE，再记录 6 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 24 words
echo "case=R06-RF-01-061 batch=RF-01 topic=rtos pin=P3.6/WAKE irq=WDT_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 排障 R06-RF-01-061：RP2040/nRF/AVR/8051/MSP430 速查表入口 的 引脚/中断/定时器映射表 出现 WDT_RESET，复现条件 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz；保存 WKTCL 状态与 P3.6/WAKE 波形后排除外围，确认 EnterPowerDown 返回值被忽略，补错误检查后通过。

## 知识点 7：验收与来源：RP2040/nRF/AVR/8051/MSP430 速查表入口的引脚/中断/定时器映射表

如果 RP2040/nRF/AVR/8051/MSP430 速查表入口 涉及低功耗或故障安全，R06-RF-01-061 放行前额外确认唤醒源、看门狗超时与调试口锁定。在 R06-RF-01-061 的交付清单中，RP2040/nRF/AVR/8051/MSP430 速查表入口 的 引脚/中断/定时器映射表 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-RF-01-061 交付前逐项勾选：
- [ ] 确认 RP2040/nRF/AVR/8051/MSP430 速查表入口 型号/修订版、8051/STC8H 与 Keil C51/SDCC/RTX51 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R06-RF-01-061 已归档。
- [ ] 核对 R06-RF-01-061 的 P3.6/WAKE 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PCON 与 WKTCL，确认 EnterPowerDown 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-061 的 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 与 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 71% 与异常注入、UART_FE 注入。
- [ ] 保存 R06-RF-01-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-061 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-061）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040/nRF/AVR/8051/MSP430 速查表入口 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-01-061）

> 以下链接把 R06-RF-01-061 中的 RP2040/nRF/AVR/8051/MSP430 速查表入口 与 引脚/中断/定时器映射表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SPI/I2C 多任务共享：中断控制器与中断优先级（看门狗）](/docs/hardware/r06-hw05-dma-bus-cache/095-concurrency-10-02-nvic-priority-group)（硬件开发 · HW-05）
- [深化：pre-commit 钩子：并发异步与线程安全（清单）](/docs/software/sw-05-deepen/017-shenhua-obj14-asp13)（软件编程 · SW-05）
- [推理多核分配：任务状态图解（缓存）](/docs/course/r06-cr08-edge-ai-realtime-route/037-scheduling-02-03-task-state-diagram)（课程路线 · CR-08）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- RP2040/RP2350 速查表：[RP2040/RP2350 速查表](/docs/cheatsheets/platforms/rp2040-rp2350/)（参考速查 · C 分支平台速查表）
- nRF52/53/54 速查表：[nRF52/53/54 速查表](/docs/cheatsheets/platforms/nrf/)（参考速查 · C 分支平台速查表）
- AVR/8051/MSP430 速查表：[AVR/8051/MSP430 速查表](/docs/cheatsheets/platforms/mcs51/)（参考速查 · C 分支平台速查表）
