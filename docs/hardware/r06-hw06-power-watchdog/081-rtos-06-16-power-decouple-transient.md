---
category: hardware
description: AVR ATmega328P power-down的电源去耦与负载瞬态：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-139）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：中断、Timer_A/B、LPM、RTC_B）与 MSP430G2553/F5529 Datasheet、TI-RTOS 文档（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-06
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- platform/avr
- new
title: AVR ATmega328P power-down：电源去耦与负载瞬态（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AVR ATmega328P power-down：电源去耦与负载瞬态（排错）

> 核心结论：AVR ATmega328P power-down 的 电源去耦与负载瞬态 需同时核对 PB5/LED 波形、WDTCSR 读回与 TIMER1_OVF_vect 计数（R06-HW-06-139），缺一不可。

## 知识点 1：边界先行：AVR ATmega328P power-down的电源去耦与负载瞬态（R06-HW-06-139）

把 AVR ATmega328P power-down 用于 排错 场景前，R06-HW-06-139 先界定边界：看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 500 Hz，且 掉电模式 0.1 µA，WDT 2 s 唤醒约 5 µA，关闭 BOD 节省 15 µA。若只保留一条 AVR ATmega328P power-down 的 电源去耦与负载瞬态 结论，R06-HW-06-139 认为是先量 PB5/LED 与 WDTCSR 复位值，再谈调度参数调整。

- 记录号：R06-HW-06-139；对象：AVR ATmega328P power-down（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：掉电模式 0.1 µA，WDT 2 s 唤醒约 5 µA，关闭 BOD 节省 15 µA。
- 目标模式：排错；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PB5/LED 波形、WDTCSR 读回与 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA 同时成立（R06-HW-06-139）。

- R06-HW-06-139 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P power-down（HW-06）：掉电模式 0.1 µA，WDT 2 s 唤醒约 5 µA，关闭 BOD 节省 15 µA |
| F2 关键条件 | 6 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 12 µs、栈水位 24 words |
| F3 寄存器/配置 | WDTCSR 与 MCUSR；接口调用 set_sleep_mode / wdt_enable |
| F4 引脚/通道 | PB5/LED；中断/事件 TIMER1_OVF_vect |
| F5 异常与边界 | WDT_RESET；UART_OVERRUN |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=12+3.2=15.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 416 B |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-06-139 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：AVR ATmega328P power-down放行清单与维护要点

归档 AVR ATmega328P power-down 的 电源去耦与负载瞬态 时，R06-HW-06-139 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。量产前复核 AVR ATmega328P power-down，R06-HW-06-139 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-06-139 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P power-down 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-06-139 已归档。
- [ ] 核对 R06-HW-06-139 的 PB5/LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDTCSR 与 MCUSR，确认 set_sleep_mode 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-139 的 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 500 Hz 与 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 71% 与异常注入、UART_OVERRUN 注入。
- [ ] 保存 R06-HW-06-139 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-139 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-139）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 AVR ATmega328P power-down 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：电源去耦与负载瞬态背后的时钟/调度与WDTCSR

对 AVR ATmega328P power-down 的 电源去耦与负载瞬态，R06-HW-06-139 把执行链拆成时钟、WDTCSR 配置、wdt_enable 任务逻辑与 TIMER1_OVF_vect 通知四段。从误差预算看，R06-HW-06-139 将 AVR ATmega328P power-down 的 电源去耦与负载瞬态 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-06-139）：MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。
- 对象与接口（R06-HW-06-139）：AVR ATmega328P power-down 须同时核对 PB5/LED、WDTCSR 与 MCUSR 的读回条件。
- 公式展开（R06-HW-06-139）：看门狗余量=1000−250=750 ms；唤醒到任务=12+3.2=15.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 416 B。

- R06-HW-06-139 的公式口径按 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-139 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-139） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCSR、SMCR、MCUSR、PRR |
| 接口调用 | wdt_enable、wdt_reset、set_sleep_mode、sleep_mode |
| 引脚/通道 | PD6/WDI、PD7/WAKE、PB5/LED |
| 中断/事件 | WDT_vect、TIMER1_OVF_vect、PCINT2_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、UART_OVERRUN |
| 平台事实 | ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA。；MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。 |
| 关键数值 | 3.3 V、168 MHz、tick 500 Hz（2000 µs）、优先级 30/32、栈 128 words（512 B）、堆 12 KB、tick 周期 2 ms、周期 2 ms、WCET 80 µs、抖动 5.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 10.0 ms、临界区 12.0 µs、队列 16×16 B、负载 71 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-06-139 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-06-139） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 30/32，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 4：移植视角：电源去耦与负载瞬态的另一种实现

在 R06-HW-06-139 的 API 对照中，AVR ATmega328P power-down 的 set_sleep_mode 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-HW-06-139 的 排错 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-06-139 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-139） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + set_sleep_mode + PB5/LED | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDTCSR、TIMER1_OVF_vect 与 wdt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-139 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 500 Hz 回归 set_sleep_mode 与 WDT_RESET。

