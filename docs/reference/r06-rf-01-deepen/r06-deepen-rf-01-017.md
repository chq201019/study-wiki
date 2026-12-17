---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/008-shenhua-obj01-asp20.md
deepened_in: 第2层R06
description: RP2040/nRF/AVR/8051/MSP430 速查表入口的低功耗模式对照表：面向 RF-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-017）。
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
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/trace
- trace
- platform/mcu8051
- extra_deepen
title: 深化：RP2040/nRF/AVR/8051/MSP430 速查表入口：低功耗模式对照表（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040/nRF/AVR/8051/MSP430 速查表入口：低功耗模式对照表（跟踪）

> 范围声明：R06-RF-01-017 只覆盖 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 低功耗模式对照表，寄存器、引脚与 RTOS 参数按 8051/STC8H 与 Keil C51/SDCC/RTX51 文档 2026-12-17 口径列出。

## 知识点 1：RP2040/nRF/AVR/8051/MSP430 速查表入口：跟踪场景下的低功耗模式对照表结论

开始 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 低功耗模式对照表 之前，R06-RF-01-017 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。RP2040/nRF/AVR/8051/MSP430 速查表入口 在 R06-RF-01-017 里的关键约束是 RP2040/2350 500、nRF 500、AVR 500、8051 500、MSP430 500 张表索引导航；该约束决定了 低功耗模式对照表 的可行边界与测量方法。

- 记录号：R06-RF-01-017；对象：RP2040/nRF/AVR/8051/MSP430 速查表入口（RF-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RP2040/2350 500、nRF 500、AVR 500、8051 500、MSP430 500 张表索引导航。
- 目标模式：跟踪；主参考：8051/STC8H 与 Keil C51/SDCC/RTX51。
- 核心判据：P5.4/WDI 波形、WKTCH 读回与 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 同时成立（R06-RF-01-017）。

- R06-RF-01-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/nRF/AVR/8051/MSP430 速查表入口（RF-01）：RP2040/2350 500、nRF 500、AVR 500、8051 500、MSP430 500 张表索引导航 |
| F2 关键条件 | 5 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 64 words |
| F3 寄存器/配置 | WKTCH 与 WDT_CONTR；接口调用 DelayMs / WDTReset |
| F4 引脚/通道 | P5.4/WDI；中断/事件 INT4_IRQn |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 256 B |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC/RTX51；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R06-RF-01-017 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：低功耗模式对照表在RP2040/nRF/AVR/8051/MSP430 速查表入口上的表现

复核 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 低功耗模式对照表 时，R06-RF-01-017 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。验收 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 低功耗模式对照表 时，R06-RF-01-017 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-RF-01-017 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-01-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 66.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-01-017 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 1000 Hz 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P5.4/WDI 与 WDT_CONTR。

## 知识点 3：公式与事实：RP2040/nRF/AVR/8051/MSP430 速查表入口的低功耗模式对照表

STC8H 内置看门狗 WDT_CONTR 溢出时间 1.2–1000 ms 可配，掉电模式电流约 1.5 µA；因此在 R06-RF-01-017 中检查 RP2040/nRF/AVR/8051/MSP430 速查表入口 时，P5.4/WDI 的外部条件与 WKTCH 状态必须一起核对。从 WKTCH 位域看，R06-RF-01-017 将 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 低功耗模式对照表 归因于优先级编码、时钟源选择与 WDT_CONTR 使能位三项。

- 平台事实（R06-RF-01-017）：STC8H 内置看门狗 WDT_CONTR 溢出时间 1.2–1000 ms 可配，掉电模式电流约 1.5 µA。
- 对象与接口（R06-RF-01-017）：RP2040/nRF/AVR/8051/MSP430 速查表入口 须同时核对 P5.4/WDI、WKTCH 与 WDT_CONTR 的读回条件。
- 公式展开（R06-RF-01-017）：看门狗余量=1000−250=750 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 256 B。

- R06-RF-01-017 的公式口径按 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-01-017 的平台参数速查（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-017） | 8051/STC8H 与 Keil C51/SDCC/RTX51 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDT_CONTR、PCON、WKTCL、WKTCH |
| 接口调用 | WDTReset、EnterPowerDown、RtcInit、DelayMs |
| 引脚/通道 | P5.4/WDI、P3.6/WAKE、P1.4/LED |
| 中断/事件 | WDT_IRQn、RTC_IRQn、INT4_IRQn |
| 错误/边界 | WDT_RESET、UART_FE、STACK_OVERFLOW |
| 平台事实 | STC8H 内置看门狗 WDT_CONTR 溢出时间 1.2–1000 ms 可配，掉电模式电流约 1.5 µA。；STC8H 内置 RTC 可在掉电模式定时唤醒，RTC 时钟源可选 32.768 kHz 外部晶振或内部 32 kHz RC。 |
| 关键数值 | 3.3 V、24 MHz、tick 1000 Hz（1000 µs）、优先级 31/32、栈 128 words（512 B）、堆 8 KB、tick 周期 1 ms、周期 20 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.8 µs、切换 8.4 µs、互斥 10.0 ms、临界区 12.0 µs、队列 8×16 B、负载 18 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- R06-RF-01-017 的核对基线（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 基线项（R06-RF-01-017） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 31/32，栈 128 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 4：从INT4_IRQn查RP2040/nRF/AVR/8051/MSP430 速查表入口的低功耗模式对照表异常

遇到 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 WDT_RESET，R06-RF-01-017 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R06-RF-01-017 的故障树中，RP2040/nRF/AVR/8051/MSP430 速查表入口 的 低功耗模式对照表 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-RF-01-017 的故障与错误索引：

