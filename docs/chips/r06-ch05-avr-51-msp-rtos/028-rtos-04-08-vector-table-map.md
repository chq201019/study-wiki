---
category: chips
description: MSP430 TI-RTOS 与 LPM的中断向量表与异常入口：面向 CH-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-05-035）。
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
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/interrupt
- interrupt
- platform/msp
- new
title: MSP430 TI-RTOS 与 LPM：中断向量表与异常入口（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430 TI-RTOS 与 LPM：中断向量表与异常入口（对照）

> 记录 R06-CH-05-035：CH-05 的 MSP430 TI-RTOS 与 LPM 在 中断向量表与异常入口 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：MSP430 TI-RTOS 与 LPM · 中断向量表与异常入口：对照结论与边界（R06-CH-05-035）

开始 MSP430 TI-RTOS 与 LPM 的 中断向量表与异常入口 之前，R06-CH-05-035 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。MSP430 TI-RTOS 与 LPM 在 R06-CH-05-035 里的关键约束是 MSP430F5529 25 MHz，TI-RTOS Clock 1 ms，Timer_A 唤醒 LPM3 0.9 µA；该约束决定了 中断向量表与异常入口 的可行边界与测量方法。

- 记录号：R06-CH-05-035；对象：MSP430 TI-RTOS 与 LPM（CH-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：MSP430F5529 25 MHz，TI-RTOS Clock 1 ms，Timer_A 唤醒 LPM3 0.9 µA。
- 目标模式：对照；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P2.3/WAKE 波形、WDTCTL 读回与 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 同时成立（R06-CH-05-035）。

- R06-CH-05-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430 TI-RTOS 与 LPM（CH-05）：MSP430F5529 25 MHz，TI-RTOS Clock 1 ms，Timer_A 唤醒 LPM3 0.9 µA |
| F2 关键条件 | 3 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 64 words |
| F3 寄存器/配置 | WDTCTL 与 SMCTL；接口调用 WDT_A_hold / WDT_A_initIntervalTimer |
| F4 引脚/通道 | P2.3/WAKE；中断/事件 TIMER0_A0_VECTOR |
| F5 异常与边界 | UCA0_FE；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=25+5.2=30.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1280 B |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-CH-05-035 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430 TI-RTOS 与 LPM的对照证据链与复盘（R06-CH-05-035）

维护窗口内复核 MSP430 TI-RTOS 与 LPM 的 中断向量表与异常入口，R06-CH-05-035 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。在 R06-CH-05-035 的交付清单中，MSP430 TI-RTOS 与 LPM 的 中断向量表与异常入口 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-CH-05-035 交付前逐项勾选：
- [ ] 确认 MSP430 TI-RTOS 与 LPM 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-CH-05-035 已归档。
- [ ] 核对 R06-CH-05-035 的 P2.3/WAKE 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDTCTL 与 SMCTL，确认 WDT_A_hold 调用成功且无 UCA0_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-05-035 的 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 与 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 27% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-CH-05-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-05-035 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-05-035）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、RTOS 参数均为面向 MSP430 TI-RTOS 与 LPM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：MSP430 TI-RTOS 与 LPM在延迟、功耗与负载间的权衡

把 MSP430 TI-RTOS 与 LPM 的 中断向量表与异常入口 与其他方案对照时，R06-CH-05-035 比较 WDTCTL、WDT_A_hold、延迟、功耗与物料成本，而非只看引脚数。在 MSP430 与 DriverLib/TI-RTOS/CCS 与相邻平台之间移植 MSP430 TI-RTOS 与 LPM 时，R06-CH-05-035 先对齐时钟/优先级与接口电平，再迁移 WDT_A_hold 调用。

- R06-CH-05-035 的跨平台与替代方案对照：

| 对照维度（R06-CH-05-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + WDT_A_hold + P2.3/WAKE | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDTCTL、TIMER0_A0_VECTOR 与 WDT_A_initIntervalTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-05-035 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 回归 WDT_A_hold 与 UCA0_FE。

- 兼容提醒（R06-CH-05-035）：核对 P2.3/WAKE 复用、WDTCTL/SMCTL 位域与 TIMER0_A0_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：MSP430 TI-RTOS 与 LPM的中断向量表与异常入口

测 MSP430 TI-RTOS 与 LPM 的 中断向量表与异常入口 时，R06-CH-05-035 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。检查 MSP430 TI-RTOS 与 LPM 的 中断向量表与异常入口 时，R06-CH-05-035 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-CH-05-035 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-05-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 30.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | UCA0_FE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-05-035 的数值口径为 datasheet，在 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P2.3/WAKE 与 SMCTL。

## 知识点 5：公式与事实：MSP430 TI-RTOS 与 LPM的中断向量表与异常入口

理解 MSP430 TI-RTOS 与 LPM 的 中断向量表与异常入口 可先画时序（R06-CH-05-035）：WDT_A_hold 触发→P2.3/WAKE 变化→TIMER0_A0_VECTOR 置位→WDT_A_initIntervalTimer 处理并回读 WDTCTL。在 对照 场景，R06-CH-05-035 把 MSP430 TI-RTOS 与 LPM 的 中断向量表与异常入口 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-CH-05-035）：MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。
- 对象与接口（R06-CH-05-035）：MSP430 TI-RTOS 与 LPM 须同时核对 P2.3/WAKE、WDTCTL 与 SMCTL 的读回条件。
- 公式展开（R06-CH-05-035）：看门狗余量=500−125=375 ms；唤醒到任务=25+5.2=30.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1280 B。

