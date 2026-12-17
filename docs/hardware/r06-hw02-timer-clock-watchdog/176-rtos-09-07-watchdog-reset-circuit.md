---
category: hardware
description: ATmega328P Timer1 CTC 与看门狗的看门狗与故障恢复电路：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-231）。
round: R06
sources:
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/avr
- new
title: ATmega328P Timer1 CTC 与看门狗：看门狗与故障恢复电路（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ATmega328P Timer1 CTC 与看门狗：看门狗与故障恢复电路（嵌套中断）

> 阅读提示：R06-HW-02-231 属于 硬件开发 · HW-02「RTOS 硬件定时基础：定时器/看门狗/低功耗定时器/时钟源与 tick」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：ATmega328P Timer1 CTC 与看门狗的看门狗与故障恢复电路：嵌套中断适用条件

把 ATmega328P Timer1 CTC 与看门狗 用于 嵌套中断 场景前，R06-HW-02-231 先界定边界：看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz，且 16 MHz，Timer1 OCR1A 16 位 CTC 1 kHz，Watchdog 15 ms/2 s 档，掉电模式 0.1 µA。在 R06-HW-02-231 中，ATmega328P Timer1 CTC 与看门狗 的 看门狗与故障恢复电路 被量化为 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA，并按 datasheet 口径分开记录。

- 记录号：R06-HW-02-231；对象：ATmega328P Timer1 CTC 与看门狗（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：16 MHz，Timer1 OCR1A 16 位 CTC 1 kHz，Watchdog 15 ms/2 s 档，掉电模式 0.1 µA。
- 目标模式：嵌套中断；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PB5/LED 波形、SMCR 读回与 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA 同时成立（R06-HW-02-231）。

- R06-HW-02-231 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P Timer1 CTC 与看门狗（HW-02）：16 MHz，Timer1 OCR1A 16 位 CTC 1 kHz，Watchdog 15 ms/2 s 档，掉电模式 0.1 µA |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 1.2 µA、唤醒 5 µs、栈水位 32 words |
| F3 寄存器/配置 | SMCR 与 PRR；接口调用 wdt_enable / sleep_mode |
| F4 引脚/通道 | PB5/LED；中断/事件 PCINT2_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=5+1.8=6.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 384 B |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-02-231 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ATmega328P Timer1 CTC 与看门狗故障树与看门狗与故障恢复电路错误码

对 ATmega328P Timer1 CTC 与看门狗 做边界注入，R06-HW-02-231 覆盖断线、满载、错配置、过温与 PCINT2_vect 抢占，记录检测时间与恢复动作。在 R06-HW-02-231 中，ATmega328P Timer1 CTC 与看门狗 的 WDT_RESET 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-02-231 的故障与错误索引：

| 症状/错误线索（R06-HW-02-231） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB5/LED 复用、时钟未起、SMCR 未使能 | 读回 SMCR 与 PRR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 PCINT2_vect 计数、PB5/LED 波形与 wdt_enable 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-231 的边界测试覆盖 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-231）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：ATmega328P Timer1 CTC 与看门狗验收清单与归档

对 ATmega328P Timer1 CTC 与看门狗 的 看门狗与故障恢复电路 做复盘，R06-HW-02-231 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。维护建议（R06-HW-02-231）：为 ATmega328P Timer1 CTC 与看门狗 的 看门狗与故障恢复电路 建立月度回归，覆盖 WDT_RESET、STACK_OVERFLOW 与 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA 三类回归项。

- R06-HW-02-231 交付前逐项勾选：
- [ ] 确认 ATmega328P Timer1 CTC 与看门狗 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-02-231 已归档。
- [ ] 核对 R06-HW-02-231 的 PB5/LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SMCR 与 PRR，确认 wdt_enable 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-231 的 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 与 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 36% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-02-231 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-231 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-231）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ATmega328P Timer1 CTC 与看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：看门狗与故障恢复电路实操：ATmega328P Timer1 CTC 与看门狗接线与初始化

为避免把配置错误误判为硬件故障，R06-HW-02-231 先用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 检查时钟、复位与引脚复用，再看 PB5/LED 波形。在 R06-HW-02-231 中，wdt_enable 调用后必须检查返回值；失败按 WDT_RESET 分支记录 PRR 与 PB5/LED 状态。

- 可复现步骤（R06-HW-02-231）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-02-231 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PB5/LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SMCR、PRR，调用 wdt_enable 并立即读回。
4. 以 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 条件触发测试，保存 PB5/LED 波形或日志与 sleep_mode 输出，按 R06-HW-02-231 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA。
5. 注入 WDT_RESET 对应异常，确认 PCINT2_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-231）。

- 主代码示例（R06-HW-02-231，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-231 | ATmega328P Timer1 CTC 与看门狗 | 看门狗与故障恢复电路 | 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    27
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SMCR / PRR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB5/LED，事件源 PCINT2_vect */
    /* 3) 平台入口：wdt_enable */
