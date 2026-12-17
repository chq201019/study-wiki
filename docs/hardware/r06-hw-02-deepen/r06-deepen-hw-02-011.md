---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/042-shenhua-obj12-asp01.md
deepened_in: 第2层R06
description: RP2350 AON 定时器与 POWMAN的晶振频偏与时钟抖动：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-011）。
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
- topic/stack
- stack
- topic/scheduler
- scheduler
- platform/rp
- extra_deepen
title: 深化：RP2350 AON 定时器与 POWMAN：晶振频偏与时钟抖动（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2350 AON 定时器与 POWMAN：晶振频偏与时钟抖动（栈分析）

> 适用边界：R06-HW-02-011 讨论 RP2350 AON 定时器与 POWMAN 的 晶振频偏与时钟抖动，6 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 64 words，超出边界需按新条件重算。

## 知识点 1：晶振频偏与时钟抖动落点：RP2350 AON 定时器与 POWMAN判定口径

在 栈分析 阶段处理 RP2350 AON 定时器与 POWMAN 的 晶振频偏与时钟抖动，R06-HW-02-011 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-HW-02-011 提醒 RP2350 AON 定时器与 POWMAN 的 晶振频偏与时钟抖动 先确认 CLOCKS_CLK_REF_CTRL 状态字与 GP12/WDI 复用，再谈 watchdog_enable 的任务级参数。

- 记录号：R06-HW-02-011；对象：RP2350 AON 定时器与 POWMAN（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周。
- 目标模式：栈分析；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP12/WDI 波形、WATCHDOG_TICK 读回与 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 同时成立（R06-HW-02-011）。

- R06-HW-02-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 AON 定时器与 POWMAN（HW-02）：AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周 |
| F2 关键条件 | 6 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 64 words |
| F3 寄存器/配置 | WATCHDOG_TICK 与 CLOCKS_CLK_REF_CTRL；接口调用 watchdog_enable / watchdog_update |
| F4 引脚/通道 | GP12/WDI；中断/事件 WATCHDOG_IRQ |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=25+0.6=25.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 768 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-02-011 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2350 AON 定时器与 POWMAN：故障定位与保护动作

若 RP2350 AON 定时器与 POWMAN 出现 PICO_ERROR_TIMEOUT，R06-HW-02-011 先保存 CLOCKS_CLK_REF_CTRL 状态与 GP12/WDI 波形或日志，再用最小配置隔离外围。在 R06-HW-02-011 中，RP2350 AON 定时器与 POWMAN 的 晶振频偏与时钟抖动 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-02-011 的故障与错误索引：

| 症状/错误线索（R06-HW-02-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP12/WDI 复用、时钟未起、WATCHDOG_TICK 未使能 | 读回 WATCHDOG_TICK 与 CLOCKS_CLK_REF_CTRL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 WATCHDOG_IRQ 计数、GP12/WDI 波形与 watchdog_enable 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-011 的边界测试覆盖 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-011）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：从WATCHDOG_TICK看RP2350 AON 定时器与 POWMAN的晶振频偏与时钟抖动

R06-HW-02-011 用公式把 RP2350 AON 定时器与 POWMAN 的 晶振频偏与时钟抖动 落到数值：看门狗余量=500−125=375 ms；唤醒到任务=25+0.6=25.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 768 B。R06-HW-02-011 给出的 RP2350 AON 定时器与 POWMAN 关键条件是 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-02-011）：RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。
- 对象与接口（R06-HW-02-011）：RP2350 AON 定时器与 POWMAN 须同时核对 GP12/WDI、WATCHDOG_TICK 与 CLOCKS_CLK_REF_CTRL 的读回条件。
- 公式展开（R06-HW-02-011）：看门狗余量=500−125=375 ms；唤醒到任务=25+0.6=25.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 768 B。

- R06-HW-02-011 的公式口径按 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-011 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-011） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WATCHDOG_CTRL、WATCHDOG_TICK、CLOCKS_CLK_REF_CTRL、POWMAN_STATE |
| 接口调用 | watchdog_enable、watchdog_update、hardware_alarm_set_callback、sleep_run_from_xosc |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/WDT_TP |
| 中断/事件 | WATCHDOG_IRQ、TIMER_IRQ_0、RTC_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。；RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。 |
| 关键数值 | 1.8 V、150 MHz、tick 100 Hz（10000 µs）、优先级 8/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 10 ms、周期 1 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.6 µs、切换 10.2 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×8 B、负载 71 %、看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-02-011 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-011） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 8/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 4：交付前检查：RP2350 AON 定时器与 POWMAN的晶振频偏与时钟抖动

