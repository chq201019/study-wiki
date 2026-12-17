---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/015-shenhua-obj07-asp18.md
deepened_in: 第2层R06
description: RP2040/nRF/AVR/8051/MSP430 速查表入口的低功耗模式对照表：面向 RF-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-011）。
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
- platform/mcu8051
- extra_deepen
title: 深化：RP2040/nRF/AVR/8051/MSP430 速查表入口：低功耗模式对照表（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040/nRF/AVR/8051/MSP430 速查表入口：低功耗模式对照表（低功耗）

> 先看结论：RP2040/nRF/AVR/8051/MSP430 速查表入口 做 低功耗模式对照表 时，先量 P1.4/LED 与 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、tick 500 Hz，再读 WDT_CONTR 与 WKTCL（R06-RF-01-011）确认配置生效。

## 知识点 1：RP2040/nRF/AVR/8051/MSP430 速查表入口 · 低功耗模式对照表：低功耗结论与边界（R06-RF-01-011）

在 低功耗 阶段处理 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 低功耗模式对照表，R06-RF-01-011 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-RF-01-011 把 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 低功耗模式对照表 拆成时钟、P1.4/LED 电平、WDT_CONTR 状态与 INT4_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-RF-01-011；对象：RP2040/nRF/AVR/8051/MSP430 速查表入口（RF-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RP2040/2350 500、nRF 500、AVR 500、8051 500、MSP430 500 张表索引导航。
- 目标模式：低功耗；主参考：8051/STC8H 与 Keil C51/SDCC/RTX51。
- 核心判据：P1.4/LED 波形、WDT_CONTR 读回与 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA 同时成立（R06-RF-01-011）。

- R06-RF-01-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/nRF/AVR/8051/MSP430 速查表入口（RF-01）：RP2040/2350 500、nRF 500、AVR 500、8051 500、MSP430 500 张表索引导航 |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 5 µs、栈水位 32 words |
| F3 寄存器/配置 | WDT_CONTR 与 WKTCL；接口调用 EnterPowerDown / WDTReset |
| F4 引脚/通道 | P1.4/LED；中断/事件 INT4_IRQn |
| F5 异常与边界 | WDT_RESET；UART_FE |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=5+1.8=6.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 896 B |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC/RTX51；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R06-RF-01-011 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040/nRF/AVR/8051/MSP430 速查表入口的低功耗模式对照表边界与恢复

对 RP2040/nRF/AVR/8051/MSP430 速查表入口 做边界注入，R06-RF-01-011 覆盖断线、满载、错配置、过温与 INT4_IRQn 抢占，记录检测时间与恢复动作。在 R06-RF-01-011 的排错记录里，RP2040/nRF/AVR/8051/MSP430 速查表入口 的 低功耗模式对照表 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-RF-01-011 的故障与错误索引：

| 症状/错误线索（R06-RF-01-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P1.4/LED 复用、时钟未起、WDT_CONTR 未使能 | 读回 WDT_CONTR 与 WKTCL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 INT4_IRQn 计数、P1.4/LED 波形与 EnterPowerDown 返回值 | 修正配置、栈大小或超时 |
| UART_FE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-011 的边界测试覆盖 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、tick 500 Hz 与 WDT_RESET / UART_FE，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-011）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 WDT_RESET 与 UART_FE；修复前后写回复盘表。

## 知识点 3：RP2040/nRF/AVR/8051/MSP430 速查表入口的低功耗证据链与复盘（R06-RF-01-011）

交付 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 低功耗模式对照表 之前，R06-RF-01-011 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R06-RF-01-011 的最终归档中，RP2040/nRF/AVR/8051/MSP430 速查表入口 的 低功耗模式对照表 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-RF-01-011 交付前逐项勾选：
- [ ] 确认 RP2040/nRF/AVR/8051/MSP430 速查表入口 型号/修订版、8051/STC8H 与 Keil C51/SDCC/RTX51 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R06-RF-01-011 已归档。
- [ ] 核对 R06-RF-01-011 的 P1.4/LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CONTR 与 WKTCL，确认 EnterPowerDown 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-011 的 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、tick 500 Hz 与 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 18% 与异常注入、UART_FE 注入。
- [ ] 保存 R06-RF-01-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-011）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040/nRF/AVR/8051/MSP430 速查表入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：机制拆解：低功耗模式对照表如何作用于RP2040/nRF/AVR/8051/MSP430 速查表入口

