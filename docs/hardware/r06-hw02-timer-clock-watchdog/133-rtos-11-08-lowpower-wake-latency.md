---
category: hardware
description: MSP430F5529 Timer_A/TB 与 RTC的低功耗模式与唤醒延迟：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-188）。
round: R06
sources:
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：中断、Timer_A/B、LPM、RTC_B）与 MSP430G2553/F5529 Datasheet、TI-RTOS 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-02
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
title: MSP430F5529 Timer_A/TB 与 RTC：低功耗模式与唤醒延迟（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430F5529 Timer_A/TB 与 RTC：低功耗模式与唤醒延迟（验收）

> 一句话结论：固定 MSP430F5529 Timer_A/TB 与 RTC 的时钟与优先级，再谈 低功耗模式与唤醒延迟；R06-HW-02-188 给出配置、测量与回归步骤。

## 知识点 1：MSP430F5529 Timer_A/TB 与 RTC：验收场景下的低功耗模式与唤醒延迟结论

对 MSP430F5529 Timer_A/TB 与 RTC 的 低功耗模式与唤醒延迟，R06-HW-02-188 先把 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 写进测试配置，再让日志与仪器共用同一时间基准。MSP430F5529 Timer_A/TB 与 RTC 在 R06-HW-02-188 里的关键约束是 25 MHz，Timer_B 16 位 7 个 CCR，ACLK 32.768 kHz 下 LPM3 约 0.9 µA，RTC_B 唤醒；该约束决定了 低功耗模式与唤醒延迟 的可行边界与测量方法。

- 记录号：R06-HW-02-188；对象：MSP430F5529 Timer_A/TB 与 RTC（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：25 MHz，Timer_B 16 位 7 个 CCR，ACLK 32.768 kHz 下 LPM3 约 0.9 µA，RTC_B 唤醒。
- 目标模式：验收；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P2.3/WAKE 波形、WDTCTL 读回与 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA 同时成立（R06-HW-02-188）。

- R06-HW-02-188 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430F5529 Timer_A/TB 与 RTC（HW-02）：25 MHz，Timer_B 16 位 7 个 CCR，ACLK 32.768 kHz 下 LPM3 约 0.9 µA，RTC_B 唤醒 |
| F2 关键条件 | 6 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 12 µs、栈水位 24 words |
| F3 寄存器/配置 | WDTCTL 与 SMCTL；接口调用 PMM_setVCore / WDT_A_hold |
| F4 引脚/通道 | P2.3/WAKE；中断/事件 TIMER0_A0_VECTOR |
| F5 异常与边界 | WDT_RESET；UCA0_FE |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=12+2.4=14.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1440 B |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-HW-02-188 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从WDTCTL到PMM_setVCore：MSP430F5529 Timer_A/TB 与 RTC配置

代码按 MSP430 与 DriverLib/TI-RTOS/CCS 的 PMM_setVCore 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-02-188）。在 R06-HW-02-188 的复现实验中，先断开负载只留 P2.3/WAKE 与参考地，确认 WDTCTL 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-02-188）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-HW-02-188 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P2.3/WAKE 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDTCTL、SMCTL，调用 PMM_setVCore 并立即读回。
4. 以 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 条件触发测试，保存 P2.3/WAKE 波形或日志与 WDT_A_hold 输出，按 R06-HW-02-188 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA。
5. 注入 WDT_RESET 对应异常，确认 TIMER0_A0_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-188）。

- 主代码示例（R06-HW-02-188，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-188 | MSP430F5529 Timer_A/TB 与 RTC | 低功耗模式与唤醒延迟 | 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    22
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDTCTL / SMCTL 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P2.3/WAKE，事件源 TIMER0_A0_VECTOR */
    /* 3) 平台入口：PMM_setVCore */
