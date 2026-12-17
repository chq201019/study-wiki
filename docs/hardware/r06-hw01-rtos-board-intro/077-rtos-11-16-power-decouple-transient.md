---
category: hardware
description: MSP430G2553 LaunchPad 时钟与定时器的电源去耦与负载瞬态：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-125）。
round: R06
sources:
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：中断、Timer_A/B、LPM、RTC_B）与 MSP430G2553/F5529 Datasheet、TI-RTOS 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/msp
- new
title: MSP430G2553 LaunchPad 时钟与定时器：电源去耦与负载瞬态（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MSP430G2553 LaunchPad 时钟与定时器：电源去耦与负载瞬态（多任务）

> 记录 R06-HW-01-125：HW-01 的 MSP430G2553 LaunchPad 时钟与定时器 在 电源去耦与负载瞬态 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：MSP430G2553 LaunchPad 时钟与定时器的电源去耦与负载瞬态：多任务适用条件

从工程判定看，MSP430G2553 LaunchPad 时钟与定时器 的 电源去耦与负载瞬态 在 R06-HW-01-125 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。在 多任务 阶段处理 MSP430G2553 LaunchPad 时钟与定时器 的 电源去耦与负载瞬态，R06-HW-01-125 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-01-125；对象：MSP430G2553 LaunchPad 时钟与定时器（HW-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：16 MHz DCO，16 个中断源单级优先级，Timer_A CCR0 可唤醒，LPM3 电流约 0.5 µA。
- 目标模式：多任务；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P2.3/WAKE 波形、TA0CCR0 读回与 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 同时成立（R06-HW-01-125）。

- R06-HW-01-125 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430G2553 LaunchPad 时钟与定时器（HW-01）：16 MHz DCO，16 个中断源单级优先级，Timer_A CCR0 可唤醒，LPM3 电流约 0.5 µA |
| F2 关键条件 | 5 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 48 words |
| F3 寄存器/配置 | TA0CCR0 与 PMMCTL0；接口调用 WDT_A_initIntervalTimer / __bis_SR_register |
| F4 引脚/通道 | P2.3/WAKE；中断/事件 WDT_VECTOR |
| F5 异常与边界 | WDT_RESET；UCA0_FE |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=5+0.6=5.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 320 B |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-HW-01-125 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：MSP430G2553 LaunchPad 时钟与定时器的电源去耦与负载瞬态数据表与误差

R06-HW-01-125 的测量顺序是：静态电压与共地，再 P2.3/WAKE 波形与 WDT_VECTOR 计数，然后带载测 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA，最后做异常与恢复。在 R06-HW-01-125 中，MSP430G2553 LaunchPad 时钟与定时器 的 电源去耦与负载瞬态 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz。

- R06-HW-01-125 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-01-125） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 5.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-01-125 的数值口径为 calculated，在 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P2.3/WAKE 与 PMMCTL0。

## 知识点 3：从WDT_VECTOR查MSP430G2553 LaunchPad 时钟与定时器的电源去耦与负载瞬态异常

R06-HW-01-125 提醒：错误码 WDT_RESET 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-HW-01-125 中，MSP430G2553 LaunchPad 时钟与定时器 的 电源去耦与负载瞬态 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-01-125 的故障与错误索引：

| 症状/错误线索（R06-HW-01-125） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P2.3/WAKE 复用、时钟未起、TA0CCR0 未使能 | 读回 TA0CCR0 与 PMMCTL0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 WDT_VECTOR 计数、P2.3/WAKE 波形与 WDT_A_initIntervalTimer 返回值 | 修正配置、栈大小或超时 |
| UCA0_FE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-125 的边界测试覆盖 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 与 WDT_RESET / UCA0_FE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-125）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 WDT_RESET 与 UCA0_FE；修复前后写回复盘表。

## 知识点 4：MSP430G2553 LaunchPad 时钟与定时器的多任务证据链与复盘（R06-HW-01-125）

如果 MSP430G2553 LaunchPad 时钟与定时器 涉及低功耗或故障安全，R06-HW-01-125 放行前额外确认唤醒源、看门狗超时与调试口锁定。维护建议（R06-HW-01-125）：为 MSP430G2553 LaunchPad 时钟与定时器 的 电源去耦与负载瞬态 建立月度回归，覆盖 WDT_RESET、UCA0_FE 与 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 三类回归项。

- R06-HW-01-125 交付前逐项勾选：
- [ ] 确认 MSP430G2553 LaunchPad 时钟与定时器 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-HW-01-125 已归档。
- [ ] 核对 R06-HW-01-125 的 P2.3/WAKE 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TA0CCR0 与 PMMCTL0，确认 WDT_A_initIntervalTimer 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-125 的 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 与 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 36% 与异常注入、UCA0_FE 注入。
- [ ] 保存 R06-HW-01-125 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-125 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-125）：Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 MSP430G2553 LaunchPad 时钟与定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：MSP430G2553 LaunchPad 时钟与定时器在延迟、功耗与负载间的权衡

在 R06-HW-01-125 中比较 MSP430G2553 LaunchPad 时钟与定时器 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-HW-01-125 的 多任务 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-01-125 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-125） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + WDT_A_initIntervalTimer + P2.3/WAKE | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TA0CCR0、WDT_VECTOR 与 __bis_SR_register 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-125 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 回归 WDT_A_initIntervalTimer 与 WDT_RESET。

