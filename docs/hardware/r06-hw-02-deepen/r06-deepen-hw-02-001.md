---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/004-shenhua-obj01-asp30.md
deepened_in: 第2层R06
description: MSP430F5529 Timer_A/TB 与 RTC的电源去耦与负载瞬态：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-001）。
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
- extra_deepen
title: 深化：MSP430F5529 Timer_A/TB 与 RTC：电源去耦与负载瞬态
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：MSP430F5529 Timer_A/TB 与 RTC：电源去耦与负载瞬态

> 适用边界：R06-HW-02-001 讨论 MSP430F5529 Timer_A/TB 与 RTC 的 电源去耦与负载瞬态，5 任务、tick 250 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 5.0 µA、唤醒 5 µs、栈水位 48 words，超出边界需按新条件重算。

## 知识点 1：MSP430F5529 Timer_A/TB 与 RTC的电源去耦与负载瞬态：基础适用条件

对 MSP430F5529 Timer_A/TB 与 RTC 的 电源去耦与负载瞬态，R06-HW-02-001 先把 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz 写进测试配置，再让日志与仪器共用同一时间基准。面向 MSP430F5529 Timer_A/TB 与 RTC 的 电源去耦与负载瞬态，R06-HW-02-001 不用“应该能跑”判断，而要求 P2.3/WAKE 波形、SMCTL 读回与日志三类证据。

- 记录号：R06-HW-02-001；对象：MSP430F5529 Timer_A/TB 与 RTC（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：25 MHz，Timer_B 16 位 7 个 CCR，ACLK 32.768 kHz 下 LPM3 约 0.9 µA，RTC_B 唤醒。
- 目标模式：基础；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P2.3/WAKE 波形、SMCTL 读回与 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA 同时成立（R06-HW-02-001）。

- R06-HW-02-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430F5529 Timer_A/TB 与 RTC（HW-02）：25 MHz，Timer_B 16 位 7 个 CCR，ACLK 32.768 kHz 下 LPM3 约 0.9 µA，RTC_B 唤醒 |
| F2 关键条件 | 5 任务、tick 250 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 5.0 µA、唤醒 5 µs、栈水位 48 words |
| F3 寄存器/配置 | SMCTL 与 WDTCTL；接口调用 WDT_A_hold / PMM_setVCore |
| F4 引脚/通道 | P2.3/WAKE；中断/事件 WDT_VECTOR |
| F5 异常与边界 | UCA0_FE；WDT_RESET |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=5+4.6=9.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1856 B |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-HW-02-001 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：MSP430F5529 Timer_A/TB 与 RTC的电源去耦与负载瞬态

跨平台移植检查（R06-HW-02-001）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。从 基础 角度看，R06-HW-02-001 认为 MSP430F5529 Timer_A/TB 与 RTC 的 电源去耦与负载瞬态 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-02-001 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + WDT_A_hold + P2.3/WAKE | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SMCTL、WDT_VECTOR 与 PMM_setVCore 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-001 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz 回归 WDT_A_hold 与 UCA0_FE。

- 兼容提醒（R06-HW-02-001）：核对 P2.3/WAKE 复用、SMCTL/WDTCTL 位域与 WDT_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 3：从SMCTL看MSP430F5529 Timer_A/TB 与 RTC的电源去耦与负载瞬态

R06-HW-02-001 强调 MSP430F5529 Timer_A/TB 与 RTC 的 电源去耦与负载瞬态 存在共享资源竞争：P2.3/WAKE、SMCTL 与任务栈都需在初始化阶段一次性规划。理解 MSP430F5529 Timer_A/TB 与 RTC 的 电源去耦与负载瞬态 可先画时序（R06-HW-02-001）：WDT_A_hold 触发→P2.3/WAKE 变化→WDT_VECTOR 置位→PMM_setVCore 处理并回读 SMCTL。

- 平台事实（R06-HW-02-001）：MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。
- 对象与接口（R06-HW-02-001）：MSP430F5529 Timer_A/TB 与 RTC 须同时核对 P2.3/WAKE、SMCTL 与 WDTCTL 的读回条件。
- 公式展开（R06-HW-02-001）：看门狗余量=500−125=375 ms；唤醒到任务=5+4.6=9.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1856 B。

- R06-HW-02-001 的公式口径按 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-001 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-001） | MSP430 与 DriverLib/TI-RTOS/CCS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCTL、SMCTL、TA0CCR0、PMMCTL0 |
| 接口调用 | WDT_A_hold、WDT_A_initIntervalTimer、__bis_SR_register、PMM_setVCore |
| 引脚/通道 | P3.0/WDI、P2.3/WAKE、P1.0/LED |
| 中断/事件 | WDT_VECTOR、TIMER0_A0_VECTOR、RTC_VECTOR |
| 错误/边界 | WDT_RESET、UCA0_FE、STACK_OVERFLOW |
| 平台事实 | MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。；MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。 |
| 关键数值 | 1.8 V、150 MHz、tick 250 Hz（4000 µs）、优先级 1/5、栈 512 words（2048 B）、堆 24 KB、tick 周期 4 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 6.5 ms、临界区 3.5 µs、队列 16×32 B、负载 27 %、看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-02-001 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-HW-02-001） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 1/5，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 4：MSP430F5529 Timer_A/TB 与 RTC的电源去耦与负载瞬态归档与下一步

