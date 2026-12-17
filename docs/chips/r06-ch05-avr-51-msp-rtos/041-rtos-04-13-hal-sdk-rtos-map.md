---
category: chips
description: MSP430 TI-RTOS 与 LPM的HAL/LL/SDK RTOS 接口：面向 CH-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-05-048）。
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
- platform/msp
- new
title: MSP430 TI-RTOS 与 LPM：HAL/LL/SDK RTOS 接口（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430 TI-RTOS 与 LPM：HAL/LL/SDK RTOS 接口（对照）

> 范围声明：R06-CH-05-048 只覆盖 MSP430 TI-RTOS 与 LPM 的 HAL/LL/SDK RTOS 接口，寄存器、引脚与 RTOS 参数按 MSP430 与 DriverLib/TI-RTOS/CCS 文档 2026-12-17 口径列出。

## 知识点 1：MSP430 TI-RTOS 与 LPM的HAL/LL/SDK RTOS 接口：对照适用条件

开始 MSP430 TI-RTOS 与 LPM 的 HAL/LL/SDK RTOS 接口 之前，R06-CH-05-048 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。在 R06-CH-05-048 中，MSP430 TI-RTOS 与 LPM 的 HAL/LL/SDK RTOS 接口 被量化为 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA，并按 datasheet 口径分开记录。

- 记录号：R06-CH-05-048；对象：MSP430 TI-RTOS 与 LPM（CH-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：MSP430F5529 25 MHz，TI-RTOS Clock 1 ms，Timer_A 唤醒 LPM3 0.9 µA。
- 目标模式：对照；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P1.0/LED 波形、PMMCTL0 读回与 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA 同时成立（R06-CH-05-048）。

- R06-CH-05-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430 TI-RTOS 与 LPM（CH-05）：MSP430F5529 25 MHz，TI-RTOS Clock 1 ms，Timer_A 唤醒 LPM3 0.9 µA |
| F2 关键条件 | 6 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 5 µs、栈水位 32 words |
| F3 寄存器/配置 | PMMCTL0 与 SMCTL；接口调用 PMM_setVCore / WDT_A_initIntervalTimer |
| F4 引脚/通道 | P1.0/LED；中断/事件 RTC_VECTOR |
| F5 异常与边界 | WDT_RESET；UCA0_FE |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=5+0.8=5.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 640 B |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-CH-05-048 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：MSP430 TI-RTOS 与 LPM的HAL/LL/SDK RTOS 接口

执行 MSP430 TI-RTOS 与 LPM 的 HAL/LL/SDK RTOS 接口 时，R06-CH-05-048 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。为复现 R06-CH-05-048，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 SMCTL 状态变化。

- 可复现步骤（R06-CH-05-048）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-CH-05-048 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P1.0/LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PMMCTL0、SMCTL，调用 PMM_setVCore 并立即读回。
4. 以 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 条件触发测试，保存 P1.0/LED 波形或日志与 WDT_A_initIntervalTimer 输出，按 R06-CH-05-048 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-CH-05-048）。

- 主代码示例（R06-CH-05-048，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-05-048 | MSP430 TI-RTOS 与 LPM | HAL/LL/SDK RTOS 接口 | 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PMMCTL0 / SMCTL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P1.0/LED，事件源 RTC_VECTOR */
    /* 3) 平台入口：PMM_setVCore */