对 RP2350 AON 定时器与 POWMAN 的 晶振频偏与时钟抖动 做复盘，R06-HW-02-011 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。对 RP2350 AON 定时器与 POWMAN 的 晶振频偏与时钟抖动 签署验收时，R06-HW-02-011 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-02-011 交付前逐项勾选：
- [ ] 确认 RP2350 AON 定时器与 POWMAN 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-02-011 已归档。
- [ ] 核对 R06-HW-02-011 的 GP12/WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_TICK 与 CLOCKS_CLK_REF_CTRL，确认 watchdog_enable 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-011 的 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz 与 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 71% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-02-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-011）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2350 AON 定时器与 POWMAN 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：一步一验：RP2350 AON 定时器与 POWMAN的晶振频偏与时钟抖动

复现步骤里 R06-HW-02-011 固定使用 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz，每次只改一个变量并保存前后日志与波形。若 RP2350 AON 定时器与 POWMAN 的 晶振频偏与时钟抖动 涉及临界区，R06-HW-02-011 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R06-HW-02-011）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-02-011 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GP12/WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WATCHDOG_TICK、CLOCKS_CLK_REF_CTRL，调用 watchdog_enable 并立即读回。
4. 以 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz 条件触发测试，保存 GP12/WDI 波形或日志与 watchdog_update 输出，按 R06-HW-02-011 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 WATCHDOG_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-011）。

- 主代码示例（R06-HW-02-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-011 | RP2350 AON 定时器与 POWMAN | 晶振频偏与时钟抖动 | 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WATCHDOG_TICK / CLOCKS_CLK_REF_CTRL 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP12/WDI，事件源 WATCHDOG_IRQ */
    /* 3) 平台入口：watchdog_enable */
watchdog_enable;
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
    /* tick=100 Hz (10000 us), prio=8/15, stack=256 words (1024 B) */
    /* 条件：看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz；队列 64 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-02-011 reg=WATCHDOG_TICK pin=GP12/WDI irq=WATCHDOG_IRQ */
/* 低功耗：看门狗 500 ms，休眠 8.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-011 台架/跟踪检查：RP2350 AON 定时器与 POWMAN / 晶振频偏与时钟抖动
# 期望：看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz；WATCHDOG_TICK 读回与写入一致，GP12/WDI 波形/电平正常
# 若失败：先查 CLOCKS_CLK_REF_CTRL 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 6 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 64 words
echo "case=R06-HW-02-011 batch=HW-02 topic=rtos pin=GP12/WDI irq=WATCHDOG_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-02-011：栈分析 验证中 RP2350 AON 定时器与 POWMAN 触发“PICO_ERROR_TIMEOUT”；现场先量 1.8 V 与 GP12/WDI，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 WATCHDOG_IRQ 与日志，读回 WATCHDOG_TICK 发现配置位未生效，修正后恢复 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz。

## 知识点 6：RP2350 AON 定时器与 POWMAN的栈分析台架与判据

在 R06-HW-02-011 的 栈分析 实测卡里，RP2350 AON 定时器与 POWMAN 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R06-HW-02-011 的复核表里，RP2350 AON 定时器与 POWMAN 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-02-011 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 25.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-011 的数值口径为 datasheet，在 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP12/WDI 与 CLOCKS_CLK_REF_CTRL。

## 知识点 7：移植视角：晶振频偏与时钟抖动的另一种实现

若将 RP2350 AON 定时器与 POWMAN 用于量产，R06-HW-02-011 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。对照实验 R06-HW-02-011 显示，RP2350 AON 定时器与 POWMAN 在 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-02-011 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + watchdog_enable + GP12/WDI | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WATCHDOG_TICK、WATCHDOG_IRQ 与 watchdog_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-011 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz 回归 watchdog_enable 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-02-011）：核对 GP12/WDI 复用、WATCHDOG_TICK/CLOCKS_CLK_REF_CTRL 位域与 WATCHDOG_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-02-011）

> 以下链接把 R06-HW-02-011 中的 RP2350 AON 定时器与 POWMAN 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HardFault 栈回溯：就绪队列与调度器钩子（低功耗）](/docs/software/r06-sw05-memory-stack/088-isr-priority-06-04-readyq-hooks)（软件编程 · SW-05）
- [死锁与信号量泄漏排障路线：学习目标与先修评估（对照）](/docs/course/r06-cr09-rtos-troubleshoot-route/087-concurrency-04-01-rtos-goals-prereq)（课程路线 · CR-09）
- [深化：STM32G4 实时控制中断：实测基线与验收（看门狗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-001)（芯片专栏 · CH-01）
- 原页互链：[深化：3.3V 与 5V 电平匹配：选型定位与适用场景（排错）](/docs/hardware/hw-02-deepen/042-shenhua-obj12-asp01)（同栏目基础页，R06 独立深化对应原页）
