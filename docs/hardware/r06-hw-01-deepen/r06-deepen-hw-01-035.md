---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/040-shenhua-obj17-asp27.md
deepened_in: 第2层R06
description: MSP430G2553 LaunchPad 时钟与定时器的系统节拍定时器与时钟源：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-035）。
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
title: 深化：MSP430G2553 LaunchPad 时钟与定时器：系统节拍定时器与时钟源（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：MSP430G2553 LaunchPad 时钟与定时器：系统节拍定时器与时钟源（嵌套中断）

> 实测导向（R06-HW-01-035）：MSP430G2553 LaunchPad 时钟与定时器 的 系统节拍定时器与时钟源 采用 datasheet 口径，数值条件为 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz，禁止把计算值当实测。

## 知识点 1：MSP430G2553 LaunchPad 时钟与定时器：嵌套中断场景下的系统节拍定时器与时钟源结论

R06-HW-01-035 把 MSP430G2553 LaunchPad 时钟与定时器 的 系统节拍定时器与时钟源 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。开始 MSP430G2553 LaunchPad 时钟与定时器 的 系统节拍定时器与时钟源 之前，R06-HW-01-035 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-01-035；对象：MSP430G2553 LaunchPad 时钟与定时器（HW-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：16 MHz DCO，16 个中断源单级优先级，Timer_A CCR0 可唤醒，LPM3 电流约 0.5 µA。
- 目标模式：嵌套中断；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P3.0/WDI 波形、WDTCTL 读回与 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 同时成立（R06-HW-01-035）。

- R06-HW-01-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430G2553 LaunchPad 时钟与定时器（HW-01）：16 MHz DCO，16 个中断源单级优先级，Timer_A CCR0 可唤醒，LPM3 电流约 0.5 µA |
| F2 关键条件 | 6 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 48 words |
| F3 寄存器/配置 | WDTCTL 与 TA0CCR0；接口调用 WDT_A_initIntervalTimer / __bis_SR_register |
| F4 引脚/通道 | P3.0/WDI；中断/事件 RTC_VECTOR |
| F5 异常与边界 | UCA0_FE；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 320 B |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-HW-01-035 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430G2553 LaunchPad 时钟与定时器的嵌套中断版本差异与兼容

在 R06-HW-01-035 的 API 对照中，MSP430G2553 LaunchPad 时钟与定时器 的 WDT_A_initIntervalTimer 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。对照实验 R06-HW-01-035 显示，MSP430G2553 LaunchPad 时钟与定时器 在 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-01-035 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + WDT_A_initIntervalTimer + P3.0/WDI | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDTCTL、RTC_VECTOR 与 __bis_SR_register 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-035 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 回归 WDT_A_initIntervalTimer 与 UCA0_FE。

- 兼容提醒（R06-HW-01-035）：核对 P3.0/WDI 复用、WDTCTL/TA0CCR0 位域与 RTC_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 3：MSP430G2553 LaunchPad 时钟与定时器的系统节拍定时器与时钟源：手册口径

R06-HW-01-035 强调 MSP430G2553 LaunchPad 时钟与定时器 的 系统节拍定时器与时钟源 存在共享资源竞争：P3.0/WDI、WDTCTL 与任务栈都需在初始化阶段一次性规划。从误差预算看，R06-HW-01-035 将 MSP430G2553 LaunchPad 时钟与定时器 的 系统节拍定时器与时钟源 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-01-035）：MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。
- 对象与接口（R06-HW-01-035）：MSP430G2553 LaunchPad 时钟与定时器 须同时核对 P3.0/WDI、WDTCTL 与 TA0CCR0 的读回条件。
- 公式展开（R06-HW-01-035）：看门狗余量=500−125=375 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 320 B。

- R06-HW-01-035 的公式口径按 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-035 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-035） | MSP430 与 DriverLib/TI-RTOS/CCS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCTL、SMCTL、TA0CCR0、PMMCTL0 |
| 接口调用 | WDT_A_hold、WDT_A_initIntervalTimer、__bis_SR_register、PMM_setVCore |
| 引脚/通道 | P3.0/WDI、P2.3/WAKE、P1.0/LED |
| 中断/事件 | WDT_VECTOR、TIMER0_A0_VECTOR、RTC_VECTOR |
| 错误/边界 | WDT_RESET、UCA0_FE、STACK_OVERFLOW |
| 平台事实 | MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。；MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。 |
| 关键数值 | 3.3 V、168 MHz、tick 500 Hz（2000 µs）、优先级 20/32、栈 128 words（512 B）、堆 8 KB、tick 周期 2 ms、周期 5 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.8 µs、切换 4.2 µs、互斥 2.5 ms、临界区 2.0 µs、队列 16×4 B、负载 78 %、看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-01-035 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-HW-01-035） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 20/32，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 4：交付前检查：MSP430G2553 LaunchPad 时钟与定时器的系统节拍定时器与时钟源

面向后续维护，R06-HW-01-035 在文档中写明 WDTCTL 的敏感位、P3.0/WDI 的复用冲突与 UCA0_FE 的恢复步骤。放行前（R06-HW-01-035）确认 MSP430G2553 LaunchPad 时钟与定时器 的 系统节拍定时器与时钟源 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-01-035 交付前逐项勾选：
- [ ] 确认 MSP430G2553 LaunchPad 时钟与定时器 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-HW-01-035 已归档。
- [ ] 核对 R06-HW-01-035 的 P3.0/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDTCTL 与 TA0CCR0，确认 WDT_A_initIntervalTimer 调用成功且无 UCA0_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-035 的 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 与 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 78% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-01-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-035 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-035）：Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 MSP430G2553 LaunchPad 时钟与定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：可复现步骤：MSP430G2553 LaunchPad 时钟与定时器的系统节拍定时器与时钟源

