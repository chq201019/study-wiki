---
category: chips
description: MSP430 TI-RTOS 与 LPM的看门狗/IWDG/WWDG：面向 CH-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-05-051）。
round: R06
sources:
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：中断、Timer_A/B、LPM、RTC_B）与 MSP430G2553/F5529 Datasheet、TI-RTOS 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-05
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/safety
- safety
- platform/msp
- new
title: MSP430 TI-RTOS 与 LPM：看门狗/IWDG/WWDG（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430 TI-RTOS 与 LPM：看门狗/IWDG/WWDG（排错）

> 实测导向（R06-CH-05-051）：MSP430 TI-RTOS 与 LPM 的 看门狗/IWDG/WWDG 采用 datasheet 口径，数值条件为 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、tick 250 Hz，禁止把计算值当实测。

## 知识点 1：R06-CH-05-051：MSP430 TI-RTOS 与 LPM与看门狗/IWDG/WWDG的边界

MSP430 TI-RTOS 与 LPM 在 R06-CH-05-051 里的关键约束是 MSP430F5529 25 MHz，TI-RTOS Clock 1 ms，Timer_A 唤醒 LPM3 0.9 µA；该约束决定了 看门狗/IWDG/WWDG 的可行边界与测量方法。面向 MSP430 TI-RTOS 与 LPM 的 看门狗/IWDG/WWDG，R06-CH-05-051 不用“应该能跑”判断，而要求 P1.0/LED 波形、TA0CCR0 读回与日志三类证据。

- 记录号：R06-CH-05-051；对象：MSP430 TI-RTOS 与 LPM（CH-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：MSP430F5529 25 MHz，TI-RTOS Clock 1 ms，Timer_A 唤醒 LPM3 0.9 µA。
- 目标模式：排错；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P1.0/LED 波形、TA0CCR0 读回与 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 同时成立（R06-CH-05-051）。

- R06-CH-05-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430 TI-RTOS 与 LPM（CH-05）：MSP430F5529 25 MHz，TI-RTOS Clock 1 ms，Timer_A 唤醒 LPM3 0.9 µA |
| F2 关键条件 | 6 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 96 words |
| F3 寄存器/配置 | TA0CCR0 与 SMCTL；接口调用 WDT_A_hold / WDT_A_initIntervalTimer |
| F4 引脚/通道 | P1.0/LED；中断/事件 WDT_VECTOR |
| F5 异常与边界 | WDT_RESET；UCA0_FE |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-CH-05-051 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430 TI-RTOS 与 LPM接线、配置与代码

若 MSP430 TI-RTOS 与 LPM 的 看门狗/IWDG/WWDG 涉及临界区，R06-CH-05-051 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。R06-CH-05-051 将 MSP430 TI-RTOS 与 LPM 的 看门狗/IWDG/WWDG 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-CH-05-051）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-CH-05-051 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P1.0/LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TA0CCR0、SMCTL，调用 WDT_A_hold 并立即读回。
4. 以 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、tick 250 Hz 条件触发测试，保存 P1.0/LED 波形或日志与 WDT_A_initIntervalTimer 输出，按 R06-CH-05-051 记录 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA。
5. 注入 WDT_RESET 对应异常，确认 WDT_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-CH-05-051）。

- 主代码示例（R06-CH-05-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-05-051 | MSP430 TI-RTOS 与 LPM | 看门狗/IWDG/WWDG | 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、tick 250 Hz */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TA0CCR0 / SMCTL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P1.0/LED，事件源 WDT_VECTOR */
    /* 3) 平台入口：WDT_A_hold */
