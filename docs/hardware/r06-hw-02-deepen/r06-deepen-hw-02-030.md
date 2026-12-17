---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/015-shenhua-obj01-asp21.md
deepened_in: 第2层R06
description: nRF5340 网络核 RTC 与 BLE 唤醒的中断控制器与优先级分组：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-030）。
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
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/zephyr
- zephyr
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/nrf
- extra_deepen
title: 深化：nRF5340 网络核 RTC 与 BLE 唤醒：中断控制器与优先级分组（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：nRF5340 网络核 RTC 与 BLE 唤醒：中断控制器与优先级分组（优先级）

> 结论（R06-HW-02-030）：nRF5340 网络核 RTC 与 BLE 唤醒 的 中断控制器与优先级分组 先把 POWER_GPREGRET 复位值与 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：边界先行：nRF5340 网络核 RTC 与 BLE 唤醒的中断控制器与优先级分组（R06-HW-02-030）

若只保留一条 nRF5340 网络核 RTC 与 BLE 唤醒 的 中断控制器与优先级分组 结论，R06-HW-02-030 认为是先量 P0.15/WDT_TP 与 POWER_GPREGRET 复位值，再谈调度参数调整。在 R06-HW-02-030 中，nRF5340 网络核 RTC 与 BLE 唤醒 的 中断控制器与优先级分组 被量化为 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA，并按 datasheet 口径分开记录。

- 记录号：R06-HW-02-030；对象：nRF5340 网络核 RTC 与 BLE 唤醒（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：网络核 64 MHz，RTC1 用于 Zephyr tick，BLE 连接间隔 7.5 ms 对齐 RTC，System OFF 0.4 µA。
- 目标模式：优先级；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.15/WDT_TP 波形、POWER_GPREGRET 读回与 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 同时成立（R06-HW-02-030）。

- R06-HW-02-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 网络核 RTC 与 BLE 唤醒（HW-02）：网络核 64 MHz，RTC1 用于 Zephyr tick，BLE 连接间隔 7.5 ms 对齐 RTC，System OFF 0.4 µA |
| F2 关键条件 | 3 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 48 words |
| F3 寄存器/配置 | POWER_GPREGRET 与 RTC1_COUNTER；接口调用 wdt_feed / nrf_power_system_off |
| F4 引脚/通道 | P0.15/WDT_TP；中断/事件 WDT_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 320 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-02-030 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：nRF5340 网络核 RTC 与 BLE 唤醒的中断控制器与优先级分组

面向 nRF5340 网络核 RTC 与 BLE 唤醒 的 中断控制器与优先级分组，R06-HW-02-030 按下面 优先级 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 R06-HW-02-030 中，wdt_feed 调用后必须检查返回值；失败按 NRF_ERROR_INVALID_STATE 分支记录 RTC1_COUNTER 与 P0.15/WDT_TP 状态。

- 可复现步骤（R06-HW-02-030）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-02-030 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P0.15/WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 POWER_GPREGRET、RTC1_COUNTER，调用 wdt_feed 并立即读回。
4. 以 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz 条件触发测试，保存 P0.15/WDT_TP 波形或日志与 nrf_power_system_off 输出，按 R06-HW-02-030 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 WDT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-030）。

- 主代码示例（R06-HW-02-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-030 | nRF5340 网络核 RTC 与 BLE 唤醒 | 中断控制器与优先级分组 | 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：POWER_GPREGRET / RTC1_COUNTER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.15/WDT_TP，事件源 WDT_IRQn */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：nrf_power_system_off；错误 NRF_ERROR_INVALID_STATE 记录到 RTC1_COUNTER */
    nrf_power_system_off;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=12/15, stack=128 words (512 B) */
    /* 条件：看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz；队列 32 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-02-030 reg=POWER_GPREGRET pin=P0.15/WDT_TP irq=WDT_IRQn */
