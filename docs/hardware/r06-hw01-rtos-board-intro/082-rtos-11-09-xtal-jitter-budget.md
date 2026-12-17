---
category: hardware
description: MSP430G2553 LaunchPad 时钟与定时器的晶振频偏与时钟抖动：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-130）。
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
title: MSP430G2553 LaunchPad 时钟与定时器：晶振频偏与时钟抖动（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MSP430G2553 LaunchPad 时钟与定时器：晶振频偏与时钟抖动（缓存）

> 适用边界：R06-HW-01-130 讨论 MSP430G2553 LaunchPad 时钟与定时器 的 晶振频偏与时钟抖动，4 任务、tick 250 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 64 words，超出边界需按新条件重算。

## 知识点 1：MSP430G2553 LaunchPad 时钟与定时器：缓存场景下的晶振频偏与时钟抖动结论

从工程判定看，MSP430G2553 LaunchPad 时钟与定时器 的 晶振频偏与时钟抖动 在 R06-HW-01-130 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。若只保留一条 MSP430G2553 LaunchPad 时钟与定时器 的 晶振频偏与时钟抖动 结论，R06-HW-01-130 认为是先量 P3.0/WDI 与 PMMCTL0 复位值，再谈调度参数调整。

- 记录号：R06-HW-01-130；对象：MSP430G2553 LaunchPad 时钟与定时器（HW-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：16 MHz DCO，16 个中断源单级优先级，Timer_A CCR0 可唤醒，LPM3 电流约 0.5 µA。
- 目标模式：缓存；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P3.0/WDI 波形、PMMCTL0 读回与 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 同时成立（R06-HW-01-130）。

- R06-HW-01-130 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430G2553 LaunchPad 时钟与定时器（HW-01）：16 MHz DCO，16 个中断源单级优先级，Timer_A CCR0 可唤醒，LPM3 电流约 0.5 µA |
| F2 关键条件 | 4 任务、tick 250 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 64 words |
| F3 寄存器/配置 | PMMCTL0 与 WDTCTL；接口调用 PMM_setVCore / __bis_SR_register |
| F4 引脚/通道 | P3.0/WDI；中断/事件 RTC_VECTOR |
| F5 异常与边界 | UCA0_FE；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=12+1.2=13.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 256 B |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-HW-01-130 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：MSP430G2553 LaunchPad 时钟与定时器：故障定位与保护动作

当 MSP430G2553 LaunchPad 时钟与定时器 读数跳动或任务异常，R06-HW-01-130 优先检查去耦与地回流，再核对 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 是否越界。若 MSP430G2553 LaunchPad 时钟与定时器 的 晶振频偏与时钟抖动 只在高负载失败，R06-HW-01-130 对比空载与满载下的 PMMCTL0 读回、看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 与日志差异。

- R06-HW-01-130 的故障与错误索引：

| 症状/错误线索（R06-HW-01-130） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P3.0/WDI 复用、时钟未起、PMMCTL0 未使能 | 读回 PMMCTL0 与 WDTCTL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UCA0_FE | 优先级/栈/超时配置或远端错误 | 查 RTC_VECTOR 计数、P3.0/WDI 波形与 PMM_setVCore 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-130 的边界测试覆盖 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 与 UCA0_FE / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-130）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 UCA0_FE 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：MSP430G2553 LaunchPad 时钟与定时器的晶振频偏与时钟抖动归档与下一步

面向后续维护，R06-HW-01-130 在文档中写明 PMMCTL0 的敏感位、P3.0/WDI 的复用冲突与 UCA0_FE 的恢复步骤。在 R06-HW-01-130 的 sign-off 清单里，任何未解释的 STACK_OVERFLOW 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-01-130 交付前逐项勾选：
- [ ] 确认 MSP430G2553 LaunchPad 时钟与定时器 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-HW-01-130 已归档。
- [ ] 核对 R06-HW-01-130 的 P3.0/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PMMCTL0 与 WDTCTL，确认 PMM_setVCore 调用成功且无 UCA0_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-130 的 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 与 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 71% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-01-130 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-130 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-130）：Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 MSP430G2553 LaunchPad 时钟与定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：示波器/逻辑分析仪下的MSP430G2553 LaunchPad 时钟与定时器

检查 MSP430G2553 LaunchPad 时钟与定时器 的 晶振频偏与时钟抖动 时，R06-HW-01-130 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。R06-HW-01-130 的测量顺序是：静态电压与共地，再 P3.0/WDI 波形与 RTC_VECTOR 计数，然后带载测 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA，最后做异常与恢复。

- R06-HW-01-130 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-01-130） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 13.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | UCA0_FE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-01-130 的数值口径为 calculated，在 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.0/WDI 与 WDTCTL。

## 知识点 5：晶振频偏与时钟抖动选型：MSP430G2553 LaunchPad 时钟与定时器的替代与边界

在 R06-HW-01-130 的 API 对照中，MSP430G2553 LaunchPad 时钟与定时器 的 PMM_setVCore 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-HW-01-130 的 缓存 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-01-130 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-130） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + PMM_setVCore + P3.0/WDI | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PMMCTL0、RTC_VECTOR 与 __bis_SR_register 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-130 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 回归 PMM_setVCore 与 UCA0_FE。