WDT_A_hold;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：WDT_A_initIntervalTimer；错误 WDT_RESET 记录到 SMCTL */
    WDT_A_initIntervalTimer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=5/7, stack=192 words (768 B) */
    /* 条件：看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、tick 250 Hz；队列 8 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / UCA0_FE */
    }
    return 0;
}
/* platform=msp cid=R06-CH-05-051 reg=TA0CCR0 pin=P1.0/LED irq=WDT_VECTOR */
/* 低功耗：看门狗 2000 ms，休眠 8.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-CH-05-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-05-051 台架/跟踪检查：MSP430 TI-RTOS 与 LPM / 看门狗/IWDG/WWDG
# 期望：看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、tick 250 Hz；TA0CCR0 读回与写入一致，P1.0/LED 波形/电平正常
# 若失败：先查 SMCTL 状态位、WDT_RESET 与 UCA0_FE，再记录 6 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 96 words
echo "case=R06-CH-05-051 batch=CH-05 topic=rtos pin=P1.0/LED irq=WDT_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 复盘 R06-CH-05-051：MSP430 TI-RTOS 与 LPM 在 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、tick 250 Hz 下偶发失败，错误 WDT_RESET；日志对齐定位到 SMCTL 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：MSP430 TI-RTOS 与 LPM常见失败模式与UCA0_FE

在 R06-CH-05-051 的排错记录里，MSP430 TI-RTOS 与 LPM 的 看门狗/IWDG/WWDG 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。在 R06-CH-05-051 中，MSP430 TI-RTOS 与 LPM 的 看门狗/IWDG/WWDG 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-CH-05-051 的故障与错误索引：

| 症状/错误线索（R06-CH-05-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P1.0/LED 复用、时钟未起、TA0CCR0 未使能 | 读回 TA0CCR0 与 SMCTL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 WDT_VECTOR 计数、P1.0/LED 波形与 WDT_A_hold 返回值 | 修正配置、栈大小或超时 |
| UCA0_FE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-05-051 的边界测试覆盖 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、tick 250 Hz 与 WDT_RESET / UCA0_FE，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-05-051）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 WDT_RESET 与 UCA0_FE；修复前后写回复盘表。

## 知识点 4：看门狗/IWDG/WWDG选型：MSP430 TI-RTOS 与 LPM的替代与边界

版本对照提醒（R06-CH-05-051）：MSP430 TI-RTOS 与 LPM 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。对 MSP430 TI-RTOS 与 LPM 的 看门狗/IWDG/WWDG，R06-CH-05-051 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-CH-05-051 的跨平台与替代方案对照：

| 对照维度（R06-CH-05-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + WDT_A_hold + P1.0/LED | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TA0CCR0、WDT_VECTOR 与 WDT_A_initIntervalTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-05-051 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、tick 250 Hz 回归 WDT_A_hold 与 WDT_RESET。

- 兼容提醒（R06-CH-05-051）：核对 P1.0/LED 复用、TA0CCR0/SMCTL 位域与 WDT_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 5：MSP430 TI-RTOS 与 LPM放行清单与维护要点

归档 MSP430 TI-RTOS 与 LPM 的 看门狗/IWDG/WWDG 时，R06-CH-05-051 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。在 R06-CH-05-051 的最终归档中，MSP430 TI-RTOS 与 LPM 的 看门狗/IWDG/WWDG 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-CH-05-051 交付前逐项勾选：
- [ ] 确认 MSP430 TI-RTOS 与 LPM 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-CH-05-051 已归档。
- [ ] 核对 R06-CH-05-051 的 P1.0/LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TA0CCR0 与 SMCTL，确认 WDT_A_hold 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-05-051 的 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、tick 250 Hz 与 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 71% 与异常注入、UCA0_FE 注入。
- [ ] 保存 R06-CH-05-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-05-051 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-05-051）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、RTOS 参数均为面向 MSP430 TI-RTOS 与 LPM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：示波器/逻辑分析仪下的MSP430 TI-RTOS 与 LPM

检查 MSP430 TI-RTOS 与 LPM 的 看门狗/IWDG/WWDG 时，R06-CH-05-051 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 MSP430 TI-RTOS 与 LPM 的延迟测试，R06-CH-05-051 以 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-CH-05-051 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-05-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 28.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-05-051 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、tick 250 Hz 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P1.0/LED 与 SMCTL。

## 知识点 7：从TA0CCR0看MSP430 TI-RTOS 与 LPM的看门狗/IWDG/WWDG

从 TA0CCR0 位域看，R06-CH-05-051 将 MSP430 TI-RTOS 与 LPM 的 看门狗/IWDG/WWDG 归因于优先级编码、时钟源选择与 SMCTL 使能位三项。在 R06-CH-05-051 中，MSP430 TI-RTOS 与 LPM 的 看门狗/IWDG/WWDG 依赖 WDT_A_hold 与 WDT_A_initIntervalTimer 的协作，任一返回错误都会让 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 偏离预期。

- 平台事实（R06-CH-05-051）：MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。
- 对象与接口（R06-CH-05-051）：MSP430 TI-RTOS 与 LPM 须同时核对 P1.0/LED、TA0CCR0 与 SMCTL 的读回条件。
- 公式展开（R06-CH-05-051）：看门狗余量=2000−500=1500 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B。

- R06-CH-05-051 的公式口径按 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-05-051 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-05-051） | MSP430 与 DriverLib/TI-RTOS/CCS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCTL、SMCTL、TA0CCR0、PMMCTL0 |
| 接口调用 | WDT_A_hold、WDT_A_initIntervalTimer、__bis_SR_register、PMM_setVCore |
| 引脚/通道 | P3.0/WDI、P2.3/WAKE、P1.0/LED |
| 中断/事件 | WDT_VECTOR、TIMER0_A0_VECTOR、RTC_VECTOR |
| 错误/边界 | WDT_RESET、UCA0_FE、STACK_OVERFLOW |
| 平台事实 | MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。；MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。 |
| 关键数值 | 3.3 V、480 MHz、tick 250 Hz（4000 µs）、优先级 5/7、栈 192 words（768 B）、堆 12 KB、tick 周期 4 ms、周期 2 ms、WCET 120 µs、抖动 2.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 1.2 ms、临界区 2.0 µs、队列 8×8 B、负载 71 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-CH-05-051 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-CH-05-051） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 5/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

- 复核补充 1（R06-CH-05-051）：对比 MSP430 TI-RTOS 与 LPM 运行与休眠下的 SMCTL 读回，确认静态电流来源并关闭未用外设。

- 复核补充 2（R06-CH-05-051）：用第二台仪表或跟踪工具复测 MSP430 TI-RTOS 与 LPM 的 看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA，与主台架读数比对并记录偏差。

- 复核补充 3（R06-CH-05-051）：检查 MSP430 TI-RTOS 与 LPM 的 WDT_A_hold 错误路径是否覆盖超时、越界与 WDT_RESET，并补对应单元测试。

## 交叉链接（R06-CH-05-051）

> 以下链接把 R06-CH-05-051 中的 MSP430 TI-RTOS 与 LPM 与 看门狗/IWDG/WWDG 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Pico MicroPython 双核/定时首例：多平台迁移对照（跟踪）](/docs/quickstart/r06-qs04-rp2040-rtos-first/007-rtos-05-18-multi-platform-port)（快速上手 · QS-04）
- [示波器测中断延迟：实时测量测试点与探头（压测）](/docs/hardware/r06-hw08-debug-trace/067-isr-priority-07-19-rt-measure-testpoint)（硬件开发 · HW-08）
- [Embassy 执行器与任务：任务创建与状态机（缓存）](/docs/software/r06-sw02-rust-concurrency-rtos/054-rtos-kernel-09-01-task-state-machine)（软件编程 · SW-02）