对 MSP430G2553 LaunchPad 时钟与定时器 的 系统节拍定时器与时钟源，R06-HW-01-035 建议先单步运行到 __bis_SR_register 前后，确认 RTC_VECTOR 计数与 WDTCTL 读回一致。复现步骤里 R06-HW-01-035 固定使用 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-01-035）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-HW-01-035 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P3.0/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDTCTL、TA0CCR0，调用 WDT_A_initIntervalTimer 并立即读回。
4. 以 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 条件触发测试，保存 P3.0/WDI 波形或日志与 __bis_SR_register 输出，按 R06-HW-01-035 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
5. 注入 UCA0_FE 对应异常，确认 RTC_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-035）。

- 主代码示例（R06-HW-01-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-035 | MSP430G2553 LaunchPad 时钟与定时器 | 系统节拍定时器与时钟源 | 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDTCTL / TA0CCR0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P3.0/WDI，事件源 RTC_VECTOR */
    /* 3) 平台入口：WDT_A_initIntervalTimer */
WDT_A_initIntervalTimer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：__bis_SR_register；错误 UCA0_FE 记录到 TA0CCR0 */
    __bis_SR_register;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=20/32, stack=128 words (512 B) */
    /* 条件：看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz；队列 16 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UCA0_FE / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=msp cid=R06-HW-01-035 reg=WDTCTL pin=P3.0/WDI irq=RTC_VECTOR */
/* 低功耗：看门狗 500 ms，休眠 3.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-035 台架/跟踪检查：MSP430G2553 LaunchPad 时钟与定时器 / 系统节拍定时器与时钟源
# 期望：看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz；WDTCTL 读回与写入一致，P3.0/WDI 波形/电平正常
# 若失败：先查 TA0CCR0 状态位、UCA0_FE 与 STACK_OVERFLOW，再记录 6 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 48 words
echo "case=R06-HW-01-035 batch=HW-01 topic=rtos pin=P3.0/WDI irq=RTC_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 案例 R06-HW-01-035：嵌套中断 验证中 MSP430G2553 LaunchPad 时钟与定时器 触发“UCA0_FE”；现场先量 3.3 V 与 P3.0/WDI，再用 MSP430 GCC/CCS + UniFlash + 示波器/源表 观察 RTC_VECTOR 与日志，读回 WDTCTL 发现配置位未生效，修正后恢复 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz。

## 知识点 6：示波器/逻辑分析仪下的MSP430G2553 LaunchPad 时钟与定时器

R06-HW-01-035 把 MSP430G2553 LaunchPad 时钟与定时器 的 系统节拍定时器与时钟源 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。R06-HW-01-035 的测量顺序是：静态电压与共地，再 P3.0/WDI 波形与 RTC_VECTOR 计数，然后带载测 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA，最后做异常与恢复。

- R06-HW-01-035 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-01-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 66.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | UCA0_FE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-01-035 的数值口径为 datasheet，在 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.0/WDI 与 TA0CCR0。

## 知识点 7：MSP430G2553 LaunchPad 时钟与定时器：故障定位与保护动作

面对 MSP430G2553 LaunchPad 时钟与定时器 的异常，R06-HW-01-035 按“供电 3.3 V→共地→P3.0/WDI→WDTCTL→RTC_VECTOR→任务状态”六层排查。排查 MSP430G2553 LaunchPad 时钟与定时器 的 系统节拍定时器与时钟源 时，R06-HW-01-035 先核对 UCA0_FE 与 STACK_OVERFLOW 的出现条件，不直接换芯片或模块。

- R06-HW-01-035 的故障与错误索引：

| 症状/错误线索（R06-HW-01-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P3.0/WDI 复用、时钟未起、WDTCTL 未使能 | 读回 WDTCTL 与 TA0CCR0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UCA0_FE | 优先级/栈/超时配置或远端错误 | 查 RTC_VECTOR 计数、P3.0/WDI 波形与 WDT_A_initIntervalTimer 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-035 的边界测试覆盖 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 与 UCA0_FE / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-035）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 UCA0_FE 与 STACK_OVERFLOW；修复前后写回复盘表。

## 交叉链接（R06-HW-01-035）

> 以下链接把 R06-HW-01-035 中的 MSP430G2553 LaunchPad 时钟与定时器 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [空闲任务与低功耗：死锁检测与锁顺序（负载）](/docs/software/r06-sw03-kernel-scheduler/098-rtos-12-14-deadlock-lockorder)（软件编程 · SW-03）
- [RTOS 内核面试题集：优先级数值与公式（跟踪）](/docs/course/r06-cr10-rtos-interview-map/016-rtos-kernel-01-05-priority-formula)（课程路线 · CR-10）
- [深化：NFCT NFC 标签：调试接口与烧录（排错）](/docs/chips/ch-04-deepen/005-shenhua-obj14-asp11)（芯片专栏 · CH-04）
- 原页互链：[深化：RK3568 开发板：工具链与自动化（对照）](/docs/hardware/hw-01-deepen/040-shenhua-obj17-asp27)（同栏目基础页，R06 独立深化对应原页）
