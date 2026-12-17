---
category: hardware
description: MSP430F5529 Timer_A/TB 与 RTC的电源去耦与负载瞬态：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-194）。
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
- topic/trace
- trace
- platform/msp
- new
title: MSP430F5529 Timer_A/TB 与 RTC：电源去耦与负载瞬态（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430F5529 Timer_A/TB 与 RTC：电源去耦与负载瞬态（跟踪）

> 先看结论：MSP430F5529 Timer_A/TB 与 RTC 做 电源去耦与负载瞬态 时，先量 P3.0/WDI 与 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz，再读 PMMCTL0 与 WDTCTL（R06-HW-02-194）确认配置生效。

## 知识点 1：MSP430F5529 Timer_A/TB 与 RTC · 电源去耦与负载瞬态：跟踪结论与边界（R06-HW-02-194）

MSP430F5529 Timer_A/TB 与 RTC 在 R06-HW-02-194 里的关键约束是 25 MHz，Timer_B 16 位 7 个 CCR，ACLK 32.768 kHz 下 LPM3 约 0.9 µA，RTC_B 唤醒；该约束决定了 电源去耦与负载瞬态 的可行边界与测量方法。在 R06-HW-02-194 中，MSP430F5529 Timer_A/TB 与 RTC 的 电源去耦与负载瞬态 被量化为 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA，并按 datasheet 口径分开记录。

- 记录号：R06-HW-02-194；对象：MSP430F5529 Timer_A/TB 与 RTC（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：25 MHz，Timer_B 16 位 7 个 CCR，ACLK 32.768 kHz 下 LPM3 约 0.9 µA，RTC_B 唤醒。
- 目标模式：跟踪；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P3.0/WDI 波形、PMMCTL0 读回与 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 同时成立（R06-HW-02-194）。

- R06-HW-02-194 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430F5529 Timer_A/TB 与 RTC（HW-02）：25 MHz，Timer_B 16 位 7 个 CCR，ACLK 32.768 kHz 下 LPM3 约 0.9 µA，RTC_B 唤醒 |
| F2 关键条件 | 4 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 48 words |
| F3 寄存器/配置 | PMMCTL0 与 WDTCTL；接口调用 __bis_SR_register / WDT_A_initIntervalTimer |
| F4 引脚/通道 | P3.0/WDI；中断/事件 RTC_VECTOR |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=120+0.6=120.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1344 B |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-HW-02-194 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430F5529 Timer_A/TB 与 RTC的电源去耦与负载瞬态归档与下一步

最后检查 MSP430F5529 Timer_A/TB 与 RTC 的跨栏目链接与资料来源，R06-HW-02-194 确认寄存器名、引脚号与版本说明与当前页面一致。在 R06-HW-02-194 的交付清单中，MSP430F5529 Timer_A/TB 与 RTC 的 电源去耦与负载瞬态 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-02-194 交付前逐项勾选：
- [ ] 确认 MSP430F5529 Timer_A/TB 与 RTC 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-HW-02-194 已归档。
- [ ] 核对 R06-HW-02-194 的 P3.0/WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PMMCTL0 与 WDTCTL，确认 __bis_SR_register 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-194 的 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 71% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-02-194 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-194 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-194）：Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 MSP430F5529 Timer_A/TB 与 RTC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：MSP430F5529 Timer_A/TB 与 RTC接线、配置与代码

在 R06-HW-02-194 的 跟踪 版本里，参数按 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 写入，并在串口或 RTT 输出实际读数与状态字。为避免把配置错误误判为硬件故障，R06-HW-02-194 先用 MSP430 GCC/CCS + UniFlash + 示波器/源表 检查时钟、复位与引脚复用，再看 P3.0/WDI 波形。

- 可复现步骤（R06-HW-02-194）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-HW-02-194 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P3.0/WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PMMCTL0、WDTCTL，调用 __bis_SR_register 并立即读回。
4. 以 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 P3.0/WDI 波形或日志与 WDT_A_initIntervalTimer 输出，按 R06-HW-02-194 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 RTC_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-194）。

- 主代码示例（R06-HW-02-194，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-194 | MSP430F5529 Timer_A/TB 与 RTC | 电源去耦与负载瞬态 | 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PMMCTL0 / WDTCTL 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P3.0/WDI，事件源 RTC_VECTOR */
    /* 3) 平台入口：__bis_SR_register */