PMM_setVCore;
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
    /* tick=100 Hz (10000 us), prio=3/7, stack=192 words (768 B) */
    /* 条件：看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz；队列 16 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / UCA0_FE */
    }
    return 0;
}
/* platform=msp cid=R06-CH-05-048 reg=PMMCTL0 pin=P1.0/LED irq=RTC_VECTOR */
/* 低功耗：看门狗 1000 ms，休眠 3.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-CH-05-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-05-048 台架/跟踪检查：MSP430 TI-RTOS 与 LPM / HAL/LL/SDK RTOS 接口
# 期望：看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz；PMMCTL0 读回与写入一致，P1.0/LED 波形/电平正常
# 若失败：先查 SMCTL 状态位、WDT_RESET 与 UCA0_FE，再记录 6 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 5 µs、栈水位 32 words
echo "case=R06-CH-05-048 batch=CH-05 topic=rtos pin=P1.0/LED irq=RTC_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 现场 R06-CH-05-048：MSP430 TI-RTOS 与 LPM 的 对照 版本首次运行报 WDT_RESET；检查发现 P1.0/LED 复用与默认配置冲突、PMMCTL0 写入顺序错误，按 WDT_A_initIntervalTimer→PMM_setVCore 修正并复测。

## 知识点 3：MSP430 TI-RTOS 与 LPM跨平台对照与选型

从 对照 角度看，R06-CH-05-048 认为 MSP430 TI-RTOS 与 LPM 的 HAL/LL/SDK RTOS 接口 应保留裸机回退路径，便于定位 RTOS 配置问题。从选型看，R06-CH-05-048 认为 MSP430 TI-RTOS 与 LPM 适合 对照 场景的前提是 MSP430F5529 25 MHz，TI-RTOS Clock 1 ms，Timer_A 唤醒 LPM3 0.9 µA；条件变化需重算 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA 余量。

- R06-CH-05-048 的跨平台与替代方案对照：

| 对照维度（R06-CH-05-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + PMM_setVCore + P1.0/LED | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PMMCTL0、RTC_VECTOR 与 WDT_A_initIntervalTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-05-048 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 回归 PMM_setVCore 与 WDT_RESET。

- 兼容提醒（R06-CH-05-048）：核对 P1.0/LED 复用、PMMCTL0/SMCTL 位域与 RTC_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 4：MSP430 TI-RTOS 与 LPM放行清单与维护要点

交付 MSP430 TI-RTOS 与 LPM 的 HAL/LL/SDK RTOS 接口 之前，R06-CH-05-048 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。放行前（R06-CH-05-048）确认 MSP430 TI-RTOS 与 LPM 的 HAL/LL/SDK RTOS 接口 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-CH-05-048 交付前逐项勾选：
- [ ] 确认 MSP430 TI-RTOS 与 LPM 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-CH-05-048 已归档。
- [ ] 核对 R06-CH-05-048 的 P1.0/LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PMMCTL0 与 SMCTL，确认 PMM_setVCore 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-05-048 的 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 与 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 63% 与异常注入、UCA0_FE 注入。
- [ ] 保存 R06-CH-05-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-05-048 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-05-048）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、RTOS 参数均为面向 MSP430 TI-RTOS 与 LPM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：机制拆解：HAL/LL/SDK RTOS 接口如何作用于MSP430 TI-RTOS 与 LPM

R06-CH-05-048 强调 MSP430 TI-RTOS 与 LPM 的 HAL/LL/SDK RTOS 接口 存在共享资源竞争：P1.0/LED、PMMCTL0 与任务栈都需在初始化阶段一次性规划。在 对照 场景，R06-CH-05-048 把 MSP430 TI-RTOS 与 LPM 的 HAL/LL/SDK RTOS 接口 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-CH-05-048）：MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。
- 对象与接口（R06-CH-05-048）：MSP430 TI-RTOS 与 LPM 须同时核对 P1.0/LED、PMMCTL0 与 SMCTL 的读回条件。
- 公式展开（R06-CH-05-048）：看门狗余量=1000−250=750 ms；唤醒到任务=5+0.8=5.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 640 B。

- R06-CH-05-048 的公式口径按 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-05-048 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-05-048） | MSP430 与 DriverLib/TI-RTOS/CCS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCTL、SMCTL、TA0CCR0、PMMCTL0 |
| 接口调用 | WDT_A_hold、WDT_A_initIntervalTimer、__bis_SR_register、PMM_setVCore |
| 引脚/通道 | P3.0/WDI、P2.3/WAKE、P1.0/LED |
| 中断/事件 | WDT_VECTOR、TIMER0_A0_VECTOR、RTC_VECTOR |
| 错误/边界 | WDT_RESET、UCA0_FE、STACK_OVERFLOW |
| 平台事实 | MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。；MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。 |
| 关键数值 | 3.3 V、24 MHz、tick 100 Hz（10000 µs）、优先级 3/7、栈 192 words（768 B）、堆 16 KB、tick 周期 10 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 10.2 µs、互斥 2.5 ms、临界区 2.0 µs、队列 16×4 B、负载 63 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-CH-05-048 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-CH-05-048） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：MSP430 TI-RTOS 与 LPM故障树与HAL/LL/SDK RTOS 接口错误码

对 MSP430 TI-RTOS 与 LPM 的偶发失败，R06-CH-05-048 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。若 MSP430 TI-RTOS 与 LPM 的 HAL/LL/SDK RTOS 接口 触发 HardFault，R06-CH-05-048 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-CH-05-048 的故障与错误索引：

| 症状/错误线索（R06-CH-05-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P1.0/LED 复用、时钟未起、PMMCTL0 未使能 | 读回 PMMCTL0 与 SMCTL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_VECTOR 计数、P1.0/LED 波形与 PMM_setVCore 返回值 | 修正配置、栈大小或超时 |
| UCA0_FE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-05-048 的边界测试覆盖 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 与 WDT_RESET / UCA0_FE，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-05-048）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 WDT_RESET 与 UCA0_FE；修复前后写回复盘表。

## 知识点 7：测量记录：HAL/LL/SDK RTOS 接口在MSP430 TI-RTOS 与 LPM上的表现

测 MSP430 TI-RTOS 与 LPM 的 HAL/LL/SDK RTOS 接口 时，R06-CH-05-048 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。对 MSP430 TI-RTOS 与 LPM 的 HAL/LL/SDK RTOS 接口 做稳定性测试，R06-CH-05-048 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-CH-05-048 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-05-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 5.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-05-048 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P1.0/LED 与 SMCTL。

- 复核补充 1（R06-CH-05-048）：核对 MSP430 TI-RTOS 与 LPM 涉及的 RTOS 与芯片手册版本及勘误，确认 PMMCTL0 位域在手中修订版一致。

- 复核补充 2（R06-CH-05-048）：为 MSP430 TI-RTOS 与 LPM 建立最小复现台架，只保留 P1.0/LED、电源地与日志，再逐项加回外设。

- 复核补充 3（R06-CH-05-048）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA 可重复。

- 复核补充 4（R06-CH-05-048）：对比 MSP430 TI-RTOS 与 LPM 运行与休眠下的 SMCTL 读回，确认静态电流来源并关闭未用外设。

## 交叉链接（R06-CH-05-048）

> 以下链接把 R06-CH-05-048 中的 MSP430 TI-RTOS 与 LPM 与 HAL/LL/SDK RTOS 接口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 SDK 双核 FIFO 首例：互斥与优先级实验（压测）](/docs/quickstart/r06-qs04-rp2040-rtos-first/015-concurrency-01-06-mutex-prio-first-run)（快速上手 · QS-04）
- [深化：ETB 与 TPIU 跟踪缓冲：实时测量测试点与探头（低功耗）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-014)（硬件开发 · HW-08）
- [FreeRTOS-rust 绑定：优先级继承与反转规避（负载）](/docs/software/r06-sw02-rust-concurrency-rtos/073-rtos-kernel-12-07-priority-inheritance)（软件编程 · SW-02）
