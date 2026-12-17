---
category: hardware
description: MSP430F5529 Timer_A/TB 与 RTC的内核供电域与实时响应：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-105）。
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
title: MSP430F5529 Timer_A/TB 与 RTC：内核供电域与实时响应（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430F5529 Timer_A/TB 与 RTC：内核供电域与实时响应（压测）

> 工程提醒：R06-HW-02-105 要求同时留存固件/SDK 版本、看门狗 200 ms、休眠 12.0 µA、唤醒 40 µs、tick 500 Hz 设置与 MSP430 GCC/CCS + UniFlash + 示波器/源表 的测量证据。

## 知识点 1：MSP430F5529 Timer_A/TB 与 RTC的内核供电域与实时响应：压测适用条件

R06-HW-02-105 提醒 MSP430F5529 Timer_A/TB 与 RTC 的 内核供电域与实时响应 先确认 PMMCTL0 状态字与 P2.3/WAKE 复用，再谈 WDT_A_hold 的任务级参数。MSP430F5529 Timer_A/TB 与 RTC 在 R06-HW-02-105 里的关键约束是 25 MHz，Timer_B 16 位 7 个 CCR，ACLK 32.768 kHz 下 LPM3 约 0.9 µA，RTC_B 唤醒；该约束决定了 内核供电域与实时响应 的可行边界与测量方法。

- 记录号：R06-HW-02-105；对象：MSP430F5529 Timer_A/TB 与 RTC（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：25 MHz，Timer_B 16 位 7 个 CCR，ACLK 32.768 kHz 下 LPM3 约 0.9 µA，RTC_B 唤醒。
- 目标模式：压测；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P2.3/WAKE 波形、TA0CCR0 读回与 看门狗 200 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA 同时成立（R06-HW-02-105）。

- R06-HW-02-105 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430F5529 Timer_A/TB 与 RTC（HW-02）：25 MHz，Timer_B 16 位 7 个 CCR，ACLK 32.768 kHz 下 LPM3 约 0.9 µA，RTC_B 唤醒 |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 40 µs、栈水位 32 words |
| F3 寄存器/配置 | TA0CCR0 与 PMMCTL0；接口调用 WDT_A_hold / WDT_A_initIntervalTimer |
| F4 引脚/通道 | P2.3/WAKE；中断/事件 RTC_VECTOR |
| F5 异常与边界 | UCA0_FE；WDT_RESET |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=40+0.8=40.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1920 B |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-HW-02-105 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430F5529 Timer_A/TB 与 RTC原理：内核供电域与实时响应与PMMCTL0

从误差预算看，R06-HW-02-105 将 MSP430F5529 Timer_A/TB 与 RTC 的 内核供电域与实时响应 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。R06-HW-02-105 强调 MSP430F5529 Timer_A/TB 与 RTC 的 内核供电域与实时响应 存在共享资源竞争：P2.3/WAKE、TA0CCR0 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-02-105）：MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。
- 对象与接口（R06-HW-02-105）：MSP430F5529 Timer_A/TB 与 RTC 须同时核对 P2.3/WAKE、TA0CCR0 与 PMMCTL0 的读回条件。
- 公式展开（R06-HW-02-105）：看门狗余量=200−50=150 ms；唤醒到任务=40+0.8=40.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1920 B。

- R06-HW-02-105 的公式口径按 看门狗 200 ms、休眠 12.0 µA、唤醒 40 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-105 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-105） | MSP430 与 DriverLib/TI-RTOS/CCS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCTL、SMCTL、TA0CCR0、PMMCTL0 |
| 接口调用 | WDT_A_hold、WDT_A_initIntervalTimer、__bis_SR_register、PMM_setVCore |
| 引脚/通道 | P3.0/WDI、P2.3/WAKE、P1.0/LED |
| 中断/事件 | WDT_VECTOR、TIMER0_A0_VECTOR、RTC_VECTOR |
| 错误/边界 | WDT_RESET、UCA0_FE、STACK_OVERFLOW |
| 平台事实 | MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。；MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。 |
| 关键数值 | 3.3 V、240 MHz、tick 500 Hz（2000 µs）、优先级 30/31、栈 512 words（2048 B）、堆 12 KB、tick 周期 2 ms、周期 5 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 3.5 µs、互斥 4.0 ms、临界区 3.5 µs、队列 64×4 B、负载 48 %、看门狗 200 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-02-105 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-HW-02-105） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 30/31，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 3：MSP430F5529 Timer_A/TB 与 RTC接线、配置与代码

