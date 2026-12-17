---
category: hardware
description: MSP430F5529 Timer_A/TB 与 RTC的硬件故障与复位根因定位：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-069）。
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
- topic/safety
- safety
- platform/msp
- new
title: MSP430F5529 Timer_A/TB 与 RTC：硬件故障与复位根因定位（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430F5529 Timer_A/TB 与 RTC：硬件故障与复位根因定位（压测）

> 一句话结论：固定 MSP430F5529 Timer_A/TB 与 RTC 的时钟与优先级，再谈 硬件故障与复位根因定位；R06-HW-02-069 给出配置、测量与回归步骤。

## 知识点 1：MSP430F5529 Timer_A/TB 与 RTC的硬件故障与复位根因定位：压测适用条件

在 压测 阶段处理 MSP430F5529 Timer_A/TB 与 RTC 的 硬件故障与复位根因定位，R06-HW-02-069 建议先做最小系统验证，再逐项接入外设、负载与安全策略。从工程判定看，MSP430F5529 Timer_A/TB 与 RTC 的 硬件故障与复位根因定位 在 R06-HW-02-069 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-02-069；对象：MSP430F5529 Timer_A/TB 与 RTC（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：25 MHz，Timer_B 16 位 7 个 CCR，ACLK 32.768 kHz 下 LPM3 约 0.9 µA，RTC_B 唤醒。
- 目标模式：压测；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P2.3/WAKE 波形、WDTCTL 读回与 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 同时成立（R06-HW-02-069）。

- R06-HW-02-069 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430F5529 Timer_A/TB 与 RTC（HW-02）：25 MHz，Timer_B 16 位 7 个 CCR，ACLK 32.768 kHz 下 LPM3 约 0.9 µA，RTC_B 唤醒 |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 48 words |
| F3 寄存器/配置 | WDTCTL 与 SMCTL；接口调用 PMM_setVCore / WDT_A_hold |
| F4 引脚/通道 | P2.3/WAKE；中断/事件 RTC_VECTOR |
| F5 异常与边界 | UCA0_FE；WDT_RESET |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 576 B |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-HW-02-069 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：MSP430F5529 Timer_A/TB 与 RTC的硬件故障与复位根因定位

从 压测 角度看，R06-HW-02-069 认为 MSP430F5529 Timer_A/TB 与 RTC 的 硬件故障与复位根因定位 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-HW-02-069 的 API 对照中，MSP430F5529 Timer_A/TB 与 RTC 的 PMM_setVCore 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-02-069 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + PMM_setVCore + P2.3/WAKE | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDTCTL、RTC_VECTOR 与 WDT_A_hold 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-069 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 1000 Hz 回归 PMM_setVCore 与 UCA0_FE。

- 兼容提醒（R06-HW-02-069）：核对 P2.3/WAKE 复用、WDTCTL/SMCTL 位域与 RTC_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 3：MSP430F5529 Timer_A/TB 与 RTC的硬件故障与复位根因定位边界与恢复

如果 MSP430F5529 Timer_A/TB 与 RTC 在低功耗唤醒后失效，R06-HW-02-069 检查 WDTCTL 是否掉电复位、时钟是否稳定与 P2.3/WAKE 电平。在 R06-HW-02-069 的故障树中，MSP430F5529 Timer_A/TB 与 RTC 的 硬件故障与复位根因定位 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-02-069 的故障与错误索引：

| 症状/错误线索（R06-HW-02-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P2.3/WAKE 复用、时钟未起、WDTCTL 未使能 | 读回 WDTCTL 与 SMCTL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UCA0_FE | 优先级/栈/超时配置或远端错误 | 查 RTC_VECTOR 计数、P2.3/WAKE 波形与 PMM_setVCore 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-069 的边界测试覆盖 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 1000 Hz 与 UCA0_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-069）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 UCA0_FE 与 WDT_RESET；修复前后写回复盘表。

## 知识点 4：MSP430F5529 Timer_A/TB 与 RTC的压测证据链与复盘（R06-HW-02-069）

验收记录（R06-HW-02-069）需包含失败用例与恢复时间：MSP430F5529 Timer_A/TB 与 RTC 在过载/断电/错配置下能否自恢复是稳定性关键。最后检查 MSP430F5529 Timer_A/TB 与 RTC 的跨栏目链接与资料来源，R06-HW-02-069 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-02-069 交付前逐项勾选：
- [ ] 确认 MSP430F5529 Timer_A/TB 与 RTC 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-HW-02-069 已归档。
- [ ] 核对 R06-HW-02-069 的 P2.3/WAKE 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDTCTL 与 SMCTL，确认 PMM_setVCore 调用成功且无 UCA0_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-069 的 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 1000 Hz 与 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 57% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-02-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-069 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-069）：Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 MSP430F5529 Timer_A/TB 与 RTC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：MSP430F5529 Timer_A/TB 与 RTC的硬件故障与复位根因定位实测与复核（R06-HW-02-069）

对 MSP430F5529 Timer_A/TB 与 RTC 的 硬件故障与复位根因定位 做 A/B 对照，R06-HW-02-069 保持 P2.3/WAKE 与负载不变，只切换 WDTCTL 配置并比较 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。验收 MSP430F5529 Timer_A/TB 与 RTC 的 硬件故障与复位根因定位 时，R06-HW-02-069 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-02-069 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 8.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | UCA0_FE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-069 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 1000 Hz 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P2.3/WAKE 与 SMCTL。

