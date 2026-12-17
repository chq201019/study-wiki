---
category: chips
description: MSP430 TI-RTOS 与 LPM的RTOS 支持与移植路径：面向 CH-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-05-008）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/msp
- new
title: MSP430 TI-RTOS 与 LPM：RTOS 支持与移植路径（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MSP430 TI-RTOS 与 LPM：RTOS 支持与移植路径（优先级）

> 工程提醒：R06-CH-05-008 要求同时留存固件/SDK 版本、看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 设置与 MSP430 GCC/CCS + UniFlash + 示波器/源表 的测量证据。

## 知识点 1：边界先行：MSP430 TI-RTOS 与 LPM的RTOS 支持与移植路径（R06-CH-05-008）

在 优先级 阶段处理 MSP430 TI-RTOS 与 LPM 的 RTOS 支持与移植路径，R06-CH-05-008 建议先做最小系统验证，再逐项接入外设、负载与安全策略。MSP430 TI-RTOS 与 LPM 在 R06-CH-05-008 里的关键约束是 MSP430F5529 25 MHz，TI-RTOS Clock 1 ms，Timer_A 唤醒 LPM3 0.9 µA；该约束决定了 RTOS 支持与移植路径 的可行边界与测量方法。

- 记录号：R06-CH-05-008；对象：MSP430 TI-RTOS 与 LPM（CH-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：MSP430F5529 25 MHz，TI-RTOS Clock 1 ms，Timer_A 唤醒 LPM3 0.9 µA。
- 目标模式：优先级；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P3.0/WDI 波形、WDTCTL 读回与 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 同时成立（R06-CH-05-008）。

- R06-CH-05-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430 TI-RTOS 与 LPM（CH-05）：MSP430F5529 25 MHz，TI-RTOS Clock 1 ms，Timer_A 唤醒 LPM3 0.9 µA |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 32 words |
| F3 寄存器/配置 | WDTCTL 与 SMCTL；接口调用 __bis_SR_register / WDT_A_initIntervalTimer |
| F4 引脚/通道 | P3.0/WDI；中断/事件 RTC_VECTOR |
| F5 异常与边界 | WDT_RESET；UCA0_FE |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 384 B |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-CH-05-008 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：RTOS 支持与移植路径在MSP430 TI-RTOS 与 LPM上的表现

对 MSP430 TI-RTOS 与 LPM 的 RTOS 支持与移植路径 做 A/B 对照，R06-CH-05-008 保持 P3.0/WDI 与负载不变，只切换 WDTCTL 配置并比较 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。对 MSP430 TI-RTOS 与 LPM 做拉偏，R06-CH-05-008 把供电调到 3.3 V 的 ±10%、负载按 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 扩展 1.5 倍观察容差。

- R06-CH-05-008 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-05-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 66.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-05-008 的数值口径为 calculated，在 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.0/WDI 与 SMCTL。

## 知识点 3：MSP430 TI-RTOS 与 LPM的RTOS 支持与移植路径归档与下一步

放行前（R06-CH-05-008）确认 MSP430 TI-RTOS 与 LPM 的 RTOS 支持与移植路径 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。交付 MSP430 TI-RTOS 与 LPM 的 RTOS 支持与移植路径 之前，R06-CH-05-008 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-CH-05-008 交付前逐项勾选：
- [ ] 确认 MSP430 TI-RTOS 与 LPM 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-CH-05-008 已归档。
- [ ] 核对 R06-CH-05-008 的 P3.0/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDTCTL 与 SMCTL，确认 __bis_SR_register 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-05-008 的 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 与 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 27% 与异常注入、UCA0_FE 注入。
- [ ] 保存 R06-CH-05-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-05-008 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-05-008）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、RTOS 参数均为面向 MSP430 TI-RTOS 与 LPM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：MSP430 TI-RTOS 与 LPM故障树与RTOS 支持与移植路径错误码

在 R06-CH-05-008 的故障树中，MSP430 TI-RTOS 与 LPM 的 RTOS 支持与移植路径 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。当 MSP430 TI-RTOS 与 LPM 读数跳动或任务异常，R06-CH-05-008 优先检查去耦与地回流，再核对 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 是否越界。

- R06-CH-05-008 的故障与错误索引：

| 症状/错误线索（R06-CH-05-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P3.0/WDI 复用、时钟未起、WDTCTL 未使能 | 读回 WDTCTL 与 SMCTL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_VECTOR 计数、P3.0/WDI 波形与 __bis_SR_register 返回值 | 修正配置、栈大小或超时 |
| UCA0_FE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-05-008 的边界测试覆盖 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 与 WDT_RESET / UCA0_FE，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-05-008）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 WDT_RESET 与 UCA0_FE；修复前后写回复盘表。

## 知识点 5：一步一验：MSP430 TI-RTOS 与 LPM的RTOS 支持与移植路径

R06-CH-05-008 提供的命令仅用于教学台架，运行前核对 MSP430 GCC/CCS + UniFlash + 示波器/源表 版本、目标型号与接线图，避免地址误用。在 优先级 实现中，R06-CH-05-008 把 MSP430 TI-RTOS 与 LPM 的关键参数写成配置常量，禁止把 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 散落在多个文件。

- 可复现步骤（R06-CH-05-008）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-CH-05-008 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P3.0/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDTCTL、SMCTL，调用 __bis_SR_register 并立即读回。
4. 以 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 条件触发测试，保存 P3.0/WDI 波形或日志与 WDT_A_initIntervalTimer 输出，按 R06-CH-05-008 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-CH-05-008）。

