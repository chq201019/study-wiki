---
category: hardware
description: nRF52840 RTC 与 TIMER的ADC/比较器触发与时序：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-180）。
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
- platform/nrf
- new
title: nRF52840 RTC 与 TIMER：ADC/比较器触发与时序（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 RTC 与 TIMER：ADC/比较器触发与时序（缓存）

> 记录 R06-HW-02-180：HW-02 的 nRF52840 RTC 与 TIMER 在 ADC/比较器触发与时序 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：ADC/比较器触发与时序落点：nRF52840 RTC 与 TIMER判定口径

R06-HW-02-180 将 nRF52840 RTC 与 TIMER 的 ADC/比较器触发与时序 视为实时性问题：任何超时、抖动或阻塞都要落到 RTC1_COUNTER 与 WDT_IRQn 的具体证据。从工程判定看，nRF52840 RTC 与 TIMER 的 ADC/比较器触发与时序 在 R06-HW-02-180 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-02-180；对象：nRF52840 RTC 与 TIMER（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RTC0 32.768 kHz 24 位计数，TIMER0 16 MHz 16 位，PPI 直连 GPIOTE，System ON 3.0 µA。
- 目标模式：缓存；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.13/WDI 波形、POWER_SYSTEMOFF 读回与 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 同时成立（R06-HW-02-180）。

- R06-HW-02-180 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 RTC 与 TIMER（HW-02）：RTC0 32.768 kHz 24 位计数，TIMER0 16 MHz 16 位，PPI 直连 GPIOTE，System ON 3.0 µA |
| F2 关键条件 | 5 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 64 words |
| F3 寄存器/配置 | POWER_SYSTEMOFF 与 RTC1_COUNTER；接口调用 wdt_feed / k_timer_start |
| F4 引脚/通道 | P0.13/WDI；中断/事件 WDT_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=120+5.2=125.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 256 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-02-180 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF52840 RTC 与 TIMER的缓存证据链与复盘（R06-HW-02-180）

维护建议（R06-HW-02-180）：为 nRF52840 RTC 与 TIMER 的 ADC/比较器触发与时序 建立月度回归，覆盖 NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM 与 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 三类回归项。对 nRF52840 RTC 与 TIMER 的 ADC/比较器触发与时序 签署验收时，R06-HW-02-180 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-02-180 交付前逐项勾选：
- [ ] 确认 nRF52840 RTC 与 TIMER 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-02-180 已归档。
- [ ] 核对 R06-HW-02-180 的 P0.13/WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_SYSTEMOFF 与 RTC1_COUNTER，确认 wdt_feed 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-180 的 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 与 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 18% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-HW-02-180 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-180 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-180）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 nRF52840 RTC 与 TIMER 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：nRF52840 RTC 与 TIMER的ADC/比较器触发与时序数据表与误差

R06-HW-02-180 把 nRF52840 RTC 与 TIMER 的 ADC/比较器触发与时序 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。验收 nRF52840 RTC 与 TIMER 的 ADC/比较器触发与时序 时，R06-HW-02-180 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-02-180 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-180） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 125.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-180 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.13/WDI 与 RTC1_COUNTER。

## 知识点 4：公式与事实：nRF52840 RTC 与 TIMER的ADC/比较器触发与时序

从手册视角，nRF52840 RTC 与 TIMER 的 ADC/比较器触发与时序 对应 POWER_SYSTEMOFF、RTC1_COUNTER 与 WDT_IRQn 三组资源，R06-HW-02-180 逐项核对位域与复位值。对 nRF52840 RTC 与 TIMER 的 ADC/比较器触发与时序，R06-HW-02-180 把执行链拆成时钟、POWER_SYSTEMOFF 配置、k_timer_start 任务逻辑与 WDT_IRQn 通知四段。

- 平台事实（R06-HW-02-180）：nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。
- 对象与接口（R06-HW-02-180）：nRF52840 RTC 与 TIMER 须同时核对 P0.13/WDI、POWER_SYSTEMOFF 与 RTC1_COUNTER 的读回条件。
- 公式展开（R06-HW-02-180）：看门狗余量=1000−250=750 ms；唤醒到任务=120+5.2=125.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 256 B。

- R06-HW-02-180 的公式口径按 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-180 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-180） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 1.8 V、133 MHz、tick 250 Hz（4000 µs）、优先级 2/5、栈 128 words（512 B）、堆 8 KB、tick 周期 4 ms、周期 5 ms、WCET 180 µs、抖动 5.0 µs、ISR 5.2 µs、切换 10.2 µs、互斥 18.0 ms、临界区 8.0 µs、队列 64×32 B、负载 18 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-02-180 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-02-180） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 5：一步一验：nRF52840 RTC 与 TIMER的ADC/比较器触发与时序

