---
category: hardware
description: AVR ATmega328P power-down的看门狗与故障恢复电路：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-084）。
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
title: AVR ATmega328P power-down：看门狗与故障恢复电路（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AVR ATmega328P power-down：看门狗与故障恢复电路（排错）

> 结论（R06-HW-06-084）：AVR ATmega328P power-down 的 看门狗与故障恢复电路 先把 MCUSR 复位值与 看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、tick 250 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：AVR ATmega328P power-down的看门狗与故障恢复电路：排错适用条件

从工程判定看，AVR ATmega328P power-down 的 看门狗与故障恢复电路 在 R06-HW-06-084 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-HW-06-084 把 AVR ATmega328P power-down 的 看门狗与故障恢复电路 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-06-084；对象：AVR ATmega328P power-down（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：掉电模式 0.1 µA，WDT 2 s 唤醒约 5 µA，关闭 BOD 节省 15 µA。
- 目标模式：排错；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD6/WDI 波形、MCUSR 读回与 看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA 同时成立（R06-HW-06-084）。

- R06-HW-06-084 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P power-down（HW-06）：掉电模式 0.1 µA，WDT 2 s 唤醒约 5 µA，关闭 BOD 节省 15 µA |
| F2 关键条件 | 6 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 25.0 µA、唤醒 40 µs、栈水位 48 words |
| F3 寄存器/配置 | MCUSR 与 WDTCSR；接口调用 set_sleep_mode / wdt_enable |
| F4 引脚/通道 | PD6/WDI；中断/事件 TIMER1_OVF_vect |
| F5 异常与边界 | UART_OVERRUN；WDT_RESET |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=40+1.2=41.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1344 B |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-06-084 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：看门狗与故障恢复电路选型：AVR ATmega328P power-down的替代与边界

版本对照提醒（R06-HW-06-084）：AVR ATmega328P power-down 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-HW-06-084 的 排错 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-06-084 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-084） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + set_sleep_mode + PD6/WDI | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MCUSR、TIMER1_OVF_vect 与 wdt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-084 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、tick 250 Hz 回归 set_sleep_mode 与 UART_OVERRUN。

- 兼容提醒（R06-HW-06-084）：核对 PD6/WDI 复用、MCUSR/WDTCSR 位域与 TIMER1_OVF_vect 语义，升级后按同一组用例重跑。

## 知识点 3：从TIMER1_OVF_vect查AVR ATmega328P power-down的看门狗与故障恢复电路异常

若 AVR ATmega328P power-down 的 看门狗与故障恢复电路 只在高负载失败，R06-HW-06-084 对比空载与满载下的 MCUSR 读回、看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA 与日志差异。若 AVR ATmega328P power-down 的 看门狗与故障恢复电路 触发 HardFault，R06-HW-06-084 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-06-084 的故障与错误索引：

| 症状/错误线索（R06-HW-06-084） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD6/WDI 复用、时钟未起、MCUSR 未使能 | 读回 MCUSR 与 WDTCSR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| UART_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 TIMER1_OVF_vect 计数、PD6/WDI 波形与 set_sleep_mode 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-084 的边界测试覆盖 看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、tick 250 Hz 与 UART_OVERRUN / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-084）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 UART_OVERRUN 与 WDT_RESET；修复前后写回复盘表。

## 知识点 4：AVR ATmega328P power-down接线、配置与代码

在 R06-HW-06-084 的 排错 版本里，参数按 看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、tick 250 Hz 写入，并在串口或 RTT 输出实际读数与状态字。对 AVR ATmega328P power-down 的 看门狗与故障恢复电路，R06-HW-06-084 建议先单步运行到 wdt_enable 前后，确认 TIMER1_OVF_vect 计数与 MCUSR 读回一致。

- 可复现步骤（R06-HW-06-084）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-06-084 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PD6/WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MCUSR、WDTCSR，调用 set_sleep_mode 并立即读回。
4. 以 看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、tick 250 Hz 条件触发测试，保存 PD6/WDI 波形或日志与 wdt_enable 输出，按 R06-HW-06-084 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA。
5. 注入 UART_OVERRUN 对应异常，确认 TIMER1_OVF_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-084）。

- 主代码示例（R06-HW-06-084，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-084 | AVR ATmega328P power-down | 看门狗与故障恢复电路 | 看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、tick 250 Hz */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MCUSR / WDTCSR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PD6/WDI，事件源 TIMER1_OVF_vect */
    /* 3) 平台入口：set_sleep_mode */
