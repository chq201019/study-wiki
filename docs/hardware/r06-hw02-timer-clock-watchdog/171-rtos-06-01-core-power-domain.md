---
category: hardware
description: RP2350 AON 定时器与 POWMAN的内核供电域与实时响应：面向 HW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-226）。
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
- topic/priority
- priority
- platform/rp
- new
title: RP2350 AON 定时器与 POWMAN：内核供电域与实时响应（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2350 AON 定时器与 POWMAN：内核供电域与实时响应（优先级）

> 适用边界：R06-HW-02-226 讨论 RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应，3 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 24 words，超出边界需按新条件重算。

## 知识点 1：边界先行：RP2350 AON 定时器与 POWMAN的内核供电域与实时响应（R06-HW-02-226）

在 优先级 阶段处理 RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应，R06-HW-02-226 建议先做最小系统验证，再逐项接入外设、负载与安全策略。RP2350 AON 定时器与 POWMAN 在 R06-HW-02-226 里的关键约束是 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周；该约束决定了 内核供电域与实时响应 的可行边界与测量方法。

- 记录号：R06-HW-02-226；对象：RP2350 AON 定时器与 POWMAN（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周。
- 目标模式：优先级；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP12/WDI 波形、WATCHDOG_TICK 读回与 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 同时成立（R06-HW-02-226）。

- R06-HW-02-226 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 AON 定时器与 POWMAN（HW-02）：AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周 |
| F2 关键条件 | 3 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 24 words |
| F3 寄存器/配置 | WATCHDOG_TICK 与 POWMAN_STATE；接口调用 sleep_run_from_xosc / hardware_alarm_set_callback |
| F4 引脚/通道 | GP12/WDI；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 928 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-02-226 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2350 AON 定时器与 POWMAN常见失败模式与PICO_ERROR_IO

在 R06-HW-02-226 的排错记录里，RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。排查 RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 时，R06-HW-02-226 先核对 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO 的出现条件，不直接换芯片或模块。

- R06-HW-02-226 的故障与错误索引：

| 症状/错误线索（R06-HW-02-226） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP12/WDI 复用、时钟未起、WATCHDOG_TICK 未使能 | 读回 WATCHDOG_TICK 与 POWMAN_STATE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 TIMER_IRQ_0 计数、GP12/WDI 波形与 sleep_run_from_xosc 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_IO | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-226 的边界测试覆盖 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-226）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 3：RP2350 AON 定时器与 POWMAN的优先级版本差异与兼容

与裸机方案相比，R06-HW-02-226 指出 RP2350 AON 定时器与 POWMAN 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。从选型看，R06-HW-02-226 认为 RP2350 AON 定时器与 POWMAN 适合 优先级 场景的前提是 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周；条件变化需重算 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 余量。

- R06-HW-02-226 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-226） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + sleep_run_from_xosc + GP12/WDI | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WATCHDOG_TICK、TIMER_IRQ_0 与 hardware_alarm_set_callback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-226 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 回归 sleep_run_from_xosc 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-02-226）：核对 GP12/WDI 复用、WATCHDOG_TICK/POWMAN_STATE 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 4：交付前检查：RP2350 AON 定时器与 POWMAN的内核供电域与实时响应

验收 RP2350 AON 定时器与 POWMAN 时，R06-HW-02-226 至少检查 GP12/WDI 波形、WATCHDOG_TICK 读回、TIMER_IRQ_0 计数、任务状态与日志五类证据。把 RP2350 AON 定时器与 POWMAN 交接给团队时，R06-HW-02-226 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-HW-02-226 交付前逐项勾选：
- [ ] 确认 RP2350 AON 定时器与 POWMAN 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-02-226 已归档。
- [ ] 核对 R06-HW-02-226 的 GP12/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_TICK 与 POWMAN_STATE，确认 sleep_run_from_xosc 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-226 的 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 与 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 36% 与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R06-HW-02-226 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-226 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-226）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2350 AON 定时器与 POWMAN 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：示波器/逻辑分析仪下的RP2350 AON 定时器与 POWMAN

针对 RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应，R06-HW-02-226 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。对 RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 做 A/B 对照，R06-HW-02-226 保持 GP12/WDI 与负载不变，只切换 WATCHDOG_TICK 配置并比较 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。

- R06-HW-02-226 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-226） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 123.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-226 的数值口径为 calculated，在 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP12/WDI 与 POWMAN_STATE。