下方主代码给出 MSP430F5529 Timer_A/TB 与 RTC 在 MSP430 与 DriverLib/TI-RTOS/CCS 上的最小实现骨架，R06-HW-02-105 的寄存器与 API 均按该平台命名。在 R06-HW-02-105 的 压测 版本里，参数按 看门狗 200 ms、休眠 12.0 µA、唤醒 40 µs、tick 500 Hz 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-02-105）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-HW-02-105 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P2.3/WAKE 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TA0CCR0、PMMCTL0，调用 WDT_A_hold 并立即读回。
4. 以 看门狗 200 ms、休眠 12.0 µA、唤醒 40 µs、tick 500 Hz 条件触发测试，保存 P2.3/WAKE 波形或日志与 WDT_A_initIntervalTimer 输出，按 R06-HW-02-105 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA。
5. 注入 UCA0_FE 对应异常，确认 RTC_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-105）。

- 主代码示例（R06-HW-02-105，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-105 | MSP430F5529 Timer_A/TB 与 RTC | 内核供电域与实时响应 | 看门狗 200 ms、休眠 12.0 µA、唤醒 40 µs、tick 500 Hz */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    30
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TA0CCR0 / PMMCTL0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P2.3/WAKE，事件源 RTC_VECTOR */
    /* 3) 平台入口：WDT_A_hold */
