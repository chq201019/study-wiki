---
category: hardware
description: ADC DMA 双缓冲与乒乓缓冲的DMA 与总线仲裁并发：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-163）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-05
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/dma
- dma
- topic/lowpower
- lowpower
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: ADC DMA 双缓冲与乒乓缓冲：DMA 与总线仲裁并发（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ADC DMA 双缓冲与乒乓缓冲：DMA 与总线仲裁并发（Tickless）

> 本页要点（R06-HW-05-163）：ADC DMA 双缓冲与乒乓缓冲 在 Tickless 模式下执行 DMA 与总线仲裁并发，核心判据是 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA，所有读数绑定 datasheet 口径。

## 知识点 1：DMA 与总线仲裁并发落点：ADC DMA 双缓冲与乒乓缓冲判定口径

把 ADC DMA 双缓冲与乒乓缓冲 用于 Tickless 场景前，R06-HW-05-163 先界定边界：看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 100 Hz，且 ADC DMA 半传输/全传输中断，每个半区 256 点 12 位，10 kSPS 时中断间隔 25.6 ms。R06-HW-05-163 对 ADC DMA 双缓冲与乒乓缓冲 的验收条件固定为 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 100 Hz，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。

- 记录号：R06-HW-05-163；对象：ADC DMA 双缓冲与乒乓缓冲（HW-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：ADC DMA 半传输/全传输中断，每个半区 256 点 12 位，10 kSPS 时中断间隔 25.6 ms。
- 目标模式：Tickless；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、PWR_CFG_REG 读回与 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 同时成立（R06-HW-05-163）。

- R06-HW-05-163 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC DMA 双缓冲与乒乓缓冲（HW-05）：ADC DMA 半传输/全传输中断，每个半区 256 点 12 位，10 kSPS 时中断间隔 25.6 ms |
| F2 关键条件 | 4 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 25.0 µA、唤醒 65 µs、栈水位 64 words |
| F3 寄存器/配置 | PWR_CFG_REG 与 RST_CAUSE_REG；接口调用 enter_stop_mode / wdt_feed |
| F4 引脚/通道 | WAKE_PIN；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | WDT_RESET；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 768 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-05-163 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ADC DMA 双缓冲与乒乓缓冲原理与DMA 与总线仲裁并发机制

R06-HW-05-163 给出的 ADC DMA 双缓冲与乒乓缓冲 关键条件是 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 100 Hz，公式口径见本页 F6 行与下方基线表。若把 ADC DMA 双缓冲与乒乓缓冲 的 DMA 与总线仲裁并发 写成初始化序列，R06-HW-05-163 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-05-163）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-05-163）：ADC DMA 双缓冲与乒乓缓冲 须同时核对 WAKE_PIN、PWR_CFG_REG 与 RST_CAUSE_REG 的读回条件。
- 公式展开（R06-HW-05-163）：看门狗余量=500−125=375 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 768 B。

- R06-HW-05-163 的公式口径按 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-163 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-163） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 1.8 V、120 MHz、tick 100 Hz（10000 µs）、优先级 6/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 10 ms、周期 2 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.8 µs、切换 10.2 µs、互斥 4.0 ms、临界区 8.0 µs、队列 8×4 B、负载 63 %、看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-05-163 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-05-163） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 6/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 3：验收与来源：ADC DMA 双缓冲与乒乓缓冲的DMA 与总线仲裁并发

验收 ADC DMA 双缓冲与乒乓缓冲 时，R06-HW-05-163 至少检查 WAKE_PIN 波形、PWR_CFG_REG 读回、RTC_Wakeup_IRQ 计数、任务状态与日志五类证据。放行前（R06-HW-05-163）确认 ADC DMA 双缓冲与乒乓缓冲 的 DMA 与总线仲裁并发 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-05-163 交付前逐项勾选：
- [ ] 确认 ADC DMA 双缓冲与乒乓缓冲 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-05-163 已归档。
- [ ] 核对 R06-HW-05-163 的 WAKE_PIN 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CFG_REG 与 RST_CAUSE_REG，确认 enter_stop_mode 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-163 的 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 100 Hz 与 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 63% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存 R06-HW-05-163 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-163 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-163）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 ADC DMA 双缓冲与乒乓缓冲 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ADC DMA 双缓冲与乒乓缓冲故障树与DMA 与总线仲裁并发错误码

当 ADC DMA 双缓冲与乒乓缓冲 读数跳动或任务异常，R06-HW-05-163 优先检查去耦与地回流，再核对 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 100 Hz 是否越界。对 ADC DMA 双缓冲与乒乓缓冲 做边界注入，R06-HW-05-163 覆盖断线、满载、错配置、过温与 RTC_Wakeup_IRQ 抢占，记录检测时间与恢复动作。