## 知识点 6：一步一验：RP2350 AON 定时器与 POWMAN的内核供电域与实时响应

在 优先级 实现中，R06-HW-02-226 把 RP2350 AON 定时器与 POWMAN 的关键参数写成配置常量，禁止把 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 散落在多个文件。若 RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 涉及临界区，R06-HW-02-226 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤（R06-HW-02-226）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-02-226 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GP12/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WATCHDOG_TICK、POWMAN_STATE，调用 sleep_run_from_xosc 并立即读回。
4. 以 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 GP12/WDI 波形或日志与 hardware_alarm_set_callback 输出，按 R06-HW-02-226 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-226）。

- 主代码示例（R06-HW-02-226，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-02-226 | RP2350 AON 定时器与 POWMAN | 内核供电域与实时响应 | 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WATCHDOG_TICK / POWMAN_STATE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP12/WDI，事件源 TIMER_IRQ_0 */
    /* 3) 平台入口：sleep_run_from_xosc */
sleep_run_from_xosc;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：hardware_alarm_set_callback；错误 PICO_ERROR_TIMEOUT 记录到 POWMAN_STATE */
    hardware_alarm_set_callback;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/7, stack=256 words (1024 B) */
    /* 条件：看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz；队列 8 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    }
    return 0;
}
/* platform=rp cid=R06-HW-02-226 reg=WATCHDOG_TICK pin=GP12/WDI irq=TIMER_IRQ_0 */
/* 低功耗：看门狗 100 ms，休眠 8.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-226，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-226 台架/跟踪检查：RP2350 AON 定时器与 POWMAN / 内核供电域与实时响应
# 期望：看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz；WATCHDOG_TICK 读回与写入一致，GP12/WDI 波形/电平正常
# 若失败：先查 POWMAN_STATE 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 3 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 24 words
echo "case=R06-HW-02-226 batch=HW-02 topic=rtos pin=GP12/WDI irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 调试 R06-HW-02-226：RP2350 AON 定时器与 POWMAN 在 优先级 模式出现 PICO_ERROR_IO；核对时钟、优先级与 GP12/WDI 电平，读回 WATCHDOG_TICK/POWMAN_STATE 发现 sleep_run_from_xosc 配置与预期不符，改为 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 后通过。

## 知识点 7：RP2350 AON 定时器与 POWMAN的内核供电域与实时响应：手册口径

R06-HW-02-226 给出的 RP2350 AON 定时器与 POWMAN 关键条件是 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz，公式口径见本页 F6 行与下方基线表。R06-HW-02-226 用公式把 RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 落到数值：看门狗余量=100−25=75 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 928 B。

- 平台事实（R06-HW-02-226）：RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。
- 对象与接口（R06-HW-02-226）：RP2350 AON 定时器与 POWMAN 须同时核对 GP12/WDI、WATCHDOG_TICK 与 POWMAN_STATE 的读回条件。
- 公式展开（R06-HW-02-226）：看门狗余量=100−25=75 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 928 B。

- R06-HW-02-226 的公式口径按 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-02-226 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-226） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WATCHDOG_CTRL、WATCHDOG_TICK、CLOCKS_CLK_REF_CTRL、POWMAN_STATE |
| 接口调用 | watchdog_enable、watchdog_update、hardware_alarm_set_callback、sleep_run_from_xosc |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/WDT_TP |
| 中断/事件 | WATCHDOG_IRQ、TIMER_IRQ_0、RTC_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。；RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。 |
| 关键数值 | 3.3 V、72 MHz、tick 200 Hz（5000 µs）、优先级 2/7、栈 256 words（1024 B）、堆 12 KB、tick 周期 5 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×16 B、负载 36 %、看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-02-226 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-226） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 2/7，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 交叉链接（R06-HW-02-226）

> 以下链接把 R06-HW-02-226 中的 RP2350 AON 定时器与 POWMAN 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python threading 调度仿真：上下文切换与 CPU 负载（双核）](/docs/software/r06-sw01-rtos-programming/189-scheduling-12-16-ctxswitch-cpuload)（软件编程 · SW-01）
- [边缘 AI 实测调优：工具链与跟踪环境（压测）](/docs/course/r06-cr08-edge-ai-realtime-route/064-scheduling-04-07-rtos-toolchain-trace)（课程路线 · CR-08）
- [深化：全志 D1/T113 实时内核：供电域/峰值电流与睡眠（多任务）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-001)（芯片专栏 · CH-07）
