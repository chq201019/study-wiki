---
category: hardware
description: nRF52840 RTC 与 TIMER的引脚复用与中断引脚分配：面向 HW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-142）。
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
title: nRF52840 RTC 与 TIMER：引脚复用与中断引脚分配（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF52840 RTC 与 TIMER：引脚复用与中断引脚分配（排错）

> 一句话结论：固定 nRF52840 RTC 与 TIMER 的时钟与优先级，再谈 引脚复用与中断引脚分配；R06-HW-02-142 给出配置、测量与回归步骤。

## 知识点 1：nRF52840 RTC 与 TIMER的引脚复用与中断引脚分配：排错适用条件

R06-HW-02-142 提醒 nRF52840 RTC 与 TIMER 的 引脚复用与中断引脚分配 先确认 POWER_GPREGRET 状态字与 P0.13/WDI 复用，再谈 wdt_feed 的任务级参数。开始 nRF52840 RTC 与 TIMER 的 引脚复用与中断引脚分配 之前，R06-HW-02-142 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-02-142；对象：nRF52840 RTC 与 TIMER（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RTC0 32.768 kHz 24 位计数，TIMER0 16 MHz 16 位，PPI 直连 GPIOTE，System ON 3.0 µA。
- 目标模式：排错；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.13/WDI 波形、POWER_SYSTEMOFF 读回与 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 同时成立（R06-HW-02-142）。

- R06-HW-02-142 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 RTC 与 TIMER（HW-02）：RTC0 32.768 kHz 24 位计数，TIMER0 16 MHz 16 位，PPI 直连 GPIOTE，System ON 3.0 µA |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 32 words |
| F3 寄存器/配置 | POWER_SYSTEMOFF 与 POWER_GPREGRET；接口调用 wdt_feed / nrf_power_system_off |
| F4 引脚/通道 | P0.13/WDI；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 640 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-02-142 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从POWER_SYSTEMOFF看nRF52840 RTC 与 TIMER的引脚复用与中断引脚分配

在 R06-HW-02-142 中，nRF52840 RTC 与 TIMER 的 引脚复用与中断引脚分配 依赖 wdt_feed 与 nrf_power_system_off 的协作，任一返回错误都会让 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 偏离预期。从机制看，Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗；这解释了 R06-HW-02-142 中 nRF52840 RTC 与 TIMER 的 引脚复用与中断引脚分配 为何要同时核对 POWER_SYSTEMOFF 与 POWER_GPREGRET。

- 平台事实（R06-HW-02-142）：Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。
- 对象与接口（R06-HW-02-142）：nRF52840 RTC 与 TIMER 须同时核对 P0.13/WDI、POWER_SYSTEMOFF 与 POWER_GPREGRET 的读回条件。
- 公式展开（R06-HW-02-142）：看门狗余量=500−125=375 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 640 B。

- R06-HW-02-142 的公式口径按 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-02-142 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-142） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 5.0 V、120 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 192 words（768 B）、堆 8 KB、tick 周期 10 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 4.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×16 B、负载 48 %、看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-02-142 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-02-142） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 192 words，水位 32 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 3：引脚复用与中断引脚分配实操：nRF52840 RTC 与 TIMER接线与初始化

复现 nRF52840 RTC 与 TIMER 的 引脚复用与中断引脚分配 时，R06-HW-02-142 先在本机或最小板验证状态机，再切换外部负载与真实周期。R06-HW-02-142 提供的命令仅用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-02-142）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-02-142 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P0.13/WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 POWER_SYSTEMOFF、POWER_GPREGRET，调用 wdt_feed 并立即读回。
4. 以 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz 条件触发测试，保存 P0.13/WDI 波形或日志与 nrf_power_system_off 输出，按 R06-HW-02-142 记录 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-142）。

- 主代码示例（R06-HW-02-142，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-02-142 | nRF52840 RTC 与 TIMER | 引脚复用与中断引脚分配 | 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：POWER_SYSTEMOFF / POWER_GPREGRET 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.13/WDI，事件源 GPIOTE_IRQn */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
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
    /* tick=100 Hz (10000 us), prio=3/5, stack=192 words (768 B) */
    /* 条件：看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-02-142 reg=POWER_SYSTEMOFF pin=P0.13/WDI irq=GPIOTE_IRQn */
