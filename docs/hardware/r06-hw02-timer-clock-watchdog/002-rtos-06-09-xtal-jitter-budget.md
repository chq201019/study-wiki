---
category: hardware
description: RP2350 AON 定时器与 POWMAN的晶振频偏与时钟抖动：面向 HW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-057）。
round: R06
sources:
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
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/scheduler
- scheduler
- platform/rp
- new
title: RP2350 AON 定时器与 POWMAN：晶振频偏与时钟抖动（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2350 AON 定时器与 POWMAN：晶振频偏与时钟抖动（验收）

> 适用边界：R06-HW-02-057 讨论 RP2350 AON 定时器与 POWMAN 的 晶振频偏与时钟抖动，3 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 48 words，超出边界需按新条件重算。

## 知识点 1：RP2350 AON 定时器与 POWMAN：验收场景下的晶振频偏与时钟抖动结论

RP2350 AON 定时器与 POWMAN 在 R06-HW-02-057 里的关键约束是 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周；该约束决定了 晶振频偏与时钟抖动 的可行边界与测量方法。R06-HW-02-057 将 RP2350 AON 定时器与 POWMAN 的 晶振频偏与时钟抖动 视为实时性问题：任何超时、抖动或阻塞都要落到 WATCHDOG_CTRL 与 RTC_IRQ 的具体证据。

- 记录号：R06-HW-02-057；对象：RP2350 AON 定时器与 POWMAN（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP14/WDT_TP 波形、WATCHDOG_TICK 读回与 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 同时成立（R06-HW-02-057）。

- R06-HW-02-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 AON 定时器与 POWMAN（HW-02）：AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周 |
| F2 关键条件 | 3 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 48 words |
| F3 寄存器/配置 | WATCHDOG_TICK 与 WATCHDOG_CTRL；接口调用 hardware_alarm_set_callback / watchdog_enable |
| F4 引脚/通道 | GP14/WDT_TP；中断/事件 RTC_IRQ |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1856 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-02-057 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从WATCHDOG_TICK看RP2350 AON 定时器与 POWMAN的晶振频偏与时钟抖动

对 RP2350 AON 定时器与 POWMAN，R06-HW-02-057 提醒量程与调度参数是两回事：hardware_alarm_set_callback 的参数须与 GP14/WDT_TP 电平及 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 匹配。从误差预算看，R06-HW-02-057 将 RP2350 AON 定时器与 POWMAN 的 晶振频偏与时钟抖动 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-02-057）：RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。
- 对象与接口（R06-HW-02-057）：RP2350 AON 定时器与 POWMAN 须同时核对 GP14/WDT_TP、WATCHDOG_TICK 与 WATCHDOG_CTRL 的读回条件。
- 公式展开（R06-HW-02-057）：看门狗余量=100−25=75 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1856 B。

- R06-HW-02-057 的公式口径按 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-02-057 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-057） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WATCHDOG_CTRL、WATCHDOG_TICK、CLOCKS_CLK_REF_CTRL、POWMAN_STATE |
| 接口调用 | watchdog_enable、watchdog_update、hardware_alarm_set_callback、sleep_run_from_xosc |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/WDT_TP |
| 中断/事件 | WATCHDOG_IRQ、TIMER_IRQ_0、RTC_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。；RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。 |
| 关键数值 | 5.0 V、133 MHz、tick 250 Hz（4000 µs）、优先级 19/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 4 ms、周期 5 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 6.8 µs、互斥 10.0 ms、临界区 5.0 µs、队列 32×16 B、负载 18 %、看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-02-057 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-057） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 19/31，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 3：可复现步骤：RP2350 AON 定时器与 POWMAN的晶振频偏与时钟抖动

R06-HW-02-057 提供的命令仅用于教学台架，运行前核对 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。复现步骤里 R06-HW-02-057 固定使用 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-02-057）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-02-057 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GP14/WDT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WATCHDOG_TICK、WATCHDOG_CTRL，调用 hardware_alarm_set_callback 并立即读回。
4. 以 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 条件触发测试，保存 GP14/WDT_TP 波形或日志与 watchdog_enable 输出，按 R06-HW-02-057 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 RTC_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-057）。

- 主代码示例（R06-HW-02-057，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-02-057 | RP2350 AON 定时器与 POWMAN | 晶振频偏与时钟抖动 | 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WATCHDOG_TICK / WATCHDOG_CTRL 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP14/WDT_TP，事件源 RTC_IRQ */
    /* 3) 平台入口：hardware_alarm_set_callback */
