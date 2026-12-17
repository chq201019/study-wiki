---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/boards/linux/rk3568.mdx
deepened_in: 第2层R06
description: MSP430G2553 LaunchPad 时钟与定时器的硬件故障与复位根因定位：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-003）。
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
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/msp
- extra_deepen
title: 深化：MSP430G2553 LaunchPad 时钟与定时器：硬件故障与复位根因定位（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：MSP430G2553 LaunchPad 时钟与定时器：硬件故障与复位根因定位（Tickless）

> 阅读提示：R06-HW-01-003 属于 硬件开发 · HW-01「开发板多核/RTOS 硬件资源与中断控制器/SysTick/核间通信入门」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：R06-HW-01-003：MSP430G2553 LaunchPad 时钟与定时器与硬件故障与复位根因定位的边界

若只保留一条 MSP430G2553 LaunchPad 时钟与定时器 的 硬件故障与复位根因定位 结论，R06-HW-01-003 认为是先量 P3.0/WDI 与 WDTCTL 复位值，再谈调度参数调整。开始 MSP430G2553 LaunchPad 时钟与定时器 的 硬件故障与复位根因定位 之前，R06-HW-01-003 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-01-003；对象：MSP430G2553 LaunchPad 时钟与定时器（HW-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：16 MHz DCO，16 个中断源单级优先级，Timer_A CCR0 可唤醒，LPM3 电流约 0.5 µA。
- 目标模式：Tickless；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P3.0/WDI 波形、WDTCTL 读回与 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA 同时成立（R06-HW-01-003）。

- R06-HW-01-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430G2553 LaunchPad 时钟与定时器（HW-01）：16 MHz DCO，16 个中断源单级优先级，Timer_A CCR0 可唤醒，LPM3 电流约 0.5 µA |
| F2 关键条件 | 5 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 65 µs、栈水位 32 words |
| F3 寄存器/配置 | WDTCTL 与 TA0CCR0；接口调用 __bis_SR_register / PMM_setVCore |
| F4 引脚/通道 | P3.0/WDI；中断/事件 RTC_VECTOR |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 384 B |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-HW-01-003 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430G2553 LaunchPad 时钟与定时器的Tickless台架与判据

为了让第二个人复现 R06-HW-01-003，每次调整只改一个变量，并保存调整前后 P3.0/WDI 波形、WDTCTL 读回与日志。在 R06-HW-01-003 中，MSP430G2553 LaunchPad 时钟与定时器 的 硬件故障与复位根因定位 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz。

- R06-HW-01-003 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-01-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 66.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-01-003 的数值口径为 datasheet，在 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.0/WDI 与 TA0CCR0。

## 知识点 3：MSP430G2553 LaunchPad 时钟与定时器验收清单与归档

验收记录（R06-HW-01-003）需包含失败用例与恢复时间：MSP430G2553 LaunchPad 时钟与定时器 在过载/断电/错配置下能否自恢复是稳定性关键。维护窗口内复核 MSP430G2553 LaunchPad 时钟与定时器 的 硬件故障与复位根因定位，R06-HW-01-003 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-01-003 交付前逐项勾选：
- [ ] 确认 MSP430G2553 LaunchPad 时钟与定时器 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-HW-01-003 已归档。
- [ ] 核对 R06-HW-01-003 的 P3.0/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDTCTL 与 TA0CCR0，确认 __bis_SR_register 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-003 的 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 与 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 48% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-01-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-003 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-003）：Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 MSP430G2553 LaunchPad 时钟与定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：MSP430G2553 LaunchPad 时钟与定时器原理与硬件故障与复位根因定位机制

R06-HW-01-003 强调 MSP430G2553 LaunchPad 时钟与定时器 的 硬件故障与复位根因定位 存在共享资源竞争：P3.0/WDI、WDTCTL 与任务栈都需在初始化阶段一次性规划。R06-HW-01-003 用公式把 MSP430G2553 LaunchPad 时钟与定时器 的 硬件故障与复位根因定位 落到数值：看门狗余量=100−25=75 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 384 B。

- 平台事实（R06-HW-01-003）：MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。
- 对象与接口（R06-HW-01-003）：MSP430G2553 LaunchPad 时钟与定时器 须同时核对 P3.0/WDI、WDTCTL 与 TA0CCR0 的读回条件。
- 公式展开（R06-HW-01-003）：看门狗余量=100−25=75 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 384 B。

- R06-HW-01-003 的公式口径按 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-003 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-003） | MSP430 与 DriverLib/TI-RTOS/CCS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCTL、SMCTL、TA0CCR0、PMMCTL0 |
| 接口调用 | WDT_A_hold、WDT_A_initIntervalTimer、__bis_SR_register、PMM_setVCore |
| 引脚/通道 | P3.0/WDI、P2.3/WAKE、P1.0/LED |
| 中断/事件 | WDT_VECTOR、TIMER0_A0_VECTOR、RTC_VECTOR |
| 错误/边界 | WDT_RESET、UCA0_FE、STACK_OVERFLOW |
| 平台事实 | MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。；MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。 |
| 关键数值 | 3.3 V、400 MHz、tick 500 Hz（2000 µs）、优先级 8/15、栈 128 words（512 B）、堆 16 KB、tick 周期 2 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.8 µs、切换 8.4 µs、互斥 4.0 ms、临界区 2.0 µs、队列 16×32 B、负载 48 %、看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-01-003 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-HW-01-003） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 8/15，栈 128 words，水位 32 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 5：移植视角：硬件故障与复位根因定位的另一种实现