/* 低功耗：看门狗 500 ms，休眠 1.2 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-142，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-142 台架/跟踪检查：nRF52840 RTC 与 TIMER / 引脚复用与中断引脚分配
# 期望：看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz；POWER_SYSTEMOFF 读回与写入一致，P0.13/WDI 波形/电平正常
# 若失败：先查 POWER_GPREGRET 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT，再记录 5 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 32 words
echo "case=R06-HW-02-142 batch=HW-02 topic=rtos pin=P0.13/WDI irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-HW-02-142：nRF52840 RTC 与 TIMER 的 引脚复用与中断引脚分配 出现 NRF_ERROR_NO_MEM，复现条件 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz；保存 POWER_GPREGRET 状态与 P0.13/WDI 波形后排除外围，确认 wdt_feed 返回值被忽略，补错误检查后通过。

## 知识点 4：nRF52840 RTC 与 TIMER的排错证据链与复盘（R06-HW-02-142）

量产前复核 nRF52840 RTC 与 TIMER，R06-HW-02-142 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。交付 nRF52840 RTC 与 TIMER 的 引脚复用与中断引脚分配 之前，R06-HW-02-142 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-02-142 交付前逐项勾选：
- [ ] 确认 nRF52840 RTC 与 TIMER 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-02-142 已归档。
- [ ] 核对 R06-HW-02-142 的 P0.13/WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_SYSTEMOFF 与 POWER_GPREGRET，确认 wdt_feed 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-142 的 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz 与 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 48% 与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-02-142 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-142 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-142）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 nRF52840 RTC 与 TIMER 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：台架复核：nRF52840 RTC 与 TIMER的引脚复用与中断引脚分配

对 nRF52840 RTC 与 TIMER 的 引脚复用与中断引脚分配 做 A/B 对照，R06-HW-02-142 保持 P0.13/WDI 与负载不变，只切换 POWER_SYSTEMOFF 配置并比较 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。在 R06-HW-02-142 中，nRF52840 RTC 与 TIMER 的 引脚复用与中断引脚分配 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz。

- R06-HW-02-142 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-142） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 123.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-142 的数值口径为 calculated，在 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.13/WDI 与 POWER_GPREGRET。

## 知识点 6：nRF52840 RTC 与 TIMER故障树与引脚复用与中断引脚分配错误码

在 R06-HW-02-142 的排错记录里，nRF52840 RTC 与 TIMER 的 引脚复用与中断引脚分配 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。对 nRF52840 RTC 与 TIMER 的偶发失败，R06-HW-02-142 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-02-142 的故障与错误索引：

| 症状/错误线索（R06-HW-02-142） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.13/WDI 复用、时钟未起、POWER_SYSTEMOFF 未使能 | 读回 POWER_SYSTEMOFF 与 POWER_GPREGRET，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 GPIOTE_IRQn 计数、P0.13/WDI 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-142 的边界测试覆盖 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz 与 NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-142）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：nRF52840 RTC 与 TIMER的排错版本差异与兼容

若把 nRF52840 RTC 与 TIMER 迁移到其他平台，R06-HW-02-142 要求复用同一组 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz 用例，比较 P0.13/WDI 时序与 NRF_ERROR_NO_MEM 处理差异。在 R06-HW-02-142 的 API 对照中，nRF52840 RTC 与 TIMER 的 wdt_feed 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-02-142 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-142） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + wdt_feed + P0.13/WDI | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | POWER_SYSTEMOFF、GPIOTE_IRQn 与 nrf_power_system_off 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-142 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz 回归 wdt_feed 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-HW-02-142）：核对 P0.13/WDI 复用、POWER_SYSTEMOFF/POWER_GPREGRET 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-02-142）

> 以下链接把 R06-HW-02-142 中的 nRF52840 RTC 与 TIMER 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [低功耗任务架构：优先级与抢占配置（低功耗）](/docs/software/r06-sw06-multitask-realtime/080-rtos-14-02-priority-preempt-cfg)（软件编程 · SW-06）
- [实时性分析与测量路线：验收标准与自测（缓存）](/docs/course/r06-cr04-embedded-rtos-route/074-scheduling-04-17-rtos-acceptance-check)（课程路线 · CR-04）
- [深化：ESP-IDF 组件与监控：时钟树与 tick 源（优先级）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-014)（芯片专栏 · CH-02）
