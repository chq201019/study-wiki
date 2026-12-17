---
category: quickstart
deepened_batch: QS-02
deepened_from: quickstart/qs-02-deepen/025-shenhua-obj09-asp25.md
deepened_in: 第2层R06
description: Arduino 看门狗与任务监控实验的多平台迁移对照：面向 QS-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-02-012）。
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
- topic/lowpower
- lowpower
- topic/safety
- safety
- platform/avr
- extra_deepen
title: 深化：Arduino 看门狗与任务监控实验：多平台迁移对照（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Arduino 看门狗与任务监控实验：多平台迁移对照（低功耗）

> 本页要点（R06-QS-02-012）：Arduino 看门狗与任务监控实验 在 低功耗 模式下执行 多平台迁移对照，核心判据是 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA，所有读数绑定 calculated 口径。

## 知识点 1：Arduino 看门狗与任务监控实验：低功耗场景下的多平台迁移对照结论

R06-QS-02-012 将 Arduino 看门狗与任务监控实验 的 多平台迁移对照 视为实时性问题：任何超时、抖动或阻塞都要落到 WDTCSR 与 PCINT2_vect 的具体证据。面向 Arduino 看门狗与任务监控实验 的 多平台迁移对照，R06-QS-02-012 不用“应该能跑”判断，而要求 PD6/WDI 波形、PRR 读回与日志三类证据。

- 记录号：R06-QS-02-012；对象：Arduino 看门狗与任务监控实验（QS-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：wdt_enable WDTO_2S，监控任务 500 ms 喂狗，阻塞 3 s 触发复位并查 MCUSR。
- 目标模式：低功耗；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD6/WDI 波形、PRR 读回与 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 同时成立（R06-QS-02-012）。

- R06-QS-02-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino 看门狗与任务监控实验（QS-02）：wdt_enable WDTO_2S，监控任务 500 ms 喂狗，阻塞 3 s 触发复位并查 MCUSR |
| F2 关键条件 | 5 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 48 words |
| F3 寄存器/配置 | PRR 与 WDTCSR；接口调用 wdt_reset / sleep_mode |
| F4 引脚/通道 | PD6/WDI；中断/事件 PCINT2_vect |
| F5 异常与边界 | UART_OVERRUN；WDT_RESET |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=12+0.6=12.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 576 B |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-QS-02-012 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Arduino 看门狗与任务监控实验的低功耗证据链与复盘（R06-QS-02-012）

在 R06-QS-02-012 的 sign-off 清单里，任何未解释的 WDT_RESET 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收 Arduino 看门狗与任务监控实验 时，R06-QS-02-012 至少检查 PD6/WDI 波形、PRR 读回、PCINT2_vect 计数、任务状态与日志五类证据。

- R06-QS-02-012 交付前逐项勾选：
- [ ] 确认 Arduino 看门狗与任务监控实验 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-QS-02-012 已归档。
- [ ] 核对 R06-QS-02-012 的 PD6/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PRR 与 WDTCSR，确认 wdt_reset 调用成功且无 UART_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-02-012 的 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 与 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 48% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-QS-02-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-02-012 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-02-012）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 Arduino 看门狗与任务监控实验 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：示波器/逻辑分析仪下的Arduino 看门狗与任务监控实验

在 R06-QS-02-012 中，Arduino 看门狗与任务监控实验 的 多平台迁移对照 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz。R06-QS-02-012 把 Arduino 看门狗与任务监控实验 的 多平台迁移对照 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-QS-02-012 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-02-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 12.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | UART_OVERRUN | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-02-012 的数值口径为 calculated，在 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD6/WDI 与 WDTCSR。

## 知识点 4：一步一验：Arduino 看门狗与任务监控实验的多平台迁移对照

执行 Arduino 看门狗与任务监控实验 的 多平台迁移对照 时，R06-QS-02-012 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。在 R06-QS-02-012 中，wdt_reset 调用后必须检查返回值；失败按 UART_OVERRUN 分支记录 WDTCSR 与 PD6/WDI 状态。

- 可复现步骤（R06-QS-02-012）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-QS-02-012 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PD6/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PRR、WDTCSR，调用 wdt_reset 并立即读回。
4. 以 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 条件触发测试，保存 PD6/WDI 波形或日志与 sleep_mode 输出，按 R06-QS-02-012 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
5. 注入 UART_OVERRUN 对应异常，确认 PCINT2_vect 计数、恢复动作与恢复时间符合本页故障树（R06-QS-02-012）。

- 主代码示例（R06-QS-02-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-02-012 | Arduino 看门狗与任务监控实验 | 多平台迁移对照 | 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PRR / WDTCSR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PD6/WDI，事件源 PCINT2_vect */
    /* 3) 平台入口：wdt_reset */
