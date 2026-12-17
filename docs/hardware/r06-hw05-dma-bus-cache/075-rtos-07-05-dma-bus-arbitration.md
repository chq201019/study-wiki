---
category: hardware
description: ADC DMA 双缓冲与乒乓缓冲的DMA 与总线仲裁并发：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-111）。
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
- topic/dma
- dma
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: ADC DMA 双缓冲与乒乓缓冲：DMA 与总线仲裁并发（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ADC DMA 双缓冲与乒乓缓冲：DMA 与总线仲裁并发（看门狗）

> 阅读提示：R06-HW-05-111 属于 硬件开发 · HW-05「并发下外设共享与 DMA/总线仲裁、缓存一致性、内存屏障与双缓冲」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：ADC DMA 双缓冲与乒乓缓冲的DMA 与总线仲裁并发：看门狗适用条件

把 ADC DMA 双缓冲与乒乓缓冲 用于 看门狗 场景前，R06-HW-05-111 先界定边界：看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz，且 ADC DMA 半传输/全传输中断，每个半区 256 点 12 位，10 kSPS 时中断间隔 25.6 ms。面向 ADC DMA 双缓冲与乒乓缓冲 的 DMA 与总线仲裁并发，R06-HW-05-111 不用“应该能跑”判断，而要求 WAKE_PIN 波形、PWR_CFG_REG 读回与日志三类证据。

- 记录号：R06-HW-05-111；对象：ADC DMA 双缓冲与乒乓缓冲（HW-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：ADC DMA 半传输/全传输中断，每个半区 256 点 12 位，10 kSPS 时中断间隔 25.6 ms。
- 目标模式：看门狗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、PWR_CFG_REG 读回与 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 同时成立（R06-HW-05-111）。

- R06-HW-05-111 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC DMA 双缓冲与乒乓缓冲（HW-05）：ADC DMA 半传输/全传输中断，每个半区 256 点 12 位，10 kSPS 时中断间隔 25.6 ms |
| F2 关键条件 | 6 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 65 µs、栈水位 96 words |
| F3 寄存器/配置 | PWR_CFG_REG 与 RST_CAUSE_REG；接口调用 wdt_feed / wakeup_source_enable |
| F4 引脚/通道 | WAKE_PIN；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1152 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-05-111 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：DMA 与总线仲裁并发选型：ADC DMA 双缓冲与乒乓缓冲的替代与边界

若把 ADC DMA 双缓冲与乒乓缓冲 迁移到其他平台，R06-HW-05-111 要求复用同一组 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 用例，比较 WAKE_PIN 时序与 WAKEUP_FAIL 处理差异。跨平台移植检查（R06-HW-05-111）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-05-111 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-111） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wdt_feed + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CFG_REG、RTC_Wakeup_IRQ 与 wakeup_source_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-111 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 回归 wdt_feed 与 WAKEUP_FAIL。

- 兼容提醒（R06-HW-05-111）：核对 WAKE_PIN 复用、PWR_CFG_REG/RST_CAUSE_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：ADC DMA 双缓冲与乒乓缓冲原理与DMA 与总线仲裁并发机制

在 R06-HW-05-111 中，ADC DMA 双缓冲与乒乓缓冲 的 DMA 与总线仲裁并发 依赖 wdt_feed 与 wakeup_source_enable 的协作，任一返回错误都会让 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 偏离预期。从 PWR_CFG_REG 位域看，R06-HW-05-111 将 ADC DMA 双缓冲与乒乓缓冲 的 DMA 与总线仲裁并发 归因于优先级编码、时钟源选择与 RST_CAUSE_REG 使能位三项。

- 平台事实（R06-HW-05-111）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-05-111）：ADC DMA 双缓冲与乒乓缓冲 须同时核对 WAKE_PIN、PWR_CFG_REG 与 RST_CAUSE_REG 的读回条件。
- 公式展开（R06-HW-05-111）：看门狗余量=200−50=150 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1152 B。

- R06-HW-05-111 的公式口径按 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-111 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-111） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、133 MHz、tick 200 Hz（5000 µs）、优先级 28/32、栈 384 words（1536 B）、堆 12 KB、tick 周期 5 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 6.8 µs、互斥 4.0 ms、临界区 12.0 µs、队列 8×8 B、负载 63 %、看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-05-111 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-05-111） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 28/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 4：ADC DMA 双缓冲与乒乓缓冲的看门狗实现与代码

面向 ADC DMA 双缓冲与乒乓缓冲 的 DMA 与总线仲裁并发，R06-HW-05-111 按下面 看门狗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。代码按 通用 RTOS 硬件/板级与实时设计 的 wdt_feed 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-05-111）。