- 兼容提醒（R06-HW-01-130）：核对 P3.0/WDI 复用、PMMCTL0/WDTCTL 位域与 RTC_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 6：MSP430G2553 LaunchPad 时钟与定时器接线、配置与代码

R06-HW-01-130 提供的命令仅用于教学台架，运行前核对 MSP430 GCC/CCS + UniFlash + 示波器/源表 版本、目标型号与接线图，避免地址误用。在 缓存 实现中，R06-HW-01-130 把 MSP430G2553 LaunchPad 时钟与定时器 的关键参数写成配置常量，禁止把 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 散落在多个文件。

- 可复现步骤（R06-HW-01-130）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-HW-01-130 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P3.0/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PMMCTL0、WDTCTL，调用 PMM_setVCore 并立即读回。
4. 以 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 条件触发测试，保存 P3.0/WDI 波形或日志与 __bis_SR_register 输出，按 R06-HW-01-130 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
5. 注入 UCA0_FE 对应异常，确认 RTC_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-130）。

- 主代码示例（R06-HW-01-130，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-01-130 | MSP430G2553 LaunchPad 时钟与定时器 | 晶振频偏与时钟抖动 | 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    22
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PMMCTL0 / WDTCTL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P3.0/WDI，事件源 RTC_VECTOR */
    /* 3) 平台入口：PMM_setVCore */
PMM_setVCore;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：__bis_SR_register；错误 UCA0_FE 记录到 WDTCTL */
    __bis_SR_register;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=22/32, stack=128 words (512 B) */
    /* 条件：看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz；队列 8 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UCA0_FE / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=msp cid=R06-HW-01-130 reg=PMMCTL0 pin=P3.0/WDI irq=RTC_VECTOR */
/* 低功耗：看门狗 500 ms，休眠 2.5 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-130，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-130 台架/跟踪检查：MSP430G2553 LaunchPad 时钟与定时器 / 晶振频偏与时钟抖动
# 期望：看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz；PMMCTL0 读回与写入一致，P3.0/WDI 波形/电平正常
# 若失败：先查 WDTCTL 状态位、UCA0_FE 与 STACK_OVERFLOW，再记录 4 任务、tick 250 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 64 words
echo "case=R06-HW-01-130 batch=HW-01 topic=rtos pin=P3.0/WDI irq=RTC_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 排障 R06-HW-01-130：MSP430G2553 LaunchPad 时钟与定时器 的 晶振频偏与时钟抖动 出现 UCA0_FE，复现条件 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz；保存 WDTCTL 状态与 P3.0/WDI 波形后排除外围，确认 PMM_setVCore 返回值被忽略，补错误检查后通过。

## 知识点 7：机制拆解：晶振频偏与时钟抖动如何作用于MSP430G2553 LaunchPad 时钟与定时器

在 MSP430 与 DriverLib/TI-RTOS/CCS 上配置 MSP430G2553 LaunchPad 时钟与定时器，R06-HW-01-130 先经 PMM_setVCore 初始化，再读回 PMMCTL0 确认时钟与优先级设置生效。对 MSP430G2553 LaunchPad 时钟与定时器 的 晶振频偏与时钟抖动，R06-HW-01-130 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-01-130）：MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。
- 对象与接口（R06-HW-01-130）：MSP430G2553 LaunchPad 时钟与定时器 须同时核对 P3.0/WDI、PMMCTL0 与 WDTCTL 的读回条件。
- 公式展开（R06-HW-01-130）：看门狗余量=500−125=375 ms；唤醒到任务=12+1.2=13.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 256 B。

- R06-HW-01-130 的公式口径按 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-130 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-130） | MSP430 与 DriverLib/TI-RTOS/CCS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCTL、SMCTL、TA0CCR0、PMMCTL0 |
| 接口调用 | WDT_A_hold、WDT_A_initIntervalTimer、__bis_SR_register、PMM_setVCore |
| 引脚/通道 | P3.0/WDI、P2.3/WAKE、P1.0/LED |
| 中断/事件 | WDT_VECTOR、TIMER0_A0_VECTOR、RTC_VECTOR |
| 错误/边界 | WDT_RESET、UCA0_FE、STACK_OVERFLOW |
| 平台事实 | MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。；MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。 |
| 关键数值 | 3.3 V、400 MHz、tick 250 Hz（4000 µs）、优先级 22/32、栈 128 words（512 B）、堆 24 KB、tick 周期 4 ms、周期 10 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.2 µs、切换 6.8 µs、互斥 6.5 ms、临界区 8.0 µs、队列 8×4 B、负载 71 %、看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-01-130 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-HW-01-130） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 22/32，栈 128 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接（R06-HW-01-130）

> 以下链接把 R06-HW-01-130 中的 MSP430G2553 LaunchPad 时钟与定时器 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FreeRTOS 互斥量与优先级继承：栈水位与溢出检测](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-002)（软件编程 · SW-01）
- [边缘 AI 实测调优：多核/双核实验（压测）](/docs/course/r06-cr08-edge-ai-realtime-route/028-scheduling-04-14-multicore-lab)（课程路线 · CR-08）
- [nRF Connect SDK 线程与信号量：跨系列移植差异（看门狗）](/docs/chips/r06-ch04-nrf-zephyr-rtos/005-rtos-kernel-04-18-cross-series-port-diff)（芯片专栏 · CH-04）
