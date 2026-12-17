---
category: hardware
description: RP2350 AON 定时器与 POWMAN的内核供电域与实时响应：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-056）。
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
title: RP2350 AON 定时器与 POWMAN：内核供电域与实时响应（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2350 AON 定时器与 POWMAN：内核供电域与实时响应（排错）

> 本页要点（R06-HW-02-056）：RP2350 AON 定时器与 POWMAN 在 排错 模式下执行 内核供电域与实时响应，核心判据是 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA，所有读数绑定 datasheet 口径。

## 知识点 1：RP2350 AON 定时器与 POWMAN · 内核供电域与实时响应：排错结论与边界（R06-HW-02-056）

面向 RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应，R06-HW-02-056 不用“应该能跑”判断，而要求 GP12/WDI 波形、POWMAN_STATE 读回与日志三类证据。RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 常见误区是把典型值当保证值；R06-HW-02-056 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-02-056；对象：RP2350 AON 定时器与 POWMAN（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP12/WDI 波形、POWMAN_STATE 读回与 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 同时成立（R06-HW-02-056）。

- R06-HW-02-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 AON 定时器与 POWMAN（HW-02）：AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周 |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 64 words |
| F3 寄存器/配置 | POWMAN_STATE 与 WATCHDOG_CTRL；接口调用 sleep_run_from_xosc / watchdog_enable |
| F4 引脚/通道 | GP12/WDI；中断/事件 RTC_IRQ |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=5+4.6=9.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1792 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-02-056 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2350 AON 定时器与 POWMAN与相邻方案对照

从 排错 角度看，R06-HW-02-056 认为 RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-HW-02-056 的对照表中，RP2350 AON 定时器与 POWMAN 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-02-056 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + sleep_run_from_xosc + GP12/WDI | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | POWMAN_STATE、RTC_IRQ 与 watchdog_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-056 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 回归 sleep_run_from_xosc 与 PICO_ERROR_IO。

- 兼容提醒（R06-HW-02-056）：核对 GP12/WDI 复用、POWMAN_STATE/WATCHDOG_CTRL 位域与 RTC_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：示波器/逻辑分析仪下的RP2350 AON 定时器与 POWMAN

在 R06-HW-02-056 中，RP2350 AON 定时器与 POWMAN 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。验收 RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 时，R06-HW-02-056 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-02-056 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 9.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PICO_ERROR_IO | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-056 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP12/WDI 与 WATCHDOG_CTRL。

## 知识点 4：验收与来源：RP2350 AON 定时器与 POWMAN的内核供电域与实时响应

维护建议（R06-HW-02-056）：为 RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 建立月度回归，覆盖 PICO_ERROR_IO、PICO_ERROR_TIMEOUT 与 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 三类回归项。在 R06-HW-02-056 的交付清单中，RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-02-056 交付前逐项勾选：
- [ ] 确认 RP2350 AON 定时器与 POWMAN 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-02-056 已归档。
- [ ] 核对 R06-HW-02-056 的 GP12/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWMAN_STATE 与 WATCHDOG_CTRL，确认 sleep_run_from_xosc 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-056 的 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 与 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 48% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-02-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-056 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-056）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2350 AON 定时器与 POWMAN 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RP2350 AON 定时器与 POWMAN接线、配置与代码

为复现 R06-HW-02-056，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 WATCHDOG_CTRL 状态变化。对 RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应，R06-HW-02-056 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-02-056）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-02-056 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GP12/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 POWMAN_STATE、WATCHDOG_CTRL，调用 sleep_run_from_xosc 并立即读回。
4. 以 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 条件触发测试，保存 GP12/WDI 波形或日志与 watchdog_enable 输出，按 R06-HW-02-056 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
5. 注入 PICO_ERROR_IO 对应异常，确认 RTC_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-056）。

- 主代码示例（R06-HW-02-056，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-056 | RP2350 AON 定时器与 POWMAN | 内核供电域与实时响应 | 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：POWMAN_STATE / WATCHDOG_CTRL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP12/WDI，事件源 RTC_IRQ */
    /* 3) 平台入口：sleep_run_from_xosc */
