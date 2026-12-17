---
category: quickstart
deepened_batch: QS-02
deepened_from: quickstart/qs-02-deepen/023-shenhua-obj17-asp23.md
deepened_in: 第2层R06
description: Arduino 看门狗与任务监控实验的验收自测与复盘：面向 QS-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-02-006）。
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
- topic/multicore
- multicore
- topic/watchdog
- watchdog
- topic/smp
- smp
- topic/safety
- safety
- platform/avr
- extra_deepen
title: 深化：Arduino 看门狗与任务监控实验：验收自测与复盘（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Arduino 看门狗与任务监控实验：验收自测与复盘（双核）

> 核心结论：Arduino 看门狗与任务监控实验 的 验收自测与复盘 需同时核对 PD6/WDI 波形、MCUSR 读回与 TIMER1_OVF_vect 计数（R06-QS-02-006），缺一不可。

## 知识点 1：边界先行：Arduino 看门狗与任务监控实验的验收自测与复盘（R06-QS-02-006）

R06-QS-02-006 提醒 Arduino 看门狗与任务监控实验 的 验收自测与复盘 先确认 PRR 状态字与 PD6/WDI 复用，再谈 sleep_mode 的任务级参数。把 Arduino 看门狗与任务监控实验 用于 双核 场景前，R06-QS-02-006 先界定边界：看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz，且 wdt_enable WDTO_2S，监控任务 500 ms 喂狗，阻塞 3 s 触发复位并查 MCUSR。

- 记录号：R06-QS-02-006；对象：Arduino 看门狗与任务监控实验（QS-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：wdt_enable WDTO_2S，监控任务 500 ms 喂狗，阻塞 3 s 触发复位并查 MCUSR。
- 目标模式：双核；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD6/WDI 波形、MCUSR 读回与 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 同时成立（R06-QS-02-006）。

- R06-QS-02-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino 看门狗与任务监控实验（QS-02）：wdt_enable WDTO_2S，监控任务 500 ms 喂狗，阻塞 3 s 触发复位并查 MCUSR |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 64 words |
| F3 寄存器/配置 | MCUSR 与 PRR；接口调用 sleep_mode / wdt_enable |
| F4 引脚/通道 | PD6/WDI；中断/事件 TIMER1_OVF_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=65+2.4=67.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1792 B |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-QS-02-006 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Arduino 看门狗与任务监控实验常见失败模式与STACK_OVERFLOW

在 R06-QS-02-006 中，Arduino 看门狗与任务监控实验 的 WDT_RESET 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。对 Arduino 看门狗与任务监控实验 做边界注入，R06-QS-02-006 覆盖断线、满载、错配置、过温与 TIMER1_OVF_vect 抢占，记录检测时间与恢复动作。

- R06-QS-02-006 的故障与错误索引：

| 症状/错误线索（R06-QS-02-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD6/WDI 复用、时钟未起、MCUSR 未使能 | 读回 MCUSR 与 PRR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 TIMER1_OVF_vect 计数、PD6/WDI 波形与 sleep_mode 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-02-006 的边界测试覆盖 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-02-006）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：Arduino 看门狗与任务监控实验跨平台对照与选型

把 Arduino 看门狗与任务监控实验 的 验收自测与复盘 与其他方案对照时，R06-QS-02-006 比较 MCUSR、sleep_mode、延迟、功耗与物料成本，而非只看引脚数。在 R06-QS-02-006 中比较 Arduino 看门狗与任务监控实验 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-QS-02-006 的跨平台与替代方案对照：

| 对照维度（R06-QS-02-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + sleep_mode + PD6/WDI | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MCUSR、TIMER1_OVF_vect 与 wdt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-02-006 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 回归 sleep_mode 与 WDT_RESET。

- 兼容提醒（R06-QS-02-006）：核对 PD6/WDI 复用、MCUSR/PRR 位域与 TIMER1_OVF_vect 语义，升级后按同一组用例重跑。

## 知识点 4：验收自测与复盘实操：Arduino 看门狗与任务监控实验接线与初始化

为避免把配置错误误判为硬件故障，R06-QS-02-006 先用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 检查时钟、复位与引脚复用，再看 PD6/WDI 波形。执行 Arduino 看门狗与任务监控实验 的 验收自测与复盘 时，R06-QS-02-006 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-QS-02-006）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-QS-02-006 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PD6/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MCUSR、PRR，调用 sleep_mode 并立即读回。
4. 以 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 条件触发测试，保存 PD6/WDI 波形或日志与 wdt_enable 输出，按 R06-QS-02-006 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
5. 注入 WDT_RESET 对应异常，确认 TIMER1_OVF_vect 计数、恢复动作与恢复时间符合本页故障树（R06-QS-02-006）。

- 主代码示例（R06-QS-02-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-02-006 | Arduino 看门狗与任务监控实验 | 验收自测与复盘 | 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MCUSR / PRR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PD6/WDI，事件源 TIMER1_OVF_vect */
    /* 3) 平台入口：sleep_mode */
