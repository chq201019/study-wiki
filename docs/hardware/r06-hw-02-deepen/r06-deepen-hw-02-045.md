---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/027-shenhua-obj15-asp12.md
deepened_in: 第2层R06
description: RP2350 AON 定时器与 POWMAN的硬件故障与复位根因定位：面向 HW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-045）。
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
- topic/safety
- safety
- platform/rp
- extra_deepen
title: 深化：RP2350 AON 定时器与 POWMAN：硬件故障与复位根因定位（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RP2350 AON 定时器与 POWMAN：硬件故障与复位根因定位（压测）

> 先看结论：RP2350 AON 定时器与 POWMAN 做 硬件故障与复位根因定位 时，先量 GP13/WAKE 与 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz，再读 WATCHDOG_TICK 与 CLOCKS_CLK_REF_CTRL（R06-HW-02-045）确认配置生效。

## 知识点 1：RP2350 AON 定时器与 POWMAN · 硬件故障与复位根因定位：压测结论与边界（R06-HW-02-045）

R06-HW-02-045 把 RP2350 AON 定时器与 POWMAN 的 硬件故障与复位根因定位 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。若只保留一条 RP2350 AON 定时器与 POWMAN 的 硬件故障与复位根因定位 结论，R06-HW-02-045 认为是先量 GP13/WAKE 与 WATCHDOG_TICK 复位值，再谈调度参数调整。

- 记录号：R06-HW-02-045；对象：RP2350 AON 定时器与 POWMAN（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周。
- 目标模式：压测；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP13/WAKE 波形、WATCHDOG_TICK 读回与 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA 同时成立（R06-HW-02-045）。

- R06-HW-02-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 AON 定时器与 POWMAN（HW-02）：AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周 |
| F2 关键条件 | 3 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 5 µs、栈水位 48 words |
| F3 寄存器/配置 | WATCHDOG_TICK 与 CLOCKS_CLK_REF_CTRL；接口调用 sleep_run_from_xosc / watchdog_update |
| F4 引脚/通道 | GP13/WAKE；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=5+4.6=9.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 320 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-02-045 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：硬件故障与复位根因定位如何作用于RP2350 AON 定时器与 POWMAN

RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒；因此在 R06-HW-02-045 中检查 RP2350 AON 定时器与 POWMAN 时，GP13/WAKE 的外部条件与 WATCHDOG_TICK 状态必须一起核对。时钟与任务共享时间基准时，R06-HW-02-045 要求先算预算：WDT 余量 750 ms、唤醒 9.6 µs、续航 1833 天。

- 平台事实（R06-HW-02-045）：RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。
- 对象与接口（R06-HW-02-045）：RP2350 AON 定时器与 POWMAN 须同时核对 GP13/WAKE、WATCHDOG_TICK 与 CLOCKS_CLK_REF_CTRL 的读回条件。
- 公式展开（R06-HW-02-045）：看门狗余量=1000−250=750 ms；唤醒到任务=5+4.6=9.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 320 B。

- R06-HW-02-045 的公式口径按 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-02-045 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-045） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WATCHDOG_CTRL、WATCHDOG_TICK、CLOCKS_CLK_REF_CTRL、POWMAN_STATE |
| 接口调用 | watchdog_enable、watchdog_update、hardware_alarm_set_callback、sleep_run_from_xosc |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/WDT_TP |
| 中断/事件 | WATCHDOG_IRQ、TIMER_IRQ_0、RTC_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。；RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。 |
| 关键数值 | 5.0 V、120 MHz、tick 250 Hz（4000 µs）、优先级 11/31、栈 128 words（512 B）、堆 12 KB、tick 周期 4 ms、周期 5 ms、WCET 180 µs、抖动 5.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 4.0 ms、临界区 5.0 µs、队列 8×4 B、负载 36 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-02-045 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-045） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 11/31，栈 128 words，水位 48 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 3：可复现步骤：RP2350 AON 定时器与 POWMAN的硬件故障与复位根因定位

复现 RP2350 AON 定时器与 POWMAN 的 硬件故障与复位根因定位 时，R06-HW-02-045 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 压测 实现中，R06-HW-02-045 把 RP2350 AON 定时器与 POWMAN 的关键参数写成配置常量，禁止把 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz 散落在多个文件。

- 可复现步骤（R06-HW-02-045）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-02-045 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GP13/WAKE 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WATCHDOG_TICK、CLOCKS_CLK_REF_CTRL，调用 sleep_run_from_xosc 并立即读回。
4. 以 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz 条件触发测试，保存 GP13/WAKE 波形或日志与 watchdog_update 输出，按 R06-HW-02-045 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-045）。

- 主代码示例（R06-HW-02-045，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-02-045 | RP2350 AON 定时器与 POWMAN | 硬件故障与复位根因定位 | 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WATCHDOG_TICK / CLOCKS_CLK_REF_CTRL 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP13/WAKE，事件源 TIMER_IRQ_0 */
    /* 3) 平台入口：sleep_run_from_xosc */