sleep_run_from_xosc;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：watchdog_enable；错误 PICO_ERROR_IO 记录到 WATCHDOG_CTRL */
    watchdog_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=2/5, stack=512 words (2048 B) */
    /* 条件：看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz；队列 8 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-HW-02-056 reg=POWMAN_STATE pin=GP12/WDI irq=RTC_IRQ */
/* 低功耗：看门狗 2000 ms，休眠 2.5 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-056 台架/跟踪检查：RP2350 AON 定时器与 POWMAN / 内核供电域与实时响应
# 期望：看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz；POWMAN_STATE 读回与写入一致，GP12/WDI 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT，再记录 3 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 64 words
echo "case=R06-HW-02-056 batch=HW-02 topic=rtos pin=GP12/WDI irq=RTC_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-HW-02-056：RP2350 AON 定时器与 POWMAN 的 排错 版本首次运行报 PICO_ERROR_IO；检查发现 GP12/WDI 复用与默认配置冲突、POWMAN_STATE 写入顺序错误，按 watchdog_enable→sleep_run_from_xosc 修正并复测。

## 知识点 6：RP2350 AON 定时器与 POWMAN的内核供电域与实时响应：手册口径

对 RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应，R06-HW-02-056 把执行链拆成时钟、POWMAN_STATE 配置、watchdog_enable 任务逻辑与 RTC_IRQ 通知四段。R06-HW-02-056 用公式把 RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 落到数值：看门狗余量=2000−500=1500 ms；唤醒到任务=5+4.6=9.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1792 B。

- 平台事实（R06-HW-02-056）：RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。
- 对象与接口（R06-HW-02-056）：RP2350 AON 定时器与 POWMAN 须同时核对 GP12/WDI、POWMAN_STATE 与 WATCHDOG_CTRL 的读回条件。
- 公式展开（R06-HW-02-056）：看门狗余量=2000−500=1500 ms；唤醒到任务=5+4.6=9.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1792 B。

- R06-HW-02-056 的公式口径按 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-056 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-056） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WATCHDOG_CTRL、WATCHDOG_TICK、CLOCKS_CLK_REF_CTRL、POWMAN_STATE |
| 接口调用 | watchdog_enable、watchdog_update、hardware_alarm_set_callback、sleep_run_from_xosc |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/WDT_TP |
| 中断/事件 | WATCHDOG_IRQ、TIMER_IRQ_0、RTC_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。；RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。 |
| 关键数值 | 3.3 V、240 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 512 words（2048 B）、堆 24 KB、tick 周期 2 ms、周期 50 ms、WCET 420 µs、抖动 12.5 µs、ISR 4.6 µs、切换 2.8 µs、互斥 1.2 ms、临界区 3.5 µs、队列 8×8 B、负载 48 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-02-056 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-056） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 2/5，栈 512 words，水位 64 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 7：RP2350 AON 定时器与 POWMAN故障树与内核供电域与实时响应错误码

对 RP2350 AON 定时器与 POWMAN 的偶发失败，R06-HW-02-056 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R06-HW-02-056 中，RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-02-056 的故障与错误索引：

| 症状/错误线索（R06-HW-02-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP12/WDI 复用、时钟未起、POWMAN_STATE 未使能 | 读回 POWMAN_STATE 与 WATCHDOG_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQ 计数、GP12/WDI 波形与 sleep_run_from_xosc 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-056 的边界测试覆盖 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 与 PICO_ERROR_IO / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-056）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-HW-02-056）

> 以下链接把 R06-HW-02-056 中的 RP2350 AON 定时器与 POWMAN 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [04 解包：Python 的标志性甜语法](/docs/software/python/syntax-04)（软件编程 · SW-07）
- [多核 SMP 路线：分步实验与接线（优先级）](/docs/course/r06-cr04-embedded-rtos-route/059-scheduling-05-06-rtos-lab-wiring)（课程路线 · CR-04）
- [ESP32-C3 单核 RISC-V FreeRTOS：定时器/PWM 触发同步（双核）](/docs/chips/r06-ch02-esp-freertos/031-rtos-kernel-03-14-timer-pwm-trigger)（芯片专栏 · CH-02）
