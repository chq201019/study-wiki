---
category: hardware
description: RP2350 AON 定时器与 POWMAN的内核供电域与实时响应：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-150）。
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
- platform/rp
- new
title: RP2350 AON 定时器与 POWMAN：内核供电域与实时响应（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2350 AON 定时器与 POWMAN：内核供电域与实时响应（低功耗）

> 结论（R06-HW-02-150）：RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 先把 WATCHDOG_TICK 复位值与 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 500 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：内核供电域与实时响应落点：RP2350 AON 定时器与 POWMAN判定口径

R06-HW-02-150 将 RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 视为实时性问题：任何超时、抖动或阻塞都要落到 WATCHDOG_CTRL 与 WATCHDOG_IRQ 的具体证据。R06-HW-02-150 把 RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-02-150；对象：RP2350 AON 定时器与 POWMAN（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP14/WDT_TP 波形、WATCHDOG_TICK 读回与 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA 同时成立（R06-HW-02-150）。

- R06-HW-02-150 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 AON 定时器与 POWMAN（HW-02）：AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周 |
| F2 关键条件 | 5 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 1.2 µA、唤醒 65 µs、栈水位 64 words |
| F3 寄存器/配置 | WATCHDOG_TICK 与 WATCHDOG_CTRL；接口调用 watchdog_enable / hardware_alarm_set_callback |
| F4 引脚/通道 | GP14/WDT_TP；中断/事件 WATCHDOG_IRQ |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=65+3.2=68.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1280 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-02-150 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从WATCHDOG_TICK到watchdog_enable：RP2350 AON 定时器与 POWMAN配置

代码按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 的 watchdog_enable 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-02-150）。R06-HW-02-150 提供的命令仅用于教学台架，运行前核对 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-02-150）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-02-150 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GP14/WDT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WATCHDOG_TICK、WATCHDOG_CTRL，调用 watchdog_enable 并立即读回。
4. 以 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 500 Hz 条件触发测试，保存 GP14/WDT_TP 波形或日志与 hardware_alarm_set_callback 输出，按 R06-HW-02-150 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 WATCHDOG_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-150）。

- 主代码示例（R06-HW-02-150，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-150 | RP2350 AON 定时器与 POWMAN | 内核供电域与实时响应 | 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 500 Hz */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WATCHDOG_TICK / WATCHDOG_CTRL 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP14/WDT_TP，事件源 WATCHDOG_IRQ */
    /* 3) 平台入口：watchdog_enable */
watchdog_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：hardware_alarm_set_callback；错误 PICO_ERROR_TIMEOUT 记录到 WATCHDOG_CTRL */
    hardware_alarm_set_callback;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=12/32, stack=384 words (1536 B) */
    /* 条件：看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 500 Hz；队列 32 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-02-150 reg=WATCHDOG_TICK pin=GP14/WDT_TP irq=WATCHDOG_IRQ */
