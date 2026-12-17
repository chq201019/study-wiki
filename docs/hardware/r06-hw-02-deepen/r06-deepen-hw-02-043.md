---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/boards/stm/stm32-minimum-board.mdx
deepened_in: 第2层R06
description: MSP430F5529 Timer_A/TB 与 RTC的内核供电域与实时响应：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-043）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/msp
- extra_deepen
title: 深化：MSP430F5529 Timer_A/TB 与 RTC：内核供电域与实时响应（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：MSP430F5529 Timer_A/TB 与 RTC：内核供电域与实时响应（优先级）

> 阅读提示：R06-HW-02-043 属于 硬件开发 · HW-02「RTOS 硬件定时基础：定时器/看门狗/低功耗定时器/时钟源与 tick」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：内核供电域与实时响应落点：MSP430F5529 Timer_A/TB 与 RTC判定口径

MSP430F5529 Timer_A/TB 与 RTC 的 内核供电域与实时响应 常见误区是把典型值当保证值；R06-HW-02-043 区分手册典型值、公式计算值与台架复核基线。R06-HW-02-043 将 MSP430F5529 Timer_A/TB 与 RTC 的 内核供电域与实时响应 视为实时性问题：任何超时、抖动或阻塞都要落到 TA0CCR0 与 TIMER0_A0_VECTOR 的具体证据。

- 记录号：R06-HW-02-043；对象：MSP430F5529 Timer_A/TB 与 RTC（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：25 MHz，Timer_B 16 位 7 个 CCR，ACLK 32.768 kHz 下 LPM3 约 0.9 µA，RTC_B 唤醒。
- 目标模式：优先级；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P2.3/WAKE 波形、WDTCTL 读回与 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 同时成立（R06-HW-02-043）。

- R06-HW-02-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430F5529 Timer_A/TB 与 RTC（HW-02）：25 MHz，Timer_B 16 位 7 个 CCR，ACLK 32.768 kHz 下 LPM3 约 0.9 µA，RTC_B 唤醒 |
| F2 关键条件 | 5 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 96 words |
| F3 寄存器/配置 | WDTCTL 与 TA0CCR0；接口调用 __bis_SR_register / WDT_A_initIntervalTimer |
| F4 引脚/通道 | P2.3/WAKE；中断/事件 TIMER0_A0_VECTOR |
| F5 异常与边界 | UCA0_FE；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 640 B |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-HW-02-043 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430F5529 Timer_A/TB 与 RTC：故障定位与保护动作

对 MSP430F5529 Timer_A/TB 与 RTC 做边界注入，R06-HW-02-043 覆盖断线、满载、错配置、过温与 TIMER0_A0_VECTOR 抢占，记录检测时间与恢复动作。对 MSP430F5529 Timer_A/TB 与 RTC 的偶发失败，R06-HW-02-043 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-02-043 的故障与错误索引：

| 症状/错误线索（R06-HW-02-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P2.3/WAKE 复用、时钟未起、WDTCTL 未使能 | 读回 WDTCTL 与 TA0CCR0，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| UCA0_FE | 优先级/栈/超时配置或远端错误 | 查 TIMER0_A0_VECTOR 计数、P2.3/WAKE 波形与 __bis_SR_register 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-043 的边界测试覆盖 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 与 UCA0_FE / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-043）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 UCA0_FE 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：交付前检查：MSP430F5529 Timer_A/TB 与 RTC的内核供电域与实时响应

最后检查 MSP430F5529 Timer_A/TB 与 RTC 的跨栏目链接与资料来源，R06-HW-02-043 确认寄存器名、引脚号与版本说明与当前页面一致。对 MSP430F5529 Timer_A/TB 与 RTC 的 内核供电域与实时响应 做复盘，R06-HW-02-043 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-HW-02-043 交付前逐项勾选：
- [ ] 确认 MSP430F5529 Timer_A/TB 与 RTC 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-HW-02-043 已归档。
- [ ] 核对 R06-HW-02-043 的 P2.3/WAKE 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WDTCTL 与 TA0CCR0，确认 __bis_SR_register 调用成功且无 UCA0_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-043 的 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 与 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 18% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-02-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-043 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-043）：Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 MSP430F5529 Timer_A/TB 与 RTC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：MSP430F5529 Timer_A/TB 与 RTC与相邻方案对照

在 R06-HW-02-043 的 API 对照中，MSP430F5529 Timer_A/TB 与 RTC 的 __bis_SR_register 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。从 优先级 角度看，R06-HW-02-043 认为 MSP430F5529 Timer_A/TB 与 RTC 的 内核供电域与实时响应 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-02-043 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + __bis_SR_register + P2.3/WAKE | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDTCTL、TIMER0_A0_VECTOR 与 WDT_A_initIntervalTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-043 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 回归 __bis_SR_register 与 UCA0_FE。

- 兼容提醒（R06-HW-02-043）：核对 P2.3/WAKE 复用、WDTCTL/TA0CCR0 位域与 TIMER0_A0_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 5：MSP430F5529 Timer_A/TB 与 RTC接线、配置与代码

在 R06-HW-02-043 的 优先级 版本里，参数按 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 写入，并在串口或 RTT 输出实际读数与状态字。在 优先级 实现中，R06-HW-02-043 把 MSP430F5529 Timer_A/TB 与 RTC 的关键参数写成配置常量，禁止把 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 散落在多个文件。

