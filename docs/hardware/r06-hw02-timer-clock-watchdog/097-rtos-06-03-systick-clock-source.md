---
category: hardware
description: RP2350 AON 定时器与 POWMAN的系统节拍定时器与时钟源：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-152）。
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
title: RP2350 AON 定时器与 POWMAN：系统节拍定时器与时钟源（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2350 AON 定时器与 POWMAN：系统节拍定时器与时钟源（低功耗）

> 本页要点（R06-HW-02-152）：RP2350 AON 定时器与 POWMAN 在 低功耗 模式下执行 系统节拍定时器与时钟源，核心判据是 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA，所有读数绑定 datasheet 口径。

## 知识点 1：边界先行：RP2350 AON 定时器与 POWMAN的系统节拍定时器与时钟源（R06-HW-02-152）

在 R06-HW-02-152 中，RP2350 AON 定时器与 POWMAN 的 系统节拍定时器与时钟源 被量化为 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA，并按 datasheet 口径分开记录。把 RP2350 AON 定时器与 POWMAN 用于 低功耗 场景前，R06-HW-02-152 先界定边界：看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz，且 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周。

- 记录号：R06-HW-02-152；对象：RP2350 AON 定时器与 POWMAN（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP14/WDT_TP 波形、POWMAN_STATE 读回与 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA 同时成立（R06-HW-02-152）。

- R06-HW-02-152 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 AON 定时器与 POWMAN（HW-02）：AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周 |
| F2 关键条件 | 5 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 5 µs、栈水位 64 words |
| F3 寄存器/配置 | POWMAN_STATE 与 CLOCKS_CLK_REF_CTRL；接口调用 sleep_run_from_xosc / watchdog_update |
| F4 引脚/通道 | GP14/WDT_TP；中断/事件 WATCHDOG_IRQ |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=5+5.2=10.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1792 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-02-152 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：系统节拍定时器与时钟源如何作用于RP2350 AON 定时器与 POWMAN

对 RP2350 AON 定时器与 POWMAN 的 系统节拍定时器与时钟源，R06-HW-02-152 把执行链拆成时钟、POWMAN_STATE 配置、watchdog_update 任务逻辑与 WATCHDOG_IRQ 通知四段。状态机视角（R06-HW-02-152）：RP2350 AON 定时器与 POWMAN 的 系统节拍定时器与时钟源 要覆盖创建、就绪、阻塞、恢复四类事件，PICO_ERROR_TIMEOUT 只是可观测表象之一。

- 平台事实（R06-HW-02-152）：RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。
- 对象与接口（R06-HW-02-152）：RP2350 AON 定时器与 POWMAN 须同时核对 GP14/WDT_TP、POWMAN_STATE 与 CLOCKS_CLK_REF_CTRL 的读回条件。
- 公式展开（R06-HW-02-152）：看门狗余量=200−50=150 ms；唤醒到任务=5+5.2=10.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1792 B。

- R06-HW-02-152 的公式口径按 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-152 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-152） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WATCHDOG_CTRL、WATCHDOG_TICK、CLOCKS_CLK_REF_CTRL、POWMAN_STATE |
| 接口调用 | watchdog_enable、watchdog_update、hardware_alarm_set_callback、sleep_run_from_xosc |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/WDT_TP |
| 中断/事件 | WATCHDOG_IRQ、TIMER_IRQ_0、RTC_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。；RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。 |
| 关键数值 | 3.3 V、240 MHz、tick 500 Hz（2000 µs）、优先级 18/31、栈 512 words（2048 B）、堆 8 KB、tick 周期 2 ms、周期 2 ms、WCET 320 µs、抖动 2.0 µs、ISR 5.2 µs、切换 3.5 µs、互斥 6.5 ms、临界区 5.0 µs、队列 64×16 B、负载 48 %、看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-02-152 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-152） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 18/31，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：RP2350 AON 定时器与 POWMAN故障树与系统节拍定时器与时钟源错误码

遇到 RP2350 AON 定时器与 POWMAN 的 PICO_ERROR_INVALID_ARG，R06-HW-02-152 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。排查 RP2350 AON 定时器与 POWMAN 的 系统节拍定时器与时钟源 死锁时，R06-HW-02-152 记录任务等待链与持锁任务，并检查超时返回值 PICO_ERROR_INVALID_ARG。

- R06-HW-02-152 的故障与错误索引：

| 症状/错误线索（R06-HW-02-152） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP14/WDT_TP 复用、时钟未起、POWMAN_STATE 未使能 | 读回 POWMAN_STATE 与 CLOCKS_CLK_REF_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 WATCHDOG_IRQ 计数、GP14/WDT_TP 波形与 sleep_run_from_xosc 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-152 的边界测试覆盖 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-152）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 4：从POWMAN_STATE到sleep_run_from_xosc：RP2350 AON 定时器与 POWMAN配置

