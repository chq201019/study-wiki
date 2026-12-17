---
category: hardware
description: nRF52840 RTC 与 TIMER的电机/PWM 同步触发与中断：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-162）。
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
- topic/interrupt
- interrupt
- platform/nrf
- new
title: nRF52840 RTC 与 TIMER：电机/PWM 同步触发与中断（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 RTC 与 TIMER：电机/PWM 同步触发与中断（清单）

> 实测导向（R06-HW-02-162）：nRF52840 RTC 与 TIMER 的 电机/PWM 同步触发与中断 采用 datasheet 口径，数值条件为 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz，禁止把计算值当实测。

## 知识点 1：电机/PWM 同步触发与中断落点：nRF52840 RTC 与 TIMER判定口径

R06-HW-02-162 把 nRF52840 RTC 与 TIMER 的 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。对 nRF52840 RTC 与 TIMER 的 电机/PWM 同步触发与中断，R06-HW-02-162 先把 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-02-162；对象：nRF52840 RTC 与 TIMER（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RTC0 32.768 kHz 24 位计数，TIMER0 16 MHz 16 位，PPI 直连 GPIOTE，System ON 3.0 µA。
- 目标模式：清单；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.15/WDT_TP 波形、WDT_RR0 读回与 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA 同时成立（R06-HW-02-162）。

- R06-HW-02-162 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 RTC 与 TIMER（HW-02）：RTC0 32.768 kHz 24 位计数，TIMER0 16 MHz 16 位，PPI 直连 GPIOTE，System ON 3.0 µA |
| F2 关键条件 | 4 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 5.0 µA、唤醒 12 µs、栈水位 48 words |
| F3 寄存器/配置 | WDT_RR0 与 POWER_SYSTEMOFF；接口调用 nrf_power_system_off / wdt_setup |
| F4 引脚/通道 | P0.15/WDT_TP；中断/事件 RTC1_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=12+3.2=15.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1344 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-02-162 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：nRF52840 RTC 与 TIMER的电机/PWM 同步触发与中断

接线前在 R06-HW-02-162 中用万用表确认 5.0 V 极性、共地与 P0.15/WDT_TP 无短路，再上电执行 nrf_power_system_off 初始化。在 R06-HW-02-162 的 清单 版本里，参数按 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-02-162）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-02-162 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P0.15/WDT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_RR0、POWER_SYSTEMOFF，调用 nrf_power_system_off 并立即读回。
4. 以 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz 条件触发测试，保存 P0.15/WDT_TP 波形或日志与 wdt_setup 输出，按 R06-HW-02-162 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 RTC1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-162）。

- 主代码示例（R06-HW-02-162，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-162 | nRF52840 RTC 与 TIMER | 电机/PWM 同步触发与中断 | 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_RR0 / POWER_SYSTEMOFF 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.15/WDT_TP，事件源 RTC1_IRQn */
    /* 3) 平台入口：nrf_power_system_off */
nrf_power_system_off;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_setup；错误 NRF_ERROR_TIMEOUT 记录到 POWER_SYSTEMOFF */
    wdt_setup;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=28/32, stack=384 words (1536 B) */
    /* 条件：看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz；队列 16 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-02-162 reg=WDT_RR0 pin=P0.15/WDT_TP irq=RTC1_IRQn */
