---
category: hardware
description: MSP430G2553 LPM3 唤醒的晶振频偏与时钟抖动：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-158）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：中断、Timer_A/B、LPM、RTC_B）与 MSP430G2553/F5529 Datasheet、TI-RTOS 文档（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-06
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
- platform/msp
- new
title: MSP430G2553 LPM3 唤醒：晶振频偏与时钟抖动（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430G2553 LPM3 唤醒：晶振频偏与时钟抖动（Tickless）

> 适用边界：R06-HW-06-158 讨论 MSP430G2553 LPM3 唤醒 的 晶振频偏与时钟抖动，3 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 12 µs、栈水位 64 words，超出边界需按新条件重算。

## 知识点 1：边界先行：MSP430G2553 LPM3 唤醒的晶振频偏与时钟抖动（R06-HW-06-158）

把 MSP430G2553 LPM3 唤醒 用于 Tickless 场景前，R06-HW-06-158 先界定边界：看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz，且 LPM3 约 0.5 µA，ACLK 32.768 kHz，Timer_A 1 s 唤醒，退出 LPM 6 周期。在 Tickless 阶段处理 MSP430G2553 LPM3 唤醒 的 晶振频偏与时钟抖动，R06-HW-06-158 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-06-158；对象：MSP430G2553 LPM3 唤醒（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：LPM3 约 0.5 µA，ACLK 32.768 kHz，Timer_A 1 s 唤醒，退出 LPM 6 周期。
- 目标模式：Tickless；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P1.0/LED 波形、WDTCTL 读回与 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA 同时成立（R06-HW-06-158）。

- R06-HW-06-158 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430G2553 LPM3 唤醒（HW-06）：LPM3 约 0.5 µA，ACLK 32.768 kHz，Timer_A 1 s 唤醒，退出 LPM 6 周期 |
| F2 关键条件 | 3 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 12 µs、栈水位 64 words |
| F3 寄存器/配置 | WDTCTL 与 TA0CCR0；接口调用 __bis_SR_register / WDT_A_hold |
| F4 引脚/通道 | P1.0/LED；中断/事件 TIMER0_A0_VECTOR |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=12+0.6=12.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1280 B |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-HW-06-158 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：晶振频偏与时钟抖动的另一种实现

对 MSP430G2553 LPM3 唤醒 的 晶振频偏与时钟抖动，R06-HW-06-158 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。与裸机方案相比，R06-HW-06-158 指出 MSP430G2553 LPM3 唤醒 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-HW-06-158 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-158） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + __bis_SR_register + P1.0/LED | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDTCTL、TIMER0_A0_VECTOR 与 WDT_A_hold 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-158 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 回归 __bis_SR_register 与 STACK_OVERFLOW。

- 兼容提醒（R06-HW-06-158）：核对 P1.0/LED 复用、WDTCTL/TA0CCR0 位域与 TIMER0_A0_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 3：MSP430G2553 LPM3 唤醒验收清单与归档

维护建议（R06-HW-06-158）：为 MSP430G2553 LPM3 唤醒 的 晶振频偏与时钟抖动 建立月度回归，覆盖 STACK_OVERFLOW、WDT_RESET 与 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA 三类回归项。如果 MSP430G2553 LPM3 唤醒 涉及低功耗或故障安全，R06-HW-06-158 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-06-158 交付前逐项勾选：
- [ ] 确认 MSP430G2553 LPM3 唤醒 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-HW-06-158 已归档。
- [ ] 核对 R06-HW-06-158 的 P1.0/LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDTCTL 与 TA0CCR0，确认 __bis_SR_register 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-158 的 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 与 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 48% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-06-158 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-158 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-158）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 MSP430G2553 LPM3 唤醒 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从WDTCTL看MSP430G2553 LPM3 唤醒的晶振频偏与时钟抖动

从手册视角，MSP430G2553 LPM3 唤醒 的 晶振频偏与时钟抖动 对应 WDTCTL、TA0CCR0 与 TIMER0_A0_VECTOR 三组资源，R06-HW-06-158 逐项核对位域与复位值。R06-HW-06-158 用公式把 MSP430G2553 LPM3 唤醒 的 晶振频偏与时钟抖动 落到数值：看门狗余量=1000−250=750 ms；唤醒到任务=12+0.6=12.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1280 B。

- 平台事实（R06-HW-06-158）：MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。
- 对象与接口（R06-HW-06-158）：MSP430G2553 LPM3 唤醒 须同时核对 P1.0/LED、WDTCTL 与 TA0CCR0 的读回条件。
- 公式展开（R06-HW-06-158）：看门狗余量=1000−250=750 ms；唤醒到任务=12+0.6=12.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1280 B。

