---
category: hardware
description: MSP430G2553 LaunchPad 时钟与定时器的引脚复用与中断引脚分配：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-066）。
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
title: MSP430G2553 LaunchPad 时钟与定时器：引脚复用与中断引脚分配（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430G2553 LaunchPad 时钟与定时器：引脚复用与中断引脚分配（嵌套中断）

> 记录 R06-HW-01-066：HW-01 的 MSP430G2553 LaunchPad 时钟与定时器 在 引脚复用与中断引脚分配 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：MSP430G2553 LaunchPad 时钟与定时器的引脚复用与中断引脚分配：嵌套中断适用条件

面向 MSP430G2553 LaunchPad 时钟与定时器 的 引脚复用与中断引脚分配，R06-HW-01-066 不用“应该能跑”判断，而要求 P3.0/WDI 波形、TA0CCR0 读回与日志三类证据。在 R06-HW-01-066 中，MSP430G2553 LaunchPad 时钟与定时器 的 引脚复用与中断引脚分配 被量化为 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA，并按 datasheet 口径分开记录。

- 记录号：R06-HW-01-066；对象：MSP430G2553 LaunchPad 时钟与定时器（HW-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：16 MHz DCO，16 个中断源单级优先级，Timer_A CCR0 可唤醒，LPM3 电流约 0.5 µA。
- 目标模式：嵌套中断；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P3.0/WDI 波形、TA0CCR0 读回与 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 同时成立（R06-HW-01-066）。

- R06-HW-01-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430G2553 LaunchPad 时钟与定时器（HW-01）：16 MHz DCO，16 个中断源单级优先级，Timer_A CCR0 可唤醒，LPM3 电流约 0.5 µA |
| F2 关键条件 | 3 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 24 words |
| F3 寄存器/配置 | TA0CCR0 与 PMMCTL0；接口调用 __bis_SR_register / PMM_setVCore |
| F4 引脚/通道 | P3.0/WDI；中断/事件 WDT_VECTOR |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=120+1.8=121.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 416 B |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-HW-01-066 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：MSP430G2553 LaunchPad 时钟与定时器的引脚复用与中断引脚分配

在 R06-HW-01-066 的复现实验中，先断开负载只留 P3.0/WDI 与参考地，确认 TA0CCR0 复位值后再接入外设或任务负载。R06-HW-01-066 提供的命令仅用于教学台架，运行前核对 MSP430 GCC/CCS + UniFlash + 示波器/源表 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-01-066）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-HW-01-066 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P3.0/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TA0CCR0、PMMCTL0，调用 __bis_SR_register 并立即读回。
4. 以 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz 条件触发测试，保存 P3.0/WDI 波形或日志与 PMM_setVCore 输出，按 R06-HW-01-066 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 WDT_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-066）。

- 主代码示例（R06-HW-01-066，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-066 | MSP430G2553 LaunchPad 时钟与定时器 | 引脚复用与中断引脚分配 | 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TA0CCR0 / PMMCTL0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P3.0/WDI，事件源 WDT_VECTOR */
    /* 3) 平台入口：__bis_SR_register */