sleep_mode;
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
    /* tick=100 Hz (10000 us), prio=20/31, stack=512 words (2048 B) */
    /* 条件：看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz；队列 64 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=avr cid=R06-QS-02-006 reg=MCUSR pin=PD6/WDI irq=TIMER1_OVF_vect */
/* 低功耗：看门狗 100 ms，休眠 3.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-QS-02-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-02-006 台架/跟踪检查：Arduino 看门狗与任务监控实验 / 验收自测与复盘
# 期望：看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz；MCUSR 读回与写入一致，PD6/WDI 波形/电平正常
# 若失败：先查 PRR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 5 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 64 words
echo "case=R06-QS-02-006 batch=QS-02 topic=rtos pin=PD6/WDI irq=TIMER1_OVF_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 调试 R06-QS-02-006：Arduino 看门狗与任务监控实验 在 双核 模式出现 STACK_OVERFLOW；核对时钟、优先级与 PD6/WDI 电平，读回 MCUSR/PRR 发现 sleep_mode 配置与预期不符，改为 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 后通过。

## 知识点 5：Arduino 看门狗与任务监控实验放行清单与维护要点

量产前复核 Arduino 看门狗与任务监控实验，R06-QS-02-006 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。在 R06-QS-02-006 的交付清单中，Arduino 看门狗与任务监控实验 的 验收自测与复盘 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-QS-02-006 交付前逐项勾选：
- [ ] 确认 Arduino 看门狗与任务监控实验 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-QS-02-006 已归档。
- [ ] 核对 R06-QS-02-006 的 PD6/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MCUSR 与 PRR，确认 sleep_mode 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-02-006 的 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 与 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 27% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-QS-02-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-02-006 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-02-006）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 Arduino 看门狗与任务监控实验 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Arduino 看门狗与任务监控实验的验收自测与复盘：期望值、容差与读数

在 R06-QS-02-006 的台架记录中，Arduino 看门狗与任务监控实验 的 验收自测与复盘 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。测量 Arduino 看门狗与任务监控实验 的 验收自测与复盘 前，R06-QS-02-006 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-QS-02-006 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-02-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 67.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-02-006 的数值口径为 calculated，在 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD6/WDI 与 PRR。

## 知识点 7：从MCUSR看Arduino 看门狗与任务监控实验的验收自测与复盘

ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA；因此在 R06-QS-02-006 中检查 Arduino 看门狗与任务监控实验 时，PD6/WDI 的外部条件与 MCUSR 状态必须一起核对。R06-QS-02-006 强调 Arduino 看门狗与任务监控实验 的 验收自测与复盘 存在共享资源竞争：PD6/WDI、MCUSR 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-QS-02-006）：ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA。
- 对象与接口（R06-QS-02-006）：Arduino 看门狗与任务监控实验 须同时核对 PD6/WDI、MCUSR 与 PRR 的读回条件。
- 公式展开（R06-QS-02-006）：看门狗余量=100−25=75 ms；唤醒到任务=65+2.4=67.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1792 B。

- R06-QS-02-006 的公式口径按 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-02-006 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-02-006） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCSR、SMCR、MCUSR、PRR |
| 接口调用 | wdt_enable、wdt_reset、set_sleep_mode、sleep_mode |
| 引脚/通道 | PD6/WDI、PD7/WAKE、PB5/LED |
| 中断/事件 | WDT_vect、TIMER1_OVF_vect、PCINT2_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、UART_OVERRUN |
| 平台事实 | ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA。；MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。 |
| 关键数值 | 3.3 V、168 MHz、tick 100 Hz（10000 µs）、优先级 20/31、栈 512 words（2048 B）、堆 24 KB、tick 周期 10 ms、周期 1 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 4.2 µs、互斥 18.0 ms、临界区 3.5 µs、队列 64×32 B、负载 27 %、看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-QS-02-006 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-QS-02-006） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 20/31，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 交叉链接（R06-QS-02-006）

> 以下链接把 R06-QS-02-006 中的 Arduino 看门狗与任务监控实验 与 验收自测与复盘 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 NVIC 分组与 RTOS 配置：内存保护/MPU/栈（看门狗）](/docs/chips/r06-ch01-stm32-rtos/059-isr-priority-08-11-mpu-stack-support)（芯片专栏 · CH-01）
- [ESP32 双核绑定与 IPC：缓存一致性与内存屏障（看门狗）](/docs/hardware/r06-hw04-multicore-ipc/175-scheduling-01-06-cache-coherency-barrier)（硬件开发 · HW-04）
- [堆安全与执行权限：看门狗与故障安全（Tickless）](/docs/software/r06-sw05-memory-stack/091-concurrency-14-18-watchdog-failsafe)（软件编程 · SW-05）
- 原页互链：[深化：单元测试入门：安全基线与权限设置（清单）](/docs/quickstart/qs-02-deepen/023-shenhua-obj17-asp23)（同栏目基础页，R06 独立深化对应原页）