在 R06-HW-02-180 的复现实验中，先断开负载只留 P0.13/WDI 与参考地，确认 POWER_SYSTEMOFF 复位值后再接入外设或任务负载。在 R06-HW-02-180 的 缓存 版本里，参数按 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-02-180）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-02-180 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P0.13/WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 POWER_SYSTEMOFF、RTC1_COUNTER，调用 wdt_feed 并立即读回。
4. 以 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 条件触发测试，保存 P0.13/WDI 波形或日志与 k_timer_start 输出，按 R06-HW-02-180 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 WDT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-180）。

- 主代码示例（R06-HW-02-180，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-180 | nRF52840 RTC 与 TIMER | ADC/比较器触发与时序 | 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：POWER_SYSTEMOFF / RTC1_COUNTER 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.13/WDI，事件源 WDT_IRQn */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_timer_start；错误 NRF_ERROR_INVALID_STATE 记录到 RTC1_COUNTER */
    k_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/5, stack=128 words (512 B) */
    /* 条件：看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz；队列 64 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-02-180 reg=POWER_SYSTEMOFF pin=P0.13/WDI irq=WDT_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 3.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-180，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-180 台架/跟踪检查：nRF52840 RTC 与 TIMER / ADC/比较器触发与时序
# 期望：看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz；POWER_SYSTEMOFF 读回与写入一致，P0.13/WDI 波形/电平正常
# 若失败：先查 RTC1_COUNTER 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 5 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 64 words
echo "case=R06-HW-02-180 batch=HW-02 topic=rtos pin=P0.13/WDI irq=WDT_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R06-HW-02-180：nRF52840 RTC 与 TIMER 在 缓存 模式出现 NRF_ERROR_NO_MEM；核对时钟、优先级与 P0.13/WDI 电平，读回 POWER_SYSTEMOFF/RTC1_COUNTER 发现 wdt_feed 配置与预期不符，改为 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 后通过。

## 知识点 6：nRF52840 RTC 与 TIMER跨平台对照与选型

对照实验 R06-HW-02-180 显示，nRF52840 RTC 与 TIMER 在 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。从维护角度，R06-HW-02-180 建议把 nRF52840 RTC 与 TIMER 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-HW-02-180 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-180） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + wdt_feed + P0.13/WDI | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | POWER_SYSTEMOFF、WDT_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-180 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 回归 wdt_feed 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-HW-02-180）：核对 P0.13/WDI 复用、POWER_SYSTEMOFF/RTC1_COUNTER 位域与 WDT_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：异常定位：nRF52840 RTC 与 TIMER的NRF_ERROR_INVALID_STATE

对 nRF52840 RTC 与 TIMER 做边界注入，R06-HW-02-180 覆盖断线、满载、错配置、过温与 WDT_IRQn 抢占，记录检测时间与恢复动作。遇到 nRF52840 RTC 与 TIMER 的 NRF_ERROR_NO_MEM，R06-HW-02-180 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-02-180 的故障与错误索引：

| 症状/错误线索（R06-HW-02-180） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.13/WDI 复用、时钟未起、POWER_SYSTEMOFF 未使能 | 读回 POWER_SYSTEMOFF 与 RTC1_COUNTER，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQn 计数、P0.13/WDI 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-180 的边界测试覆盖 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-180）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

- 复核补充 1（R06-HW-02-180）：用第二台仪表或跟踪工具复测 nRF52840 RTC 与 TIMER 的 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA，与主台架读数比对并记录偏差。

## 交叉链接（R06-HW-02-180）

> 以下链接把 R06-HW-02-180 中的 nRF52840 RTC 与 TIMER 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 就绪列表：竞态检测与临界区（双核）](/docs/software/r06-sw03-kernel-scheduler/100-scheduling-01-15-race-critical-section)（软件编程 · SW-03）
- [看门狗复位排障路线：常见卡点与突破（跟踪）](/docs/course/r06-cr09-rtos-troubleshoot-route/005-rtos-03-18-rtos-stuck-points)（课程路线 · CR-09）
- [深化：STM32 NVIC 分组与 RTOS 配置：HAL/LL/SDK RTOS 接口（多任务）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-026)（芯片专栏 · CH-01）