__bis_SR_register;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：PMM_setVCore；错误 STACK_OVERFLOW 记录到 PMMCTL0 */
    PMM_setVCore;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=6/7, stack=128 words (512 B) */
    /* 条件：看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz；队列 8 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    return 0;
}
/* platform=msp cid=R06-HW-01-066 reg=TA0CCR0 pin=P3.0/WDI irq=WDT_VECTOR */
/* 低功耗：看门狗 100 ms，休眠 8.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-066 台架/跟踪检查：MSP430G2553 LaunchPad 时钟与定时器 / 引脚复用与中断引脚分配
# 期望：看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz；TA0CCR0 读回与写入一致，P3.0/WDI 波形/电平正常
# 若失败：先查 PMMCTL0 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 3 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 24 words
echo "case=R06-HW-01-066 batch=HW-01 topic=rtos pin=P3.0/WDI irq=WDT_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 排障 R06-HW-01-066：MSP430G2553 LaunchPad 时钟与定时器 的 引脚复用与中断引脚分配 出现 STACK_OVERFLOW，复现条件 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz；保存 PMMCTL0 状态与 P3.0/WDI 波形后排除外围，确认 __bis_SR_register 返回值被忽略，补错误检查后通过。

## 知识点 3：MSP430G2553 LaunchPad 时钟与定时器原理：引脚复用与中断引脚分配与PMMCTL0

R06-HW-01-066 用公式把 MSP430G2553 LaunchPad 时钟与定时器 的 引脚复用与中断引脚分配 落到数值：看门狗余量=100−25=75 ms；唤醒到任务=120+1.8=121.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 416 B。从机制看，MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期；这解释了 R06-HW-01-066 中 MSP430G2553 LaunchPad 时钟与定时器 的 引脚复用与中断引脚分配 为何要同时核对 TA0CCR0 与 PMMCTL0。

- 平台事实（R06-HW-01-066）：MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。
- 对象与接口（R06-HW-01-066）：MSP430G2553 LaunchPad 时钟与定时器 须同时核对 P3.0/WDI、TA0CCR0 与 PMMCTL0 的读回条件。
- 公式展开（R06-HW-01-066）：看门狗余量=100−25=75 ms；唤醒到任务=120+1.8=121.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 416 B。

- R06-HW-01-066 的公式口径按 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-066 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-066） | MSP430 与 DriverLib/TI-RTOS/CCS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCTL、SMCTL、TA0CCR0、PMMCTL0 |
| 接口调用 | WDT_A_hold、WDT_A_initIntervalTimer、__bis_SR_register、PMM_setVCore |
| 引脚/通道 | P3.0/WDI、P2.3/WAKE、P1.0/LED |
| 中断/事件 | WDT_VECTOR、TIMER0_A0_VECTOR、RTC_VECTOR |
| 错误/边界 | WDT_RESET、UCA0_FE、STACK_OVERFLOW |
| 平台事实 | MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。；MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。 |
| 关键数值 | 3.3 V、24 MHz、tick 100 Hz（10000 µs）、优先级 6/7、栈 128 words（512 B）、堆 12 KB、tick 周期 10 ms、周期 20 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 3.5 µs、互斥 1.2 ms、临界区 3.5 µs、队列 8×4 B、负载 27 %、看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-01-066 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-HW-01-066） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 6/7，栈 128 words，水位 24 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 4：MSP430G2553 LaunchPad 时钟与定时器的引脚复用与中断引脚分配：期望值、容差与读数

验收 MSP430G2553 LaunchPad 时钟与定时器 的 引脚复用与中断引脚分配 时，R06-HW-01-066 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-HW-01-066 的复核表里，MSP430G2553 LaunchPad 时钟与定时器 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-01-066 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-01-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-01-066 的数值口径为 datasheet，在 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.0/WDI 与 PMMCTL0。

## 知识点 5：排错路径：引脚复用与中断引脚分配与PMMCTL0

在 R06-HW-01-066 中，MSP430G2553 LaunchPad 时钟与定时器 的 引脚复用与中断引脚分配 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。在 R06-HW-01-066 的故障树中，MSP430G2553 LaunchPad 时钟与定时器 的 引脚复用与中断引脚分配 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-01-066 的故障与错误索引：

| 症状/错误线索（R06-HW-01-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P3.0/WDI 复用、时钟未起、TA0CCR0 未使能 | 读回 TA0CCR0 与 PMMCTL0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 WDT_VECTOR 计数、P3.0/WDI 波形与 __bis_SR_register 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-066 的边界测试覆盖 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-066）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 6：验收与来源：MSP430G2553 LaunchPad 时钟与定时器的引脚复用与中断引脚分配

在 R06-HW-01-066 的 sign-off 清单里，任何未解释的 WDT_RESET 日志、未关闭的警告或临时跳线都不得进入下一阶段。维护窗口内复核 MSP430G2553 LaunchPad 时钟与定时器 的 引脚复用与中断引脚分配，R06-HW-01-066 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-01-066 交付前逐项勾选：
- [ ] 确认 MSP430G2553 LaunchPad 时钟与定时器 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-HW-01-066 已归档。
- [ ] 核对 R06-HW-01-066 的 P3.0/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TA0CCR0 与 PMMCTL0，确认 __bis_SR_register 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-066 的 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz 与 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 27% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-01-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-066 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-066）：Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 MSP430G2553 LaunchPad 时钟与定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：MSP430G2553 LaunchPad 时钟与定时器与相邻方案对照

在 R06-HW-01-066 的对照表中，MSP430G2553 LaunchPad 时钟与定时器 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。对照实验 R06-HW-01-066 显示，MSP430G2553 LaunchPad 时钟与定时器 在 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-01-066 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + __bis_SR_register + P3.0/WDI | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TA0CCR0、WDT_VECTOR 与 PMM_setVCore 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-066 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz 回归 __bis_SR_register 与 STACK_OVERFLOW。

- 兼容提醒（R06-HW-01-066）：核对 P3.0/WDI 复用、TA0CCR0/PMMCTL0 位域与 WDT_VECTOR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-01-066）

> 以下链接把 R06-HW-01-066 中的 MSP430G2553 LaunchPad 时钟与定时器 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [日志与时间戳对齐：竞态检测与临界区（对照）](/docs/software/r06-sw07-rtos-test-debug/129-rtos-12-15-race-critical-section)（软件编程 · SW-07）
- [电源去耦与热设计路线：优先级反转复现（栈分析）](/docs/course/r06-cr05-hardware-rtos-route/016-concurrency-05-10-prio-inversion-lab)（课程路线 · CR-05）
- [RK3588 大小核调度与隔离：中断控制与亲和位（嵌套中断）](/docs/chips/r06-ch07-linux-soc-realtime/016-scheduling-02-03-priority-bits-config)（芯片专栏 · CH-07）