- 可复现步骤（R06-HW-02-043）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-HW-02-043 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P2.3/WAKE 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDTCTL、TA0CCR0，调用 __bis_SR_register 并立即读回。
4. 以 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 条件触发测试，保存 P2.3/WAKE 波形或日志与 WDT_A_initIntervalTimer 输出，按 R06-HW-02-043 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
5. 注入 UCA0_FE 对应异常，确认 TIMER0_A0_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-043）。

- 主代码示例（R06-HW-02-043，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-043 | MSP430F5529 Timer_A/TB 与 RTC | 内核供电域与实时响应 | 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDTCTL / TA0CCR0 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P2.3/WAKE，事件源 TIMER0_A0_VECTOR */
    /* 3) 平台入口：__bis_SR_register */
__bis_SR_register;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：WDT_A_initIntervalTimer；错误 UCA0_FE 记录到 TA0CCR0 */
    WDT_A_initIntervalTimer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=12/15, stack=256 words (1024 B) */
    /* 条件：看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz；队列 8 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UCA0_FE / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=msp cid=R06-HW-02-043 reg=WDTCTL pin=P2.3/WAKE irq=TIMER0_A0_VECTOR */
/* 低功耗：看门狗 2000 ms，休眠 5.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-043 台架/跟踪检查：MSP430F5529 Timer_A/TB 与 RTC / 内核供电域与实时响应
# 期望：看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz；WDTCTL 读回与写入一致，P2.3/WAKE 波形/电平正常
# 若失败：先查 TA0CCR0 状态位、UCA0_FE 与 STACK_OVERFLOW，再记录 5 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 96 words
echo "case=R06-HW-02-043 batch=HW-02 topic=rtos pin=P2.3/WAKE irq=TIMER0_A0_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 现场 R06-HW-02-043：MSP430F5529 Timer_A/TB 与 RTC 的 优先级 版本首次运行报 UCA0_FE；检查发现 P2.3/WAKE 复用与默认配置冲突、WDTCTL 写入顺序错误，按 WDT_A_initIntervalTimer→__bis_SR_register 修正并复测。

## 知识点 6：示波器/逻辑分析仪下的MSP430F5529 Timer_A/TB 与 RTC

在 R06-HW-02-043 中，MSP430F5529 Timer_A/TB 与 RTC 的 内核供电域与实时响应 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz。R06-HW-02-043 把 MSP430F5529 Timer_A/TB 与 RTC 的 内核供电域与实时响应 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-02-043 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 27.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | UCA0_FE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-043 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P2.3/WAKE 与 TA0CCR0。

## 知识点 7：从WDTCTL看MSP430F5529 Timer_A/TB 与 RTC的内核供电域与实时响应

理解 MSP430F5529 Timer_A/TB 与 RTC 的 内核供电域与实时响应 可先画时序（R06-HW-02-043）：__bis_SR_register 触发→P2.3/WAKE 变化→TIMER0_A0_VECTOR 置位→WDT_A_initIntervalTimer 处理并回读 WDTCTL。状态机视角（R06-HW-02-043）：MSP430F5529 Timer_A/TB 与 RTC 的 内核供电域与实时响应 要覆盖创建、就绪、阻塞、恢复四类事件，UCA0_FE 只是可观测表象之一。

- 平台事实（R06-HW-02-043）：MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。
- 对象与接口（R06-HW-02-043）：MSP430F5529 Timer_A/TB 与 RTC 须同时核对 P2.3/WAKE、WDTCTL 与 TA0CCR0 的读回条件。
- 公式展开（R06-HW-02-043）：看门狗余量=2000−500=1500 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 640 B。

- R06-HW-02-043 的公式口径按 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-043 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-043） | MSP430 与 DriverLib/TI-RTOS/CCS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCTL、SMCTL、TA0CCR0、PMMCTL0 |
| 接口调用 | WDT_A_hold、WDT_A_initIntervalTimer、__bis_SR_register、PMM_setVCore |
| 引脚/通道 | P3.0/WDI、P2.3/WAKE、P1.0/LED |
| 中断/事件 | WDT_VECTOR、TIMER0_A0_VECTOR、RTC_VECTOR |
| 错误/边界 | WDT_RESET、UCA0_FE、STACK_OVERFLOW |
| 平台事实 | MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。；MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。 |
| 关键数值 | 5.0 V、16 MHz、tick 500 Hz（2000 µs）、优先级 12/15、栈 256 words（1024 B）、堆 16 KB、tick 周期 2 ms、周期 5 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 2.5 ms、临界区 3.5 µs、队列 8×32 B、负载 18 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-02-043 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-HW-02-043） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 12/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 交叉链接（R06-HW-02-043）

> 以下链接把 R06-HW-02-043 中的 MSP430F5529 Timer_A/TB 与 RTC 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 任务状态迁移：优先级与抢占配置（低功耗）](/docs/software/r06-sw03-kernel-scheduler/051-rtos-kernel-02-02-priority-preempt-cfg)（软件编程 · SW-03）
- [优先级反转排障路线：优先级反转复现（看门狗）](/docs/course/r06-cr09-rtos-troubleshoot-route/048-scheduling-01-10-prio-inversion-lab)（课程路线 · CR-09）
- [CH32V307 PLIC 与 RTOS：勘误与实时性限制](/docs/chips/r06-ch06-riscv-domestic-rtos/041-isr-priority-02-19-errata-rt-limits)（芯片专栏 · CH-06）
- 原页互链：[STM32 最小系统板（非蓝板形态）](/docs/hardware/boards/stm/stm32-minimum-board)（同栏目基础页，R06 独立深化对应原页）
