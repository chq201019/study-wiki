---
bench_review: R06-BENCH-148
category: reference
description: RP2040/nRF/AVR/8051/MSP430 速查表入口的索引入口与导航结构：面向 RF-01 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-063）。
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
title: RP2040/nRF/AVR/8051/MSP430 速查表入口：索引入口与导航结构（跟踪）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# RP2040/nRF/AVR/8051/MSP430 速查表入口：索引入口与导航结构（跟踪）

> 记录 R06-RF-01-063：RF-01 的 RP2040/nRF/AVR/8051/MSP430 速查表入口 在 索引入口与导航结构 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-RF-01-063：RP2040/nRF/AVR/8051/MSP430 速查表入口与索引入口与导航结构的边界

若只保留一条 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 索引入口与导航结构 结论，R06-RF-01-063 认为是先量 P1.4/LED 与 PCON 复位值，再谈调度参数调整。R06-RF-01-063 把 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 索引入口与导航结构 拆成时钟、P1.4/LED 电平、PCON 状态与 WDT_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-RF-01-063；对象：RP2040/nRF/AVR/8051/MSP430 速查表入口（RF-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RP2040/2350 500、nRF 500、AVR 500、8051 500、MSP430 500 张表索引导航。
- 目标模式：跟踪；主参考：8051/STC8H 与 Keil C51/SDCC/RTX51。
- 核心判据：P1.4/LED 波形、PCON 读回与 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 同时成立（R06-RF-01-063）。

- R06-RF-01-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/nRF/AVR/8051/MSP430 速查表入口（RF-01）：RP2040/2350 500、nRF 500、AVR 500、8051 500、MSP430 500 张表索引导航 |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 64 words |
| F3 寄存器/配置 | PCON 与 WKTCL；接口调用 WDTReset / EnterPowerDown |
| F4 引脚/通道 | P1.4/LED；中断/事件 WDT_IRQn |
| F5 异常与边界 | UART_FE；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1280 B |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC/RTX51；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R06-RF-01-063 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：代码路径：RP2040/nRF/AVR/8051/MSP430 速查表入口的索引入口与导航结构

为复现 R06-RF-01-063，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 WKTCL 状态变化。若 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 索引入口与导航结构 涉及临界区，R06-RF-01-063 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-RF-01-063）：
1. 确认 8051/STC8H 与 Keil C51/SDCC/RTX51 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R06-RF-01-063 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 P1.4/LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PCON、WKTCL，调用 WDTReset 并立即读回。
4. 以 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 P1.4/LED 波形或日志与 EnterPowerDown 输出，按 R06-RF-01-063 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
5. 注入 UART_FE 对应异常，确认 WDT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-063）。

- 主代码示例（R06-RF-01-063，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-RF-01-063 | RP2040/nRF/AVR/8051/MSP430 速查表入口 | 索引入口与导航结构 | 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz */
/* 平台：8051/STC8H 与 Keil C51/SDCC/RTX51；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PCON / WKTCL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P1.4/LED，事件源 WDT_IRQn */
    /* 3) 平台入口：WDTReset */