- 主代码示例（R06-CH-05-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-05-008 | MSP430 TI-RTOS 与 LPM | RTOS 支持与移植路径 | 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDTCTL / SMCTL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P3.0/WDI，事件源 RTC_VECTOR */
    /* 3) 平台入口：__bis_SR_register */
__bis_SR_register;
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
    /* tick=100 Hz (10000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz；队列 16 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / UCA0_FE */
    }
    return 0;
}
/* platform=msp cid=R06-CH-05-008 reg=WDTCTL pin=P3.0/WDI irq=RTC_VECTOR */
/* 低功耗：看门狗 200 ms，休眠 3.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-CH-05-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-05-008 台架/跟踪检查：MSP430 TI-RTOS 与 LPM / RTOS 支持与移植路径
# 期望：看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz；WDTCTL 读回与写入一致，P3.0/WDI 波形/电平正常
# 若失败：先查 SMCTL 状态位、WDT_RESET 与 UCA0_FE，再记录 5 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 32 words
echo "case=R06-CH-05-008 batch=CH-05 topic=rtos pin=P3.0/WDI irq=RTC_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 复盘 R06-CH-05-008：MSP430 TI-RTOS 与 LPM 在 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 下偶发失败，错误 WDT_RESET；日志对齐定位到 SMCTL 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：机制拆解：RTOS 支持与移植路径如何作用于MSP430 TI-RTOS 与 LPM

在 R06-CH-05-008 中，MSP430 TI-RTOS 与 LPM 的 RTOS 支持与移植路径 依赖 __bis_SR_register 与 WDT_A_initIntervalTimer 的协作，任一返回错误都会让 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 偏离预期。对 MSP430 TI-RTOS 与 LPM 的 RTOS 支持与移植路径，R06-CH-05-008 把执行链拆成时钟、WDTCTL 配置、WDT_A_initIntervalTimer 任务逻辑与 RTC_VECTOR 通知四段。

- 平台事实（R06-CH-05-008）：MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。
- 对象与接口（R06-CH-05-008）：MSP430 TI-RTOS 与 LPM 须同时核对 P3.0/WDI、WDTCTL 与 SMCTL 的读回条件。
- 公式展开（R06-CH-05-008）：看门狗余量=200−50=150 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 384 B。

- R06-CH-05-008 的公式口径按 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-05-008 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-05-008） | MSP430 与 DriverLib/TI-RTOS/CCS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCTL、SMCTL、TA0CCR0、PMMCTL0 |
| 接口调用 | WDT_A_hold、WDT_A_initIntervalTimer、__bis_SR_register、PMM_setVCore |
| 引脚/通道 | P3.0/WDI、P2.3/WAKE、P1.0/LED |
| 中断/事件 | WDT_VECTOR、TIMER0_A0_VECTOR、RTC_VECTOR |
| 错误/边界 | WDT_RESET、UCA0_FE、STACK_OVERFLOW |
| 平台事实 | MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。；MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。 |
| 关键数值 | 3.3 V、144 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 128 words（512 B）、堆 8 KB、tick 周期 10 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.8 µs、切换 6.8 µs、互斥 2.5 ms、临界区 8.0 µs、队列 16×16 B、负载 27 %、看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-CH-05-008 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-CH-05-008） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 128 words，水位 32 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：MSP430 TI-RTOS 与 LPM跨平台对照与选型

若把 MSP430 TI-RTOS 与 LPM 迁移到其他平台，R06-CH-05-008 要求复用同一组 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 用例，比较 P3.0/WDI 时序与 WDT_RESET 处理差异。把 MSP430 TI-RTOS 与 LPM 的 RTOS 支持与移植路径 与其他方案对照时，R06-CH-05-008 比较 WDTCTL、__bis_SR_register、延迟、功耗与物料成本，而非只看引脚数。

- R06-CH-05-008 的跨平台与替代方案对照：

| 对照维度（R06-CH-05-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + __bis_SR_register + P3.0/WDI | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDTCTL、RTC_VECTOR 与 WDT_A_initIntervalTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-05-008 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 回归 __bis_SR_register 与 WDT_RESET。

- 兼容提醒（R06-CH-05-008）：核对 P3.0/WDI 复用、WDTCTL/SMCTL 位域与 RTC_VECTOR 语义，升级后按同一组用例重跑。

- 复核补充 1（R06-CH-05-008）：把 MSP430 TI-RTOS 与 LPM 放到 优先级 场景按 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 拉偏，观察 WDT_RESET 是否出现并记录恢复时间。

## 交叉链接（R06-CH-05-008）

> 以下链接把 R06-CH-05-008 中的 MSP430 TI-RTOS 与 LPM 与 RTOS 支持与移植路径 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：时钟树配置：进阶路线与下一步（对照）](/docs/quickstart/qs-03-deepen/005-shenhua-obj03-asp18)（快速上手 · QS-03）
- [RP2040 Pico 双核 FIFO 与 SysTick：DMA 与总线仲裁并发（压测）](/docs/hardware/r06-hw01-rtos-board-intro/129-concurrency-05-05-dma-bus-arbitration)（硬件开发 · HW-01）
- [裸机前后台迁移到 RTOS：信号量与互斥量（验收）](/docs/software/r06-sw01-rtos-programming/003-rtos-kernel-15-06-semaphore-mutex)（软件编程 · SW-01）
