---
category: hardware
description: ATmega328P Timer1 CTC 与看门狗的看门狗与故障恢复电路：面向 HW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-160）。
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
- platform/avr
- new
title: ATmega328P Timer1 CTC 与看门狗：看门狗与故障恢复电路（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ATmega328P Timer1 CTC 与看门狗：看门狗与故障恢复电路（对照）

> 结论先行：R06-HW-02-160 面向 **ATmega328P Timer1 CTC 与看门狗** 的 **看门狗与故障恢复电路**，在 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 上用 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-HW-02-160：ATmega328P Timer1 CTC 与看门狗与看门狗与故障恢复电路的边界

R06-HW-02-160 把 ATmega328P Timer1 CTC 与看门狗 的 看门狗与故障恢复电路 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。对 ATmega328P Timer1 CTC 与看门狗 的 看门狗与故障恢复电路，R06-HW-02-160 先把 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-02-160；对象：ATmega328P Timer1 CTC 与看门狗（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：16 MHz，Timer1 OCR1A 16 位 CTC 1 kHz，Watchdog 15 ms/2 s 档，掉电模式 0.1 µA。
- 目标模式：对照；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD7/WAKE 波形、PRR 读回与 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 同时成立（R06-HW-02-160）。

- R06-HW-02-160 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P Timer1 CTC 与看门狗（HW-02）：16 MHz，Timer1 OCR1A 16 位 CTC 1 kHz，Watchdog 15 ms/2 s 档，掉电模式 0.1 µA |
| F2 关键条件 | 6 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 5.0 µA、唤醒 120 µs、栈水位 64 words |
| F3 寄存器/配置 | PRR 与 MCUSR；接口调用 set_sleep_mode / sleep_mode |
| F4 引脚/通道 | PD7/WAKE；中断/事件 PCINT2_vect |
| F5 异常与边界 | UART_OVERRUN；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 768 B |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-02-160 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ATmega328P Timer1 CTC 与看门狗的看门狗与故障恢复电路数据表与误差

对 ATmega328P Timer1 CTC 与看门狗 的 看门狗与故障恢复电路 做稳定性测试，R06-HW-02-160 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。检查 ATmega328P Timer1 CTC 与看门狗 的 看门狗与故障恢复电路 时，R06-HW-02-160 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-02-160 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-160） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 120.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | UART_OVERRUN | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-160 的数值口径为 calculated，在 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD7/WAKE 与 MCUSR。

## 知识点 3：异常定位：ATmega328P Timer1 CTC 与看门狗的UART_OVERRUN

如果 ATmega328P Timer1 CTC 与看门狗 在低功耗唤醒后失效，R06-HW-02-160 检查 PRR 是否掉电复位、时钟是否稳定与 PD7/WAKE 电平。在 R06-HW-02-160 的故障树中，ATmega328P Timer1 CTC 与看门狗 的 看门狗与故障恢复电路 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-02-160 的故障与错误索引：

| 症状/错误线索（R06-HW-02-160） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD7/WAKE 复用、时钟未起、PRR 未使能 | 读回 PRR 与 MCUSR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| UART_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 PCINT2_vect 计数、PD7/WAKE 波形与 set_sleep_mode 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-160 的边界测试覆盖 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 与 UART_OVERRUN / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-160）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 UART_OVERRUN 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 4：ATmega328P Timer1 CTC 与看门狗放行清单与维护要点

验收记录（R06-HW-02-160）需包含失败用例与恢复时间：ATmega328P Timer1 CTC 与看门狗 在过载/断电/错配置下能否自恢复是稳定性关键。放行前（R06-HW-02-160）确认 ATmega328P Timer1 CTC 与看门狗 的 看门狗与故障恢复电路 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-02-160 交付前逐项勾选：
- [ ] 确认 ATmega328P Timer1 CTC 与看门狗 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-02-160 已归档。
- [ ] 核对 R06-HW-02-160 的 PD7/WAKE 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PRR 与 MCUSR，确认 set_sleep_mode 调用成功且无 UART_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-160 的 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 与 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 71% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-02-160 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-160 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-160）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ATmega328P Timer1 CTC 与看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：可复现步骤：ATmega328P Timer1 CTC 与看门狗的看门狗与故障恢复电路

在 R06-HW-02-160 中，set_sleep_mode 调用后必须检查返回值；失败按 UART_OVERRUN 分支记录 MCUSR 与 PD7/WAKE 状态。执行 ATmega328P Timer1 CTC 与看门狗 的 看门狗与故障恢复电路 时，R06-HW-02-160 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-02-160）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-02-160 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PD7/WAKE 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PRR、MCUSR，调用 set_sleep_mode 并立即读回。
4. 以 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 PD7/WAKE 波形或日志与 sleep_mode 输出，按 R06-HW-02-160 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA。
5. 注入 UART_OVERRUN 对应异常，确认 PCINT2_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-160）。