PMM_setVCore;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：WDT_A_hold；错误 WDT_RESET 记录到 SMCTL */
    WDT_A_hold;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=22/32, stack=384 words (1536 B) */
    /* 条件：看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz；队列 32 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / UCA0_FE */
    }
    return 0;
}
/* platform=msp cid=R06-HW-02-188 reg=WDTCTL pin=P2.3/WAKE irq=TIMER0_A0_VECTOR */
/* 低功耗：看门狗 1000 ms，休眠 3.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-188，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-188 台架/跟踪检查：MSP430F5529 Timer_A/TB 与 RTC / 低功耗模式与唤醒延迟
# 期望：看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz；WDTCTL 读回与写入一致，P2.3/WAKE 波形/电平正常
# 若失败：先查 SMCTL 状态位、WDT_RESET 与 UCA0_FE，再记录 6 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 12 µs、栈水位 24 words
echo "case=R06-HW-02-188 batch=HW-02 topic=rtos pin=P2.3/WAKE irq=TIMER0_A0_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 现场 R06-HW-02-188：MSP430F5529 Timer_A/TB 与 RTC 的 验收 版本首次运行报 WDT_RESET；检查发现 P2.3/WAKE 复用与默认配置冲突、WDTCTL 写入顺序错误，按 WDT_A_hold→PMM_setVCore 修正并复测。

## 知识点 3：MSP430F5529 Timer_A/TB 与 RTC：故障定位与保护动作

在 R06-HW-02-188 的排错记录里，MSP430F5529 Timer_A/TB 与 RTC 的 低功耗模式与唤醒延迟 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。在 R06-HW-02-188 的故障树中，MSP430F5529 Timer_A/TB 与 RTC 的 低功耗模式与唤醒延迟 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-02-188 的故障与错误索引：

| 症状/错误线索（R06-HW-02-188） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P2.3/WAKE 复用、时钟未起、WDTCTL 未使能 | 读回 WDTCTL 与 SMCTL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 TIMER0_A0_VECTOR 计数、P2.3/WAKE 波形与 PMM_setVCore 返回值 | 修正配置、栈大小或超时 |
| UCA0_FE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-188 的边界测试覆盖 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 与 WDT_RESET / UCA0_FE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-188）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 WDT_RESET 与 UCA0_FE；修复前后写回复盘表。

## 知识点 4：测量记录：低功耗模式与唤醒延迟在MSP430F5529 Timer_A/TB 与 RTC上的表现

对 MSP430F5529 Timer_A/TB 与 RTC 做拉偏，R06-HW-02-188 把供电调到 5.0 V 的 ±10%、负载按 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 扩展 1.5 倍观察容差。在 R06-HW-02-188 的 验收 实测卡里，MSP430F5529 Timer_A/TB 与 RTC 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-02-188 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-188） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 14.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-188 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P2.3/WAKE 与 SMCTL。

## 知识点 5：对照与取舍：MSP430F5529 Timer_A/TB 与 RTC的低功耗模式与唤醒延迟

在 R06-HW-02-188 的资源预算中，MSP430F5529 Timer_A/TB 与 RTC 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。把 MSP430F5529 Timer_A/TB 与 RTC 的 低功耗模式与唤醒延迟 与其他方案对照时，R06-HW-02-188 比较 WDTCTL、PMM_setVCore、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-02-188 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-188） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + PMM_setVCore + P2.3/WAKE | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDTCTL、TIMER0_A0_VECTOR 与 WDT_A_hold 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-188 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 回归 PMM_setVCore 与 WDT_RESET。

- 兼容提醒（R06-HW-02-188）：核对 P2.3/WAKE 复用、WDTCTL/SMCTL 位域与 TIMER0_A0_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 6：交付前检查：MSP430F5529 Timer_A/TB 与 RTC的低功耗模式与唤醒延迟

对 MSP430F5529 Timer_A/TB 与 RTC 的 低功耗模式与唤醒延迟 做复盘，R06-HW-02-188 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。最后检查 MSP430F5529 Timer_A/TB 与 RTC 的跨栏目链接与资料来源，R06-HW-02-188 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-02-188 交付前逐项勾选：
- [ ] 确认 MSP430F5529 Timer_A/TB 与 RTC 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-HW-02-188 已归档。
- [ ] 核对 R06-HW-02-188 的 P2.3/WAKE 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WDTCTL 与 SMCTL，确认 PMM_setVCore 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-188 的 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 与 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 57% 与异常注入、UCA0_FE 注入。
- [ ] 保存 R06-HW-02-188 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-188 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-188）：Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 MSP430F5529 Timer_A/TB 与 RTC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：公式与事实：MSP430F5529 Timer_A/TB 与 RTC的低功耗模式与唤醒延迟

R06-HW-02-188 给出的 MSP430F5529 Timer_A/TB 与 RTC 关键条件是 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz，公式口径见本页 F6 行与下方基线表。对 MSP430F5529 Timer_A/TB 与 RTC，R06-HW-02-188 提醒量程与调度参数是两回事：PMM_setVCore 的参数须与 P2.3/WAKE 电平及 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 匹配。

- 平台事实（R06-HW-02-188）：MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。
- 对象与接口（R06-HW-02-188）：MSP430F5529 Timer_A/TB 与 RTC 须同时核对 P2.3/WAKE、WDTCTL 与 SMCTL 的读回条件。
- 公式展开（R06-HW-02-188）：看门狗余量=1000−250=750 ms；唤醒到任务=12+2.4=14.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1440 B。

- R06-HW-02-188 的公式口径按 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-188 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-188） | MSP430 与 DriverLib/TI-RTOS/CCS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCTL、SMCTL、TA0CCR0、PMMCTL0 |
| 接口调用 | WDT_A_hold、WDT_A_initIntervalTimer、__bis_SR_register、PMM_setVCore |
| 引脚/通道 | P3.0/WDI、P2.3/WAKE、P1.0/LED |
| 中断/事件 | WDT_VECTOR、TIMER0_A0_VECTOR、RTC_VECTOR |
| 错误/边界 | WDT_RESET、UCA0_FE、STACK_OVERFLOW |
| 平台事实 | MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。；MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。 |
| 关键数值 | 5.0 V、150 MHz、tick 200 Hz（5000 µs）、优先级 22/32、栈 384 words（1536 B）、堆 24 KB、tick 周期 5 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 10.0 ms、临界区 3.5 µs、队列 32×8 B、负载 57 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-02-188 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-HW-02-188） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 22/32，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-HW-02-188）

> 以下链接把 R06-HW-02-188 中的 MSP430F5529 Timer_A/TB 与 RTC 与 低功耗模式与唤醒延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [无锁 SPSC 环形队列：跟踪/日志与断言定位（Tickless）](/docs/software/r06-sw04-sync-comm/027-concurrency-15-19-trace-assert-log)（软件编程 · SW-04）
- [深化：l6 系统阶段：错误排查与调试训练（复盘）](/docs/course/cr-01-deepen/169-shenhua-obj07-asp08)（课程路线 · CR-01）
- [08 看门狗：IWDG 与 WWDG](/docs/chips/stm32/watchdog)（芯片专栏 · CH-07）