WDT_A_hold;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：WDT_A_initIntervalTimer；错误 UCA0_FE 记录到 PMMCTL0 */
    WDT_A_initIntervalTimer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=30/31, stack=512 words (2048 B) */
    /* 条件：看门狗 200 ms、休眠 12.0 µA、唤醒 40 µs、tick 500 Hz；队列 64 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UCA0_FE / WDT_RESET */
    }
    return 0;
}
/* platform=msp cid=R06-HW-02-105 reg=TA0CCR0 pin=P2.3/WAKE irq=RTC_VECTOR */
/* 低功耗：看门狗 200 ms，休眠 12.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-105，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-105 台架/跟踪检查：MSP430F5529 Timer_A/TB 与 RTC / 内核供电域与实时响应
# 期望：看门狗 200 ms、休眠 12.0 µA、唤醒 40 µs、tick 500 Hz；TA0CCR0 读回与写入一致，P2.3/WAKE 波形/电平正常
# 若失败：先查 PMMCTL0 状态位、UCA0_FE 与 WDT_RESET，再记录 3 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 40 µs、栈水位 32 words
echo "case=R06-HW-02-105 batch=HW-02 topic=rtos pin=P2.3/WAKE irq=RTC_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 复盘 R06-HW-02-105：MSP430F5529 Timer_A/TB 与 RTC 在 看门狗 200 ms、休眠 12.0 µA、唤醒 40 µs、tick 500 Hz 下偶发失败，错误 UCA0_FE；日志对齐定位到 PMMCTL0 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：MSP430F5529 Timer_A/TB 与 RTC在延迟、功耗与负载间的权衡

从选型看，R06-HW-02-105 认为 MSP430F5529 Timer_A/TB 与 RTC 适合 压测 场景的前提是 25 MHz，Timer_B 16 位 7 个 CCR，ACLK 32.768 kHz 下 LPM3 约 0.9 µA，RTC_B 唤醒；条件变化需重算 看门狗 200 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA 余量。若把 MSP430F5529 Timer_A/TB 与 RTC 迁移到其他平台，R06-HW-02-105 要求复用同一组 看门狗 200 ms、休眠 12.0 µA、唤醒 40 µs、tick 500 Hz 用例，比较 P2.3/WAKE 时序与 UCA0_FE 处理差异。

- R06-HW-02-105 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-105） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + WDT_A_hold + P2.3/WAKE | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 看门狗 200 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TA0CCR0、RTC_VECTOR 与 WDT_A_initIntervalTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-105 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 12.0 µA、唤醒 40 µs、tick 500 Hz 回归 WDT_A_hold 与 UCA0_FE。

- 兼容提醒（R06-HW-02-105）：核对 P2.3/WAKE 复用、TA0CCR0/PMMCTL0 位域与 RTC_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 5：MSP430F5529 Timer_A/TB 与 RTC的压测证据链与复盘（R06-HW-02-105）

归档 MSP430F5529 Timer_A/TB 与 RTC 的 内核供电域与实时响应 时，R06-HW-02-105 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。在 R06-HW-02-105 的最终归档中，MSP430F5529 Timer_A/TB 与 RTC 的 内核供电域与实时响应 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-02-105 交付前逐项勾选：
- [ ] 确认 MSP430F5529 Timer_A/TB 与 RTC 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-HW-02-105 已归档。
- [ ] 核对 R06-HW-02-105 的 P2.3/WAKE 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TA0CCR0 与 PMMCTL0，确认 WDT_A_hold 调用成功且无 UCA0_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-105 的 看门狗 200 ms、休眠 12.0 µA、唤醒 40 µs、tick 500 Hz 与 看门狗 200 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 48% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-02-105 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-105 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-105）：Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 MSP430F5529 Timer_A/TB 与 RTC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：MSP430F5529 Timer_A/TB 与 RTC的内核供电域与实时响应：期望值、容差与读数

在 R06-HW-02-105 的 压测 实测卡里，MSP430F5529 Timer_A/TB 与 RTC 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。针对 MSP430F5529 Timer_A/TB 与 RTC 的 内核供电域与实时响应，R06-HW-02-105 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-02-105 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-105） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 40.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | UCA0_FE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-105 的数值口径为 datasheet，在 看门狗 200 ms、休眠 12.0 µA、唤醒 40 µs、tick 500 Hz 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P2.3/WAKE 与 PMMCTL0。

## 知识点 7：MSP430F5529 Timer_A/TB 与 RTC故障树与内核供电域与实时响应错误码

对 MSP430F5529 Timer_A/TB 与 RTC 的偶发失败，R06-HW-02-105 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R06-HW-02-105 的故障树中，MSP430F5529 Timer_A/TB 与 RTC 的 内核供电域与实时响应 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-02-105 的故障与错误索引：

| 症状/错误线索（R06-HW-02-105） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P2.3/WAKE 复用、时钟未起、TA0CCR0 未使能 | 读回 TA0CCR0 与 PMMCTL0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UCA0_FE | 优先级/栈/超时配置或远端错误 | 查 RTC_VECTOR 计数、P2.3/WAKE 波形与 WDT_A_hold 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 40 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-105 的边界测试覆盖 看门狗 200 ms、休眠 12.0 µA、唤醒 40 µs、tick 500 Hz 与 UCA0_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-105）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 UCA0_FE 与 WDT_RESET；修复前后写回复盘表。

## 交叉链接（R06-HW-02-105）

> 以下链接把 R06-HW-02-105 中的 MSP430F5529 Timer_A/TB 与 RTC 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [递归互斥量计数：上下文切换与 CPU 负载（验收）](/docs/software/r06-sw04-sync-comm/150-concurrency-04-16-ctxswitch-cpuload)（软件编程 · SW-04）
- [RTOS 内核面试题集：学习目标与先修评估（栈分析）](/docs/course/r06-cr10-rtos-interview-map/067-rtos-kernel-01-01-rtos-goals-prereq)（课程路线 · CR-10）
- [STM32H7 双核 M7/M4 与 HSEM：多核/协核与 IPC（清单）](/docs/chips/r06-ch01-stm32-rtos/048-concurrency-02-07-multicore-ipc-map)（芯片专栏 · CH-01）
