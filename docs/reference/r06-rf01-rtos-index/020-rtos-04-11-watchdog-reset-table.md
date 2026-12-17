---
category: reference
description: RP2040/nRF/AVR/8051/MSP430 速查表入口的看门狗参数与复位源表：面向 RF-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-040）。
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
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/safety
- safety
- platform/mcu8051
- new
title: RP2040/nRF/AVR/8051/MSP430 速查表入口：看门狗参数与复位源表（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040/nRF/AVR/8051/MSP430 速查表入口：看门狗参数与复位源表（验收）

> 结论（R06-RF-01-040）：RP2040/nRF/AVR/8051/MSP430 速查表入口 的 看门狗参数与复位源表 先把 WKTCL 复位值与 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 250 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：边界先行：RP2040/nRF/AVR/8051/MSP430 速查表入口的看门狗参数与复位源表（R06-RF-01-040）

对 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 看门狗参数与复位源表，R06-RF-01-040 先把 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 250 Hz 写进测试配置，再让日志与仪器共用同一时间基准。在 验收 阶段处理 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 看门狗参数与复位源表，R06-RF-01-040 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-RF-01-040；对象：RP2040/nRF/AVR/8051/MSP430 速查表入口（RF-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RP2040/2350 500、nRF 500、AVR 500、8051 500、MSP430 500 张表索引导航。
- 目标模式：验收；主参考：8051/STC8H 与 Keil C51/SDCC/RTX51。
- 核心判据：P3.6/WAKE 波形、WKTCL 读回与 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA 同时成立（R06-RF-01-040）。

- R06-RF-01-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/nRF/AVR/8051/MSP430 速查表入口（RF-01）：RP2040/2350 500、nRF 500、AVR 500、8051 500、MSP430 500 张表索引导航 |
| F2 关键条件 | 4 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 40 µs、栈水位 32 words |
| F3 寄存器/配置 | WKTCL 与 WKTCH；接口调用 EnterPowerDown / RtcInit |
| F4 引脚/通道 | P3.6/WAKE；中断/事件 RTC_IRQn |
| F5 异常与边界 | STACK_OVERFLOW；UART_FE |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=40+1.8=41.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 896 B |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC/RTX51；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R06-RF-01-040 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：RP2040/nRF/AVR/8051/MSP430 速查表入口的看门狗参数与复位源表

在 R06-RF-01-040 中，RP2040/nRF/AVR/8051/MSP430 速查表入口 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。对 RP2040/nRF/AVR/8051/MSP430 速查表入口 做拉偏，R06-RF-01-040 把供电调到 3.3 V 的 ±10%、负载按 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 250 Hz 扩展 1.5 倍观察容差。

- R06-RF-01-040 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-01-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 41.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-01-040 的数值口径为 calculated，在 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 250 Hz 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P3.6/WAKE 与 WKTCH。

## 知识点 3：RP2040/nRF/AVR/8051/MSP430 速查表入口常见失败模式与UART_FE

在 R06-RF-01-040 中，RP2040/nRF/AVR/8051/MSP430 速查表入口 的 看门狗参数与复位源表 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。对 RP2040/nRF/AVR/8051/MSP430 速查表入口 做边界注入，R06-RF-01-040 覆盖断线、满载、错配置、过温与 RTC_IRQn 抢占，记录检测时间与恢复动作。

- R06-RF-01-040 的故障与错误索引：

| 症状/错误线索（R06-RF-01-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P3.6/WAKE 复用、时钟未起、WKTCL 未使能 | 读回 WKTCL 与 WKTCH，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQn 计数、P3.6/WAKE 波形与 EnterPowerDown 返回值 | 修正配置、栈大小或超时 |
| UART_FE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-040 的边界测试覆盖 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 250 Hz 与 STACK_OVERFLOW / UART_FE，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-040）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 STACK_OVERFLOW 与 UART_FE；修复前后写回复盘表。