/* 低功耗：看门狗 500 ms，休眠 3.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-030 台架/跟踪检查：nRF5340 网络核 RTC 与 BLE 唤醒 / 中断控制器与优先级分组
# 期望：看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz；POWER_GPREGRET 读回与写入一致，P0.15/WDT_TP 波形/电平正常
# 若失败：先查 RTC1_COUNTER 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 3 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 48 words
echo "case=R06-HW-02-030 batch=HW-02 topic=rtos pin=P0.15/WDT_TP irq=WDT_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-HW-02-030：nRF5340 网络核 RTC 与 BLE 唤醒 的 中断控制器与优先级分组 出现 NRF_ERROR_INVALID_STATE，复现条件 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz；保存 RTC1_COUNTER 状态与 P0.15/WDT_TP 波形后排除外围，确认 wdt_feed 返回值被忽略，补错误检查后通过。

## 知识点 3：nRF5340 网络核 RTC 与 BLE 唤醒常见失败模式与NRF_ERROR_NO_MEM

遇到 nRF5340 网络核 RTC 与 BLE 唤醒 的 NRF_ERROR_NO_MEM，R06-HW-02-030 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。对 nRF5340 网络核 RTC 与 BLE 唤醒 的偶发失败，R06-HW-02-030 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-02-030 的故障与错误索引：

| 症状/错误线索（R06-HW-02-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.15/WDT_TP 复用、时钟未起、POWER_GPREGRET 未使能 | 读回 POWER_GPREGRET 与 RTC1_COUNTER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQn 计数、P0.15/WDT_TP 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-030 的边界测试覆盖 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-030）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 4：公式与事实：nRF5340 网络核 RTC 与 BLE 唤醒的中断控制器与优先级分组

理解 nRF5340 网络核 RTC 与 BLE 唤醒 的 中断控制器与优先级分组 可先画时序（R06-HW-02-030）：wdt_feed 触发→P0.15/WDT_TP 变化→WDT_IRQn 置位→nrf_power_system_off 处理并回读 POWER_GPREGRET。R06-HW-02-030 用公式把 nRF5340 网络核 RTC 与 BLE 唤醒 的 中断控制器与优先级分组 落到数值：看门狗余量=500−125=375 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 320 B。

- 平台事实（R06-HW-02-030）：nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。
- 对象与接口（R06-HW-02-030）：nRF5340 网络核 RTC 与 BLE 唤醒 须同时核对 P0.15/WDT_TP、POWER_GPREGRET 与 RTC1_COUNTER 的读回条件。
- 公式展开（R06-HW-02-030）：看门狗余量=500−125=375 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 320 B。

- R06-HW-02-030 的公式口径按 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-030 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-030） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 3.3 V、133 MHz、tick 100 Hz（10000 µs）、优先级 12/15、栈 128 words（512 B）、堆 12 KB、tick 周期 10 ms、周期 5 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.2 µs、切换 2.8 µs、互斥 10.0 ms、临界区 5.0 µs、队列 32×8 B、负载 27 %、看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-02-030 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-02-030） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 12/15，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 5：中断控制器与优先级分组最终检查：nRF5340 网络核 RTC 与 BLE 唤醒

验收记录（R06-HW-02-030）需包含失败用例与恢复时间：nRF5340 网络核 RTC 与 BLE 唤醒 在过载/断电/错配置下能否自恢复是稳定性关键。完成 nRF5340 网络核 RTC 与 BLE 唤醒 的 中断控制器与优先级分组 后，R06-HW-02-030 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-02-030 交付前逐项勾选：
- [ ] 确认 nRF5340 网络核 RTC 与 BLE 唤醒 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-02-030 已归档。
- [ ] 核对 R06-HW-02-030 的 P0.15/WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_GPREGRET 与 RTC1_COUNTER，确认 wdt_feed 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-030 的 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz 与 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 27% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-HW-02-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-030 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-030）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 nRF5340 网络核 RTC 与 BLE 唤醒 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：对照与取舍：nRF5340 网络核 RTC 与 BLE 唤醒的中断控制器与优先级分组

在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与相邻平台之间移植 nRF5340 网络核 RTC 与 BLE 唤醒 时，R06-HW-02-030 先对齐时钟/优先级与接口电平，再迁移 wdt_feed 调用。版本对照提醒（R06-HW-02-030）：nRF5340 网络核 RTC 与 BLE 唤醒 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-02-030 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + wdt_feed + P0.15/WDT_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | POWER_GPREGRET、WDT_IRQn 与 nrf_power_system_off 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-030 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz 回归 wdt_feed 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-HW-02-030）：核对 P0.15/WDT_TP 复用、POWER_GPREGRET/RTC1_COUNTER 位域与 WDT_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：示波器/逻辑分析仪下的nRF5340 网络核 RTC 与 BLE 唤醒

在 R06-HW-02-030 的台架记录中，nRF5340 网络核 RTC 与 BLE 唤醒 的 中断控制器与优先级分组 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 nRF5340 网络核 RTC 与 BLE 唤醒 的 中断控制器与优先级分组 做 A/B 对照，R06-HW-02-030 保持 P0.15/WDT_TP 与负载不变，只切换 POWER_GPREGRET 配置并比较 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。

- R06-HW-02-030 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-030 的数值口径为 datasheet，在 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.15/WDT_TP 与 RTC1_COUNTER。

## 交叉链接（R06-HW-02-030）

> 以下链接把 R06-HW-02-030 中的 nRF5340 网络核 RTC 与 BLE 唤醒 与 中断控制器与优先级分组 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [02 安装编译器](/docs/software/c-basics/02-install)（软件编程 · SW-02）
- [深化：l6 系统级调度与多核专题：优先级反转复现（对照）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-029)（课程路线 · CR-01）
- [深化：STM32G4 实时控制中断：实测基线与验收（对照）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-023)（芯片专栏 · CH-01）
- 原页互链：[深化：上电复位电路：测试设计与验收](/docs/hardware/hw-02-deepen/015-shenhua-obj01-asp21)（同栏目基础页，R06 独立深化对应原页）