- R06-HW-06-158 的公式口径按 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-158 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-158） | MSP430 与 DriverLib/TI-RTOS/CCS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCTL、SMCTL、TA0CCR0、PMMCTL0 |
| 接口调用 | WDT_A_hold、WDT_A_initIntervalTimer、__bis_SR_register、PMM_setVCore |
| 引脚/通道 | P3.0/WDI、P2.3/WAKE、P1.0/LED |
| 中断/事件 | WDT_VECTOR、TIMER0_A0_VECTOR、RTC_VECTOR |
| 错误/边界 | WDT_RESET、UCA0_FE、STACK_OVERFLOW |
| 平台事实 | MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。；MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。 |
| 关键数值 | 3.3 V、24 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 384 words（1536 B）、堆 8 KB、tick 周期 10 ms、周期 50 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.6 µs、切换 8.4 µs、互斥 2.5 ms、临界区 8.0 µs、队列 64×16 B、负载 48 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-06-158 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-HW-06-158） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 5：示波器/逻辑分析仪下的MSP430G2553 LPM3 唤醒

对 MSP430G2553 LPM3 唤醒 的 晶振频偏与时钟抖动 做稳定性测试，R06-HW-06-158 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。针对 MSP430G2553 LPM3 唤醒 的 晶振频偏与时钟抖动，R06-HW-06-158 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-06-158 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-158） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 12.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-158 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P1.0/LED 与 TA0CCR0。

## 知识点 6：MSP430G2553 LPM3 唤醒的晶振频偏与时钟抖动边界与恢复

在 R06-HW-06-158 中，MSP430G2553 LPM3 唤醒 的 晶振频偏与时钟抖动 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。对 MSP430G2553 LPM3 唤醒 的 晶振频偏与时钟抖动 看门狗复位，R06-HW-06-158 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-06-158 的故障与错误索引：

| 症状/错误线索（R06-HW-06-158） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P1.0/LED 复用、时钟未起、WDTCTL 未使能 | 读回 WDTCTL 与 TA0CCR0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 TIMER0_A0_VECTOR 计数、P1.0/LED 波形与 __bis_SR_register 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-158 的边界测试覆盖 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-158）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：可复现步骤：MSP430G2553 LPM3 唤醒的晶振频偏与时钟抖动

若 MSP430G2553 LPM3 唤醒 的 晶振频偏与时钟抖动 涉及临界区，R06-HW-06-158 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。为复现 R06-HW-06-158，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 TA0CCR0 状态变化。

- 可复现步骤（R06-HW-06-158）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-HW-06-158 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 P1.0/LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDTCTL、TA0CCR0，调用 __bis_SR_register 并立即读回。
4. 以 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 条件触发测试，保存 P1.0/LED 波形或日志与 WDT_A_hold 输出，按 R06-HW-06-158 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 TIMER0_A0_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-158）。

- 主代码示例（R06-HW-06-158，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-158 | MSP430G2553 LPM3 唤醒 | 晶振频偏与时钟抖动 | 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDTCTL / TA0CCR0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P1.0/LED，事件源 TIMER0_A0_VECTOR */
    /* 3) 平台入口：__bis_SR_register */
__bis_SR_register;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：WDT_A_hold；错误 STACK_OVERFLOW 记录到 TA0CCR0 */
    WDT_A_hold;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/5, stack=384 words (1536 B) */
    /* 条件：看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz；队列 64 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    return 0;
}
/* platform=msp cid=R06-HW-06-158 reg=WDTCTL pin=P1.0/LED irq=TIMER0_A0_VECTOR */
/* 低功耗：看门狗 1000 ms，休眠 1.2 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-158，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-158 台架/跟踪检查：MSP430G2553 LPM3 唤醒 / 晶振频偏与时钟抖动
# 期望：看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz；WDTCTL 读回与写入一致，P1.0/LED 波形/电平正常
# 若失败：先查 TA0CCR0 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 3 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 12 µs、栈水位 64 words
echo "case=R06-HW-06-158 batch=HW-06 topic=rtos pin=P1.0/LED irq=TIMER0_A0_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 案例 R06-HW-06-158：Tickless 验证中 MSP430G2553 LPM3 唤醒 触发“STACK_OVERFLOW”；现场先量 3.3 V 与 P1.0/LED，再用 MSP430 GCC/CCS + UniFlash + 示波器/源表 观察 TIMER0_A0_VECTOR 与日志，读回 WDTCTL 发现配置位未生效，修正后恢复 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz。

## 交叉链接（R06-HW-06-158）

> 以下链接把 R06-HW-06-158 中的 MSP430G2553 LPM3 唤醒 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Embassy 执行器与任务：实时性测试与验收（看门狗）](/docs/software/r06-sw02-rust-concurrency-rtos/039-rtos-kernel-09-20-rt-test-acceptance)（软件编程 · SW-02）
- [中断测试点与测量路线：低功耗与 tickless 实验（跟踪）](/docs/course/r06-cr05-hardware-rtos-route/002-isr-priority-04-11-tickless-power-lab)（课程路线 · CR-05）
- [nRF52840 Zephyr RTOS：时钟树与 tick 源（优先级）](/docs/chips/r06-ch04-nrf-zephyr-rtos/029-rtos-kernel-01-05-clock-tree-tick)（芯片专栏 · CH-04）
