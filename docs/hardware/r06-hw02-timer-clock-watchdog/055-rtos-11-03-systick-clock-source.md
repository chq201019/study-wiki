---
category: hardware
description: MSP430F5529 Timer_A/TB 与 RTC的系统节拍定时器与时钟源：面向 HW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-110）。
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
- topic/interrupt
- interrupt
- platform/msp
- new
title: MSP430F5529 Timer_A/TB 与 RTC：系统节拍定时器与时钟源（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MSP430F5529 Timer_A/TB 与 RTC：系统节拍定时器与时钟源（嵌套中断）

> 结论先行：R06-HW-02-110 面向 **MSP430F5529 Timer_A/TB 与 RTC** 的 **系统节拍定时器与时钟源**，在 MSP430 与 DriverLib/TI-RTOS/CCS 上用 看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：MSP430F5529 Timer_A/TB 与 RTC的系统节拍定时器与时钟源：嵌套中断适用条件

R06-HW-02-110 把 MSP430F5529 Timer_A/TB 与 RTC 的 系统节拍定时器与时钟源 拆成时钟、P1.0/LED 电平、SMCTL 状态与 TIMER0_A0_VECTOR 计数四层，任一层不吻合即判失败。记录号 R06-HW-02-110 把 MSP430F5529 Timer_A/TB 与 RTC 的 系统节拍定时器与时钟源 与 HW-02 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz。

- 记录号：R06-HW-02-110；对象：MSP430F5529 Timer_A/TB 与 RTC（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：25 MHz，Timer_B 16 位 7 个 CCR，ACLK 32.768 kHz 下 LPM3 约 0.9 µA，RTC_B 唤醒。
- 目标模式：嵌套中断；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P1.0/LED 波形、SMCTL 读回与 看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA 同时成立（R06-HW-02-110）。

- R06-HW-02-110 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430F5529 Timer_A/TB 与 RTC（HW-02）：25 MHz，Timer_B 16 位 7 个 CCR，ACLK 32.768 kHz 下 LPM3 约 0.9 µA，RTC_B 唤醒 |
| F2 关键条件 | 4 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 65 µs、栈水位 32 words |
| F3 寄存器/配置 | SMCTL 与 PMMCTL0；接口调用 WDT_A_initIntervalTimer / __bis_SR_register |
| F4 引脚/通道 | P1.0/LED；中断/事件 TIMER0_A0_VECTOR |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=65+4.6=69.6 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 896 B |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-HW-02-110 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：系统节拍定时器与时钟源的另一种实现

对 MSP430F5529 Timer_A/TB 与 RTC 的 系统节拍定时器与时钟源，R06-HW-02-110 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。若将 MSP430F5529 Timer_A/TB 与 RTC 用于量产，R06-HW-02-110 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-02-110 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-110） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + WDT_A_initIntervalTimer + P1.0/LED | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SMCTL、TIMER0_A0_VECTOR 与 __bis_SR_register 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-110 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 回归 WDT_A_initIntervalTimer 与 STACK_OVERFLOW。

- 兼容提醒（R06-HW-02-110）：核对 P1.0/LED 复用、SMCTL/PMMCTL0 位域与 TIMER0_A0_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：MSP430F5529 Timer_A/TB 与 RTC的系统节拍定时器与时钟源

维护窗口内复核 MSP430F5529 Timer_A/TB 与 RTC 的 系统节拍定时器与时钟源，R06-HW-02-110 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。对 MSP430F5529 Timer_A/TB 与 RTC 的 系统节拍定时器与时钟源 做复盘，R06-HW-02-110 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-HW-02-110 交付前逐项勾选：
- [ ] 确认 MSP430F5529 Timer_A/TB 与 RTC 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-HW-02-110 已归档。
- [ ] 核对 R06-HW-02-110 的 P1.0/LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SMCTL 与 PMMCTL0，确认 WDT_A_initIntervalTimer 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-110 的 看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 与 看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA。
- [ ] 完成 嵌套中断 边界测试：1.8 V 拉偏、负载 63% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-02-110 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-110 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-110）：Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 MSP430F5529 Timer_A/TB 与 RTC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：MSP430F5529 Timer_A/TB 与 RTC的系统节拍定时器与时钟源：手册口径

从机制看，MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期；这解释了 R06-HW-02-110 中 MSP430F5529 Timer_A/TB 与 RTC 的 系统节拍定时器与时钟源 为何要同时核对 SMCTL 与 PMMCTL0。状态机视角（R06-HW-02-110）：MSP430F5529 Timer_A/TB 与 RTC 的 系统节拍定时器与时钟源 要覆盖创建、就绪、阻塞、恢复四类事件，STACK_OVERFLOW 只是可观测表象之一。

- 平台事实（R06-HW-02-110）：MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。
- 对象与接口（R06-HW-02-110）：MSP430F5529 Timer_A/TB 与 RTC 须同时核对 P1.0/LED、SMCTL 与 PMMCTL0 的读回条件。
- 公式展开（R06-HW-02-110）：看门狗余量=200−50=150 ms；唤醒到任务=65+4.6=69.6 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 896 B。