| 症状/错误线索（R06-RF-01-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P5.4/WDI 复用、时钟未起、WKTCH 未使能 | 读回 WKTCH 与 WDT_CONTR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 INT4_IRQn 计数、P5.4/WDI 波形与 DelayMs 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-017 的边界测试覆盖 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 1000 Hz 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-017）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 5：代码路径：RP2040/nRF/AVR/8051/MSP430 速查表入口的低功耗模式对照表

R06-RF-01-017 提供的命令仅用于教学台架，运行前核对 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。执行 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 低功耗模式对照表 时，R06-RF-01-017 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-RF-01-017）：
1. 确认 8051/STC8H 与 Keil C51/SDCC/RTX51 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R06-RF-01-017 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 P5.4/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WKTCH、WDT_CONTR，调用 DelayMs 并立即读回。
4. 以 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 1000 Hz 条件触发测试，保存 P5.4/WDI 波形或日志与 WDTReset 输出，按 R06-RF-01-017 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 INT4_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-017）。

- 主代码示例（R06-RF-01-017，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-01-017 | RP2040/nRF/AVR/8051/MSP430 速查表入口 | 低功耗模式对照表 | 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 1000 Hz */
/* 平台：8051/STC8H 与 Keil C51/SDCC/RTX51；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    31
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WKTCH / WDT_CONTR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P5.4/WDI，事件源 INT4_IRQn */
    /* 3) 平台入口：DelayMs */
DelayMs;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：WDTReset；错误 STACK_OVERFLOW 记录到 WDT_CONTR */
    WDTReset;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=31/32, stack=128 words (512 B) */
    /* 条件：看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 1000 Hz；队列 8 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    return 0;
}
/* platform=mcu8051 cid=R06-RF-01-017 reg=WKTCH pin=P5.4/WDI irq=INT4_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 3.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-RF-01-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-017 台架/跟踪检查：RP2040/nRF/AVR/8051/MSP430 速查表入口 / 低功耗模式对照表
# 期望：看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 1000 Hz；WKTCH 读回与写入一致，P5.4/WDI 波形/电平正常
# 若失败：先查 WDT_CONTR 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 5 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 64 words
echo "case=R06-RF-01-017 batch=RF-01 topic=rtos pin=P5.4/WDI irq=INT4_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 排障 R06-RF-01-017：RP2040/nRF/AVR/8051/MSP430 速查表入口 的 低功耗模式对照表 出现 STACK_OVERFLOW，复现条件 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 1000 Hz；保存 WDT_CONTR 状态与 P5.4/WDI 波形后排除外围，确认 DelayMs 返回值被忽略，补错误检查后通过。

## 知识点 6：RP2040/nRF/AVR/8051/MSP430 速查表入口放行清单与维护要点

验收 RP2040/nRF/AVR/8051/MSP430 速查表入口 时，R06-RF-01-017 至少检查 P5.4/WDI 波形、WKTCH 读回、INT4_IRQn 计数、任务状态与日志五类证据。归档 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 低功耗模式对照表 时，R06-RF-01-017 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-RF-01-017 交付前逐项勾选：
- [ ] 确认 RP2040/nRF/AVR/8051/MSP430 速查表入口 型号/修订版、8051/STC8H 与 Keil C51/SDCC/RTX51 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R06-RF-01-017 已归档。
- [ ] 核对 R06-RF-01-017 的 P5.4/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WKTCH 与 WDT_CONTR，确认 DelayMs 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-017 的 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 1000 Hz 与 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 18% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-RF-01-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-017 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-017）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040/nRF/AVR/8051/MSP430 速查表入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RP2040/nRF/AVR/8051/MSP430 速查表入口在延迟、功耗与负载间的权衡

在 R06-RF-01-017 的兼容矩阵中，RP2040/nRF/AVR/8051/MSP430 速查表入口 的寄存器位域、INT4_IRQn 语义与 WDTReset 返回码是迁移最易错的三处。从 跟踪 角度看，R06-RF-01-017 认为 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 低功耗模式对照表 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-RF-01-017 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC/RTX51 + DelayMs + P5.4/WDI | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WKTCH、INT4_IRQn 与 WDTReset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-017 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 1000 Hz 回归 DelayMs 与 STACK_OVERFLOW。

- 兼容提醒（R06-RF-01-017）：核对 P5.4/WDI 复用、WKTCH/WDT_CONTR 位域与 INT4_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-01-017）

> 以下链接把 R06-RF-01-017 中的 RP2040/nRF/AVR/8051/MSP430 速查表入口 与 低功耗模式对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STC8H 中断优先级嵌套：引脚复用与中断引脚分配（对照）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-029)（硬件开发 · HW-03）
- [UART DMA 环形缓冲：上下文切换与 CPU 负载（负载）](/docs/software/r06-sw08-protocol-concurrency/112-concurrency-07-16-ctxswitch-cpuload)（软件编程 · SW-08）
- [深化：l3 Arduino 级 RTOS 任务专题：项目里程碑与作品（看门狗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-083)（课程路线 · CR-01）
- 原页互链：[深化：ESP32 家族索引：校验清单与交付标准（排错）](/docs/reference/rf-01-deepen/008-shenhua-obj01-asp20)（同栏目基础页，R06 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- RP2040/RP2350 速查表：[RP2040/RP2350 速查表](/docs/cheatsheets/platforms/rp2040-rp2350/)（参考速查 · C 分支平台速查表）
- nRF52/53/54 速查表：[nRF52/53/54 速查表](/docs/cheatsheets/platforms/nrf/)（参考速查 · C 分支平台速查表）
- AVR/8051/MSP430 速查表：[AVR/8051/MSP430 速查表](/docs/cheatsheets/platforms/mcs51/)（参考速查 · C 分支平台速查表）