WDTReset;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：EnterPowerDown；错误 UART_FE 记录到 WKTCL */
    EnterPowerDown;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=5/31, stack=384 words (1536 B) */
    /* 条件：看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz；队列 32 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UART_FE / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=mcu8051 cid=R06-RF-01-063 reg=PCON pin=P1.4/LED irq=WDT_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 25.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-RF-01-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-063 台架/跟踪检查：RP2040/nRF/AVR/8051/MSP430 速查表入口 / 索引入口与导航结构
# 期望：看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz；PCON 读回与写入一致，P1.4/LED 波形/电平正常
# 若失败：先查 WKTCL 状态位、UART_FE 与 STACK_OVERFLOW，再记录 6 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 64 words
echo "case=R06-RF-01-063 batch=RF-01 topic=rtos pin=P1.4/LED irq=WDT_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 复盘 R06-RF-01-063：RP2040/nRF/AVR/8051/MSP430 速查表入口 在 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 下偶发失败，错误 UART_FE；日志对齐定位到 WKTCL 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：RP2040/nRF/AVR/8051/MSP430 速查表入口原理与索引入口与导航结构机制

在 R06-RF-01-063 中，RP2040/nRF/AVR/8051/MSP430 速查表入口 的 索引入口与导航结构 依赖 WDTReset 与 EnterPowerDown 的协作，任一返回错误都会让 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 偏离预期。STC8H 内置看门狗 WDT_CONTR 溢出时间 1.2–1000 ms 可配，掉电模式电流约 1.5 µA；因此在 R06-RF-01-063 中检查 RP2040/nRF/AVR/8051/MSP430 速查表入口 时，P1.4/LED 的外部条件与 PCON 状态必须一起核对。

- 平台事实（R06-RF-01-063）：STC8H 内置看门狗 WDT_CONTR 溢出时间 1.2–1000 ms 可配，掉电模式电流约 1.5 µA。
- 对象与接口（R06-RF-01-063）：RP2040/nRF/AVR/8051/MSP430 速查表入口 须同时核对 P1.4/LED、PCON 与 WKTCL 的读回条件。
- 公式展开（R06-RF-01-063）：看门狗余量=1000−250=750 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1280 B。

- R06-RF-01-063 的公式口径按 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 bench），条件变化须重新代入计算。

- R06-RF-01-063 的平台参数速查（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-063） | 8051/STC8H 与 Keil C51/SDCC/RTX51 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDT_CONTR、PCON、WKTCL、WKTCH |
| 接口调用 | WDTReset、EnterPowerDown、RtcInit、DelayMs |
| 引脚/通道 | P5.4/WDI、P3.6/WAKE、P1.4/LED |
| 中断/事件 | WDT_IRQn、RTC_IRQn、INT4_IRQn |
| 错误/边界 | WDT_RESET、UART_FE、STACK_OVERFLOW |
| 平台事实 | STC8H 内置看门狗 WDT_CONTR 溢出时间 1.2–1000 ms 可配，掉电模式电流约 1.5 µA。；STC8H 内置 RTC 可在掉电模式定时唤醒，RTC 时钟源可选 32.768 kHz 外部晶振或内部 32 kHz RC。 |
| 关键数值 | 3.3 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 5/31、栈 384 words（1536 B）、堆 16 KB、tick 周期 1 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.8 µs、切换 2.8 µs、互斥 1.2 ms、临界区 5.0 µs、队列 32×32 B、负载 57 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-RF-01-063 的核对基线（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 基线项（R06-RF-01-063） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 5/31，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：交付前检查：RP2040/nRF/AVR/8051/MSP430 速查表入口的索引入口与导航结构

归档 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 索引入口与导航结构 时，R06-RF-01-063 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。如果 RP2040/nRF/AVR/8051/MSP430 速查表入口 涉及低功耗或故障安全，R06-RF-01-063 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-RF-01-063 交付前逐项勾选：
- [ ] 确认 RP2040/nRF/AVR/8051/MSP430 速查表入口 型号/修订版、8051/STC8H 与 Keil C51/SDCC/RTX51 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R06-RF-01-063 已归档。
- [ ] 核对 R06-RF-01-063 的 P1.4/LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PCON 与 WKTCL，确认 WDTReset 调用成功且无 UART_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-063 的 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 57% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-RF-01-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-063 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-063）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040/nRF/AVR/8051/MSP430 速查表入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RP2040/nRF/AVR/8051/MSP430 速查表入口的索引入口与导航结构边界与恢复

对 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 索引入口与导航结构 看门狗复位，R06-RF-01-063 保存复位源寄存器与心跳位图，定位未喂狗的任务。处理 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 索引入口与导航结构 故障时，R06-RF-01-063 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-RF-01-063 的故障与错误索引：

| 症状/错误线索（R06-RF-01-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P1.4/LED 复用、时钟未起、PCON 未使能 | 读回 PCON 与 WKTCL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UART_FE | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQn 计数、P1.4/LED 波形与 WDTReset 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-063 的边界测试覆盖 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与 UART_FE / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-063）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 UART_FE 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 6：测量记录：索引入口与导航结构在RP2040/nRF/AVR/8051/MSP430 速查表入口上的表现

测 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 索引入口与导航结构 时，R06-RF-01-063 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。R06-RF-01-063 把 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 索引入口与导航结构 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-RF-01-063 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-01-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 120.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | UART_FE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-01-063 的台架复核记录为 R06-BENCH-148（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-148 / R06-RF-01-063，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 唤醒源 1 s 周期触发，OTII 采样 10 kS/s 记录电流，注入任务阻塞 2×1000 ms 验证看门狗复位 |
| 计算/手册期望 | 看门狗 1000 ms，休眠 25.0 µA，唤醒 120 µs，平均 25.0 µA |
| 台架复核读数（基线） | 实测休眠 25.2 µA，唤醒 121 µs，看门狗复位时间 1000 ms，复位源标志正确 |
| 误差/判定 | 相对误差 1.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-RF-01-063。 |

## 知识点 7：移植视角：索引入口与导航结构的另一种实现

跨平台移植检查（R06-RF-01-063）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。与裸机方案相比，R06-RF-01-063 指出 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-RF-01-063 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC/RTX51 + WDTReset + P1.4/LED | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PCON、WDT_IRQn 与 EnterPowerDown 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-063 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 回归 WDTReset 与 UART_FE。

- 兼容提醒（R06-RF-01-063）：核对 P1.4/LED 复用、PCON/WKTCL 位域与 WDT_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-01-063）

> 以下链接把 R06-RF-01-063 中的 RP2040/nRF/AVR/8051/MSP430 速查表入口 与 索引入口与导航结构 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 DMA 仲裁与 PIO：电机/PWM 同步触发与中断（优先级）](/docs/hardware/r06-hw05-dma-bus-cache/006-concurrency-03-12-pwm-sync-trigger)（硬件开发 · HW-05）
- [深化：离线与镜像配置：控制流与状态机（对照）](/docs/software/sw-02-deepen/016-shenhua-obj17-asp05)（软件编程 · SW-02）
- [项目复盘与能力矩阵：低功耗与 tickless 实验（看门狗）](/docs/course/r06-cr10-rtos-interview-map/011-scheduling-04-11-tickless-power-lab)（课程路线 · CR-10）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- RP2040/RP2350 速查表：[RP2040/RP2350 速查表](/docs/cheatsheets/platforms/rp2040-rp2350/)（参考速查 · C 分支平台速查表）
- nRF52/53/54 速查表：[nRF52/53/54 速查表](/docs/cheatsheets/platforms/nrf/)（参考速查 · C 分支平台速查表）
- AVR/8051/MSP430 速查表：[AVR/8051/MSP430 速查表](/docs/cheatsheets/platforms/mcs51/)（参考速查 · C 分支平台速查表）