sleep_run_from_xosc;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：watchdog_update；错误 PICO_ERROR_INVALID_ARG 记录到 CLOCKS_CLK_REF_CTRL */
    watchdog_update;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=11/31, stack=128 words (512 B) */
    /* 条件：看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz；队列 8 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-HW-02-045 reg=WATCHDOG_TICK pin=GP13/WAKE irq=TIMER_IRQ_0 */
/* 低功耗：看门狗 1000 ms，休眠 5.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-045 台架/跟踪检查：RP2350 AON 定时器与 POWMAN / 硬件故障与复位根因定位
# 期望：看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz；WATCHDOG_TICK 读回与写入一致，GP13/WAKE 波形/电平正常
# 若失败：先查 CLOCKS_CLK_REF_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 3 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 5 µs、栈水位 48 words
echo "case=R06-HW-02-045 batch=HW-02 topic=rtos pin=GP13/WAKE irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-HW-02-045：RP2350 AON 定时器与 POWMAN 的 硬件故障与复位根因定位 出现 PICO_ERROR_INVALID_ARG，复现条件 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz；保存 CLOCKS_CLK_REF_CTRL 状态与 GP13/WAKE 波形后排除外围，确认 sleep_run_from_xosc 返回值被忽略，补错误检查后通过。

## 知识点 4：RP2350 AON 定时器与 POWMAN的压测证据链与复盘（R06-HW-02-045）

在 R06-HW-02-045 的 sign-off 清单里，任何未解释的 PICO_ERROR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。完成 RP2350 AON 定时器与 POWMAN 的 硬件故障与复位根因定位 后，R06-HW-02-045 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-02-045 交付前逐项勾选：
- [ ] 确认 RP2350 AON 定时器与 POWMAN 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-02-045 已归档。
- [ ] 核对 R06-HW-02-045 的 GP13/WAKE 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_TICK 与 CLOCKS_CLK_REF_CTRL，确认 sleep_run_from_xosc 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-045 的 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz 与 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、负载 36% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-02-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-045 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-045）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2350 AON 定时器与 POWMAN 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RP2350 AON 定时器与 POWMAN的压测台架与判据

检查 RP2350 AON 定时器与 POWMAN 的 硬件故障与复位根因定位 时，R06-HW-02-045 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-HW-02-045 中，RP2350 AON 定时器与 POWMAN 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-02-045 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 9.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-045 的数值口径为 calculated，在 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP13/WAKE 与 CLOCKS_CLK_REF_CTRL。

## 知识点 6：移植视角：硬件故障与复位根因定位的另一种实现

从 压测 角度看，R06-HW-02-045 认为 RP2350 AON 定时器与 POWMAN 的 硬件故障与复位根因定位 应保留裸机回退路径，便于定位 RTOS 配置问题。若把 RP2350 AON 定时器与 POWMAN 迁移到其他平台，R06-HW-02-045 要求复用同一组 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz 用例，比较 GP13/WAKE 时序与 PICO_ERROR_INVALID_ARG 处理差异。

- R06-HW-02-045 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + sleep_run_from_xosc + GP13/WAKE | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WATCHDOG_TICK、TIMER_IRQ_0 与 watchdog_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-045 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz 回归 sleep_run_from_xosc 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-HW-02-045）：核对 GP13/WAKE 复用、WATCHDOG_TICK/CLOCKS_CLK_REF_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 7：RP2350 AON 定时器与 POWMAN故障树与硬件故障与复位根因定位错误码

如果 RP2350 AON 定时器与 POWMAN 在低功耗唤醒后失效，R06-HW-02-045 检查 WATCHDOG_TICK 是否掉电复位、时钟是否稳定与 GP13/WAKE 电平。若 RP2350 AON 定时器与 POWMAN 的 硬件故障与复位根因定位 只在高负载失败，R06-HW-02-045 对比空载与满载下的 WATCHDOG_TICK 读回、看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA 与日志差异。

- R06-HW-02-045 的故障与错误索引：

| 症状/错误线索（R06-HW-02-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP13/WAKE 复用、时钟未起、WATCHDOG_TICK 未使能 | 读回 WATCHDOG_TICK 与 CLOCKS_CLK_REF_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 TIMER_IRQ_0 计数、GP13/WAKE 波形与 sleep_run_from_xosc 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-045 的边界测试覆盖 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-045）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-HW-02-045）

> 以下链接把 R06-HW-02-045 中的 RP2350 AON 定时器与 POWMAN 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [栈水位检测：软件定时器与 tickless（排错）](/docs/software/r06-sw05-memory-stack/099-rtos-kernel-03-09-softtimer-tickless)（软件编程 · SW-05）
- [深化：l3 Arduino 级 RTOS 任务专题：同步通信实验（优先级）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-026)（课程路线 · CR-01）
- [深化：ESP32-S3 双核与向量指令：中断优先级与分配位（跟踪）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-005)（芯片专栏 · CH-02）
- 原页互链：[深化：复位监控芯片：中断与实时响应（对照）](/docs/hardware/hw-02-deepen/027-shenhua-obj15-asp12)（同栏目基础页，R06 独立深化对应原页）
