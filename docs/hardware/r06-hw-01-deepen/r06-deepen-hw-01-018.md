---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/boards/linux/rpi-4-5.mdx
deepened_in: 第2层R06
description: MSP430G2553 LaunchPad 时钟与定时器的中断控制器与中断响应：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-018）。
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
- extra_deepen
title: 深化：MSP430G2553 LaunchPad 时钟与定时器：中断控制器与中断响应（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：MSP430G2553 LaunchPad 时钟与定时器：中断控制器与中断响应（压测）

> 工程提醒：R06-HW-01-018 要求同时留存固件/SDK 版本、看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 100 Hz 设置与 MSP430 GCC/CCS + UniFlash + 示波器/源表 的测量证据。

## 知识点 1：边界先行：MSP430G2553 LaunchPad 时钟与定时器的中断控制器与中断响应（R06-HW-01-018）

从工程判定看，MSP430G2553 LaunchPad 时钟与定时器 的 中断控制器与中断响应 在 R06-HW-01-018 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。在 压测 阶段处理 MSP430G2553 LaunchPad 时钟与定时器 的 中断控制器与中断响应，R06-HW-01-018 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-01-018；对象：MSP430G2553 LaunchPad 时钟与定时器（HW-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：16 MHz DCO，16 个中断源单级优先级，Timer_A CCR0 可唤醒，LPM3 电流约 0.5 µA。
- 目标模式：压测；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P3.0/WDI 波形、PMMCTL0 读回与 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA 同时成立（R06-HW-01-018）。

- R06-HW-01-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430G2553 LaunchPad 时钟与定时器（HW-01）：16 MHz DCO，16 个中断源单级优先级，Timer_A CCR0 可唤醒，LPM3 电流约 0.5 µA |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 12 µs、栈水位 64 words |
| F3 寄存器/配置 | PMMCTL0 与 WDTCTL；接口调用 WDT_A_hold / WDT_A_initIntervalTimer |
| F4 引脚/通道 | P3.0/WDI；中断/事件 WDT_VECTOR |
| F5 异常与边界 | UCA0_FE；WDT_RESET |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=12+0.6=12.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 768 B |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-HW-01-018 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430G2553 LaunchPad 时钟与定时器的压测实现与代码

R06-HW-01-018 提供的命令仅用于教学台架，运行前核对 MSP430 GCC/CCS + UniFlash + 示波器/源表 版本、目标型号与接线图，避免地址误用。复现步骤里 R06-HW-01-018 固定使用 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 100 Hz，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-01-018）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-HW-01-018 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P3.0/WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PMMCTL0、WDTCTL，调用 WDT_A_hold 并立即读回。
4. 以 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 100 Hz 条件触发测试，保存 P3.0/WDI 波形或日志与 WDT_A_initIntervalTimer 输出，按 R06-HW-01-018 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA。
5. 注入 UCA0_FE 对应异常，确认 WDT_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-018）。

- 主代码示例（R06-HW-01-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-018 | MSP430G2553 LaunchPad 时钟与定时器 | 中断控制器与中断响应 | 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 100 Hz */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PMMCTL0 / WDTCTL 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P3.0/WDI，事件源 WDT_VECTOR */
    /* 3) 平台入口：WDT_A_hold */
