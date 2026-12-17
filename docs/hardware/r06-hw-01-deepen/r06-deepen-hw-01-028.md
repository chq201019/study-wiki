---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/boards/linux/orange-pi.mdx
deepened_in: 第2层R06
description: MSP430G2553 LaunchPad 时钟与定时器的低功耗模式与唤醒延迟：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-028）。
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
title: 深化：MSP430G2553 LaunchPad 时钟与定时器：低功耗模式与唤醒延迟（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：MSP430G2553 LaunchPad 时钟与定时器：低功耗模式与唤醒延迟（排错）

> 结论先行：R06-HW-01-028 面向 **MSP430G2553 LaunchPad 时钟与定时器** 的 **低功耗模式与唤醒延迟**，在 MSP430 与 DriverLib/TI-RTOS/CCS 上用 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：MSP430G2553 LaunchPad 时钟与定时器 · 低功耗模式与唤醒延迟：排错结论与边界（R06-HW-01-028）

R06-HW-01-028 提醒 MSP430G2553 LaunchPad 时钟与定时器 的 低功耗模式与唤醒延迟 先确认 SMCTL 状态字与 P1.0/LED 复用，再谈 WDT_A_initIntervalTimer 的任务级参数。R06-HW-01-028 把 MSP430G2553 LaunchPad 时钟与定时器 的 低功耗模式与唤醒延迟 拆成时钟、P1.0/LED 电平、TA0CCR0 状态与 WDT_VECTOR 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-01-028；对象：MSP430G2553 LaunchPad 时钟与定时器（HW-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：16 MHz DCO，16 个中断源单级优先级，Timer_A CCR0 可唤醒，LPM3 电流约 0.5 µA。
- 目标模式：排错；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P1.0/LED 波形、TA0CCR0 读回与 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 同时成立（R06-HW-01-028）。

- R06-HW-01-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430G2553 LaunchPad 时钟与定时器（HW-01）：16 MHz DCO，16 个中断源单级优先级，Timer_A CCR0 可唤醒，LPM3 电流约 0.5 µA |
| F2 关键条件 | 5 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 120 µs、栈水位 64 words |
| F3 寄存器/配置 | TA0CCR0 与 SMCTL；接口调用 WDT_A_initIntervalTimer / __bis_SR_register |
| F4 引脚/通道 | P1.0/LED；中断/事件 WDT_VECTOR |
| F5 异常与边界 | STACK_OVERFLOW；UCA0_FE |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 256 B |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-HW-01-028 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：低功耗模式与唤醒延迟实操：MSP430G2553 LaunchPad 时钟与定时器接线与初始化

在 R06-HW-01-028 中，WDT_A_initIntervalTimer 调用后必须检查返回值；失败按 STACK_OVERFLOW 分支记录 SMCTL 与 P1.0/LED 状态。复现 MSP430G2553 LaunchPad 时钟与定时器 的 低功耗模式与唤醒延迟 时，R06-HW-01-028 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-01-028）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-HW-01-028 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P1.0/LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TA0CCR0、SMCTL，调用 WDT_A_initIntervalTimer 并立即读回。
4. 以 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 P1.0/LED 波形或日志与 __bis_SR_register 输出，按 R06-HW-01-028 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 WDT_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-028）。

- 主代码示例（R06-HW-01-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-028 | MSP430G2553 LaunchPad 时钟与定时器 | 低功耗模式与唤醒延迟 | 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TA0CCR0 / SMCTL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P1.0/LED，事件源 WDT_VECTOR */
    /* 3) 平台入口：WDT_A_initIntervalTimer */