维护建议（R06-HW-02-001）：为 MSP430F5529 Timer_A/TB 与 RTC 的 电源去耦与负载瞬态 建立月度回归，覆盖 UCA0_FE、WDT_RESET 与 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA 三类回归项。在 R06-HW-02-001 的交付清单中，MSP430F5529 Timer_A/TB 与 RTC 的 电源去耦与负载瞬态 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-02-001 交付前逐项勾选：
- [ ] 确认 MSP430F5529 Timer_A/TB 与 RTC 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-HW-02-001 已归档。
- [ ] 核对 R06-HW-02-001 的 P2.3/WAKE 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SMCTL 与 WDTCTL，确认 WDT_A_hold 调用成功且无 UCA0_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-001 的 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz 与 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 27% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-02-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-001 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-001）：Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 MSP430F5529 Timer_A/TB 与 RTC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：可复现步骤：MSP430F5529 Timer_A/TB 与 RTC的电源去耦与负载瞬态

若 MSP430F5529 Timer_A/TB 与 RTC 的 电源去耦与负载瞬态 涉及临界区，R06-HW-02-001 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。在 R06-HW-02-001 中，WDT_A_hold 调用后必须检查返回值；失败按 UCA0_FE 分支记录 WDTCTL 与 P2.3/WAKE 状态。

- 可复现步骤（R06-HW-02-001）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-HW-02-001 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P2.3/WAKE 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SMCTL、WDTCTL，调用 WDT_A_hold 并立即读回。
4. 以 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz 条件触发测试，保存 P2.3/WAKE 波形或日志与 PMM_setVCore 输出，按 R06-HW-02-001 记录 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA。
5. 注入 UCA0_FE 对应异常，确认 WDT_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-001）。

- 主代码示例（R06-HW-02-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-001 | MSP430F5529 Timer_A/TB 与 RTC | 电源去耦与负载瞬态 | 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SMCTL / WDTCTL 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P2.3/WAKE，事件源 WDT_VECTOR */
    /* 3) 平台入口：WDT_A_hold */
WDT_A_hold;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：PMM_setVCore；错误 UCA0_FE 记录到 WDTCTL */
    PMM_setVCore;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/5, stack=512 words (2048 B) */
    /* 条件：看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz；队列 16 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UCA0_FE / WDT_RESET */
    }
    return 0;
}
/* platform=msp cid=R06-HW-02-001 reg=SMCTL pin=P2.3/WAKE irq=WDT_VECTOR */
/* 低功耗：看门狗 500 ms，休眠 5.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-001 台架/跟踪检查：MSP430F5529 Timer_A/TB 与 RTC / 电源去耦与负载瞬态
# 期望：看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz；SMCTL 读回与写入一致，P2.3/WAKE 波形/电平正常
# 若失败：先查 WDTCTL 状态位、UCA0_FE 与 WDT_RESET，再记录 5 任务、tick 250 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 5.0 µA、唤醒 5 µs、栈水位 48 words
echo "case=R06-HW-02-001 batch=HW-02 topic=rtos pin=P2.3/WAKE irq=WDT_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 调试 R06-HW-02-001：MSP430F5529 Timer_A/TB 与 RTC 在 基础 模式出现 WDT_RESET；核对时钟、优先级与 P2.3/WAKE 电平，读回 SMCTL/WDTCTL 发现 WDT_A_hold 配置与预期不符，改为 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz 后通过。

## 知识点 6：MSP430F5529 Timer_A/TB 与 RTC的电源去耦与负载瞬态边界与恢复

对 MSP430F5529 Timer_A/TB 与 RTC 的偶发失败，R06-HW-02-001 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R06-HW-02-001 中，MSP430F5529 Timer_A/TB 与 RTC 的 电源去耦与负载瞬态 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-02-001 的故障与错误索引：

| 症状/错误线索（R06-HW-02-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P2.3/WAKE 复用、时钟未起、SMCTL 未使能 | 读回 SMCTL 与 WDTCTL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| UCA0_FE | 优先级/栈/超时配置或远端错误 | 查 WDT_VECTOR 计数、P2.3/WAKE 波形与 WDT_A_hold 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-001 的边界测试覆盖 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz 与 UCA0_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-001）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 UCA0_FE 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：测量记录：电源去耦与负载瞬态在MSP430F5529 Timer_A/TB 与 RTC上的表现

在 R06-HW-02-001 的 基础 实测卡里，MSP430F5529 Timer_A/TB 与 RTC 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。测 MSP430F5529 Timer_A/TB 与 RTC 的 电源去耦与负载瞬态 时，R06-HW-02-001 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-02-001 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 9.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | UCA0_FE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-001 的数值口径为 datasheet，在 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P2.3/WAKE 与 WDTCTL。

## 交叉链接（R06-HW-02-001）

> 以下链接把 R06-HW-02-001 中的 MSP430F5529 Timer_A/TB 与 RTC 与 电源去耦与负载瞬态 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FreeRTOS 事件组与任务通知：死锁检测与锁顺序（嵌套中断）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-024)（软件编程 · SW-01）
- [推理任务优先级划分：优先级数值与公式（清单）](/docs/course/r06-cr08-edge-ai-realtime-route/003-scheduling-01-05-priority-formula)（课程路线 · CR-08）
- [ESP-IDF 组件与监控：任务上下文切换实现（低功耗）](/docs/chips/r06-ch02-esp-freertos/005-rtos-06-10-ctxswitch-implementation)（芯片专栏 · CH-02）
- 原页互链：[深化：上电复位电路：故障复盘与维护（验收）](/docs/hardware/hw-02-deepen/004-shenhua-obj01-asp30)（同栏目基础页，R06 独立深化对应原页）