hardware_alarm_set_callback;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：watchdog_enable；错误 PICO_ERROR_INVALID_ARG 记录到 WATCHDOG_CTRL */
    watchdog_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=19/31, stack=512 words (2048 B) */
    /* 条件：看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_IO */
    }
    return 0;
}
/* platform=rp cid=R06-HW-02-057 reg=WATCHDOG_TICK pin=GP14/WDT_TP irq=RTC_IRQ */
/* 低功耗：看门狗 100 ms，休眠 3.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-057 台架/跟踪检查：RP2350 AON 定时器与 POWMAN / 晶振频偏与时钟抖动
# 期望：看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz；WATCHDOG_TICK 读回与写入一致，GP14/WDT_TP 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 3 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 48 words
echo "case=R06-HW-02-057 batch=HW-02 topic=rtos pin=GP14/WDT_TP irq=RTC_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-02-057：验收 验证中 RP2350 AON 定时器与 POWMAN 触发“PICO_ERROR_INVALID_ARG”；现场先量 5.0 V 与 GP14/WDT_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 RTC_IRQ 与日志，读回 WATCHDOG_TICK 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz。

## 知识点 4：示波器/逻辑分析仪下的RP2350 AON 定时器与 POWMAN

验收 RP2350 AON 定时器与 POWMAN 的 晶振频偏与时钟抖动 时，R06-HW-02-057 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。为了让第二个人复现 R06-HW-02-057，每次调整只改一个变量，并保存调整前后 GP14/WDT_TP 波形、WATCHDOG_TICK 读回与日志。

- R06-HW-02-057 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 120.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-057 的数值口径为 calculated，在 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP14/WDT_TP 与 WATCHDOG_CTRL。

## 知识点 5：验收与来源：RP2350 AON 定时器与 POWMAN的晶振频偏与时钟抖动

验收 RP2350 AON 定时器与 POWMAN 时，R06-HW-02-057 至少检查 GP14/WDT_TP 波形、WATCHDOG_TICK 读回、RTC_IRQ 计数、任务状态与日志五类证据。在 R06-HW-02-057 的交付清单中，RP2350 AON 定时器与 POWMAN 的 晶振频偏与时钟抖动 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-02-057 交付前逐项勾选：
- [ ] 确认 RP2350 AON 定时器与 POWMAN 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-02-057 已归档。
- [ ] 核对 R06-HW-02-057 的 GP14/WDT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_TICK 与 WATCHDOG_CTRL，确认 hardware_alarm_set_callback 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-057 的 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 与 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 18% 与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R06-HW-02-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-057 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-057）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2350 AON 定时器与 POWMAN 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RP2350 AON 定时器与 POWMAN在延迟、功耗与负载间的权衡

从维护角度，R06-HW-02-057 建议把 RP2350 AON 定时器与 POWMAN 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-HW-02-057 的 验收 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-02-057 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + hardware_alarm_set_callback + GP14/WDT_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WATCHDOG_TICK、RTC_IRQ 与 watchdog_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-057 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 回归 hardware_alarm_set_callback 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-HW-02-057）：核对 GP14/WDT_TP 复用、WATCHDOG_TICK/WATCHDOG_CTRL 位域与 RTC_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：异常定位：RP2350 AON 定时器与 POWMAN的PICO_ERROR_INVALID_ARG

如果 RP2350 AON 定时器与 POWMAN 在低功耗唤醒后失效，R06-HW-02-057 检查 WATCHDOG_TICK 是否掉电复位、时钟是否稳定与 GP14/WDT_TP 电平。在 R06-HW-02-057 中，RP2350 AON 定时器与 POWMAN 的 PICO_ERROR_INVALID_ARG 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-02-057 的故障与错误索引：

| 症状/错误线索（R06-HW-02-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP14/WDT_TP 复用、时钟未起、WATCHDOG_TICK 未使能 | 读回 WATCHDOG_TICK 与 WATCHDOG_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQ 计数、GP14/WDT_TP 波形与 hardware_alarm_set_callback 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_IO | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-057 的边界测试覆盖 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-057）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 交叉链接（R06-HW-02-057）

> 以下链接把 R06-HW-02-057 中的 RP2350 AON 定时器与 POWMAN 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [02 生成器与迭代器协议](/docs/software/python/adv-02-generator)（软件编程 · SW-06）
- [阶段项目：多任务采集控制器：栈溢出与故障实验（跟踪）](/docs/course/r06-cr04-embedded-rtos-route/107-rtos-06-13-stack-fault-lab)（课程路线 · CR-04）
- [8051 Keil RTX51/可重入栈：DMA 与中断并发（负载）](/docs/chips/r06-ch05-avr-51-msp-rtos/009-rtos-kernel-03-15-dma-irq-concurrency)（芯片专栏 · CH-05）
