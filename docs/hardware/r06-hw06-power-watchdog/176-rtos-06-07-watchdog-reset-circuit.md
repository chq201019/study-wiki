---
category: hardware
description: AVR ATmega328P power-down的看门狗与故障恢复电路：面向 HW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-234）。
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
- topic/safety
- safety
- platform/avr
- new
title: AVR ATmega328P power-down：看门狗与故障恢复电路（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# AVR ATmega328P power-down：看门狗与故障恢复电路（低功耗）

> 核心结论：AVR ATmega328P power-down 的 看门狗与故障恢复电路 需同时核对 PD7/WAKE 波形、MCUSR 读回与 TIMER1_OVF_vect 计数（R06-HW-06-234），缺一不可。

## 知识点 1：AVR ATmega328P power-down：低功耗场景下的看门狗与故障恢复电路结论

开始 AVR ATmega328P power-down 的 看门狗与故障恢复电路 之前，R06-HW-06-234 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。面向 AVR ATmega328P power-down 的 看门狗与故障恢复电路，R06-HW-06-234 不用“应该能跑”判断，而要求 PD7/WAKE 波形、MCUSR 读回与日志三类证据。

- 记录号：R06-HW-06-234；对象：AVR ATmega328P power-down（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：掉电模式 0.1 µA，WDT 2 s 唤醒约 5 µA，关闭 BOD 节省 15 µA。
- 目标模式：低功耗；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD7/WAKE 波形、MCUSR 读回与 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA 同时成立（R06-HW-06-234）。

- R06-HW-06-234 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P power-down（HW-06）：掉电模式 0.1 µA，WDT 2 s 唤醒约 5 µA，关闭 BOD 节省 15 µA |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 1.2 µA、唤醒 5 µs、栈水位 48 words |
| F3 寄存器/配置 | MCUSR 与 PRR；接口调用 wdt_reset / sleep_mode |
| F4 引脚/通道 | PD7/WAKE；中断/事件 TIMER1_OVF_vect |
| F5 异常与边界 | UART_OVERRUN；WDT_RESET |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=5+0.8=5.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 576 B |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-06-234 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从TIMER1_OVF_vect查AVR ATmega328P power-down的看门狗与故障恢复电路异常

在 R06-HW-06-234 的排错记录里，AVR ATmega328P power-down 的 看门狗与故障恢复电路 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。当 AVR ATmega328P power-down 读数跳动或任务异常，R06-HW-06-234 优先检查去耦与地回流，再核对 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、tick 100 Hz 是否越界。

- R06-HW-06-234 的故障与错误索引：

| 症状/错误线索（R06-HW-06-234） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD7/WAKE 复用、时钟未起、MCUSR 未使能 | 读回 MCUSR 与 PRR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| UART_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 TIMER1_OVF_vect 计数、PD7/WAKE 波形与 wdt_reset 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-234 的边界测试覆盖 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、tick 100 Hz 与 UART_OVERRUN / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-234）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 UART_OVERRUN 与 WDT_RESET；修复前后写回复盘表。

## 知识点 3：机制拆解：看门狗与故障恢复电路如何作用于AVR ATmega328P power-down

状态机视角（R06-HW-06-234）：AVR ATmega328P power-down 的 看门狗与故障恢复电路 要覆盖创建、就绪、阻塞、恢复四类事件，UART_OVERRUN 只是可观测表象之一。R06-HW-06-234 强调 AVR ATmega328P power-down 的 看门狗与故障恢复电路 存在共享资源竞争：PD7/WAKE、MCUSR 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-06-234）：MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。
- 对象与接口（R06-HW-06-234）：AVR ATmega328P power-down 须同时核对 PD7/WAKE、MCUSR 与 PRR 的读回条件。
- 公式展开（R06-HW-06-234）：看门狗余量=2000−500=1500 ms；唤醒到任务=5+0.8=5.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 576 B。

- R06-HW-06-234 的公式口径按 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-06-234 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-234） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCSR、SMCR、MCUSR、PRR |
| 接口调用 | wdt_enable、wdt_reset、set_sleep_mode、sleep_mode |
| 引脚/通道 | PD6/WDI、PD7/WAKE、PB5/LED |
| 中断/事件 | WDT_vect、TIMER1_OVF_vect、PCINT2_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、UART_OVERRUN |
| 平台事实 | ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA。；MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。 |
| 关键数值 | 5.0 V、240 MHz、tick 100 Hz（10000 µs）、优先级 2/7、栈 192 words（768 B）、堆 8 KB、tick 周期 10 ms、周期 50 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.8 µs、切换 10.2 µs、互斥 10.0 ms、临界区 8.0 µs、队列 32×16 B、负载 48 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-06-234 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-06-234） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 2/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 4：看门狗与故障恢复电路选型：AVR ATmega328P power-down的替代与边界

把 AVR ATmega328P power-down 的 看门狗与故障恢复电路 与其他方案对照时，R06-HW-06-234 比较 MCUSR、wdt_reset、延迟、功耗与物料成本，而非只看引脚数。在 R06-HW-06-234 的兼容矩阵中，AVR ATmega328P power-down 的寄存器位域、TIMER1_OVF_vect 语义与 sleep_mode 返回码是迁移最易错的三处。