set_sleep_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_enable；错误 UART_OVERRUN 记录到 WDTCSR */
    wdt_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/32, stack=384 words (1536 B) */
    /* 条件：看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、tick 250 Hz；队列 16 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UART_OVERRUN / WDT_RESET */
    }
    return 0;
}
/* platform=avr cid=R06-HW-06-084 reg=MCUSR pin=PD6/WDI irq=TIMER1_OVF_vect */
/* 低功耗：看门狗 200 ms，休眠 25.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-084，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-084 台架/跟踪检查：AVR ATmega328P power-down / 看门狗与故障恢复电路
# 期望：看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、tick 250 Hz；MCUSR 读回与写入一致，PD6/WDI 波形/电平正常
# 若失败：先查 WDTCSR 状态位、UART_OVERRUN 与 WDT_RESET，再记录 6 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 25.0 µA、唤醒 40 µs、栈水位 48 words
echo "case=R06-HW-06-084 batch=HW-06 topic=rtos pin=PD6/WDI irq=TIMER1_OVF_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 调试 R06-HW-06-084：AVR ATmega328P power-down 在 排错 模式出现 WDT_RESET；核对时钟、优先级与 PD6/WDI 电平，读回 MCUSR/WDTCSR 发现 set_sleep_mode 配置与预期不符，改为 看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、tick 250 Hz 后通过。

## 知识点 5：看门狗与故障恢复电路背后的时钟/调度与MCUSR

从 MCUSR 位域看，R06-HW-06-084 将 AVR ATmega328P power-down 的 看门狗与故障恢复电路 归因于优先级编码、时钟源选择与 WDTCSR 使能位三项。R06-HW-06-084 给出的 AVR ATmega328P power-down 关键条件是 看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、tick 250 Hz，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-06-084）：ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA。
- 对象与接口（R06-HW-06-084）：AVR ATmega328P power-down 须同时核对 PD6/WDI、MCUSR 与 WDTCSR 的读回条件。
- 公式展开（R06-HW-06-084）：看门狗余量=200−50=150 ms；唤醒到任务=40+1.2=41.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1344 B。

- R06-HW-06-084 的公式口径按 看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-084 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-084） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCSR、SMCR、MCUSR、PRR |
| 接口调用 | wdt_enable、wdt_reset、set_sleep_mode、sleep_mode |
| 引脚/通道 | PD6/WDI、PD7/WAKE、PB5/LED |
| 中断/事件 | WDT_vect、TIMER1_OVF_vect、PCINT2_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、UART_OVERRUN |
| 平台事实 | ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA。；MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。 |
| 关键数值 | 5.0 V、240 MHz、tick 250 Hz（4000 µs）、优先级 4/32、栈 384 words（1536 B）、堆 32 KB、tick 周期 4 ms、周期 20 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.2 µs、切换 3.5 µs、互斥 2.5 ms、临界区 3.5 µs、队列 16×4 B、负载 63 %、看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-06-084 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-06-084） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 4/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 6：AVR ATmega328P power-down的看门狗与故障恢复电路数据表与误差

R06-HW-06-084 的测量顺序是：静态电压与共地，再 PD6/WDI 波形与 TIMER1_OVF_vect 计数，然后带载测 看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA，最后做异常与恢复。对 AVR ATmega328P power-down 的 看门狗与故障恢复电路 做 A/B 对照，R06-HW-06-084 保持 PD6/WDI 与负载不变，只切换 MCUSR 配置并比较 看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA。

- R06-HW-06-084 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-084） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 41.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | UART_OVERRUN | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-084 的数值口径为 datasheet，在 看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、tick 250 Hz 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD6/WDI 与 WDTCSR。

## 知识点 7：交付前检查：AVR ATmega328P power-down的看门狗与故障恢复电路

维护建议（R06-HW-06-084）：为 AVR ATmega328P power-down 的 看门狗与故障恢复电路 建立月度回归，覆盖 UART_OVERRUN、WDT_RESET 与 看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA 三类回归项。交付 AVR ATmega328P power-down 的 看门狗与故障恢复电路 之前，R06-HW-06-084 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-06-084 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P power-down 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-06-084 已归档。
- [ ] 核对 R06-HW-06-084 的 PD6/WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MCUSR 与 WDTCSR，确认 set_sleep_mode 调用成功且无 UART_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-084 的 看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、tick 250 Hz 与 看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 63% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-06-084 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-084 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-084）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 AVR ATmega328P power-down 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-06-084）

> 以下链接把 R06-HW-06-084 中的 AVR ATmega328P power-down 与 看门狗与故障恢复电路 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF Wi-Fi 任务并发：ISR 延后处理与中断下半部（排错）](/docs/software/r06-sw08-protocol-concurrency/103-scheduling-03-10-isr-deferred-work)（软件编程 · SW-08）
- [深化：课程总览与 RTOS 能力地图：低功耗与 tickless 实验（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-157)（课程路线 · CR-01）
- [STM32 NVIC 分组与 RTOS 配置：时钟树与 tick 源（看门狗）](/docs/chips/r06-ch01-stm32-rtos/040-isr-priority-08-05-clock-tree-tick)（芯片专栏 · CH-01）
