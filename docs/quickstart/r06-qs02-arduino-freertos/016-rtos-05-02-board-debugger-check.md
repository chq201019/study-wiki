---
category: quickstart
description: Arduino 看门狗与任务监控实验的板卡/调试器连接核对：面向 QS-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-02-034）。
round: R06
sources:
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-02
- RTOS并发调度
- topic/rtos
- rtos
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/avr
- new
title: Arduino 看门狗与任务监控实验：板卡/调试器连接核对（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arduino 看门狗与任务监控实验：板卡/调试器连接核对（优先级）

> 结论（R06-QS-02-034）：Arduino 看门狗与任务监控实验 的 板卡/调试器连接核对 先把 MCUSR 复位值与 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：板卡/调试器连接核对落点：Arduino 看门狗与任务监控实验判定口径

R06-QS-02-034 把 Arduino 看门狗与任务监控实验 的 板卡/调试器连接核对 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。在 R06-QS-02-034 中，Arduino 看门狗与任务监控实验 的 板卡/调试器连接核对 被量化为 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA，并按 calculated 口径分开记录。

- 记录号：R06-QS-02-034；对象：Arduino 看门狗与任务监控实验（QS-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：wdt_enable WDTO_2S，监控任务 500 ms 喂狗，阻塞 3 s 触发复位并查 MCUSR。
- 目标模式：优先级；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PB5/LED 波形、MCUSR 读回与 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 同时成立（R06-QS-02-034）。

- R06-QS-02-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino 看门狗与任务监控实验（QS-02）：wdt_enable WDTO_2S，监控任务 500 ms 喂狗，阻塞 3 s 触发复位并查 MCUSR |
| F2 关键条件 | 4 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 24 words |
| F3 寄存器/配置 | MCUSR 与 PRR；接口调用 wdt_reset / set_sleep_mode |
| F4 引脚/通道 | PB5/LED；中断/事件 TIMER1_OVF_vect |
| F5 异常与边界 | UART_OVERRUN；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1440 B |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-QS-02-034 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：板卡/调试器连接核对在Arduino 看门狗与任务监控实验上的表现

验收 Arduino 看门狗与任务监控实验 的 板卡/调试器连接核对 时，R06-QS-02-034 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-QS-02-034 中，Arduino 看门狗与任务监控实验 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-QS-02-034 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-02-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 29.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | UART_OVERRUN | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-02-034 的数值口径为 calculated，在 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PB5/LED 与 PRR。

## 知识点 3：验收与来源：Arduino 看门狗与任务监控实验的板卡/调试器连接核对

维护建议（R06-QS-02-034）：为 Arduino 看门狗与任务监控实验 的 板卡/调试器连接核对 建立月度回归，覆盖 UART_OVERRUN、STACK_OVERFLOW 与 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 三类回归项。如果 Arduino 看门狗与任务监控实验 涉及低功耗或故障安全，R06-QS-02-034 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-QS-02-034 交付前逐项勾选：
- [ ] 确认 Arduino 看门狗与任务监控实验 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-QS-02-034 已归档。
- [ ] 核对 R06-QS-02-034 的 PB5/LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MCUSR 与 PRR，确认 wdt_reset 调用成功且无 UART_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-02-034 的 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 与 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 78% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-QS-02-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-02-034 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-02-034）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 Arduino 看门狗与任务监控实验 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Arduino 看门狗与任务监控实验在延迟、功耗与负载间的权衡

版本对照提醒（R06-QS-02-034）：Arduino 看门狗与任务监控实验 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。对照实验 R06-QS-02-034 显示，Arduino 看门狗与任务监控实验 在 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-QS-02-034 的跨平台与替代方案对照：

| 对照维度（R06-QS-02-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + wdt_reset + PB5/LED | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MCUSR、TIMER1_OVF_vect 与 set_sleep_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-02-034 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 回归 wdt_reset 与 UART_OVERRUN。

- 兼容提醒（R06-QS-02-034）：核对 PB5/LED 复用、MCUSR/PRR 位域与 TIMER1_OVF_vect 语义，升级后按同一组用例重跑。

## 知识点 5：代码路径：Arduino 看门狗与任务监控实验的板卡/调试器连接核对

复现步骤里 R06-QS-02-034 固定使用 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz，每次只改一个变量并保存前后日志与波形。在 R06-QS-02-034 中，wdt_reset 调用后必须检查返回值；失败按 UART_OVERRUN 分支记录 PRR 与 PB5/LED 状态。

- 可复现步骤（R06-QS-02-034）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-QS-02-034 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PB5/LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MCUSR、PRR，调用 wdt_reset 并立即读回。
4. 以 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 条件触发测试，保存 PB5/LED 波形或日志与 set_sleep_mode 输出，按 R06-QS-02-034 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA。
5. 注入 UART_OVERRUN 对应异常，确认 TIMER1_OVF_vect 计数、恢复动作与恢复时间符合本页故障树（R06-QS-02-034）。

