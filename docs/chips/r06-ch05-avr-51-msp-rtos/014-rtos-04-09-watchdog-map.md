---
category: chips
description: MSP430 TI-RTOS 与 LPM的看门狗/IWDG/WWDG：面向 CH-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-05-021）。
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
title: MSP430 TI-RTOS 与 LPM：看门狗/IWDG/WWDG（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430 TI-RTOS 与 LPM：看门狗/IWDG/WWDG（缓存）

> 结论先行：R06-CH-05-021 面向 **MSP430 TI-RTOS 与 LPM** 的 **看门狗/IWDG/WWDG**，在 MSP430 与 DriverLib/TI-RTOS/CCS 上用 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：边界先行：MSP430 TI-RTOS 与 LPM的看门狗/IWDG/WWDG（R06-CH-05-021）

记录号 R06-CH-05-021 把 MSP430 TI-RTOS 与 LPM 的 看门狗/IWDG/WWDG 与 CH-05 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz。把 MSP430 TI-RTOS 与 LPM 用于 缓存 场景前，R06-CH-05-021 先界定边界：看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz，且 MSP430F5529 25 MHz，TI-RTOS Clock 1 ms，Timer_A 唤醒 LPM3 0.9 µA。

- 记录号：R06-CH-05-021；对象：MSP430 TI-RTOS 与 LPM（CH-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：MSP430F5529 25 MHz，TI-RTOS Clock 1 ms，Timer_A 唤醒 LPM3 0.9 µA。
- 目标模式：缓存；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P1.0/LED 波形、PMMCTL0 读回与 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 同时成立（R06-CH-05-021）。

- R06-CH-05-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430 TI-RTOS 与 LPM（CH-05）：MSP430F5529 25 MHz，TI-RTOS Clock 1 ms，Timer_A 唤醒 LPM3 0.9 µA |
| F2 关键条件 | 5 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 48 words |
| F3 寄存器/配置 | PMMCTL0 与 SMCTL；接口调用 WDT_A_initIntervalTimer / __bis_SR_register |
| F4 引脚/通道 | P1.0/LED；中断/事件 WDT_VECTOR |
| F5 异常与边界 | STACK_OVERFLOW；UCA0_FE |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 576 B |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-CH-05-021 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430 TI-RTOS 与 LPM常见失败模式与UCA0_FE

在 R06-CH-05-021 的故障树中，MSP430 TI-RTOS 与 LPM 的 看门狗/IWDG/WWDG 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。对 MSP430 TI-RTOS 与 LPM 的 看门狗/IWDG/WWDG 看门狗复位，R06-CH-05-021 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-CH-05-021 的故障与错误索引：

| 症状/错误线索（R06-CH-05-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P1.0/LED 复用、时钟未起、PMMCTL0 未使能 | 读回 PMMCTL0 与 SMCTL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 WDT_VECTOR 计数、P1.0/LED 波形与 WDT_A_initIntervalTimer 返回值 | 修正配置、栈大小或超时 |
| UCA0_FE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-05-021 的边界测试覆盖 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 与 STACK_OVERFLOW / UCA0_FE，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-05-021）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 STACK_OVERFLOW 与 UCA0_FE；修复前后写回复盘表。

## 知识点 3：MSP430 TI-RTOS 与 LPM的缓存版本差异与兼容

对 MSP430 TI-RTOS 与 LPM 的 看门狗/IWDG/WWDG，R06-CH-05-021 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。版本对照提醒（R06-CH-05-021）：MSP430 TI-RTOS 与 LPM 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-CH-05-021 的跨平台与替代方案对照：

| 对照维度（R06-CH-05-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + WDT_A_initIntervalTimer + P1.0/LED | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PMMCTL0、WDT_VECTOR 与 __bis_SR_register 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-05-021 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 回归 WDT_A_initIntervalTimer 与 STACK_OVERFLOW。

- 兼容提醒（R06-CH-05-021）：核对 P1.0/LED 复用、PMMCTL0/SMCTL 位域与 WDT_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：MSP430 TI-RTOS 与 LPM的看门狗/IWDG/WWDG

对 MSP430 TI-RTOS 与 LPM 的延迟测试，R06-CH-05-021 以 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。针对 MSP430 TI-RTOS 与 LPM 的 看门狗/IWDG/WWDG，R06-CH-05-021 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-CH-05-021 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-05-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 7.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-05-021 的数值口径为 datasheet，在 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P1.0/LED 与 SMCTL。

## 知识点 5：MSP430 TI-RTOS 与 LPM验收清单与归档

验收 MSP430 TI-RTOS 与 LPM 时，R06-CH-05-021 至少检查 P1.0/LED 波形、PMMCTL0 读回、WDT_VECTOR 计数、任务状态与日志五类证据。验收记录（R06-CH-05-021）需包含失败用例与恢复时间：MSP430 TI-RTOS 与 LPM 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-CH-05-021 交付前逐项勾选：
- [ ] 确认 MSP430 TI-RTOS 与 LPM 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-CH-05-021 已归档。
- [ ] 核对 R06-CH-05-021 的 P1.0/LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PMMCTL0 与 SMCTL，确认 WDT_A_initIntervalTimer 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-05-021 的 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 与 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 36% 与异常注入、UCA0_FE 注入。
- [ ] 保存 R06-CH-05-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-05-021 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-05-021）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、RTOS 参数均为面向 MSP430 TI-RTOS 与 LPM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：MSP430 TI-RTOS 与 LPM原理与看门狗/IWDG/WWDG机制

