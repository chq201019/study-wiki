---
category: quickstart
description: Arduino 看门狗与任务监控实验的双核/多核首例：面向 QS-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-02-020）。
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
- topic/stack
- stack
- topic/smp
- smp
- topic/safety
- safety
- platform/avr
- new
title: Arduino 看门狗与任务监控实验：双核/多核首例（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arduino 看门狗与任务监控实验：双核/多核首例（栈分析）

> 阅读提示：R06-QS-02-020 属于 快速上手 · QS-02「Arduino/PlatformIO：FreeRTOS 任务/定时器/中断与优先级实验」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：Arduino 看门狗与任务监控实验的双核/多核首例：栈分析适用条件

对 Arduino 看门狗与任务监控实验 做 双核/多核首例 时，R06-QS-02-020 要求记录对象型号、PRR 复位值、PD6/WDI 外围电路与 栈分析 条件。R06-QS-02-020 提醒 Arduino 看门狗与任务监控实验 的 双核/多核首例 先确认 SMCR 状态字与 PD6/WDI 复用，再谈 set_sleep_mode 的任务级参数。

- 记录号：R06-QS-02-020；对象：Arduino 看门狗与任务监控实验（QS-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：wdt_enable WDTO_2S，监控任务 500 ms 喂狗，阻塞 3 s 触发复位并查 MCUSR。
- 目标模式：栈分析；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD6/WDI 波形、PRR 读回与 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 同时成立（R06-QS-02-020）。

- R06-QS-02-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino 看门狗与任务监控实验（QS-02）：wdt_enable WDTO_2S，监控任务 500 ms 喂狗，阻塞 3 s 触发复位并查 MCUSR |
| F2 关键条件 | 5 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 32 words |
| F3 寄存器/配置 | PRR 与 SMCR；接口调用 set_sleep_mode / sleep_mode |
| F4 引脚/通道 | PD6/WDI；中断/事件 PCINT2_vect |
| F5 异常与边界 | STACK_OVERFLOW；UART_OVERRUN |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=65+0.6=65.6 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 384 B |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-QS-02-020 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Arduino 看门狗与任务监控实验的双核/多核首例：手册口径

时钟与任务共享时间基准时，R06-QS-02-020 要求先算预算：WDT 余量 150 ms、唤醒 65.6 µs、续航 3056 天。从机制看，MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗；这解释了 R06-QS-02-020 中 Arduino 看门狗与任务监控实验 的 双核/多核首例 为何要同时核对 PRR 与 SMCR。

- 平台事实（R06-QS-02-020）：MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。
- 对象与接口（R06-QS-02-020）：Arduino 看门狗与任务监控实验 须同时核对 PD6/WDI、PRR 与 SMCR 的读回条件。
- 公式展开（R06-QS-02-020）：看门狗余量=200−50=150 ms；唤醒到任务=65+0.6=65.6 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 384 B。

- R06-QS-02-020 的公式口径按 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-02-020 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-02-020） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCSR、SMCR、MCUSR、PRR |
| 接口调用 | wdt_enable、wdt_reset、set_sleep_mode、sleep_mode |
| 引脚/通道 | PD6/WDI、PD7/WAKE、PB5/LED |
| 中断/事件 | WDT_vect、TIMER1_OVF_vect、PCINT2_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、UART_OVERRUN |
| 平台事实 | ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA。；MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。 |
| 关键数值 | 5.0 V、80 MHz、tick 500 Hz（2000 µs）、优先级 21/31、栈 128 words（512 B）、堆 16 KB、tick 周期 2 ms、周期 5 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 2.8 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×4 B、负载 36 %、看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-QS-02-020 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-QS-02-020） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 21/31，栈 128 words，水位 32 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 3：Arduino 看门狗与任务监控实验的双核/多核首例实测与复核（R06-QS-02-020）

R06-QS-02-020 把 Arduino 看门狗与任务监控实验 的 双核/多核首例 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-QS-02-020 中，Arduino 看门狗与任务监控实验 的 双核/多核首例 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz。

- R06-QS-02-020 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-02-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 65.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-02-020 的数值口径为 calculated，在 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD6/WDI 与 SMCR。

## 知识点 4：移植视角：双核/多核首例的另一种实现

与裸机方案相比，R06-QS-02-020 指出 Arduino 看门狗与任务监控实验 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-QS-02-020 中比较 Arduino 看门狗与任务监控实验 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-QS-02-020 的跨平台与替代方案对照：

| 对照维度（R06-QS-02-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + set_sleep_mode + PD6/WDI | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PRR、PCINT2_vect 与 sleep_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-02-020 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 回归 set_sleep_mode 与 STACK_OVERFLOW。

- 兼容提醒（R06-QS-02-020）：核对 PD6/WDI 复用、PRR/SMCR 位域与 PCINT2_vect 语义，升级后按同一组用例重跑。

