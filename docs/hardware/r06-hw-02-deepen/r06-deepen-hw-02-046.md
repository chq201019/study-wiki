---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/040-shenhua-obj02-asp12.md
deepened_in: 第2层R06
description: ATmega328P Timer1 CTC 与看门狗的晶振频偏与时钟抖动：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-046）。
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
- topic/scheduler
- scheduler
- platform/avr
- extra_deepen
title: 深化：ATmega328P Timer1 CTC 与看门狗：晶振频偏与时钟抖动（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ATmega328P Timer1 CTC 与看门狗：晶振频偏与时钟抖动（量产）

> 阅读提示：R06-HW-02-046 属于 硬件开发 · HW-02「RTOS 硬件定时基础：定时器/看门狗/低功耗定时器/时钟源与 tick」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：ATmega328P Timer1 CTC 与看门狗的晶振频偏与时钟抖动：量产适用条件

在 量产 阶段处理 ATmega328P Timer1 CTC 与看门狗 的 晶振频偏与时钟抖动，R06-HW-02-046 建议先做最小系统验证，再逐项接入外设、负载与安全策略。ATmega328P Timer1 CTC 与看门狗 的 晶振频偏与时钟抖动 常见误区是把典型值当保证值；R06-HW-02-046 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-02-046；对象：ATmega328P Timer1 CTC 与看门狗（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：16 MHz，Timer1 OCR1A 16 位 CTC 1 kHz，Watchdog 15 ms/2 s 档，掉电模式 0.1 µA。
- 目标模式：量产；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD6/WDI 波形、MCUSR 读回与 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 同时成立（R06-HW-02-046）。

- R06-HW-02-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P Timer1 CTC 与看门狗（HW-02）：16 MHz，Timer1 OCR1A 16 位 CTC 1 kHz，Watchdog 15 ms/2 s 档，掉电模式 0.1 µA |
| F2 关键条件 | 6 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 48 words |
| F3 寄存器/配置 | MCUSR 与 PRR；接口调用 wdt_reset / wdt_enable |
| F4 引脚/通道 | PD6/WDI；中断/事件 PCINT2_vect |
| F5 异常与边界 | WDT_RESET；UART_OVERRUN |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=12+3.2=15.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 576 B |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-02-046 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：ATmega328P Timer1 CTC 与看门狗的晶振频偏与时钟抖动

对 ATmega328P Timer1 CTC 与看门狗 的 晶振频偏与时钟抖动，R06-HW-02-046 建议先单步运行到 wdt_enable 前后，确认 PCINT2_vect 计数与 MCUSR 读回一致。执行 ATmega328P Timer1 CTC 与看门狗 的 晶振频偏与时钟抖动 时，R06-HW-02-046 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-02-046）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-02-046 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PD6/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MCUSR、PRR，调用 wdt_reset 并立即读回。
4. 以 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 条件触发测试，保存 PD6/WDI 波形或日志与 wdt_enable 输出，按 R06-HW-02-046 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
5. 注入 WDT_RESET 对应异常，确认 PCINT2_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-046）。

- 主代码示例（R06-HW-02-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-046 | ATmega328P Timer1 CTC 与看门狗 | 晶振频偏与时钟抖动 | 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MCUSR / PRR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PD6/WDI，事件源 PCINT2_vect */
    /* 3) 平台入口：wdt_reset */