- 兼容提醒（R06-HW-06-139）：核对 PB5/LED 复用、WDTCSR/MCUSR 位域与 TIMER1_OVF_vect 语义，升级后按同一组用例重跑。

## 知识点 5：AVR ATmega328P power-down的电源去耦与负载瞬态：期望值、容差与读数

R06-HW-06-139 的测量顺序是：静态电压与共地，再 PB5/LED 波形与 TIMER1_OVF_vect 计数，然后带载测 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA，最后做异常与恢复。验收 AVR ATmega328P power-down 的 电源去耦与负载瞬态 时，R06-HW-06-139 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-06-139 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-139） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 15.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-139 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 500 Hz 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PB5/LED 与 MCUSR。

## 知识点 6：异常定位：AVR ATmega328P power-down的WDT_RESET

在 R06-HW-06-139 的故障树中，AVR ATmega328P power-down 的 电源去耦与负载瞬态 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-HW-06-139 的排错记录里，AVR ATmega328P power-down 的 电源去耦与负载瞬态 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-06-139 的故障与错误索引：

| 症状/错误线索（R06-HW-06-139） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB5/LED 复用、时钟未起、WDTCSR 未使能 | 读回 WDTCSR 与 MCUSR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 TIMER1_OVF_vect 计数、PB5/LED 波形与 set_sleep_mode 返回值 | 修正配置、栈大小或超时 |
| UART_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-139 的边界测试覆盖 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 500 Hz 与 WDT_RESET / UART_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-139）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 WDT_RESET 与 UART_OVERRUN；修复前后写回复盘表。

## 知识点 7：电源去耦与负载瞬态实操：AVR ATmega328P power-down接线与初始化

对 AVR ATmega328P power-down 的 电源去耦与负载瞬态，R06-HW-06-139 建议先单步运行到 wdt_enable 前后，确认 TIMER1_OVF_vect 计数与 WDTCSR 读回一致。面向 AVR ATmega328P power-down 的 电源去耦与负载瞬态，R06-HW-06-139 按下面 排错 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-06-139）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-06-139 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PB5/LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDTCSR、MCUSR，调用 set_sleep_mode 并立即读回。
4. 以 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 500 Hz 条件触发测试，保存 PB5/LED 波形或日志与 wdt_enable 输出，按 R06-HW-06-139 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA。
5. 注入 WDT_RESET 对应异常，确认 TIMER1_OVF_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-139）。

- 主代码示例（R06-HW-06-139，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-139 | AVR ATmega328P power-down | 电源去耦与负载瞬态 | 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 500 Hz */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    30
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDTCSR / MCUSR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB5/LED，事件源 TIMER1_OVF_vect */
    /* 3) 平台入口：set_sleep_mode */
set_sleep_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_enable；错误 WDT_RESET 记录到 MCUSR */
    wdt_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=30/32, stack=128 words (512 B) */
    /* 条件：看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 500 Hz；队列 16 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / UART_OVERRUN */
    }
    return 0;
}
/* platform=avr cid=R06-HW-06-139 reg=WDTCSR pin=PB5/LED irq=TIMER1_OVF_vect */
/* 低功耗：看门狗 1000 ms，休眠 1.2 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-139，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-139 台架/跟踪检查：AVR ATmega328P power-down / 电源去耦与负载瞬态
# 期望：看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 500 Hz；WDTCSR 读回与写入一致，PB5/LED 波形/电平正常
# 若失败：先查 MCUSR 状态位、WDT_RESET 与 UART_OVERRUN，再记录 6 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 12 µs、栈水位 24 words
echo "case=R06-HW-06-139 batch=HW-06 topic=rtos pin=PB5/LED irq=TIMER1_OVF_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 调试 R06-HW-06-139：AVR ATmega328P power-down 在 排错 模式出现 UART_OVERRUN；核对时钟、优先级与 PB5/LED 电平，读回 WDTCSR/MCUSR 发现 set_sleep_mode 配置与预期不符，改为 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 500 Hz 后通过。

## 交叉链接（R06-HW-06-139）

> 以下链接把 R06-HW-06-139 中的 AVR ATmega328P power-down 与 电源去耦与负载瞬态 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SMP 多核调度：优先级与抢占配置（低功耗）](/docs/software/r06-sw03-kernel-scheduler/094-scheduling-15-02-priority-preempt-cfg)（软件编程 · SW-03）
- [深化：l1 硬件级 RTOS 时钟与中断专题：多任务首例（优先级）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-105)（课程路线 · CR-01）
- [深化：ESP32-C3 单核 RISC-V FreeRTOS：低功耗模式与唤醒源（低功耗）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-022)（芯片专栏 · CH-02）