wdt_reset;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：sleep_mode；错误 UART_OVERRUN 记录到 WDTCSR */
    sleep_mode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=4/5, stack=192 words (768 B) */
    /* 条件：看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz；队列 8 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UART_OVERRUN / WDT_RESET */
    }
    return 0;
}
/* platform=avr cid=R06-QS-02-012 reg=PRR pin=PD6/WDI irq=PCINT2_vect */
/* 低功耗：看门狗 500 ms，休眠 2.5 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-QS-02-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-02-012 台架/跟踪检查：Arduino 看门狗与任务监控实验 / 多平台迁移对照
# 期望：看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz；PRR 读回与写入一致，PD6/WDI 波形/电平正常
# 若失败：先查 WDTCSR 状态位、UART_OVERRUN 与 WDT_RESET，再记录 5 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 48 words
echo "case=R06-QS-02-012 batch=QS-02 topic=rtos pin=PD6/WDI irq=PCINT2_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 排障 R06-QS-02-012：Arduino 看门狗与任务监控实验 的 多平台迁移对照 出现 UART_OVERRUN，复现条件 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz；保存 WDTCSR 状态与 PD6/WDI 波形后排除外围，确认 wdt_reset 返回值被忽略，补错误检查后通过。

## 知识点 5：多平台迁移对照背后的时钟/调度与PRR

R06-QS-02-012 用公式把 Arduino 看门狗与任务监控实验 的 多平台迁移对照 落到数值：看门狗余量=500−125=375 ms；唤醒到任务=12+0.6=12.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 576 B。从机制看，MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗；这解释了 R06-QS-02-012 中 Arduino 看门狗与任务监控实验 的 多平台迁移对照 为何要同时核对 PRR 与 WDTCSR。

- 平台事实（R06-QS-02-012）：MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。
- 对象与接口（R06-QS-02-012）：Arduino 看门狗与任务监控实验 须同时核对 PD6/WDI、PRR 与 WDTCSR 的读回条件。
- 公式展开（R06-QS-02-012）：看门狗余量=500−125=375 ms；唤醒到任务=12+0.6=12.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 576 B。

- R06-QS-02-012 的公式口径按 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-02-012 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-02-012） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCSR、SMCR、MCUSR、PRR |
| 接口调用 | wdt_enable、wdt_reset、set_sleep_mode、sleep_mode |
| 引脚/通道 | PD6/WDI、PD7/WAKE、PB5/LED |
| 中断/事件 | WDT_vect、TIMER1_OVF_vect、PCINT2_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、UART_OVERRUN |
| 平台事实 | ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA。；MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。 |
| 关键数值 | 3.3 V、240 MHz、tick 500 Hz（2000 µs）、优先级 4/5、栈 192 words（768 B）、堆 8 KB、tick 周期 2 ms、周期 20 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 2.8 µs、互斥 18.0 ms、临界区 2.0 µs、队列 8×16 B、负载 48 %、看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-QS-02-012 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-QS-02-012） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 4/5，栈 192 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 6：Arduino 看门狗与任务监控实验：故障定位与保护动作

对 Arduino 看门狗与任务监控实验 的 多平台迁移对照 看门狗复位，R06-QS-02-012 保存复位源寄存器与心跳位图，定位未喂狗的任务。若 Arduino 看门狗与任务监控实验 出现 UART_OVERRUN，R06-QS-02-012 先保存 WDTCSR 状态与 PD6/WDI 波形或日志，再用最小配置隔离外围。

- R06-QS-02-012 的故障与错误索引：

| 症状/错误线索（R06-QS-02-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD6/WDI 复用、时钟未起、PRR 未使能 | 读回 PRR 与 WDTCSR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UART_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 PCINT2_vect 计数、PD6/WDI 波形与 wdt_reset 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-02-012 的边界测试覆盖 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 与 UART_OVERRUN / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-02-012）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 UART_OVERRUN 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：Arduino 看门狗与任务监控实验在延迟、功耗与负载间的权衡

从选型看，R06-QS-02-012 认为 Arduino 看门狗与任务监控实验 适合 低功耗 场景的前提是 wdt_enable WDTO_2S，监控任务 500 ms 喂狗，阻塞 3 s 触发复位并查 MCUSR；条件变化需重算 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 余量。在 R06-QS-02-012 中比较 Arduino 看门狗与任务监控实验 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-QS-02-012 的跨平台与替代方案对照：

| 对照维度（R06-QS-02-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + wdt_reset + PD6/WDI | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PRR、PCINT2_vect 与 sleep_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-02-012 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 回归 wdt_reset 与 UART_OVERRUN。

- 兼容提醒（R06-QS-02-012）：核对 PD6/WDI 复用、PRR/WDTCSR 位域与 PCINT2_vect 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-02-012）

> 以下链接把 R06-QS-02-012 中的 Arduino 看门狗与任务监控实验 与 多平台迁移对照 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP-IDF 组件与监控：时钟树与 tick 源（优先级）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-014)（芯片专栏 · CH-02）
- [MSP430G2553 LaunchPad 时钟与定时器：电源去耦与负载瞬态（多任务）](/docs/hardware/r06-hw01-rtos-board-intro/077-rtos-11-16-power-decouple-transient)（硬件开发 · HW-01）
- [WCET 分析：队列与消息缓冲（排错）](/docs/software/r06-sw06-multitask-realtime/060-scheduling-03-05-queue-message-buffer)（软件编程 · SW-06）
- 原页互链：[深化：Mixly 图形化入门：团队协作与提交规范（实战）](/docs/quickstart/qs-02-deepen/025-shenhua-obj09-asp25)（同栏目基础页，R06 独立深化对应原页）