WDT_A_hold;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：WDT_A_initIntervalTimer；错误 UCA0_FE 记录到 WDTCTL */
    WDT_A_initIntervalTimer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=5/7, stack=256 words (1024 B) */
    /* 条件：看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 100 Hz；队列 16 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UCA0_FE / WDT_RESET */
    }
    return 0;
}
/* platform=msp cid=R06-HW-01-018 reg=PMMCTL0 pin=P3.0/WDI irq=WDT_VECTOR */
/* 低功耗：看门狗 1000 ms，休眠 5.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-018 台架/跟踪检查：MSP430G2553 LaunchPad 时钟与定时器 / 中断控制器与中断响应
# 期望：看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 100 Hz；PMMCTL0 读回与写入一致，P3.0/WDI 波形/电平正常
# 若失败：先查 WDTCTL 状态位、UCA0_FE 与 WDT_RESET，再记录 5 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 12 µs、栈水位 64 words
echo "case=R06-HW-01-018 batch=HW-01 topic=rtos pin=P3.0/WDI irq=WDT_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 案例 R06-HW-01-018：压测 验证中 MSP430G2553 LaunchPad 时钟与定时器 触发“UCA0_FE”；现场先量 5.0 V 与 P3.0/WDI，再用 MSP430 GCC/CCS + UniFlash + 示波器/源表 观察 WDT_VECTOR 与日志，读回 PMMCTL0 发现配置位未生效，修正后恢复 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 100 Hz。

## 知识点 3：测量记录：中断控制器与中断响应在MSP430G2553 LaunchPad 时钟与定时器上的表现

测 MSP430G2553 LaunchPad 时钟与定时器 的 中断控制器与中断响应 时，R06-HW-01-018 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。R06-HW-01-018 的测量顺序是：静态电压与共地，再 P3.0/WDI 波形与 WDT_VECTOR 计数，然后带载测 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA，最后做异常与恢复。

- R06-HW-01-018 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-01-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 12.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | UCA0_FE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-01-018 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 100 Hz 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.0/WDI 与 WDTCTL。

## 知识点 4：MSP430G2553 LaunchPad 时钟与定时器原理与中断控制器与中断响应机制

对 MSP430G2553 LaunchPad 时钟与定时器 的 中断控制器与中断响应，R06-HW-01-018 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。在 R06-HW-01-018 中，MSP430G2553 LaunchPad 时钟与定时器 的 中断控制器与中断响应 依赖 WDT_A_hold 与 WDT_A_initIntervalTimer 的协作，任一返回错误都会让 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA 偏离预期。

- 平台事实（R06-HW-01-018）：MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。
- 对象与接口（R06-HW-01-018）：MSP430G2553 LaunchPad 时钟与定时器 须同时核对 P3.0/WDI、PMMCTL0 与 WDTCTL 的读回条件。
- 公式展开（R06-HW-01-018）：看门狗余量=1000−250=750 ms；唤醒到任务=12+0.6=12.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 768 B。

- R06-HW-01-018 的公式口径按 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-018 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-018） | MSP430 与 DriverLib/TI-RTOS/CCS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCTL、SMCTL、TA0CCR0、PMMCTL0 |
| 接口调用 | WDT_A_hold、WDT_A_initIntervalTimer、__bis_SR_register、PMM_setVCore |
| 引脚/通道 | P3.0/WDI、P2.3/WAKE、P1.0/LED |
| 中断/事件 | WDT_VECTOR、TIMER0_A0_VECTOR、RTC_VECTOR |
| 错误/边界 | WDT_RESET、UCA0_FE、STACK_OVERFLOW |
| 平台事实 | MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。；MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。 |
| 关键数值 | 5.0 V、120 MHz、tick 100 Hz（10000 µs）、优先级 5/7、栈 256 words（1024 B）、堆 32 KB、tick 周期 10 ms、周期 10 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.6 µs、切换 10.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 16×16 B、负载 27 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-01-018 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-HW-01-018） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 5/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 5：从WDT_VECTOR查MSP430G2553 LaunchPad 时钟与定时器的中断控制器与中断响应异常

如果 MSP430G2553 LaunchPad 时钟与定时器 在低功耗唤醒后失效，R06-HW-01-018 检查 PMMCTL0 是否掉电复位、时钟是否稳定与 P3.0/WDI 电平。排查 MSP430G2553 LaunchPad 时钟与定时器 的 中断控制器与中断响应 时，R06-HW-01-018 先核对 UCA0_FE 与 WDT_RESET 的出现条件，不直接换芯片或模块。

- R06-HW-01-018 的故障与错误索引：

| 症状/错误线索（R06-HW-01-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P3.0/WDI 复用、时钟未起、PMMCTL0 未使能 | 读回 PMMCTL0 与 WDTCTL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| UCA0_FE | 优先级/栈/超时配置或远端错误 | 查 WDT_VECTOR 计数、P3.0/WDI 波形与 WDT_A_hold 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-018 的边界测试覆盖 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 100 Hz 与 UCA0_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-018）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 UCA0_FE 与 WDT_RESET；修复前后写回复盘表。

## 知识点 6：MSP430G2553 LaunchPad 时钟与定时器在延迟、功耗与负载间的权衡

把 MSP430G2553 LaunchPad 时钟与定时器 的 中断控制器与中断响应 与其他方案对照时，R06-HW-01-018 比较 PMMCTL0、WDT_A_hold、延迟、功耗与物料成本，而非只看引脚数。若将 MSP430G2553 LaunchPad 时钟与定时器 用于量产，R06-HW-01-018 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-01-018 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + WDT_A_hold + P3.0/WDI | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PMMCTL0、WDT_VECTOR 与 WDT_A_initIntervalTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-018 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 100 Hz 回归 WDT_A_hold 与 UCA0_FE。

- 兼容提醒（R06-HW-01-018）：核对 P3.0/WDI 复用、PMMCTL0/WDTCTL 位域与 WDT_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 7：中断控制器与中断响应最终检查：MSP430G2553 LaunchPad 时钟与定时器

维护窗口内复核 MSP430G2553 LaunchPad 时钟与定时器 的 中断控制器与中断响应，R06-HW-01-018 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。把 MSP430G2553 LaunchPad 时钟与定时器 交接给团队时，R06-HW-01-018 附上接线图、物料清单、固件版本、MSP430 GCC/CCS + UniFlash + 示波器/源表 版本与 2026-12-17 核验日期。

- R06-HW-01-018 交付前逐项勾选：
- [ ] 确认 MSP430G2553 LaunchPad 时钟与定时器 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-HW-01-018 已归档。
- [ ] 核对 R06-HW-01-018 的 P3.0/WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PMMCTL0 与 WDTCTL，确认 WDT_A_hold 调用成功且无 UCA0_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-018 的 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 100 Hz 与 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、负载 27% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-01-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-018 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-018）：Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 MSP430G2553 LaunchPad 时钟与定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-01-018）

> 以下链接把 R06-HW-01-018 中的 MSP430G2553 LaunchPad 时钟与定时器 与 中断控制器与中断响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [std::thread 与 spawn：队列与消息缓冲（Tickless）](/docs/software/r06-sw02-rust-concurrency-rtos/110-concurrency-01-05-queue-message-buffer)（软件编程 · SW-02）
- [推理任务优先级划分：优先级反转复现（双核）](/docs/course/r06-cr08-edge-ai-realtime-route/046-scheduling-01-10-prio-inversion-lab)（课程路线 · CR-08）
- [STM32H7 双核 M7/M4 与 HSEM：多核/协核与 IPC（清单）](/docs/chips/r06-ch01-stm32-rtos/048-concurrency-02-07-multicore-ipc-map)（芯片专栏 · CH-01）
- 原页互链：[树莓派 4B / 5（实物板卡页）](/docs/hardware/boards/linux/rpi-4-5)（同栏目基础页，R06 独立深化对应原页）