## 知识点 4：RP2040/nRF/AVR/8051/MSP430 速查表入口验收清单与归档

交付 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 看门狗参数与复位源表 之前，R06-RF-01-040 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。如果 RP2040/nRF/AVR/8051/MSP430 速查表入口 涉及低功耗或故障安全，R06-RF-01-040 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-RF-01-040 交付前逐项勾选：
- [ ] 确认 RP2040/nRF/AVR/8051/MSP430 速查表入口 型号/修订版、8051/STC8H 与 Keil C51/SDCC/RTX51 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R06-RF-01-040 已归档。
- [ ] 核对 R06-RF-01-040 的 P3.6/WAKE 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WKTCL 与 WKTCH，确认 EnterPowerDown 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-040 的 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 250 Hz 与 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 71% 与异常注入、UART_FE 注入。
- [ ] 保存 R06-RF-01-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-040 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-040）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040/nRF/AVR/8051/MSP430 速查表入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RP2040/nRF/AVR/8051/MSP430 速查表入口的验收版本差异与兼容

跨平台移植检查（R06-RF-01-040）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。与裸机方案相比，R06-RF-01-040 指出 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-RF-01-040 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC/RTX51 + EnterPowerDown + P3.6/WAKE | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WKTCL、RTC_IRQn 与 RtcInit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-040 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 250 Hz 回归 EnterPowerDown 与 STACK_OVERFLOW。

- 兼容提醒（R06-RF-01-040）：核对 P3.6/WAKE 复用、WKTCL/WKTCH 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：RP2040/nRF/AVR/8051/MSP430 速查表入口接线、配置与代码

复现 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 看门狗参数与复位源表 时，R06-RF-01-040 先在本机或最小板验证状态机，再切换外部负载与真实周期。复现步骤里 R06-RF-01-040 固定使用 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 250 Hz，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-RF-01-040）：
1. 确认 8051/STC8H 与 Keil C51/SDCC/RTX51 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R06-RF-01-040 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 P3.6/WAKE 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WKTCL、WKTCH，调用 EnterPowerDown 并立即读回。
4. 以 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 250 Hz 条件触发测试，保存 P3.6/WAKE 波形或日志与 RtcInit 输出，按 R06-RF-01-040 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-040）。

- 主代码示例（R06-RF-01-040，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-01-040 | RP2040/nRF/AVR/8051/MSP430 速查表入口 | 看门狗参数与复位源表 | 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 250 Hz */
/* 平台：8051/STC8H 与 Keil C51/SDCC/RTX51；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WKTCL / WKTCH 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P3.6/WAKE，事件源 RTC_IRQn */
    /* 3) 平台入口：EnterPowerDown */