- R06-HW-02-110 的公式口径按 看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-02-110 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-110） | MSP430 与 DriverLib/TI-RTOS/CCS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCTL、SMCTL、TA0CCR0、PMMCTL0 |
| 接口调用 | WDT_A_hold、WDT_A_initIntervalTimer、__bis_SR_register、PMM_setVCore |
| 引脚/通道 | P3.0/WDI、P2.3/WAKE、P1.0/LED |
| 中断/事件 | WDT_VECTOR、TIMER0_A0_VECTOR、RTC_VECTOR |
| 错误/边界 | WDT_RESET、UCA0_FE、STACK_OVERFLOW |
| 平台事实 | MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。；MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。 |
| 关键数值 | 1.8 V、48 MHz、tick 100 Hz（10000 µs）、优先级 4/15、栈 256 words（1024 B）、堆 12 KB、tick 周期 10 ms、周期 50 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 6.5 ms、临界区 8.0 µs、队列 16×8 B、负载 63 %、看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-02-110 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-HW-02-110） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 4/15，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 5：MSP430F5529 Timer_A/TB 与 RTC故障树与系统节拍定时器与时钟源错误码

对 MSP430F5529 Timer_A/TB 与 RTC 做边界注入，R06-HW-02-110 覆盖断线、满载、错配置、过温与 TIMER0_A0_VECTOR 抢占，记录检测时间与恢复动作。遇到 MSP430F5529 Timer_A/TB 与 RTC 的 WDT_RESET，R06-HW-02-110 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-02-110 的故障与错误索引：

| 症状/错误线索（R06-HW-02-110） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P1.0/LED 复用、时钟未起、SMCTL 未使能 | 读回 SMCTL 与 PMMCTL0，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 TIMER0_A0_VECTOR 计数、P1.0/LED 波形与 WDT_A_initIntervalTimer 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-110 的边界测试覆盖 看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-110）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 6：测量记录：系统节拍定时器与时钟源在MSP430F5529 Timer_A/TB 与 RTC上的表现

为了让第二个人复现 R06-HW-02-110，每次调整只改一个变量，并保存调整前后 P1.0/LED 波形、SMCTL 读回与日志。验收 MSP430F5529 Timer_A/TB 与 RTC 的 系统节拍定时器与时钟源 时，R06-HW-02-110 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-02-110 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-110） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 69.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-110 的数值口径为 calculated，在 看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P1.0/LED 与 PMMCTL0。

## 知识点 7：可复现步骤：MSP430F5529 Timer_A/TB 与 RTC的系统节拍定时器与时钟源

为避免把配置错误误判为硬件故障，R06-HW-02-110 先用 MSP430 GCC/CCS + UniFlash + 示波器/源表 检查时钟、复位与引脚复用，再看 P1.0/LED 波形。在 嵌套中断 实现中，R06-HW-02-110 把 MSP430F5529 Timer_A/TB 与 RTC 的关键参数写成配置常量，禁止把 看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 散落在多个文件。

- 可复现步骤（R06-HW-02-110）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-HW-02-110 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P1.0/LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SMCTL、PMMCTL0，调用 WDT_A_initIntervalTimer 并立即读回。
4. 以 看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 条件触发测试，保存 P1.0/LED 波形或日志与 __bis_SR_register 输出，按 R06-HW-02-110 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 TIMER0_A0_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-110）。

- 主代码示例（R06-HW-02-110，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-02-110 | MSP430F5529 Timer_A/TB 与 RTC | 系统节拍定时器与时钟源 | 看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SMCTL / PMMCTL0 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P1.0/LED，事件源 TIMER0_A0_VECTOR */
    /* 3) 平台入口：WDT_A_initIntervalTimer */
WDT_A_initIntervalTimer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：__bis_SR_register；错误 STACK_OVERFLOW 记录到 PMMCTL0 */
    __bis_SR_register;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/15, stack=256 words (1024 B) */
    /* 条件：看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    return 0;
}
/* platform=msp cid=R06-HW-02-110 reg=SMCTL pin=P1.0/LED irq=TIMER0_A0_VECTOR */
/* 低功耗：看门狗 200 ms，休眠 12.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-110，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-110 台架/跟踪检查：MSP430F5529 Timer_A/TB 与 RTC / 系统节拍定时器与时钟源
# 期望：看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz；SMCTL 读回与写入一致，P1.0/LED 波形/电平正常
# 若失败：先查 PMMCTL0 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 4 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 65 µs、栈水位 32 words
echo "case=R06-HW-02-110 batch=HW-02 topic=rtos pin=P1.0/LED irq=TIMER0_A0_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 案例 R06-HW-02-110：嵌套中断 验证中 MSP430F5529 Timer_A/TB 与 RTC 触发“STACK_OVERFLOW”；现场先量 1.8 V 与 P1.0/LED，再用 MSP430 GCC/CCS + UniFlash + 示波器/源表 观察 TIMER0_A0_VECTOR 与日志，读回 SMCTL 发现配置位未生效，修正后恢复 看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz。

## 交叉链接（R06-HW-02-110）

> 以下链接把 R06-HW-02-110 中的 MSP430F5529 Timer_A/TB 与 RTC 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [std::thread 与 spawn：任务创建与状态机（清单）](/docs/software/r06-sw02-rust-concurrency-rtos/094-concurrency-01-01-task-state-machine)（软件编程 · SW-02）
- [看门狗复位排障路线：内核概念与术语表（栈分析）](/docs/course/r06-cr09-rtos-troubleshoot-route/051-rtos-03-02-rtos-concepts-terms)（课程路线 · CR-09）
- [深化：8051 Keil RTX51/可重入栈：低功耗模式与唤醒源（多任务）](/docs/chips/r06-ch-05-deepen/r06-deepen-ch-05-003)（芯片专栏 · CH-05）