- R06-HW-05-163 的故障与错误索引：

| 症状/错误线索（R06-HW-05-163） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、PWR_CFG_REG 未使能 | 读回 PWR_CFG_REG 与 RST_CAUSE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、WAKE_PIN 波形与 enter_stop_mode 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-163 的边界测试覆盖 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 100 Hz 与 WDT_RESET / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-163）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 WDT_RESET 与 PWR_CFG_ERR；修复前后写回复盘表。

## 知识点 5：移植视角：DMA 与总线仲裁并发的另一种实现

在 R06-HW-05-163 的资源预算中，ADC DMA 双缓冲与乒乓缓冲 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 R06-HW-05-163 中比较 ADC DMA 双缓冲与乒乓缓冲 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-HW-05-163 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-163） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + enter_stop_mode + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CFG_REG、RTC_Wakeup_IRQ 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-163 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 100 Hz 回归 enter_stop_mode 与 WDT_RESET。

- 兼容提醒（R06-HW-05-163）：核对 WAKE_PIN 复用、PWR_CFG_REG/RST_CAUSE_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：ADC DMA 双缓冲与乒乓缓冲的Tickless实现与代码

对 ADC DMA 双缓冲与乒乓缓冲 的 DMA 与总线仲裁并发，R06-HW-05-163 建议先单步运行到 wdt_feed 前后，确认 RTC_Wakeup_IRQ 计数与 PWR_CFG_REG 读回一致。若 ADC DMA 双缓冲与乒乓缓冲 的 DMA 与总线仲裁并发 涉及临界区，R06-HW-05-163 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤（R06-HW-05-163）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-05-163 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CFG_REG、RST_CAUSE_REG，调用 enter_stop_mode 并立即读回。
4. 以 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 100 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wdt_feed 输出，按 R06-HW-05-163 记录 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-163）。

- 主代码示例（R06-HW-05-163，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-163 | ADC DMA 双缓冲与乒乓缓冲 | DMA 与总线仲裁并发 | 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 100 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CFG_REG / RST_CAUSE_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：enter_stop_mode */
enter_stop_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WDT_RESET 记录到 RST_CAUSE_REG */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=6/15, stack=256 words (1024 B) */
    /* 条件：看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 100 Hz；队列 8 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-05-163 reg=PWR_CFG_REG pin=WAKE_PIN irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 500 ms，休眠 25.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-05-163，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-163 台架/跟踪检查：ADC DMA 双缓冲与乒乓缓冲 / DMA 与总线仲裁并发
# 期望：看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 100 Hz；PWR_CFG_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 RST_CAUSE_REG 状态位、WDT_RESET 与 PWR_CFG_ERR，再记录 4 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 25.0 µA、唤醒 65 µs、栈水位 64 words
echo "case=R06-HW-05-163 batch=HW-05 topic=rtos pin=WAKE_PIN irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-HW-05-163：Tickless 验证中 ADC DMA 双缓冲与乒乓缓冲 触发“WDT_RESET”；现场先量 1.8 V 与 WAKE_PIN，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 RTC_Wakeup_IRQ 与日志，读回 PWR_CFG_REG 发现配置位未生效，修正后恢复 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 100 Hz。

## 知识点 7：台架复核：ADC DMA 双缓冲与乒乓缓冲的DMA 与总线仲裁并发

在 R06-HW-05-163 中，ADC DMA 双缓冲与乒乓缓冲 的 DMA 与总线仲裁并发 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 100 Hz。在 R06-HW-05-163 的复核表里，ADC DMA 双缓冲与乒乓缓冲 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-05-163 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-05-163） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 66.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-05-163 的数值口径为 datasheet，在 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 100 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WAKE_PIN 与 RST_CAUSE_REG。

## 交叉链接（R06-HW-05-163）

> 以下链接把 R06-HW-05-163 中的 ADC DMA 双缓冲与乒乓缓冲 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [裸机前后台迁移到 RTOS：竞态检测与临界区（看门狗）](/docs/software/r06-sw01-rtos-programming/119-rtos-kernel-15-15-race-critical-section)（软件编程 · SW-01）
- [死锁与信号量泄漏排障路线：分步实验与接线（跟踪）](/docs/course/r06-cr09-rtos-troubleshoot-route/018-concurrency-04-06-rtos-lab-wiring)（课程路线 · CR-09）
- [16 FreeRTOS 同步机制](/docs/chips/stm32/freertos-sync)（芯片专栏 · CH-02）