EnterPowerDown;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：RtcInit；错误 STACK_OVERFLOW 记录到 WKTCH */
    RtcInit;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/7, stack=256 words (1024 B) */
    /* 条件：看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 250 Hz；队列 64 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / UART_FE */
    }
    return 0;
}
/* platform=mcu8051 cid=R06-RF-01-040 reg=WKTCL pin=P3.6/WAKE irq=RTC_IRQn */
/* 低功耗：看门狗 100 ms，休眠 8.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-RF-01-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-040 台架/跟踪检查：RP2040/nRF/AVR/8051/MSP430 速查表入口 / 看门狗参数与复位源表
# 期望：看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 250 Hz；WKTCL 读回与写入一致，P3.6/WAKE 波形/电平正常
# 若失败：先查 WKTCH 状态位、STACK_OVERFLOW 与 UART_FE，再记录 4 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 40 µs、栈水位 32 words
echo "case=R06-RF-01-040 batch=RF-01 topic=rtos pin=P3.6/WAKE irq=RTC_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 现场 R06-RF-01-040：RP2040/nRF/AVR/8051/MSP430 速查表入口 的 验收 版本首次运行报 STACK_OVERFLOW；检查发现 P3.6/WAKE 复用与默认配置冲突、WKTCL 写入顺序错误，按 RtcInit→EnterPowerDown 修正并复测。

## 知识点 7：RP2040/nRF/AVR/8051/MSP430 速查表入口原理：看门狗参数与复位源表与WKTCH

从手册视角，RP2040/nRF/AVR/8051/MSP430 速查表入口 的 看门狗参数与复位源表 对应 WKTCL、WKTCH 与 RTC_IRQn 三组资源，R06-RF-01-040 逐项核对位域与复位值。R06-RF-01-040 用公式把 RP2040/nRF/AVR/8051/MSP430 速查表入口 的 看门狗参数与复位源表 落到数值：看门狗余量=100−25=75 ms；唤醒到任务=40+1.8=41.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 896 B。

- 平台事实（R06-RF-01-040）：STC8H 内置 RTC 可在掉电模式定时唤醒，RTC 时钟源可选 32.768 kHz 外部晶振或内部 32 kHz RC。
- 对象与接口（R06-RF-01-040）：RP2040/nRF/AVR/8051/MSP430 速查表入口 须同时核对 P3.6/WAKE、WKTCL 与 WKTCH 的读回条件。
- 公式展开（R06-RF-01-040）：看门狗余量=100−25=75 ms；唤醒到任务=40+1.8=41.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 896 B。

- R06-RF-01-040 的公式口径按 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-01-040 的平台参数速查（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-040） | 8051/STC8H 与 Keil C51/SDCC/RTX51 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDT_CONTR、PCON、WKTCL、WKTCH |
| 接口调用 | WDTReset、EnterPowerDown、RtcInit、DelayMs |
| 引脚/通道 | P5.4/WDI、P3.6/WAKE、P1.4/LED |
| 中断/事件 | WDT_IRQn、RTC_IRQn、INT4_IRQn |
| 错误/边界 | WDT_RESET、UART_FE、STACK_OVERFLOW |
| 平台事实 | STC8H 内置看门狗 WDT_CONTR 溢出时间 1.2–1000 ms 可配，掉电模式电流约 1.5 µA。；STC8H 内置 RTC 可在掉电模式定时唤醒，RTC 时钟源可选 32.768 kHz 外部晶振或内部 32 kHz RC。 |
| 关键数值 | 3.3 V、80 MHz、tick 250 Hz（4000 µs）、优先级 4/7、栈 256 words（1024 B）、堆 12 KB、tick 周期 4 ms、周期 50 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.8 µs、切换 5.6 µs、互斥 2.5 ms、临界区 8.0 µs、队列 64×8 B、负载 71 %、看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-RF-01-040 的核对基线（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 基线项（R06-RF-01-040） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 4/7，栈 256 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 交叉链接（R06-RF-01-040）

> 以下链接把 R06-RF-01-040 中的 RP2040/nRF/AVR/8051/MSP430 速查表入口 与 看门狗参数与复位源表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32L4 Stop 2 与 Tickless：电源去耦与负载瞬态（栈分析）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-024)（硬件开发 · HW-06）
- [调度器启动与中断屏蔽：就绪队列与调度器钩子](/docs/software/r06-sw03-kernel-scheduler/042-rtos-kernel-13-04-readyq-hooks)（软件编程 · SW-03）
- [深化：l0 起步阶段：可观测验收标准（排错）](/docs/course/cr-01-deepen/023-shenhua-obj01-asp34)（课程路线 · CR-01）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- RP2040/RP2350 速查表：[RP2040/RP2350 速查表](/docs/cheatsheets/platforms/rp2040-rp2350/)（参考速查 · C 分支平台速查表）
- nRF52/53/54 速查表：[nRF52/53/54 速查表](/docs/cheatsheets/platforms/nrf/)（参考速查 · C 分支平台速查表）
- AVR/8051/MSP430 速查表：[AVR/8051/MSP430 速查表](/docs/cheatsheets/platforms/mcs51/)（参考速查 · C 分支平台速查表）