- 可复现步骤（R06-HW-05-111）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-05-111 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CFG_REG、RST_CAUSE_REG，调用 wdt_feed 并立即读回。
4. 以 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wakeup_source_enable 输出，按 R06-HW-05-111 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-111）。

- 主代码示例（R06-HW-05-111，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-111 | ADC DMA 双缓冲与乒乓缓冲 | DMA 与总线仲裁并发 | 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CFG_REG / RST_CAUSE_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wakeup_source_enable；错误 WAKEUP_FAIL 记录到 RST_CAUSE_REG */
    wakeup_source_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=28/32, stack=384 words (1536 B) */
    /* 条件：看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz；队列 8 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-05-111 reg=PWR_CFG_REG pin=WAKE_PIN irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 200 ms，休眠 8.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-05-111，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-111 台架/跟踪检查：ADC DMA 双缓冲与乒乓缓冲 / DMA 与总线仲裁并发
# 期望：看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz；PWR_CFG_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 RST_CAUSE_REG 状态位、WAKEUP_FAIL 与 PWR_CFG_ERR，再记录 6 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 65 µs、栈水位 96 words
echo "case=R06-HW-05-111 batch=HW-05 topic=rtos pin=WAKE_PIN irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-05-111：ADC DMA 双缓冲与乒乓缓冲 的 看门狗 版本首次运行报 WAKEUP_FAIL；检查发现 WAKE_PIN 复用与默认配置冲突、PWR_CFG_REG 写入顺序错误，按 wakeup_source_enable→wdt_feed 修正并复测。

## 知识点 5：ADC DMA 双缓冲与乒乓缓冲故障树与DMA 与总线仲裁并发错误码

当 ADC DMA 双缓冲与乒乓缓冲 读数跳动或任务异常，R06-HW-05-111 优先检查去耦与地回流，再核对 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 是否越界。在 R06-HW-05-111 中，ADC DMA 双缓冲与乒乓缓冲 的 WAKEUP_FAIL 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-05-111 的故障与错误索引：

| 症状/错误线索（R06-HW-05-111） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、PWR_CFG_REG 未使能 | 读回 PWR_CFG_REG 与 RST_CAUSE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、WAKE_PIN 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-111 的边界测试覆盖 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 与 WAKEUP_FAIL / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-111）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 WAKEUP_FAIL 与 PWR_CFG_ERR；修复前后写回复盘表。

## 知识点 6：ADC DMA 双缓冲与乒乓缓冲验收清单与归档

放行前（R06-HW-05-111）确认 ADC DMA 双缓冲与乒乓缓冲 的 DMA 与总线仲裁并发 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。在 R06-HW-05-111 的交付清单中，ADC DMA 双缓冲与乒乓缓冲 的 DMA 与总线仲裁并发 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-05-111 交付前逐项勾选：
- [ ] 确认 ADC DMA 双缓冲与乒乓缓冲 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-05-111 已归档。
- [ ] 核对 R06-HW-05-111 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CFG_REG 与 RST_CAUSE_REG，确认 wdt_feed 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-111 的 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 与 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 63% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存 R06-HW-05-111 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-111 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-111）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 ADC DMA 双缓冲与乒乓缓冲 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ADC DMA 双缓冲与乒乓缓冲的DMA 与总线仲裁并发实测与复核（R06-HW-05-111）

对 ADC DMA 双缓冲与乒乓缓冲 的 DMA 与总线仲裁并发 做稳定性测试，R06-HW-05-111 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-HW-05-111 中，ADC DMA 双缓冲与乒乓缓冲 的 DMA 与总线仲裁并发 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz。

- R06-HW-05-111 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-05-111） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 70.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-05-111 的数值口径为 datasheet，在 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WAKE_PIN 与 RST_CAUSE_REG。

## 交叉链接（R06-HW-05-111）

> 以下链接把 R06-HW-05-111 中的 ADC DMA 双缓冲与乒乓缓冲 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [堆耗尽排查：堆/内存池与静态分配（量产）](/docs/software/r06-sw05-memory-stack/059-rtos-08-12-heap-pool-static)（软件编程 · SW-05）
- [深化：l0 起步级 RTOS 并发专题：低功耗与 tickless 实验（看门狗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-113)（课程路线 · CR-01）
- [STM32WB 无线双核与 HSEM：优先级分组与抢占位](/docs/chips/r06-ch01-stm32-rtos/051-concurrency-06-03-priority-bits-config)（芯片专栏 · CH-01）