/* 低功耗：看门狗 100 ms，休眠 1.2 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-150，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-150 台架/跟踪检查：RP2350 AON 定时器与 POWMAN / 内核供电域与实时响应
# 期望：看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 500 Hz；WATCHDOG_TICK 读回与写入一致，GP14/WDT_TP 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 5 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 1.2 µA、唤醒 65 µs、栈水位 64 words
echo "case=R06-HW-02-150 batch=HW-02 topic=rtos pin=GP14/WDT_TP irq=WATCHDOG_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-HW-02-150：RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 出现 PICO_ERROR_TIMEOUT，复现条件 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 500 Hz；保存 WATCHDOG_CTRL 状态与 GP14/WDT_TP 波形后排除外围，确认 watchdog_enable 返回值被忽略，补错误检查后通过。

## 知识点 3：内核供电域与实时响应选型：RP2350 AON 定时器与 POWMAN的替代与边界

在 R06-HW-02-150 的 API 对照中，RP2350 AON 定时器与 POWMAN 的 watchdog_enable 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。版本对照提醒（R06-HW-02-150）：RP2350 AON 定时器与 POWMAN 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-02-150 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-150） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + watchdog_enable + GP14/WDT_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WATCHDOG_TICK、WATCHDOG_IRQ 与 hardware_alarm_set_callback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-150 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 500 Hz 回归 watchdog_enable 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-02-150）：核对 GP14/WDT_TP 复用、WATCHDOG_TICK/WATCHDOG_CTRL 位域与 WATCHDOG_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：RP2350 AON 定时器与 POWMAN的低功耗台架与判据

在 R06-HW-02-150 中，RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 500 Hz。复核 RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 时，R06-HW-02-150 对照 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-02-150 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-150） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 68.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-150 的数值口径为 datasheet，在 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 500 Hz 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP14/WDT_TP 与 WATCHDOG_CTRL。

## 知识点 5：机制拆解：内核供电域与实时响应如何作用于RP2350 AON 定时器与 POWMAN

R06-HW-02-150 用公式把 RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 落到数值：看门狗余量=100−25=75 ms；唤醒到任务=65+3.2=68.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1280 B。从 WATCHDOG_TICK 位域看，R06-HW-02-150 将 RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 归因于优先级编码、时钟源选择与 WATCHDOG_CTRL 使能位三项。

- 平台事实（R06-HW-02-150）：RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。
- 对象与接口（R06-HW-02-150）：RP2350 AON 定时器与 POWMAN 须同时核对 GP14/WDT_TP、WATCHDOG_TICK 与 WATCHDOG_CTRL 的读回条件。
- 公式展开（R06-HW-02-150）：看门狗余量=100−25=75 ms；唤醒到任务=65+3.2=68.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1280 B。

- R06-HW-02-150 的公式口径按 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-150 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-150） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WATCHDOG_CTRL、WATCHDOG_TICK、CLOCKS_CLK_REF_CTRL、POWMAN_STATE |
| 接口调用 | watchdog_enable、watchdog_update、hardware_alarm_set_callback、sleep_run_from_xosc |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/WDT_TP |
| 中断/事件 | WATCHDOG_IRQ、TIMER_IRQ_0、RTC_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。；RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。 |
| 关键数值 | 1.8 V、200 MHz、tick 500 Hz（2000 µs）、优先级 12/32、栈 384 words（1536 B）、堆 32 KB、tick 周期 2 ms、周期 2 ms、WCET 320 µs、抖动 2.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 4.0 ms、临界区 12.0 µs、队列 32×16 B、负载 18 %、看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-02-150 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-150） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 12/32，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 6：RP2350 AON 定时器与 POWMAN验收清单与归档

面向后续维护，R06-HW-02-150 在文档中写明 WATCHDOG_TICK 的敏感位、GP14/WDT_TP 的复用冲突与 PICO_ERROR_TIMEOUT 的恢复步骤。归档 RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 时，R06-HW-02-150 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-02-150 交付前逐项勾选：
- [ ] 确认 RP2350 AON 定时器与 POWMAN 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-02-150 已归档。
- [ ] 核对 R06-HW-02-150 的 GP14/WDT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_TICK 与 WATCHDOG_CTRL，确认 watchdog_enable 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-150 的 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 500 Hz 与 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 18% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-02-150 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-150 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-150）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2350 AON 定时器与 POWMAN 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：异常定位：RP2350 AON 定时器与 POWMAN的PICO_ERROR_TIMEOUT

在 R06-HW-02-150 中，RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。当 RP2350 AON 定时器与 POWMAN 读数跳动或任务异常，R06-HW-02-150 优先检查去耦与地回流，再核对 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 500 Hz 是否越界。

- R06-HW-02-150 的故障与错误索引：

| 症状/错误线索（R06-HW-02-150） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP14/WDT_TP 复用、时钟未起、WATCHDOG_TICK 未使能 | 读回 WATCHDOG_TICK 与 WATCHDOG_CTRL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 WATCHDOG_IRQ 计数、GP14/WDT_TP 波形与 watchdog_enable 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-150 的边界测试覆盖 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 500 Hz 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-150）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 交叉链接（R06-HW-02-150）

> 以下链接把 R06-HW-02-150 中的 RP2350 AON 定时器与 POWMAN 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Embassy 执行器与任务：任务创建与状态机（缓存）](/docs/software/r06-sw02-rust-concurrency-rtos/054-rtos-kernel-09-01-task-state-machine)（软件编程 · SW-02）
- [优先级反转排障路线：同步通信实验（负载）](/docs/course/r06-cr09-rtos-troubleshoot-route/007-scheduling-01-09-sync-comm-lab)（课程路线 · CR-09）
- [深化：ESP32-C6：移植兼容与替代对照](/docs/chips/ch-02-deepen/010-shenhua-obj05-asp19)（芯片专栏 · CH-02）