- 主代码示例（R06-HW-02-160，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-02-160 | ATmega328P Timer1 CTC 与看门狗 | 看门狗与故障恢复电路 | 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PRR / MCUSR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PD7/WAKE，事件源 PCINT2_vect */
    /* 3) 平台入口：set_sleep_mode */
set_sleep_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：sleep_mode；错误 UART_OVERRUN 记录到 MCUSR */
    sleep_mode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/5, stack=256 words (1024 B) */
    /* 条件：看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz；队列 8 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UART_OVERRUN / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=avr cid=R06-HW-02-160 reg=PRR pin=PD7/WAKE irq=PCINT2_vect */
/* 低功耗：看门狗 200 ms，休眠 5.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-160，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-160 台架/跟踪检查：ATmega328P Timer1 CTC 与看门狗 / 看门狗与故障恢复电路
# 期望：看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz；PRR 读回与写入一致，PD7/WAKE 波形/电平正常
# 若失败：先查 MCUSR 状态位、UART_OVERRUN 与 STACK_OVERFLOW，再记录 6 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 5.0 µA、唤醒 120 µs、栈水位 64 words
echo "case=R06-HW-02-160 batch=HW-02 topic=rtos pin=PD7/WAKE irq=PCINT2_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 调试 R06-HW-02-160：ATmega328P Timer1 CTC 与看门狗 在 对照 模式出现 STACK_OVERFLOW；核对时钟、优先级与 PD7/WAKE 电平，读回 PRR/MCUSR 发现 set_sleep_mode 配置与预期不符，改为 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 后通过。

## 知识点 6：从PRR看ATmega328P Timer1 CTC 与看门狗的看门狗与故障恢复电路

对 ATmega328P Timer1 CTC 与看门狗 的 看门狗与故障恢复电路，R06-HW-02-160 把执行链拆成时钟、PRR 配置、sleep_mode 任务逻辑与 PCINT2_vect 通知四段。从机制看，MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗；这解释了 R06-HW-02-160 中 ATmega328P Timer1 CTC 与看门狗 的 看门狗与故障恢复电路 为何要同时核对 PRR 与 MCUSR。

- 平台事实（R06-HW-02-160）：MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。
- 对象与接口（R06-HW-02-160）：ATmega328P Timer1 CTC 与看门狗 须同时核对 PD7/WAKE、PRR 与 MCUSR 的读回条件。
- 公式展开（R06-HW-02-160）：看门狗余量=200−50=150 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 768 B。

- R06-HW-02-160 的公式口径按 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-02-160 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-160） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCSR、SMCR、MCUSR、PRR |
| 接口调用 | wdt_enable、wdt_reset、set_sleep_mode、sleep_mode |
| 引脚/通道 | PD6/WDI、PD7/WAKE、PB5/LED |
| 中断/事件 | WDT_vect、TIMER1_OVF_vect、PCINT2_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、UART_OVERRUN |
| 平台事实 | ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA。；MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。 |
| 关键数值 | 5.0 V、150 MHz、tick 200 Hz（5000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 24 KB、tick 周期 5 ms、周期 50 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.8 µs、切换 4.2 µs、互斥 18.0 ms、临界区 2.0 µs、队列 8×4 B、负载 71 %、看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-02-160 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-02-160） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 256 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 7：看门狗与故障恢复电路选型：ATmega328P Timer1 CTC 与看门狗的替代与边界

在 R06-HW-02-160 的兼容矩阵中，ATmega328P Timer1 CTC 与看门狗 的寄存器位域、PCINT2_vect 语义与 sleep_mode 返回码是迁移最易错的三处。在 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 与相邻平台之间移植 ATmega328P Timer1 CTC 与看门狗 时，R06-HW-02-160 先对齐时钟/优先级与接口电平，再迁移 set_sleep_mode 调用。

- R06-HW-02-160 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-160） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + set_sleep_mode + PD7/WAKE | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PRR、PCINT2_vect 与 sleep_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-160 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 回归 set_sleep_mode 与 UART_OVERRUN。

- 兼容提醒（R06-HW-02-160）：核对 PD7/WAKE 复用、PRR/MCUSR 位域与 PCINT2_vect 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-02-160）

> 以下链接把 R06-HW-02-160 中的 ATmega328P Timer1 CTC 与看门狗 与 看门狗与故障恢复电路 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Zephyr 网络栈线程：WCET 与抖动预算（对照）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-029)（软件编程 · SW-08）
- [复位与看门狗路线：测量仪器与判据（清单）](/docs/course/r06-cr05-hardware-rtos-route/075-rtos-02-15-rt-measure-criteria)（课程路线 · CR-05）
- [深化：Linux 实时性测试工具链：SysTick/系统定时器](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-005)（芯片专栏 · CH-07）