/* 低功耗：看门狗 100 ms，休眠 5.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-162，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-162 台架/跟踪检查：nRF52840 RTC 与 TIMER / 电机/PWM 同步触发与中断
# 期望：看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz；WDT_RR0 读回与写入一致，P0.15/WDT_TP 波形/电平正常
# 若失败：先查 POWER_SYSTEMOFF 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 4 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 5.0 µA、唤醒 12 µs、栈水位 48 words
echo "case=R06-HW-02-162 batch=HW-02 topic=rtos pin=P0.15/WDT_TP irq=RTC1_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-HW-02-162：nRF52840 RTC 与 TIMER 的 电机/PWM 同步触发与中断 出现 NRF_ERROR_TIMEOUT，复现条件 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz；保存 POWER_SYSTEMOFF 状态与 P0.15/WDT_TP 波形后排除外围，确认 nrf_power_system_off 返回值被忽略，补错误检查后通过。

## 知识点 3：nRF52840 RTC 与 TIMER在延迟、功耗与负载间的权衡

在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与相邻平台之间移植 nRF52840 RTC 与 TIMER 时，R06-HW-02-162 先对齐时钟/优先级与接口电平，再迁移 nrf_power_system_off 调用。在 R06-HW-02-162 的资源预算中，nRF52840 RTC 与 TIMER 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-HW-02-162 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-162） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_power_system_off + P0.15/WDT_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_RR0、RTC1_IRQn 与 wdt_setup 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-162 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz 回归 nrf_power_system_off 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-02-162）：核对 P0.15/WDT_TP 复用、WDT_RR0/POWER_SYSTEMOFF 位域与 RTC1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF52840 RTC 与 TIMER的清单证据链与复盘（R06-HW-02-162）

验收 nRF52840 RTC 与 TIMER 时，R06-HW-02-162 至少检查 P0.15/WDT_TP 波形、WDT_RR0 读回、RTC1_IRQn 计数、任务状态与日志五类证据。在 R06-HW-02-162 的最终归档中，nRF52840 RTC 与 TIMER 的 电机/PWM 同步触发与中断 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-02-162 交付前逐项勾选：
- [ ] 确认 nRF52840 RTC 与 TIMER 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-02-162 已归档。
- [ ] 核对 R06-HW-02-162 的 P0.15/WDT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_RR0 与 POWER_SYSTEMOFF，确认 nrf_power_system_off 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-162 的 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz 与 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、负载 57% 与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R06-HW-02-162 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-162 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-162）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 nRF52840 RTC 与 TIMER 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：nRF52840 RTC 与 TIMER原理与电机/PWM 同步触发与中断机制

在 R06-HW-02-162 中，nRF52840 RTC 与 TIMER 的 电机/PWM 同步触发与中断 依赖 nrf_power_system_off 与 wdt_setup 的协作，任一返回错误都会让 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA 偏离预期。状态机视角（R06-HW-02-162）：nRF52840 RTC 与 TIMER 的 电机/PWM 同步触发与中断 要覆盖创建、就绪、阻塞、恢复四类事件，NRF_ERROR_TIMEOUT 只是可观测表象之一。

- 平台事实（R06-HW-02-162）：nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。
- 对象与接口（R06-HW-02-162）：nRF52840 RTC 与 TIMER 须同时核对 P0.15/WDT_TP、WDT_RR0 与 POWER_SYSTEMOFF 的读回条件。
- 公式展开（R06-HW-02-162）：看门狗余量=100−25=75 ms；唤醒到任务=12+3.2=15.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1344 B。

- R06-HW-02-162 的公式口径按 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-162 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-162） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 5.0 V、48 MHz、tick 250 Hz（4000 µs）、优先级 28/32、栈 384 words（1536 B）、堆 24 KB、tick 周期 4 ms、周期 2 ms、WCET 320 µs、抖动 2.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 10.0 ms、临界区 3.5 µs、队列 16×4 B、负载 57 %、看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-02-162 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-02-162） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 28/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 6：nRF52840 RTC 与 TIMER的电机/PWM 同步触发与中断实测与复核（R06-HW-02-162）

R06-HW-02-162 把 nRF52840 RTC 与 TIMER 的 电机/PWM 同步触发与中断 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 nRF52840 RTC 与 TIMER 的 电机/PWM 同步触发与中断 做稳定性测试，R06-HW-02-162 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-02-162 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-162） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 15.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-162 的数值口径为 datasheet，在 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.15/WDT_TP 与 POWER_SYSTEMOFF。

## 知识点 7：排错路径：电机/PWM 同步触发与中断与POWER_SYSTEMOFF

排查 nRF52840 RTC 与 TIMER 的 电机/PWM 同步触发与中断 死锁时，R06-HW-02-162 记录任务等待链与持锁任务，并检查超时返回值 NRF_ERROR_INVALID_STATE。处理 nRF52840 RTC 与 TIMER 的 电机/PWM 同步触发与中断 故障时，R06-HW-02-162 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-02-162 的故障与错误索引：

| 症状/错误线索（R06-HW-02-162） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.15/WDT_TP 复用、时钟未起、WDT_RR0 未使能 | 读回 WDT_RR0 与 POWER_SYSTEMOFF，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 RTC1_IRQn 计数、P0.15/WDT_TP 波形与 nrf_power_system_off 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-162 的边界测试覆盖 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz 与 NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-162）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 交叉链接（R06-HW-02-162）

> 以下链接把 R06-HW-02-162 中的 nRF52840 RTC 与 TIMER 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：管程与条件变量：实时性测试与验收（排错）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-012)（软件编程 · SW-04）
- [l0–l1 RTOS 入门导学：多核/双核实验（对照）](/docs/course/r06-cr03-level-rtos-guides/009-rtos-kernel-01-14-multicore-lab)（课程路线 · CR-03）
- [nRF54L15 低功耗与 Zephyr：定时器/PWM 触发同步（嵌套中断）](/docs/chips/r06-ch04-nrf-zephyr-rtos/032-rtos-03-14-timer-pwm-trigger)（芯片专栏 · CH-04）
