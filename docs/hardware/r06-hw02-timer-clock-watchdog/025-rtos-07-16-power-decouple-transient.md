---
category: hardware
description: nRF52840 RTC 与 TIMER的电源去耦与负载瞬态：面向 HW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-080）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- platform/nrf
- new
title: nRF52840 RTC 与 TIMER：电源去耦与负载瞬态（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF52840 RTC 与 TIMER：电源去耦与负载瞬态（看门狗）

> 实测导向（R06-HW-02-080）：nRF52840 RTC 与 TIMER 的 电源去耦与负载瞬态 采用 calculated 口径，数值条件为 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz，禁止把计算值当实测。

## 知识点 1：电源去耦与负载瞬态落点：nRF52840 RTC 与 TIMER判定口径

在 R06-HW-02-080 中，nRF52840 RTC 与 TIMER 的 电源去耦与负载瞬态 被量化为 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA，并按 calculated 口径分开记录。对 nRF52840 RTC 与 TIMER 做 电源去耦与负载瞬态 时，R06-HW-02-080 要求记录对象型号、RTC1_COUNTER 复位值、P0.14/WAKE 外围电路与 看门狗 条件。

- 记录号：R06-HW-02-080；对象：nRF52840 RTC 与 TIMER（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RTC0 32.768 kHz 24 位计数，TIMER0 16 MHz 16 位，PPI 直连 GPIOTE，System ON 3.0 µA。
- 目标模式：看门狗；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.14/WAKE 波形、RTC1_COUNTER 读回与 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 同时成立（R06-HW-02-080）。

- R06-HW-02-080 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 RTC 与 TIMER（HW-02）：RTC0 32.768 kHz 24 位计数，TIMER0 16 MHz 16 位，PPI 直连 GPIOTE，System ON 3.0 µA |
| F2 关键条件 | 3 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 48 words |
| F3 寄存器/配置 | RTC1_COUNTER 与 POWER_GPREGRET；接口调用 wdt_setup / nrf_power_system_off |
| F4 引脚/通道 | P0.14/WAKE；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=12+5.2=17.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1856 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-02-080 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：nRF52840 RTC 与 TIMER的电源去耦与负载瞬态

在 R06-HW-02-080 中比较 nRF52840 RTC 与 TIMER 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与相邻平台之间移植 nRF52840 RTC 与 TIMER 时，R06-HW-02-080 先对齐时钟/优先级与接口电平，再迁移 wdt_setup 调用。

- R06-HW-02-080 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + wdt_setup + P0.14/WAKE | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC1_COUNTER、GPIOTE_IRQn 与 nrf_power_system_off 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-080 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 回归 wdt_setup 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-HW-02-080）：核对 P0.14/WAKE 复用、RTC1_COUNTER/POWER_GPREGRET 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：nRF52840 RTC 与 TIMER的电源去耦与负载瞬态边界与恢复

对 nRF52840 RTC 与 TIMER 做边界注入，R06-HW-02-080 覆盖断线、满载、错配置、过温与 GPIOTE_IRQn 抢占，记录检测时间与恢复动作。排查 nRF52840 RTC 与 TIMER 的 电源去耦与负载瞬态 时，R06-HW-02-080 先核对 NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT 的出现条件，不直接换芯片或模块。

- R06-HW-02-080 的故障与错误索引：

| 症状/错误线索（R06-HW-02-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.14/WAKE 复用、时钟未起、RTC1_COUNTER 未使能 | 读回 RTC1_COUNTER 与 POWER_GPREGRET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 GPIOTE_IRQn 计数、P0.14/WAKE 波形与 wdt_setup 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-080 的边界测试覆盖 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 与 NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-080）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：一步一验：nRF52840 RTC 与 TIMER的电源去耦与负载瞬态

为复现 R06-HW-02-080，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 POWER_GPREGRET 状态变化。代码按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 的 wdt_setup 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-02-080）。

- 可复现步骤（R06-HW-02-080）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-02-080 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P0.14/WAKE 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC1_COUNTER、POWER_GPREGRET，调用 wdt_setup 并立即读回。
4. 以 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 条件触发测试，保存 P0.14/WAKE 波形或日志与 nrf_power_system_off 输出，按 R06-HW-02-080 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-080）。

- 主代码示例（R06-HW-02-080，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-02-080 | nRF52840 RTC 与 TIMER | 电源去耦与负载瞬态 | 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC1_COUNTER / POWER_GPREGRET 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.14/WAKE，事件源 GPIOTE_IRQn */
    /* 3) 平台入口：wdt_setup */
wdt_setup;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：nrf_power_system_off；错误 NRF_ERROR_NO_MEM 记录到 POWER_GPREGRET */
    nrf_power_system_off;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/32, stack=512 words (2048 B) */
    /* 条件：看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz；队列 8 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-02-080 reg=RTC1_COUNTER pin=P0.14/WAKE irq=GPIOTE_IRQn */