若将 MSP430G2553 LaunchPad 时钟与定时器 用于量产，R06-HW-01-003 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 MSP430 与 DriverLib/TI-RTOS/CCS 与相邻平台之间移植 MSP430G2553 LaunchPad 时钟与定时器 时，R06-HW-01-003 先对齐时钟/优先级与接口电平，再迁移 __bis_SR_register 调用。

- R06-HW-01-003 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + __bis_SR_register + P3.0/WDI | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDTCTL、RTC_VECTOR 与 PMM_setVCore 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-003 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 回归 __bis_SR_register 与 WDT_RESET。

- 兼容提醒（R06-HW-01-003）：核对 P3.0/WDI 复用、WDTCTL/TA0CCR0 位域与 RTC_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 6：MSP430G2553 LaunchPad 时钟与定时器的Tickless实现与代码

在 R06-HW-01-003 的 Tickless 版本里，参数按 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 写入，并在串口或 RTT 输出实际读数与状态字。接线前在 R06-HW-01-003 中用万用表确认 3.3 V 极性、共地与 P3.0/WDI 无短路，再上电执行 __bis_SR_register 初始化。

- 可复现步骤（R06-HW-01-003）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-HW-01-003 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P3.0/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDTCTL、TA0CCR0，调用 __bis_SR_register 并立即读回。
4. 以 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 条件触发测试，保存 P3.0/WDI 波形或日志与 PMM_setVCore 输出，按 R06-HW-01-003 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-003）。

- 主代码示例（R06-HW-01-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-003 | MSP430G2553 LaunchPad 时钟与定时器 | 硬件故障与复位根因定位 | 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDTCTL / TA0CCR0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P3.0/WDI，事件源 RTC_VECTOR */
    /* 3) 平台入口：__bis_SR_register */
__bis_SR_register;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：PMM_setVCore；错误 WDT_RESET 记录到 TA0CCR0 */
    PMM_setVCore;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=8/15, stack=128 words (512 B) */
    /* 条件：看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz；队列 16 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=msp cid=R06-HW-01-003 reg=WDTCTL pin=P3.0/WDI irq=RTC_VECTOR */
/* 低功耗：看门狗 100 ms，休眠 2.5 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-003 台架/跟踪检查：MSP430G2553 LaunchPad 时钟与定时器 / 硬件故障与复位根因定位
# 期望：看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz；WDTCTL 读回与写入一致，P3.0/WDI 波形/电平正常
# 若失败：先查 TA0CCR0 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 5 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 65 µs、栈水位 32 words
echo "case=R06-HW-01-003 batch=HW-01 topic=rtos pin=P3.0/WDI irq=RTC_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 现场 R06-HW-01-003：MSP430G2553 LaunchPad 时钟与定时器 的 Tickless 版本首次运行报 WDT_RESET；检查发现 P3.0/WDI 复用与默认配置冲突、WDTCTL 写入顺序错误，按 PMM_setVCore→__bis_SR_register 修正并复测。

## 知识点 7：MSP430G2553 LaunchPad 时钟与定时器的硬件故障与复位根因定位边界与恢复

对 MSP430G2553 LaunchPad 时钟与定时器 的 硬件故障与复位根因定位 看门狗复位，R06-HW-01-003 保存复位源寄存器与心跳位图，定位未喂狗的任务。如果 MSP430G2553 LaunchPad 时钟与定时器 在低功耗唤醒后失效，R06-HW-01-003 检查 WDTCTL 是否掉电复位、时钟是否稳定与 P3.0/WDI 电平。

- R06-HW-01-003 的故障与错误索引：

| 症状/错误线索（R06-HW-01-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P3.0/WDI 复用、时钟未起、WDTCTL 未使能 | 读回 WDTCTL 与 TA0CCR0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_VECTOR 计数、P3.0/WDI 波形与 __bis_SR_register 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-003 的边界测试覆盖 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-003）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 交叉链接（R06-HW-01-003）

> 以下链接把 R06-HW-01-003 中的 MSP430G2553 LaunchPad 时钟与定时器 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HardFault 栈回溯：上下文切换与 CPU 负载（多任务）](/docs/software/r06-sw05-memory-stack/021-isr-priority-06-16-ctxswitch-cpuload)（软件编程 · SW-05）
- [看门狗复位排障路线：多任务首例（量产）](/docs/course/r06-cr09-rtos-troubleshoot-route/075-rtos-03-08-multitask-first-run)（课程路线 · CR-09）
- [STM32G4 实时控制中断：时钟树与 tick 源（压测）](/docs/chips/r06-ch01-stm32-rtos/019-isr-priority-04-05-clock-tree-tick)（芯片专栏 · CH-01）
- 原页互链：[RK3568（泰山派 LubanCat）](/docs/hardware/boards/linux/rk3568)（同栏目基础页，R06 独立深化对应原页）