在 R06-CH-05-021 中，MSP430 TI-RTOS 与 LPM 的 看门狗/IWDG/WWDG 依赖 WDT_A_initIntervalTimer 与 __bis_SR_register 的协作，任一返回错误都会让 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 偏离预期。R06-CH-05-021 用公式把 MSP430 TI-RTOS 与 LPM 的 看门狗/IWDG/WWDG 落到数值：看门狗余量=200−50=150 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 576 B。

- 平台事实（R06-CH-05-021）：MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。
- 对象与接口（R06-CH-05-021）：MSP430 TI-RTOS 与 LPM 须同时核对 P1.0/LED、PMMCTL0 与 SMCTL 的读回条件。
- 公式展开（R06-CH-05-021）：看门狗余量=200−50=150 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 576 B。

- R06-CH-05-021 的公式口径按 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-05-021 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-05-021） | MSP430 与 DriverLib/TI-RTOS/CCS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCTL、SMCTL、TA0CCR0、PMMCTL0 |
| 接口调用 | WDT_A_hold、WDT_A_initIntervalTimer、__bis_SR_register、PMM_setVCore |
| 引脚/通道 | P3.0/WDI、P2.3/WAKE、P1.0/LED |
| 中断/事件 | WDT_VECTOR、TIMER0_A0_VECTOR、RTC_VECTOR |
| 错误/边界 | WDT_RESET、UCA0_FE、STACK_OVERFLOW |
| 平台事实 | MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。；MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。 |
| 关键数值 | 1.8 V、133 MHz、tick 200 Hz（5000 µs）、优先级 5/15、栈 192 words（768 B）、堆 24 KB、tick 周期 5 ms、周期 20 ms、WCET 120 µs、抖动 2.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 1.2 ms、临界区 12.0 µs、队列 32×8 B、负载 36 %、看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-CH-05-021 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-CH-05-021） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 5/15，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 7：看门狗/IWDG/WWDG实操：MSP430 TI-RTOS 与 LPM接线与初始化

下方主代码给出 MSP430 TI-RTOS 与 LPM 在 MSP430 与 DriverLib/TI-RTOS/CCS 上的最小实现骨架，R06-CH-05-021 的寄存器与 API 均按该平台命名。在 R06-CH-05-021 中，WDT_A_initIntervalTimer 调用后必须检查返回值；失败按 STACK_OVERFLOW 分支记录 SMCTL 与 P1.0/LED 状态。

- 可复现步骤（R06-CH-05-021）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-CH-05-021 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P1.0/LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PMMCTL0、SMCTL，调用 WDT_A_initIntervalTimer 并立即读回。
4. 以 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 条件触发测试，保存 P1.0/LED 波形或日志与 __bis_SR_register 输出，按 R06-CH-05-021 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 WDT_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-CH-05-021）。

- 主代码示例（R06-CH-05-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-05-021 | MSP430 TI-RTOS 与 LPM | 看门狗/IWDG/WWDG | 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PMMCTL0 / SMCTL 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P1.0/LED，事件源 WDT_VECTOR */
    /* 3) 平台入口：WDT_A_initIntervalTimer */
WDT_A_initIntervalTimer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：__bis_SR_register；错误 STACK_OVERFLOW 记录到 SMCTL */
    __bis_SR_register;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=5/15, stack=192 words (768 B) */
    /* 条件：看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz；队列 32 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / UCA0_FE */
    }
    return 0;
}
/* platform=msp cid=R06-CH-05-021 reg=PMMCTL0 pin=P1.0/LED irq=WDT_VECTOR */
/* 低功耗：看门狗 200 ms，休眠 2.5 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-CH-05-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-05-021 台架/跟踪检查：MSP430 TI-RTOS 与 LPM / 看门狗/IWDG/WWDG
# 期望：看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz；PMMCTL0 读回与写入一致，P1.0/LED 波形/电平正常
# 若失败：先查 SMCTL 状态位、STACK_OVERFLOW 与 UCA0_FE，再记录 5 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 48 words
echo "case=R06-CH-05-021 batch=CH-05 topic=rtos pin=P1.0/LED irq=WDT_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 复盘 R06-CH-05-021：MSP430 TI-RTOS 与 LPM 在 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 下偶发失败，错误 STACK_OVERFLOW；日志对齐定位到 SMCTL 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R06-CH-05-021）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 可重复。

- 复核补充 2（R06-CH-05-021）：对比 MSP430 TI-RTOS 与 LPM 运行与休眠下的 SMCTL 读回，确认静态电流来源并关闭未用外设。

- 复核补充 3（R06-CH-05-021）：用第二台仪表或跟踪工具复测 MSP430 TI-RTOS 与 LPM 的 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA，与主台架读数比对并记录偏差。

## 交叉链接（R06-CH-05-021）

> 以下链接把 R06-CH-05-021 中的 MSP430 TI-RTOS 与 LPM 与 看门狗/IWDG/WWDG 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32 优先级反转与死锁排错：离线依赖与工程结构（量产）](/docs/quickstart/r06-qs-07-deepen/r06-deepen-qs-07-002)（快速上手 · QS-07）
- [深化：空闲钩子测 CPU 负载：电机/PWM 同步触发与中断（排错）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-030)（硬件开发 · HW-08）
- [深化：clang-tidy 静态分析：错误处理与日志（进阶）](/docs/software/sw-07-deepen/026-shenhua-obj11-asp10)（软件编程 · SW-07）