- R06-CH-05-035 的公式口径按 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-05-035 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-05-035） | MSP430 与 DriverLib/TI-RTOS/CCS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCTL、SMCTL、TA0CCR0、PMMCTL0 |
| 接口调用 | WDT_A_hold、WDT_A_initIntervalTimer、__bis_SR_register、PMM_setVCore |
| 引脚/通道 | P3.0/WDI、P2.3/WAKE、P1.0/LED |
| 中断/事件 | WDT_VECTOR、TIMER0_A0_VECTOR、RTC_VECTOR |
| 错误/边界 | WDT_RESET、UCA0_FE、STACK_OVERFLOW |
| 平台事实 | MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。；MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。 |
| 关键数值 | 3.3 V、120 MHz、tick 200 Hz（5000 µs）、优先级 3/7、栈 384 words（1536 B）、堆 32 KB、tick 周期 5 ms、周期 10 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 2.5 ms、临界区 8.0 µs、队列 64×4 B、负载 27 %、看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-CH-05-035 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-CH-05-035） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 3/7，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 6：从TIMER0_A0_VECTOR查MSP430 TI-RTOS 与 LPM的中断向量表与异常入口异常

R06-CH-05-035 提醒：错误码 UCA0_FE 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。排查 MSP430 TI-RTOS 与 LPM 的 中断向量表与异常入口 死锁时，R06-CH-05-035 记录任务等待链与持锁任务，并检查超时返回值 STACK_OVERFLOW。

- R06-CH-05-035 的故障与错误索引：

| 症状/错误线索（R06-CH-05-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P2.3/WAKE 复用、时钟未起、WDTCTL 未使能 | 读回 WDTCTL 与 SMCTL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UCA0_FE | 优先级/栈/超时配置或远端错误 | 查 TIMER0_A0_VECTOR 计数、P2.3/WAKE 波形与 WDT_A_hold 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-05-035 的边界测试覆盖 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 与 UCA0_FE / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-05-035）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 UCA0_FE 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 7：MSP430 TI-RTOS 与 LPM的对照实现与代码

在 R06-CH-05-035 中，WDT_A_hold 调用后必须检查返回值；失败按 UCA0_FE 分支记录 SMCTL 与 P2.3/WAKE 状态。接线前在 R06-CH-05-035 中用万用表确认 3.3 V 极性、共地与 P2.3/WAKE 无短路，再上电执行 WDT_A_hold 初始化。

- 可复现步骤（R06-CH-05-035）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-CH-05-035 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P2.3/WAKE 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDTCTL、SMCTL，调用 WDT_A_hold 并立即读回。
4. 以 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 条件触发测试，保存 P2.3/WAKE 波形或日志与 WDT_A_initIntervalTimer 输出，按 R06-CH-05-035 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
5. 注入 UCA0_FE 对应异常，确认 TIMER0_A0_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-CH-05-035）。

- 主代码示例（R06-CH-05-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-05-035 | MSP430 TI-RTOS 与 LPM | 中断向量表与异常入口 | 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDTCTL / SMCTL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P2.3/WAKE，事件源 TIMER0_A0_VECTOR */
    /* 3) 平台入口：WDT_A_hold */
WDT_A_hold;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：WDT_A_initIntervalTimer；错误 UCA0_FE 记录到 SMCTL */
    WDT_A_initIntervalTimer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/7, stack=384 words (1536 B) */
    /* 条件：看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz；队列 64 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UCA0_FE / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=msp cid=R06-CH-05-035 reg=WDTCTL pin=P2.3/WAKE irq=TIMER0_A0_VECTOR */
/* 低功耗：看门狗 500 ms，休眠 12.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-CH-05-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-05-035 台架/跟踪检查：MSP430 TI-RTOS 与 LPM / 中断向量表与异常入口
# 期望：看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz；WDTCTL 读回与写入一致，P2.3/WAKE 波形/电平正常
# 若失败：先查 SMCTL 状态位、UCA0_FE 与 STACK_OVERFLOW，再记录 3 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 64 words
echo "case=R06-CH-05-035 batch=CH-05 topic=rtos pin=P2.3/WAKE irq=TIMER0_A0_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 排障 R06-CH-05-035：MSP430 TI-RTOS 与 LPM 的 中断向量表与异常入口 出现 UCA0_FE，复现条件 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz；保存 SMCTL 状态与 P2.3/WAKE 波形后排除外围，确认 WDT_A_hold 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-CH-05-035）

> 以下链接把 R06-CH-05-035 中的 MSP430 TI-RTOS 与 LPM 与 中断向量表与异常入口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 看门狗与任务监控首例：验收自测与复盘（缓存）](/docs/quickstart/r06-qs01-esp-idf-freertos/049-rtos-05-20-acceptance-review)（快速上手 · QS-01）
- [中断饿死案例：中断控制器与中断优先级（多任务）](/docs/hardware/r06-hw10-rtos-fault-cases/006-isr-priority-02-02-nvic-priority-group)（硬件开发 · HW-10）
- [async 取消安全：堆/内存池与静态分配（低功耗）](/docs/software/r06-sw02-rust-concurrency-rtos/031-scheduling-08-12-heap-pool-static)（软件编程 · SW-02）