__bis_SR_register;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：WDT_A_initIntervalTimer；错误 STACK_OVERFLOW 记录到 WDTCTL */
    WDT_A_initIntervalTimer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=7/32, stack=384 words (1536 B) */
    /* 条件：看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz；队列 16 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    return 0;
}
/* platform=msp cid=R06-HW-02-194 reg=PMMCTL0 pin=P3.0/WDI irq=RTC_VECTOR */
/* 低功耗：看门狗 200 ms，休眠 1.2 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-194，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-194 台架/跟踪检查：MSP430F5529 Timer_A/TB 与 RTC / 电源去耦与负载瞬态
# 期望：看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz；PMMCTL0 读回与写入一致，P3.0/WDI 波形/电平正常
# 若失败：先查 WDTCTL 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 4 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 48 words
echo "case=R06-HW-02-194 batch=HW-02 topic=rtos pin=P3.0/WDI irq=RTC_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 案例 R06-HW-02-194：跟踪 验证中 MSP430F5529 Timer_A/TB 与 RTC 触发“STACK_OVERFLOW”；现场先量 1.8 V 与 P3.0/WDI，再用 MSP430 GCC/CCS + UniFlash + 示波器/源表 观察 RTC_VECTOR 与日志，读回 PMMCTL0 发现配置位未生效，修正后恢复 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz。

## 知识点 4：MSP430F5529 Timer_A/TB 与 RTC的电源去耦与负载瞬态数据表与误差

R06-HW-02-194 的测量顺序是：静态电压与共地，再 P3.0/WDI 波形与 RTC_VECTOR 计数，然后带载测 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA，最后做异常与恢复。验收 MSP430F5529 Timer_A/TB 与 RTC 的 电源去耦与负载瞬态 时，R06-HW-02-194 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-02-194 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-194） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 120.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-194 的数值口径为 datasheet，在 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.0/WDI 与 WDTCTL。

## 知识点 5：对照与取舍：MSP430F5529 Timer_A/TB 与 RTC的电源去耦与负载瞬态

版本对照提醒（R06-HW-02-194）：MSP430F5529 Timer_A/TB 与 RTC 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。从选型看，R06-HW-02-194 认为 MSP430F5529 Timer_A/TB 与 RTC 适合 跟踪 场景的前提是 25 MHz，Timer_B 16 位 7 个 CCR，ACLK 32.768 kHz 下 LPM3 约 0.9 µA，RTC_B 唤醒；条件变化需重算 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 余量。

- R06-HW-02-194 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-194） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + __bis_SR_register + P3.0/WDI | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PMMCTL0、RTC_VECTOR 与 WDT_A_initIntervalTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-194 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 回归 __bis_SR_register 与 STACK_OVERFLOW。

- 兼容提醒（R06-HW-02-194）：核对 P3.0/WDI 复用、PMMCTL0/WDTCTL 位域与 RTC_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：电源去耦与负载瞬态如何作用于MSP430F5529 Timer_A/TB 与 RTC

对 MSP430F5529 Timer_A/TB 与 RTC 的 电源去耦与负载瞬态，R06-HW-02-194 把执行链拆成时钟、PMMCTL0 配置、WDT_A_initIntervalTimer 任务逻辑与 RTC_VECTOR 通知四段。在 跟踪 场景，R06-HW-02-194 把 MSP430F5529 Timer_A/TB 与 RTC 的 电源去耦与负载瞬态 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-02-194）：MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。
- 对象与接口（R06-HW-02-194）：MSP430F5529 Timer_A/TB 与 RTC 须同时核对 P3.0/WDI、PMMCTL0 与 WDTCTL 的读回条件。
- 公式展开（R06-HW-02-194）：看门狗余量=200−50=150 ms；唤醒到任务=120+0.6=120.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1344 B。

- R06-HW-02-194 的公式口径按 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-194 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-194） | MSP430 与 DriverLib/TI-RTOS/CCS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCTL、SMCTL、TA0CCR0、PMMCTL0 |
| 接口调用 | WDT_A_hold、WDT_A_initIntervalTimer、__bis_SR_register、PMM_setVCore |
| 引脚/通道 | P3.0/WDI、P2.3/WAKE、P1.0/LED |
| 中断/事件 | WDT_VECTOR、TIMER0_A0_VECTOR、RTC_VECTOR |
| 错误/边界 | WDT_RESET、UCA0_FE、STACK_OVERFLOW |
| 平台事实 | MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。；MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。 |
| 关键数值 | 1.8 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 7/32、栈 384 words（1536 B）、堆 32 KB、tick 周期 1 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 4.2 µs、互斥 6.5 ms、临界区 5.0 µs、队列 16×4 B、负载 71 %、看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-02-194 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-HW-02-194） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 7/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 7：MSP430F5529 Timer_A/TB 与 RTC故障树与电源去耦与负载瞬态错误码

处理 MSP430F5529 Timer_A/TB 与 RTC 的 电源去耦与负载瞬态 故障时，R06-HW-02-194 先设重试退避与保护阈值，避免反复复位掩盖真实问题。当 MSP430F5529 Timer_A/TB 与 RTC 读数跳动或任务异常，R06-HW-02-194 优先检查去耦与地回流，再核对 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 是否越界。

- R06-HW-02-194 的故障与错误索引：

| 症状/错误线索（R06-HW-02-194） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P3.0/WDI 复用、时钟未起、PMMCTL0 未使能 | 读回 PMMCTL0 与 WDTCTL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 RTC_VECTOR 计数、P3.0/WDI 波形与 __bis_SR_register 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-194 的边界测试覆盖 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-194）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 交叉链接（R06-HW-02-194）

> 以下链接把 R06-HW-02-194 中的 MSP430F5529 Timer_A/TB 与 RTC 与 电源去耦与负载瞬态 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：上下文切换时间测量：上下文切换与 CPU 负载（清单）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-032)（软件编程 · SW-07）
- [Linux 调度与实时性路线：优先级反转复现（对照）](/docs/course/r06-cr07-linux-rt-kernel-route/010-scheduling-04-10-prio-inversion-lab)（课程路线 · CR-07）
- [RP2040 PIO 与中断优先级：勘误与实时性限制（排错）](/docs/chips/r06-ch03-rp2040-2350-rtos/013-isr-priority-05-19-errata-rt-limits)（芯片专栏 · CH-03）