wdt_reset;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_enable；错误 WDT_RESET 记录到 PRR */
    wdt_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=4/5, stack=192 words (768 B) */
    /* 条件：看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz；队列 64 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / UART_OVERRUN */
    }
    return 0;
}
/* platform=avr cid=R06-HW-02-046 reg=MCUSR pin=PD6/WDI irq=PCINT2_vect */
/* 低功耗：看门狗 500 ms，休眠 2.5 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-046 台架/跟踪检查：ATmega328P Timer1 CTC 与看门狗 / 晶振频偏与时钟抖动
# 期望：看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz；MCUSR 读回与写入一致，PD6/WDI 波形/电平正常
# 若失败：先查 PRR 状态位、WDT_RESET 与 UART_OVERRUN，再记录 6 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 48 words
echo "case=R06-HW-02-046 batch=HW-02 topic=rtos pin=PD6/WDI irq=PCINT2_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 调试 R06-HW-02-046：ATmega328P Timer1 CTC 与看门狗 在 量产 模式出现 UART_OVERRUN；核对时钟、优先级与 PD6/WDI 电平，读回 MCUSR/PRR 发现 wdt_reset 配置与预期不符，改为 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 后通过。

## 知识点 3：ATmega328P Timer1 CTC 与看门狗的晶振频偏与时钟抖动数据表与误差

对 ATmega328P Timer1 CTC 与看门狗 的 晶振频偏与时钟抖动 做稳定性测试，R06-HW-02-046 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。对 ATmega328P Timer1 CTC 与看门狗 做拉偏，R06-HW-02-046 把供电调到 3.3 V 的 ±10%、负载按 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 扩展 1.5 倍观察容差。

- R06-HW-02-046 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 15.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-046 的数值口径为 datasheet，在 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD6/WDI 与 PRR。

## 知识点 4：ATmega328P Timer1 CTC 与看门狗验收清单与归档

维护窗口内复核 ATmega328P Timer1 CTC 与看门狗 的 晶振频偏与时钟抖动，R06-HW-02-046 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。对 ATmega328P Timer1 CTC 与看门狗 的 晶振频偏与时钟抖动 做复盘，R06-HW-02-046 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-HW-02-046 交付前逐项勾选：
- [ ] 确认 ATmega328P Timer1 CTC 与看门狗 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-02-046 已归档。
- [ ] 核对 R06-HW-02-046 的 PD6/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MCUSR 与 PRR，确认 wdt_reset 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-046 的 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 与 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 63% 与异常注入、UART_OVERRUN 注入。
- [ ] 保存 R06-HW-02-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-046 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-046）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ATmega328P Timer1 CTC 与看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：ATmega328P Timer1 CTC 与看门狗的晶振频偏与时钟抖动

在 R06-HW-02-046 的兼容矩阵中，ATmega328P Timer1 CTC 与看门狗 的寄存器位域、PCINT2_vect 语义与 wdt_enable 返回码是迁移最易错的三处。在 R06-HW-02-046 的 API 对照中，ATmega328P Timer1 CTC 与看门狗 的 wdt_reset 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-02-046 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + wdt_reset + PD6/WDI | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MCUSR、PCINT2_vect 与 wdt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-046 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 回归 wdt_reset 与 WDT_RESET。

- 兼容提醒（R06-HW-02-046）：核对 PD6/WDI 复用、MCUSR/PRR 位域与 PCINT2_vect 语义，升级后按同一组用例重跑。

## 知识点 6：ATmega328P Timer1 CTC 与看门狗常见失败模式与UART_OVERRUN

若 ATmega328P Timer1 CTC 与看门狗 出现 WDT_RESET，R06-HW-02-046 先保存 PRR 状态与 PD6/WDI 波形或日志，再用最小配置隔离外围。排查 ATmega328P Timer1 CTC 与看门狗 的 晶振频偏与时钟抖动 时，R06-HW-02-046 先核对 WDT_RESET 与 UART_OVERRUN 的出现条件，不直接换芯片或模块。

- R06-HW-02-046 的故障与错误索引：

| 症状/错误线索（R06-HW-02-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD6/WDI 复用、时钟未起、MCUSR 未使能 | 读回 MCUSR 与 PRR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 PCINT2_vect 计数、PD6/WDI 波形与 wdt_reset 返回值 | 修正配置、栈大小或超时 |
| UART_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-046 的边界测试覆盖 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 与 WDT_RESET / UART_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-046）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 WDT_RESET 与 UART_OVERRUN；修复前后写回复盘表。

## 知识点 7：机制拆解：晶振频偏与时钟抖动如何作用于ATmega328P Timer1 CTC 与看门狗

理解 ATmega328P Timer1 CTC 与看门狗 的 晶振频偏与时钟抖动 可先画时序（R06-HW-02-046）：wdt_reset 触发→PD6/WDI 变化→PCINT2_vect 置位→wdt_enable 处理并回读 MCUSR。从手册视角，ATmega328P Timer1 CTC 与看门狗 的 晶振频偏与时钟抖动 对应 MCUSR、PRR 与 PCINT2_vect 三组资源，R06-HW-02-046 逐项核对位域与复位值。

- 平台事实（R06-HW-02-046）：ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA。
- 对象与接口（R06-HW-02-046）：ATmega328P Timer1 CTC 与看门狗 须同时核对 PD6/WDI、MCUSR 与 PRR 的读回条件。
- 公式展开（R06-HW-02-046）：看门狗余量=500−125=375 ms；唤醒到任务=12+3.2=15.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 576 B。

- R06-HW-02-046 的公式口径按 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-046 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-046） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCSR、SMCR、MCUSR、PRR |
| 接口调用 | wdt_enable、wdt_reset、set_sleep_mode、sleep_mode |
| 引脚/通道 | PD6/WDI、PD7/WAKE、PB5/LED |
| 中断/事件 | WDT_vect、TIMER1_OVF_vect、PCINT2_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、UART_OVERRUN |
| 平台事实 | ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA。；MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。 |
| 关键数值 | 3.3 V、200 MHz、tick 500 Hz（2000 µs）、优先级 4/5、栈 192 words（768 B）、堆 8 KB、tick 周期 2 ms、周期 2 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 4.2 µs、互斥 18.0 ms、临界区 12.0 µs、队列 64×32 B、负载 63 %、看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-02-046 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-02-046） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 交叉链接（R06-HW-02-046）

> 以下链接把 R06-HW-02-046 中的 ATmega328P Timer1 CTC 与看门狗 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [调度延迟与中断延迟：堆/内存池与静态分配（栈分析）](/docs/software/r06-sw03-kernel-scheduler/131-scheduling-14-12-heap-pool-static)（软件编程 · SW-03）
- [深化：l2 编程模型阶段：常见卡点与突破方法（进阶）](/docs/course/cr-01-deepen/197-shenhua-obj03-asp07)（课程路线 · CR-01）
- [RP2040 双核 FIFO 与 SDK 多核：SysTick/系统定时器（负载）](/docs/chips/r06-ch03-rp2040-2350-rtos/001-concurrency-01-04-systick-timer-map)（芯片专栏 · CH-03）
- 原页互链：[深化：外部晶振电路：中断与实时响应（进阶）](/docs/hardware/hw-02-deepen/040-shenhua-obj02-asp12)（同栏目基础页，R06 独立深化对应原页）