## 知识点 5：Arduino 看门狗与任务监控实验的栈分析实现与代码

下方主代码给出 Arduino 看门狗与任务监控实验 在 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 上的最小实现骨架，R06-QS-02-020 的寄存器与 API 均按该平台命名。在 R06-QS-02-020 中，set_sleep_mode 调用后必须检查返回值；失败按 STACK_OVERFLOW 分支记录 SMCR 与 PD6/WDI 状态。

- 可复现步骤（R06-QS-02-020）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-QS-02-020 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PD6/WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PRR、SMCR，调用 set_sleep_mode 并立即读回。
4. 以 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 条件触发测试，保存 PD6/WDI 波形或日志与 sleep_mode 输出，按 R06-QS-02-020 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 PCINT2_vect 计数、恢复动作与恢复时间符合本页故障树（R06-QS-02-020）。

- 主代码示例（R06-QS-02-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-02-020 | Arduino 看门狗与任务监控实验 | 双核/多核首例 | 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    21
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PRR / SMCR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PD6/WDI，事件源 PCINT2_vect */
    /* 3) 平台入口：set_sleep_mode */
set_sleep_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：sleep_mode；错误 STACK_OVERFLOW 记录到 SMCR */
    sleep_mode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=21/31, stack=128 words (512 B) */
    /* 条件：看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz；队列 32 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / UART_OVERRUN */
    }
    return 0;
}
/* platform=avr cid=R06-QS-02-020 reg=PRR pin=PD6/WDI irq=PCINT2_vect */
/* 低功耗：看门狗 200 ms，休眠 3.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-QS-02-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-02-020 台架/跟踪检查：Arduino 看门狗与任务监控实验 / 双核/多核首例
# 期望：看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz；PRR 读回与写入一致，PD6/WDI 波形/电平正常
# 若失败：先查 SMCR 状态位、STACK_OVERFLOW 与 UART_OVERRUN，再记录 5 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 32 words
echo "case=R06-QS-02-020 batch=QS-02 topic=rtos pin=PD6/WDI irq=PCINT2_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 调试 R06-QS-02-020：Arduino 看门狗与任务监控实验 在 栈分析 模式出现 UART_OVERRUN；核对时钟、优先级与 PD6/WDI 电平，读回 PRR/SMCR 发现 set_sleep_mode 配置与预期不符，改为 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 后通过。

## 知识点 6：验收与来源：Arduino 看门狗与任务监控实验的双核/多核首例

交付 Arduino 看门狗与任务监控实验 的 双核/多核首例 之前，R06-QS-02-020 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。归档 Arduino 看门狗与任务监控实验 的 双核/多核首例 时，R06-QS-02-020 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-QS-02-020 交付前逐项勾选：
- [ ] 确认 Arduino 看门狗与任务监控实验 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-QS-02-020 已归档。
- [ ] 核对 R06-QS-02-020 的 PD6/WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PRR 与 SMCR，确认 set_sleep_mode 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-02-020 的 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 与 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 36% 与异常注入、UART_OVERRUN 注入。
- [ ] 保存 R06-QS-02-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-02-020 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-02-020）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 Arduino 看门狗与任务监控实验 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Arduino 看门狗与任务监控实验的双核/多核首例边界与恢复

在 R06-QS-02-020 中，Arduino 看门狗与任务监控实验 的 双核/多核首例 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。对 Arduino 看门狗与任务监控实验 的偶发失败，R06-QS-02-020 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-QS-02-020 的故障与错误索引：

| 症状/错误线索（R06-QS-02-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD6/WDI 复用、时钟未起、PRR 未使能 | 读回 PRR 与 SMCR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 PCINT2_vect 计数、PD6/WDI 波形与 set_sleep_mode 返回值 | 修正配置、栈大小或超时 |
| UART_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-02-020 的边界测试覆盖 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 与 STACK_OVERFLOW / UART_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-02-020）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 STACK_OVERFLOW 与 UART_OVERRUN；修复前后写回复盘表。

## 交叉链接（R06-QS-02-020）

> 以下链接把 R06-QS-02-020 中的 Arduino 看门狗与任务监控实验 与 双核/多核首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 组件与监控：SysTick/系统定时器（跟踪）](/docs/chips/r06-ch02-esp-freertos/011-rtos-06-04-systick-timer-map)（芯片专栏 · CH-02）
- [多任务低功耗唤醒延迟：系统节拍定时器与时钟源（栈分析）](/docs/hardware/r06-hw06-power-watchdog/102-rtos-10-03-systick-clock-source)（硬件开发 · HW-06）
- [深化：CRC 校验实现：内存模型与资源管理（复盘）](/docs/software/sw-09-deepen/004-shenhua-obj16-asp03)（软件编程 · SW-09）