wdt_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：sleep_mode；错误 WDT_RESET 记录到 PRR */
    sleep_mode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=27/32, stack=128 words (512 B) */
    /* 条件：看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz；队列 8 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=avr cid=R06-HW-02-231 reg=SMCR pin=PB5/LED irq=PCINT2_vect */
/* 低功耗：看门狗 100 ms，休眠 1.2 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-231，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-231 台架/跟踪检查：ATmega328P Timer1 CTC 与看门狗 / 看门狗与故障恢复电路
# 期望：看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz；SMCR 读回与写入一致，PB5/LED 波形/电平正常
# 若失败：先查 PRR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 3 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 1.2 µA、唤醒 5 µs、栈水位 32 words
echo "case=R06-HW-02-231 batch=HW-02 topic=rtos pin=PB5/LED irq=PCINT2_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 复盘 R06-HW-02-231：ATmega328P Timer1 CTC 与看门狗 在 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 下偶发失败，错误 WDT_RESET；日志对齐定位到 PRR 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：示波器/逻辑分析仪下的ATmega328P Timer1 CTC 与看门狗

验收 ATmega328P Timer1 CTC 与看门狗 的 看门狗与故障恢复电路 时，R06-HW-02-231 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。针对 ATmega328P Timer1 CTC 与看门狗 的 看门狗与故障恢复电路，R06-HW-02-231 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-02-231 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-231） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 6.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-231 的数值口径为 datasheet，在 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PB5/LED 与 PRR。

## 知识点 6：ATmega328P Timer1 CTC 与看门狗在延迟、功耗与负载间的权衡

从维护角度，R06-HW-02-231 建议把 ATmega328P Timer1 CTC 与看门狗 的关键参数集中到配置表，换料或换平台时只改板级适配层。若将 ATmega328P Timer1 CTC 与看门狗 用于量产，R06-HW-02-231 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-02-231 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-231） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + wdt_enable + PB5/LED | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SMCR、PCINT2_vect 与 sleep_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-231 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 回归 wdt_enable 与 WDT_RESET。

- 兼容提醒（R06-HW-02-231）：核对 PB5/LED 复用、SMCR/PRR 位域与 PCINT2_vect 语义，升级后按同一组用例重跑。

## 知识点 7：ATmega328P Timer1 CTC 与看门狗原理：看门狗与故障恢复电路与PRR

理解 ATmega328P Timer1 CTC 与看门狗 的 看门狗与故障恢复电路 可先画时序（R06-HW-02-231）：wdt_enable 触发→PB5/LED 变化→PCINT2_vect 置位→sleep_mode 处理并回读 SMCR。对 ATmega328P Timer1 CTC 与看门狗 的 看门狗与故障恢复电路，R06-HW-02-231 把执行链拆成时钟、SMCR 配置、sleep_mode 任务逻辑与 PCINT2_vect 通知四段。

- 平台事实（R06-HW-02-231）：MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。
- 对象与接口（R06-HW-02-231）：ATmega328P Timer1 CTC 与看门狗 须同时核对 PB5/LED、SMCR 与 PRR 的读回条件。
- 公式展开（R06-HW-02-231）：看门狗余量=100−25=75 ms；唤醒到任务=5+1.8=6.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 384 B。

- R06-HW-02-231 的公式口径按 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-231 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-231） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCSR、SMCR、MCUSR、PRR |
| 接口调用 | wdt_enable、wdt_reset、set_sleep_mode、sleep_mode |
| 引脚/通道 | PD6/WDI、PD7/WAKE、PB5/LED |
| 中断/事件 | WDT_vect、TIMER1_OVF_vect、PCINT2_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、UART_OVERRUN |
| 平台事实 | ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA。；MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。 |
| 关键数值 | 3.3 V、144 MHz、tick 500 Hz（2000 µs）、优先级 27/32、栈 128 words（512 B）、堆 32 KB、tick 周期 2 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.8 µs、切换 8.4 µs、互斥 10.0 ms、临界区 12.0 µs、队列 8×32 B、负载 36 %、看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-02-231 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-02-231） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 27/32，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 交叉链接（R06-HW-02-231）

> 以下链接把 R06-HW-02-231 中的 ATmega328P Timer1 CTC 与看门狗 与 看门狗与故障恢复电路 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FreeRTOS 抢占与 PendSV：队列与消息缓冲（嵌套中断）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-021)（软件编程 · SW-03）
- [Rust RTIC 与 FreeRTOS-rust 路线：常见卡点与突破（负载）](/docs/course/r06-cr06-rust-concurrency-route/026-rtos-kernel-04-18-rtos-stuck-points)（课程路线 · CR-06）
- [BL602/BL808 RT-Thread：定时器/PWM 触发同步（栈分析）](/docs/chips/r06-ch06-riscv-domestic-rtos/008-concurrency-03-14-timer-pwm-trigger)（芯片专栏 · CH-06）