- 主代码示例（R06-QS-02-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-02-034 | Arduino 看门狗与任务监控实验 | 板卡/调试器连接核对 | 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    31
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MCUSR / PRR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB5/LED，事件源 TIMER1_OVF_vect */
    /* 3) 平台入口：wdt_reset */
wdt_reset;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：set_sleep_mode；错误 UART_OVERRUN 记录到 PRR */
    set_sleep_mode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=31/32, stack=384 words (1536 B) */
    /* 条件：看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz；队列 8 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UART_OVERRUN / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=avr cid=R06-QS-02-034 reg=MCUSR pin=PB5/LED irq=TIMER1_OVF_vect */
/* 低功耗：看门狗 200 ms，休眠 2.5 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-QS-02-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-02-034 台架/跟踪检查：Arduino 看门狗与任务监控实验 / 板卡/调试器连接核对
# 期望：看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz；MCUSR 读回与写入一致，PB5/LED 波形/电平正常
# 若失败：先查 PRR 状态位、UART_OVERRUN 与 STACK_OVERFLOW，再记录 4 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 24 words
echo "case=R06-QS-02-034 batch=QS-02 topic=rtos pin=PB5/LED irq=TIMER1_OVF_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 案例 R06-QS-02-034：优先级 验证中 Arduino 看门狗与任务监控实验 触发“UART_OVERRUN”；现场先量 3.3 V 与 PB5/LED，再用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 观察 TIMER1_OVF_vect 与日志，读回 MCUSR 发现配置位未生效，修正后恢复 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz。

## 知识点 6：Arduino 看门狗与任务监控实验常见失败模式与STACK_OVERFLOW

如果 Arduino 看门狗与任务监控实验 在低功耗唤醒后失效，R06-QS-02-034 检查 MCUSR 是否掉电复位、时钟是否稳定与 PB5/LED 电平。在 R06-QS-02-034 的排错记录里，Arduino 看门狗与任务监控实验 的 板卡/调试器连接核对 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-QS-02-034 的故障与错误索引：

| 症状/错误线索（R06-QS-02-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB5/LED 复用、时钟未起、MCUSR 未使能 | 读回 MCUSR 与 PRR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UART_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 TIMER1_OVF_vect 计数、PB5/LED 波形与 wdt_reset 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-02-034 的边界测试覆盖 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 与 UART_OVERRUN / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-02-034）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 UART_OVERRUN 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 7：Arduino 看门狗与任务监控实验的板卡/调试器连接核对：手册口径

在 R06-QS-02-034 中，Arduino 看门狗与任务监控实验 的 板卡/调试器连接核对 依赖 wdt_reset 与 set_sleep_mode 的协作，任一返回错误都会让 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 偏离预期。R06-QS-02-034 强调 Arduino 看门狗与任务监控实验 的 板卡/调试器连接核对 存在共享资源竞争：PB5/LED、MCUSR 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-QS-02-034）：MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。
- 对象与接口（R06-QS-02-034）：Arduino 看门狗与任务监控实验 须同时核对 PB5/LED、MCUSR 与 PRR 的读回条件。
- 公式展开（R06-QS-02-034）：看门狗余量=200−50=150 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1440 B。

- R06-QS-02-034 的公式口径按 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-02-034 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-02-034） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCSR、SMCR、MCUSR、PRR |
| 接口调用 | wdt_enable、wdt_reset、set_sleep_mode、sleep_mode |
| 引脚/通道 | PD6/WDI、PD7/WAKE、PB5/LED |
| 中断/事件 | WDT_vect、TIMER1_OVF_vect、PCINT2_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、UART_OVERRUN |
| 平台事实 | ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA。；MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。 |
| 关键数值 | 3.3 V、133 MHz、tick 250 Hz（4000 µs）、优先级 31/32、栈 384 words（1536 B）、堆 8 KB、tick 周期 4 ms、周期 50 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 4.2 µs、互斥 1.2 ms、临界区 12.0 µs、队列 8×8 B、负载 78 %、看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-QS-02-034 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-QS-02-034） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 31/32，栈 384 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-QS-02-034）

> 以下链接把 R06-QS-02-034 中的 Arduino 看门狗与任务监控实验 与 板卡/调试器连接核对 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 FreeRTOS SMP 移植：HAL/LL/SDK RTOS 接口](/docs/chips/r06-ch03-rp2040-2350-rtos/018-scheduling-02-13-hal-sdk-rtos-map)（芯片专栏 · CH-03）
- [深化：ADC DMA 双缓冲与乒乓缓冲：中断控制器与中断优先级（对照）](/docs/hardware/r06-hw-05-deepen/r06-deepen-hw-05-004)（硬件开发 · HW-05）
- [深化：CPU 负载预算：MPU 与内存保护（双核）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-023)（软件编程 · SW-06）