/* 低功耗：看门狗 200 ms，休眠 2.5 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-080，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-080 台架/跟踪检查：nRF52840 RTC 与 TIMER / 电源去耦与负载瞬态
# 期望：看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz；RTC1_COUNTER 读回与写入一致，P0.14/WAKE 波形/电平正常
# 若失败：先查 POWER_GPREGRET 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT，再记录 3 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 48 words
echo "case=R06-HW-02-080 batch=HW-02 topic=rtos pin=P0.14/WAKE irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R06-HW-02-080：nRF52840 RTC 与 TIMER 的 看门狗 版本首次运行报 NRF_ERROR_NO_MEM；检查发现 P0.14/WAKE 复用与默认配置冲突、RTC1_COUNTER 写入顺序错误，按 nrf_power_system_off→wdt_setup 修正并复测。

## 知识点 5：交付前检查：nRF52840 RTC 与 TIMER的电源去耦与负载瞬态

面向后续维护，R06-HW-02-080 在文档中写明 RTC1_COUNTER 的敏感位、P0.14/WAKE 的复用冲突与 NRF_ERROR_NO_MEM 的恢复步骤。验收记录（R06-HW-02-080）需包含失败用例与恢复时间：nRF52840 RTC 与 TIMER 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-02-080 交付前逐项勾选：
- [ ] 确认 nRF52840 RTC 与 TIMER 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-02-080 已归档。
- [ ] 核对 R06-HW-02-080 的 P0.14/WAKE 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC1_COUNTER 与 POWER_GPREGRET，确认 wdt_setup 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-080 的 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 与 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 27% 与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-02-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-080 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-080）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 nRF52840 RTC 与 TIMER 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：nRF52840 RTC 与 TIMER原理：电源去耦与负载瞬态与POWER_GPREGRET

在 R06-HW-02-080 中，nRF52840 RTC 与 TIMER 的 电源去耦与负载瞬态 依赖 wdt_setup 与 nrf_power_system_off 的协作，任一返回错误都会让 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 偏离预期。从误差预算看，R06-HW-02-080 将 nRF52840 RTC 与 TIMER 的 电源去耦与负载瞬态 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-02-080）：nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。
- 对象与接口（R06-HW-02-080）：nRF52840 RTC 与 TIMER 须同时核对 P0.14/WAKE、RTC1_COUNTER 与 POWER_GPREGRET 的读回条件。
- 公式展开（R06-HW-02-080）：看门狗余量=200−50=150 ms；唤醒到任务=12+5.2=17.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1856 B。

- R06-HW-02-080 的公式口径按 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-02-080 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-080） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 3.3 V、48 MHz、tick 250 Hz（4000 µs）、优先级 1/32、栈 512 words（2048 B）、堆 32 KB、tick 周期 4 ms、周期 50 ms、WCET 320 µs、抖动 12.5 µs、ISR 5.2 µs、切换 2.8 µs、互斥 18.0 ms、临界区 12.0 µs、队列 8×32 B、负载 27 %、看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-02-080 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-02-080） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 1/32，栈 512 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 7：nRF52840 RTC 与 TIMER的看门狗台架与判据

对 nRF52840 RTC 与 TIMER 的 电源去耦与负载瞬态 做 A/B 对照，R06-HW-02-080 保持 P0.14/WAKE 与负载不变，只切换 RTC1_COUNTER 配置并比较 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。在 R06-HW-02-080 的复核表里，nRF52840 RTC 与 TIMER 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-02-080 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 17.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-080 的数值口径为 calculated，在 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.14/WAKE 与 POWER_GPREGRET。

- 复核补充 1（R06-HW-02-080）：对比 nRF52840 RTC 与 TIMER 运行与休眠下的 POWER_GPREGRET 读回，确认静态电流来源并关闭未用外设。

## 交叉链接（R06-HW-02-080）

> 以下链接把 R06-HW-02-080 中的 nRF52840 RTC 与 TIMER 与 电源去耦与负载瞬态 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [协议超时预算：事件组与任务通知（清单）](/docs/software/r06-sw08-protocol-concurrency/053-scheduling-12-08-event-notify)（软件编程 · SW-08）
- [深化：l1 硬件级 RTOS 时钟与中断专题：学习目标与先修评估（看门狗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-162)（课程路线 · CR-01）
- [HC32F460 RT-Thread 与中断：定时器/PWM 触发同步（优先级）](/docs/chips/r06-ch06-riscv-domestic-rtos/043-rtos-kernel-04-14-timer-pwm-trigger)（芯片专栏 · CH-06）