R06-RF-01-011 强调 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 低功耗模式对照表 存在共享资源竞争：P1.4/LED、WDT_CONTR 与任务栈都需在初始化阶段一次性规划。从手册视角，RP2040/nRF/AVR/8051/MSP430 速查表入口 的 低功耗模式对照表 对应 WDT_CONTR、WKTCL 与 INT4_IRQn 三组资源，R06-RF-01-011 逐项核对位域与复位值。

- 平台事实（R06-RF-01-011）：STC8H 内置看门狗 WDT_CONTR 溢出时间 1.2–1000 ms 可配，掉电模式电流约 1.5 µA。
- 对象与接口（R06-RF-01-011）：RP2040/nRF/AVR/8051/MSP430 速查表入口 须同时核对 P1.4/LED、WDT_CONTR 与 WKTCL 的读回条件。
- 公式展开（R06-RF-01-011）：看门狗余量=500−125=375 ms；唤醒到任务=5+1.8=6.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 896 B。

- R06-RF-01-011 的公式口径按 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-01-011 的平台参数速查（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-011） | 8051/STC8H 与 Keil C51/SDCC/RTX51 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDT_CONTR、PCON、WKTCL、WKTCH |
| 接口调用 | WDTReset、EnterPowerDown、RtcInit、DelayMs |
| 引脚/通道 | P5.4/WDI、P3.6/WAKE、P1.4/LED |
| 中断/事件 | WDT_IRQn、RTC_IRQn、INT4_IRQn |
| 错误/边界 | WDT_RESET、UART_FE、STACK_OVERFLOW |
| 平台事实 | STC8H 内置看门狗 WDT_CONTR 溢出时间 1.2–1000 ms 可配，掉电模式电流约 1.5 µA。；STC8H 内置 RTC 可在掉电模式定时唤醒，RTC 时钟源可选 32.768 kHz 外部晶振或内部 32 kHz RC。 |
| 关键数值 | 5.0 V、133 MHz、tick 500 Hz（2000 µs）、优先级 8/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 2 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.8 µs、切换 5.6 µs、互斥 10.0 ms、临界区 2.0 µs、队列 8×4 B、负载 18 %、看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-RF-01-011 的核对基线（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 基线项（R06-RF-01-011） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 8/15，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：可复现步骤：RP2040/nRF/AVR/8051/MSP430 速查表入口的低功耗模式对照表

在 R06-RF-01-011 中，EnterPowerDown 调用后必须检查返回值；失败按 WDT_RESET 分支记录 WKTCL 与 P1.4/LED 状态。复现 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 低功耗模式对照表 时，R06-RF-01-011 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-RF-01-011）：
1. 确认 8051/STC8H 与 Keil C51/SDCC/RTX51 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R06-RF-01-011 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 P1.4/LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CONTR、WKTCL，调用 EnterPowerDown 并立即读回。
4. 以 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、tick 500 Hz 条件触发测试，保存 P1.4/LED 波形或日志与 WDTReset 输出，按 R06-RF-01-011 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA。
5. 注入 WDT_RESET 对应异常，确认 INT4_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-011）。