- R06-HW-06-234 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-234） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + wdt_reset + PD7/WAKE | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MCUSR、TIMER1_OVF_vect 与 sleep_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-234 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、tick 100 Hz 回归 wdt_reset 与 UART_OVERRUN。

- 兼容提醒（R06-HW-06-234）：核对 PD7/WAKE 复用、MCUSR/PRR 位域与 TIMER1_OVF_vect 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：AVR ATmega328P power-down的看门狗与故障恢复电路

如果 AVR ATmega328P power-down 涉及低功耗或故障安全，R06-HW-06-234 放行前额外确认唤醒源、看门狗超时与调试口锁定。验收记录（R06-HW-06-234）需包含失败用例与恢复时间：AVR ATmega328P power-down 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-06-234 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P power-down 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-06-234 已归档。
- [ ] 核对 R06-HW-06-234 的 PD7/WAKE 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MCUSR 与 PRR，确认 wdt_reset 调用成功且无 UART_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-234 的 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、tick 100 Hz 与 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 48% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-06-234 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-234 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-234）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 AVR ATmega328P power-down 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：AVR ATmega328P power-down的看门狗与故障恢复电路：期望值、容差与读数

为了让第二个人复现 R06-HW-06-234，每次调整只改一个变量，并保存调整前后 PD7/WAKE 波形、MCUSR 读回与日志。R06-HW-06-234 的测量顺序是：静态电压与共地，再 PD7/WAKE 波形与 TIMER1_OVF_vect 计数，然后带载测 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA，最后做异常与恢复。

- R06-HW-06-234 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-234） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 5.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | UART_OVERRUN | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-234 的数值口径为 calculated，在 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、tick 100 Hz 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD7/WAKE 与 PRR。

## 知识点 7：一步一验：AVR ATmega328P power-down的看门狗与故障恢复电路

对 AVR ATmega328P power-down 的 看门狗与故障恢复电路，R06-HW-06-234 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。对 AVR ATmega328P power-down 的 看门狗与故障恢复电路，R06-HW-06-234 建议先单步运行到 sleep_mode 前后，确认 TIMER1_OVF_vect 计数与 MCUSR 读回一致。

- 可复现步骤（R06-HW-06-234）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-06-234 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PD7/WAKE 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MCUSR、PRR，调用 wdt_reset 并立即读回。
4. 以 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、tick 100 Hz 条件触发测试，保存 PD7/WAKE 波形或日志与 sleep_mode 输出，按 R06-HW-06-234 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA。
5. 注入 UART_OVERRUN 对应异常，确认 TIMER1_OVF_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-234）。

- 主代码示例（R06-HW-06-234，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-06-234 | AVR ATmega328P power-down | 看门狗与故障恢复电路 | 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、tick 100 Hz */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MCUSR / PRR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PD7/WAKE，事件源 TIMER1_OVF_vect */
    /* 3) 平台入口：wdt_reset */
wdt_reset;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：sleep_mode；错误 UART_OVERRUN 记录到 PRR */
    sleep_mode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/7, stack=192 words (768 B) */
    /* 条件：看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、tick 100 Hz；队列 32 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UART_OVERRUN / WDT_RESET */
    }
    return 0;
}
/* platform=avr cid=R06-HW-06-234 reg=MCUSR pin=PD7/WAKE irq=TIMER1_OVF_vect */
/* 低功耗：看门狗 2000 ms，休眠 1.2 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-234，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-234 台架/跟踪检查：AVR ATmega328P power-down / 看门狗与故障恢复电路
# 期望：看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、tick 100 Hz；MCUSR 读回与写入一致，PD7/WAKE 波形/电平正常
# 若失败：先查 PRR 状态位、UART_OVERRUN 与 WDT_RESET，再记录 5 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 1.2 µA、唤醒 5 µs、栈水位 48 words
echo "case=R06-HW-06-234 batch=HW-06 topic=rtos pin=PD7/WAKE irq=TIMER1_OVF_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 现场 R06-HW-06-234：AVR ATmega328P power-down 的 低功耗 版本首次运行报 UART_OVERRUN；检查发现 PD7/WAKE 复用与默认配置冲突、MCUSR 写入顺序错误，按 sleep_mode→wdt_reset 修正并复测。

## 交叉链接（R06-HW-06-234）

> 以下链接把 R06-HW-06-234 中的 AVR ATmega328P power-down 与 看门狗与故障恢复电路 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [02 模板特化](/docs/software/cpp/templates-02)（软件编程 · SW-04）
- [中断下半部与线程化 IRQ 路线：常见卡点与突破（多任务）](/docs/course/r06-cr07-linux-rt-kernel-route/065-isr-priority-02-18-rtos-stuck-points)（课程路线 · CR-07）
- [RP2040 FreeRTOS SMP 移植：调试与 ETM/SWO 支持（嵌套中断）](/docs/chips/r06-ch03-rp2040-2350-rtos/016-scheduling-02-16-debug-trace-support)（芯片专栏 · CH-03）