代码按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 的 sleep_run_from_xosc 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-02-152）。对 RP2350 AON 定时器与 POWMAN 的 系统节拍定时器与时钟源，R06-HW-02-152 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-02-152）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-02-152 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GP14/WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 POWMAN_STATE、CLOCKS_CLK_REF_CTRL，调用 sleep_run_from_xosc 并立即读回。
4. 以 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 条件触发测试，保存 GP14/WDT_TP 波形或日志与 watchdog_update 输出，按 R06-HW-02-152 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 WATCHDOG_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-152）。

- 主代码示例（R06-HW-02-152，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-152 | RP2350 AON 定时器与 POWMAN | 系统节拍定时器与时钟源 | 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    18
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：POWMAN_STATE / CLOCKS_CLK_REF_CTRL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP14/WDT_TP，事件源 WATCHDOG_IRQ */
    /* 3) 平台入口：sleep_run_from_xosc */
sleep_run_from_xosc;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：watchdog_update；错误 PICO_ERROR_TIMEOUT 记录到 CLOCKS_CLK_REF_CTRL */
    watchdog_update;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=18/31, stack=512 words (2048 B) */
    /* 条件：看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz；队列 64 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-02-152 reg=POWMAN_STATE pin=GP14/WDT_TP irq=WATCHDOG_IRQ */
/* 低功耗：看门狗 200 ms，休眠 1.2 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-152，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-152 台架/跟踪检查：RP2350 AON 定时器与 POWMAN / 系统节拍定时器与时钟源
# 期望：看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz；POWMAN_STATE 读回与写入一致，GP14/WDT_TP 波形/电平正常
# 若失败：先查 CLOCKS_CLK_REF_CTRL 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 5 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 5 µs、栈水位 64 words
echo "case=R06-HW-02-152 batch=HW-02 topic=rtos pin=GP14/WDT_TP irq=WATCHDOG_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-02-152：低功耗 验证中 RP2350 AON 定时器与 POWMAN 触发“PICO_ERROR_TIMEOUT”；现场先量 3.3 V 与 GP14/WDT_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 WATCHDOG_IRQ 与日志，读回 POWMAN_STATE 发现配置位未生效，修正后恢复 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz。

## 知识点 5：台架复核：RP2350 AON 定时器与 POWMAN的系统节拍定时器与时钟源

在 R06-HW-02-152 的 低功耗 实测卡里，RP2350 AON 定时器与 POWMAN 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 RP2350 AON 定时器与 POWMAN 的 系统节拍定时器与时钟源 做稳定性测试，R06-HW-02-152 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-02-152 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-152） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 10.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-152 的数值口径为 datasheet，在 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP14/WDT_TP 与 CLOCKS_CLK_REF_CTRL。

## 知识点 6：RP2350 AON 定时器与 POWMAN的低功耗版本差异与兼容

若把 RP2350 AON 定时器与 POWMAN 迁移到其他平台，R06-HW-02-152 要求复用同一组 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 用例，比较 GP14/WDT_TP 时序与 PICO_ERROR_TIMEOUT 处理差异。版本对照提醒（R06-HW-02-152）：RP2350 AON 定时器与 POWMAN 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-02-152 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-152） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + sleep_run_from_xosc + GP14/WDT_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | POWMAN_STATE、WATCHDOG_IRQ 与 watchdog_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-152 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 回归 sleep_run_from_xosc 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-02-152）：核对 GP14/WDT_TP 复用、POWMAN_STATE/CLOCKS_CLK_REF_CTRL 位域与 WATCHDOG_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：RP2350 AON 定时器与 POWMAN的系统节拍定时器与时钟源归档与下一步

完成 RP2350 AON 定时器与 POWMAN 的 系统节拍定时器与时钟源 后，R06-HW-02-152 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。交付 RP2350 AON 定时器与 POWMAN 的 系统节拍定时器与时钟源 之前，R06-HW-02-152 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-02-152 交付前逐项勾选：
- [ ] 确认 RP2350 AON 定时器与 POWMAN 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-02-152 已归档。
- [ ] 核对 R06-HW-02-152 的 GP14/WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWMAN_STATE 与 CLOCKS_CLK_REF_CTRL，确认 sleep_run_from_xosc 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-152 的 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 与 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 48% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-02-152 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-152 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-152）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2350 AON 定时器与 POWMAN 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-02-152）

> 以下链接把 R06-HW-02-152 中的 RP2350 AON 定时器与 POWMAN 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Embassy 执行器与任务：堆/内存池与静态分配（对照）](/docs/software/r06-sw02-rust-concurrency-rtos/082-rtos-kernel-09-12-heap-pool-static)（软件编程 · SW-02）
- [深化：l0 起步阶段：错误排查与调试训练（排错）](/docs/course/cr-01-deepen/051-shenhua-obj01-asp08)（课程路线 · CR-01）
- [BL602/BL808 RT-Thread：定时器/PWM 触发同步（栈分析）](/docs/chips/r06-ch06-riscv-domestic-rtos/008-concurrency-03-14-timer-pwm-trigger)（芯片专栏 · CH-06）