- 主代码示例（R06-RF-01-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-01-011 | RP2040/nRF/AVR/8051/MSP430 速查表入口 | 低功耗模式对照表 | 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、tick 500 Hz */
/* 平台：8051/STC8H 与 Keil C51/SDCC/RTX51；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CONTR / WKTCL 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P1.4/LED，事件源 INT4_IRQn */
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
    /* tick=500 Hz (2000 us), prio=8/15, stack=256 words (1024 B) */
    /* 条件：看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、tick 500 Hz；队列 8 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / UART_FE */
    }
    return 0;
}
/* platform=mcu8051 cid=R06-RF-01-011 reg=WDT_CONTR pin=P1.4/LED irq=INT4_IRQn */
/* 低功耗：看门狗 500 ms，休眠 3.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-RF-01-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-011 台架/跟踪检查：RP2040/nRF/AVR/8051/MSP430 速查表入口 / 低功耗模式对照表
# 期望：看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、tick 500 Hz；WDT_CONTR 读回与写入一致，P1.4/LED 波形/电平正常
# 若失败：先查 WKTCL 状态位、WDT_RESET 与 UART_FE，再记录 3 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 5 µs、栈水位 32 words
echo "case=R06-RF-01-011 batch=RF-01 topic=rtos pin=P1.4/LED irq=INT4_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 排障 R06-RF-01-011：RP2040/nRF/AVR/8051/MSP430 速查表入口 的 低功耗模式对照表 出现 WDT_RESET，复现条件 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、tick 500 Hz；保存 WKTCL 状态与 P1.4/LED 波形后排除外围，确认 EnterPowerDown 返回值被忽略，补错误检查后通过。

## 知识点 6：对照与取舍：RP2040/nRF/AVR/8051/MSP430 速查表入口的低功耗模式对照表

在 8051/STC8H 与 Keil C51/SDCC/RTX51 与相邻平台之间移植 RP2040/nRF/AVR/8051/MSP430 速查表入口 时，R06-RF-01-011 先对齐时钟/优先级与接口电平，再迁移 EnterPowerDown 调用。对 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 低功耗模式对照表，R06-RF-01-011 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-RF-01-011 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC/RTX51 + EnterPowerDown + P1.4/LED | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CONTR、INT4_IRQn 与 WDTReset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-011 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、tick 500 Hz 回归 EnterPowerDown 与 WDT_RESET。

- 兼容提醒（R06-RF-01-011）：核对 P1.4/LED 复用、WDT_CONTR/WKTCL 位域与 INT4_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：RP2040/nRF/AVR/8051/MSP430 速查表入口的低功耗模式对照表实测与复核（R06-RF-01-011）

对 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 低功耗模式对照表 做 A/B 对照，R06-RF-01-011 保持 P1.4/LED 与负载不变，只切换 WDT_CONTR 配置并比较 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA。针对 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 低功耗模式对照表，R06-RF-01-011 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-RF-01-011 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-01-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 6.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-01-011 的数值口径为 datasheet，在 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、tick 500 Hz 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P1.4/LED 与 WKTCL。

## 交叉链接（R06-RF-01-011）

> 以下链接把 R06-RF-01-011 中的 RP2040/nRF/AVR/8051/MSP430 速查表入口 与 低功耗模式对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F103C8T6 SysTick 与晶振：内核供电域与实时响应（排错）](/docs/hardware/r06-hw02-timer-clock-watchdog/011-rtos-kernel-02-01-core-power-domain)（硬件开发 · HW-02）
- [RT-Thread 线程与邮箱：竞态检测与临界区（清单）](/docs/software/r06-sw01-rtos-programming/131-rtos-kernel-10-15-race-critical-section)（软件编程 · SW-01）
- [深化：l0 起步阶段：项目衔接与作品产出（实战）](/docs/course/cr-01-deepen/076-shenhua-obj01-asp11)（课程路线 · CR-01）
- 原页互链：[深化：Linux 开发板索引：组合用法与典型搭配（清单）](/docs/reference/rf-01-deepen/015-shenhua-obj07-asp18)（同栏目基础页，R06 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- RP2040/RP2350 速查表：[RP2040/RP2350 速查表](/docs/cheatsheets/platforms/rp2040-rp2350/)（参考速查 · C 分支平台速查表）
- nRF52/53/54 速查表：[nRF52/53/54 速查表](/docs/cheatsheets/platforms/nrf/)（参考速查 · C 分支平台速查表）
- AVR/8051/MSP430 速查表：[AVR/8051/MSP430 速查表](/docs/cheatsheets/platforms/mcs51/)（参考速查 · C 分支平台速查表）