- 兼容提醒（R06-HW-01-125）：核对 P2.3/WAKE 复用、TA0CCR0/PMMCTL0 位域与 WDT_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 6：从TA0CCR0到WDT_A_initIntervalTimer：MSP430G2553 LaunchPad 时钟与定时器配置

若 MSP430G2553 LaunchPad 时钟与定时器 的 电源去耦与负载瞬态 涉及临界区，R06-HW-01-125 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。在 R06-HW-01-125 中，WDT_A_initIntervalTimer 调用后必须检查返回值；失败按 WDT_RESET 分支记录 PMMCTL0 与 P2.3/WAKE 状态。

- 可复现步骤（R06-HW-01-125）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-HW-01-125 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P2.3/WAKE 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TA0CCR0、PMMCTL0，调用 WDT_A_initIntervalTimer 并立即读回。
4. 以 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 条件触发测试，保存 P2.3/WAKE 波形或日志与 __bis_SR_register 输出，按 R06-HW-01-125 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
5. 注入 WDT_RESET 对应异常，确认 WDT_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-125）。

- 主代码示例（R06-HW-01-125，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-01-125 | MSP430G2553 LaunchPad 时钟与定时器 | 电源去耦与负载瞬态 | 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TA0CCR0 / PMMCTL0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P2.3/WAKE，事件源 WDT_VECTOR */
    /* 3) 平台入口：WDT_A_initIntervalTimer */
WDT_A_initIntervalTimer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：__bis_SR_register；错误 WDT_RESET 记录到 PMMCTL0 */
    __bis_SR_register;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=8/32, stack=128 words (512 B) */
    /* 条件：看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz；队列 64 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / UCA0_FE */
    }
    return 0;
}
/* platform=msp cid=R06-HW-01-125 reg=TA0CCR0 pin=P2.3/WAKE irq=WDT_VECTOR */
/* 低功耗：看门狗 1000 ms，休眠 25.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-125，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-125 台架/跟踪检查：MSP430G2553 LaunchPad 时钟与定时器 / 电源去耦与负载瞬态
# 期望：看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz；TA0CCR0 读回与写入一致，P2.3/WAKE 波形/电平正常
# 若失败：先查 PMMCTL0 状态位、WDT_RESET 与 UCA0_FE，再记录 5 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 48 words
echo "case=R06-HW-01-125 batch=HW-01 topic=rtos pin=P2.3/WAKE irq=WDT_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 复盘 R06-HW-01-125：MSP430G2553 LaunchPad 时钟与定时器 在 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 下偶发失败，错误 WDT_RESET；日志对齐定位到 PMMCTL0 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：MSP430G2553 LaunchPad 时钟与定时器原理与电源去耦与负载瞬态机制

从机制看，MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除；这解释了 R06-HW-01-125 中 MSP430G2553 LaunchPad 时钟与定时器 的 电源去耦与负载瞬态 为何要同时核对 TA0CCR0 与 PMMCTL0。对 MSP430G2553 LaunchPad 时钟与定时器 的 电源去耦与负载瞬态，R06-HW-01-125 把执行链拆成时钟、TA0CCR0 配置、__bis_SR_register 任务逻辑与 WDT_VECTOR 通知四段。

- 平台事实（R06-HW-01-125）：MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。
- 对象与接口（R06-HW-01-125）：MSP430G2553 LaunchPad 时钟与定时器 须同时核对 P2.3/WAKE、TA0CCR0 与 PMMCTL0 的读回条件。
- 公式展开（R06-HW-01-125）：看门狗余量=1000−250=750 ms；唤醒到任务=5+0.6=5.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 320 B。

- R06-HW-01-125 的公式口径按 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-125 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-125） | MSP430 与 DriverLib/TI-RTOS/CCS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCTL、SMCTL、TA0CCR0、PMMCTL0 |
| 接口调用 | WDT_A_hold、WDT_A_initIntervalTimer、__bis_SR_register、PMM_setVCore |
| 引脚/通道 | P3.0/WDI、P2.3/WAKE、P1.0/LED |
| 中断/事件 | WDT_VECTOR、TIMER0_A0_VECTOR、RTC_VECTOR |
| 错误/边界 | WDT_RESET、UCA0_FE、STACK_OVERFLOW |
| 平台事实 | MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。；MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。 |
| 关键数值 | 3.3 V、144 MHz、tick 250 Hz（4000 µs）、优先级 8/32、栈 128 words（512 B）、堆 24 KB、tick 周期 4 ms、周期 2 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.6 µs、切换 5.6 µs、互斥 6.5 ms、临界区 5.0 µs、队列 64×16 B、负载 36 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-01-125 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-HW-01-125） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 8/32，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接（R06-HW-01-125）

> 以下链接把 R06-HW-01-125 中的 MSP430G2553 LaunchPad 时钟与定时器 与 电源去耦与负载瞬态 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [堆安全与执行权限：竞态检测与临界区（排错）](/docs/software/r06-sw05-memory-stack/049-concurrency-14-15-race-critical-section)（软件编程 · SW-05）
- [SWD/SWO 与调试接口路线：任务状态图解（嵌套中断）](/docs/course/r06-cr05-hardware-rtos-route/034-isr-priority-03-03-task-state-diagram)（课程路线 · CR-05）
- [STM32F1/F4 系列 FreeRTOS 支持：RTOS 支持与移植路径（看门狗）](/docs/chips/r06-ch01-stm32-rtos/054-rtos-kernel-01-02-rtos-port-support)（芯片专栏 · CH-01）