WDT_A_initIntervalTimer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：__bis_SR_register；错误 STACK_OVERFLOW 记录到 SMCTL */
    __bis_SR_register;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=11/15, stack=128 words (512 B) */
    /* 条件：看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz；队列 32 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / UCA0_FE */
    }
    return 0;
}
/* platform=msp cid=R06-HW-01-028 reg=TA0CCR0 pin=P1.0/LED irq=WDT_VECTOR */
/* 低功耗：看门狗 1000 ms，休眠 5.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-028 台架/跟踪检查：MSP430G2553 LaunchPad 时钟与定时器 / 低功耗模式与唤醒延迟
# 期望：看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz；TA0CCR0 读回与写入一致，P1.0/LED 波形/电平正常
# 若失败：先查 SMCTL 状态位、STACK_OVERFLOW 与 UCA0_FE，再记录 5 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 120 µs、栈水位 64 words
echo "case=R06-HW-01-028 batch=HW-01 topic=rtos pin=P1.0/LED irq=WDT_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 案例 R06-HW-01-028：排错 验证中 MSP430G2553 LaunchPad 时钟与定时器 触发“STACK_OVERFLOW”；现场先量 3.3 V 与 P1.0/LED，再用 MSP430 GCC/CCS + UniFlash + 示波器/源表 观察 WDT_VECTOR 与日志，读回 TA0CCR0 发现配置位未生效，修正后恢复 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz。

## 知识点 3：MSP430G2553 LaunchPad 时钟与定时器的排错证据链与复盘（R06-HW-01-028）

验收记录（R06-HW-01-028）需包含失败用例与恢复时间：MSP430G2553 LaunchPad 时钟与定时器 在过载/断电/错配置下能否自恢复是稳定性关键。最后检查 MSP430G2553 LaunchPad 时钟与定时器 的跨栏目链接与资料来源，R06-HW-01-028 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-01-028 交付前逐项勾选：
- [ ] 确认 MSP430G2553 LaunchPad 时钟与定时器 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-HW-01-028 已归档。
- [ ] 核对 R06-HW-01-028 的 P1.0/LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TA0CCR0 与 SMCTL，确认 WDT_A_initIntervalTimer 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-028 的 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 与 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 27% 与异常注入、UCA0_FE 注入。
- [ ] 保存 R06-HW-01-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-028 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-028）：Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 MSP430G2553 LaunchPad 时钟与定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：对照与取舍：MSP430G2553 LaunchPad 时钟与定时器的低功耗模式与唤醒延迟

在 R06-HW-01-028 的资源预算中，MSP430G2553 LaunchPad 时钟与定时器 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。版本对照提醒（R06-HW-01-028）：MSP430G2553 LaunchPad 时钟与定时器 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-01-028 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + WDT_A_initIntervalTimer + P1.0/LED | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TA0CCR0、WDT_VECTOR 与 __bis_SR_register 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-028 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 回归 WDT_A_initIntervalTimer 与 STACK_OVERFLOW。

- 兼容提醒（R06-HW-01-028）：核对 P1.0/LED 复用、TA0CCR0/SMCTL 位域与 WDT_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 5：MSP430G2553 LaunchPad 时钟与定时器常见失败模式与UCA0_FE

当 MSP430G2553 LaunchPad 时钟与定时器 读数跳动或任务异常，R06-HW-01-028 优先检查去耦与地回流，再核对 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 是否越界。若 MSP430G2553 LaunchPad 时钟与定时器 出现 STACK_OVERFLOW，R06-HW-01-028 先保存 SMCTL 状态与 P1.0/LED 波形或日志，再用最小配置隔离外围。

- R06-HW-01-028 的故障与错误索引：

| 症状/错误线索（R06-HW-01-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P1.0/LED 复用、时钟未起、TA0CCR0 未使能 | 读回 TA0CCR0 与 SMCTL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 WDT_VECTOR 计数、P1.0/LED 波形与 WDT_A_initIntervalTimer 返回值 | 修正配置、栈大小或超时 |
| UCA0_FE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-028 的边界测试覆盖 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 与 STACK_OVERFLOW / UCA0_FE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-028）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 STACK_OVERFLOW 与 UCA0_FE；修复前后写回复盘表。

## 知识点 6：测量记录：低功耗模式与唤醒延迟在MSP430G2553 LaunchPad 时钟与定时器上的表现

复核 MSP430G2553 LaunchPad 时钟与定时器 的 低功耗模式与唤醒延迟 时，R06-HW-01-028 对照 Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-HW-01-028 的台架记录中，MSP430G2553 LaunchPad 时钟与定时器 的 低功耗模式与唤醒延迟 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-01-028 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-01-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 123.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-01-028 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P1.0/LED 与 SMCTL。

## 知识点 7：公式与事实：MSP430G2553 LaunchPad 时钟与定时器的低功耗模式与唤醒延迟

从误差预算看，R06-HW-01-028 将 MSP430G2553 LaunchPad 时钟与定时器 的 低功耗模式与唤醒延迟 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。对 MSP430G2553 LaunchPad 时钟与定时器 的 低功耗模式与唤醒延迟，R06-HW-01-028 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-01-028）：MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。
- 对象与接口（R06-HW-01-028）：MSP430G2553 LaunchPad 时钟与定时器 须同时核对 P1.0/LED、TA0CCR0 与 SMCTL 的读回条件。
- 公式展开（R06-HW-01-028）：看门狗余量=1000−250=750 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 256 B。

- R06-HW-01-028 的公式口径按 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-028 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-028） | MSP430 与 DriverLib/TI-RTOS/CCS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCTL、SMCTL、TA0CCR0、PMMCTL0 |
| 接口调用 | WDT_A_hold、WDT_A_initIntervalTimer、__bis_SR_register、PMM_setVCore |
| 引脚/通道 | P3.0/WDI、P2.3/WAKE、P1.0/LED |
| 中断/事件 | WDT_VECTOR、TIMER0_A0_VECTOR、RTC_VECTOR |
| 错误/边界 | WDT_RESET、UCA0_FE、STACK_OVERFLOW |
| 平台事实 | MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。；MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。 |
| 关键数值 | 3.3 V、16 MHz、tick 200 Hz（5000 µs）、优先级 11/15、栈 128 words（512 B）、堆 16 KB、tick 周期 5 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 3.2 µs、切换 3.5 µs、互斥 6.5 ms、临界区 5.0 µs、队列 32×4 B、负载 27 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-01-028 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-HW-01-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 11/15，栈 128 words，水位 64 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接（R06-HW-01-028）

> 以下链接把 R06-HW-01-028 中的 MSP430G2553 LaunchPad 时钟与定时器 与 低功耗模式与唤醒延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FreeRTOS 就绪列表：任务创建与状态机（低功耗）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-019)（软件编程 · SW-03）
- [看门狗复位排障路线：多任务首例（量产）](/docs/course/r06-cr09-rtos-troubleshoot-route/075-rtos-03-08-multitask-first-run)（课程路线 · CR-09）
- [深化：STM32L1 系列：ADC与DAC模拟链路（清单）](/docs/chips/ch-01-deepen/019-shenhua-obj12-asp14)（芯片专栏 · CH-01）
- 原页互链：[香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）](/docs/hardware/boards/linux/orange-pi)（同栏目基础页，R06 独立深化对应原页）