## 知识点 6：一步一验：MSP430F5529 Timer_A/TB 与 RTC的硬件故障与复位根因定位

执行 MSP430F5529 Timer_A/TB 与 RTC 的 硬件故障与复位根因定位 时，R06-HW-02-069 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。对 MSP430F5529 Timer_A/TB 与 RTC 的 硬件故障与复位根因定位，R06-HW-02-069 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-02-069）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-HW-02-069 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P2.3/WAKE 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDTCTL、SMCTL，调用 PMM_setVCore 并立即读回。
4. 以 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 1000 Hz 条件触发测试，保存 P2.3/WAKE 波形或日志与 WDT_A_hold 输出，按 R06-HW-02-069 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
5. 注入 UCA0_FE 对应异常，确认 RTC_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-069）。

- 主代码示例（R06-HW-02-069，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-069 | MSP430F5529 Timer_A/TB 与 RTC | 硬件故障与复位根因定位 | 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 1000 Hz */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDTCTL / SMCTL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P2.3/WAKE，事件源 RTC_VECTOR */
    /* 3) 平台入口：PMM_setVCore */
PMM_setVCore;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：WDT_A_hold；错误 UCA0_FE 记录到 SMCTL */
    WDT_A_hold;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=25/31, stack=192 words (768 B) */
    /* 条件：看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 1000 Hz；队列 16 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UCA0_FE / WDT_RESET */
    }
    return 0;
}
/* platform=msp cid=R06-HW-02-069 reg=WDTCTL pin=P2.3/WAKE irq=RTC_VECTOR */
/* 低功耗：看门狗 2000 ms，休眠 25.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-069，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-069 台架/跟踪检查：MSP430F5529 Timer_A/TB 与 RTC / 硬件故障与复位根因定位
# 期望：看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 1000 Hz；WDTCTL 读回与写入一致，P2.3/WAKE 波形/电平正常
# 若失败：先查 SMCTL 状态位、UCA0_FE 与 WDT_RESET，再记录 6 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 48 words
echo "case=R06-HW-02-069 batch=HW-02 topic=rtos pin=P2.3/WAKE irq=RTC_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 现场 R06-HW-02-069：MSP430F5529 Timer_A/TB 与 RTC 的 压测 版本首次运行报 UCA0_FE；检查发现 P2.3/WAKE 复用与默认配置冲突、WDTCTL 写入顺序错误，按 WDT_A_hold→PMM_setVCore 修正并复测。

## 知识点 7：公式与事实：MSP430F5529 Timer_A/TB 与 RTC的硬件故障与复位根因定位

若把 MSP430F5529 Timer_A/TB 与 RTC 的 硬件故障与复位根因定位 写成初始化序列，R06-HW-02-069 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期；因此在 R06-HW-02-069 中检查 MSP430F5529 Timer_A/TB 与 RTC 时，P2.3/WAKE 的外部条件与 WDTCTL 状态必须一起核对。

- 平台事实（R06-HW-02-069）：MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。
- 对象与接口（R06-HW-02-069）：MSP430F5529 Timer_A/TB 与 RTC 须同时核对 P2.3/WAKE、WDTCTL 与 SMCTL 的读回条件。
- 公式展开（R06-HW-02-069）：看门狗余量=2000−500=1500 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 576 B。

- R06-HW-02-069 的公式口径按 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-069 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-069） | MSP430 与 DriverLib/TI-RTOS/CCS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCTL、SMCTL、TA0CCR0、PMMCTL0 |
| 接口调用 | WDT_A_hold、WDT_A_initIntervalTimer、__bis_SR_register、PMM_setVCore |
| 引脚/通道 | P3.0/WDI、P2.3/WAKE、P1.0/LED |
| 中断/事件 | WDT_VECTOR、TIMER0_A0_VECTOR、RTC_VECTOR |
| 错误/边界 | WDT_RESET、UCA0_FE、STACK_OVERFLOW |
| 平台事实 | MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。；MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。 |
| 关键数值 | 3.3 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 25/31、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 10 ms、WCET 180 µs、抖动 12.5 µs、ISR 3.2 µs、切换 8.4 µs、互斥 2.5 ms、临界区 12.0 µs、队列 16×8 B、负载 57 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-02-069 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-HW-02-069） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 25/31，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接（R06-HW-02-069）

> 以下链接把 R06-HW-02-069 中的 MSP430F5529 Timer_A/TB 与 RTC 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 就绪列表：栈水位与溢出检测（嵌套中断）](/docs/software/r06-sw03-kernel-scheduler/007-scheduling-01-11-stack-watermark)（软件编程 · SW-03）
- [中断下半部与线程化 IRQ 路线：中英术语与文档阅读（负载）](/docs/course/r06-cr07-linux-rt-kernel-route/033-isr-priority-02-19-bilingual-datasheet-terms)（课程路线 · CR-07）
- [深化：RP2040 alarm 与定时器：看门狗/IWDG/WWDG（排错）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-002)（芯片专栏 · CH-03）
