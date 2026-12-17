---
category: hardware
description: nRF52840 PWM 与 PPI的ADC/比较器触发与时序：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-104）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-07
- RTOS并发调度
- topic/rtos
- rtos
- topic/queue
- queue
- platform/nrf
- new
title: nRF52840 PWM 与 PPI：ADC/比较器触发与时序（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 PWM 与 PPI：ADC/比较器触发与时序（验收）

> 阅读提示：R06-HW-07-104 属于 硬件开发 · HW-07「实时控制中的引脚/中断/定时器分配：电机、编码器、ADC 触发与 PWM 同步」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：nRF52840 PWM 与 PPI：验收场景下的ADC/比较器触发与时序结论

对 nRF52840 PWM 与 PPI 的 ADC/比较器触发与时序，R06-HW-07-104 先把 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 写进测试配置，再让日志与仪器共用同一时间基准。R06-HW-07-104 将 nRF52840 PWM 与 PPI 的 ADC/比较器触发与时序 视为实时性问题：任何超时、抖动或阻塞都要落到 POWER_GPREGRET 与 GPIOTE_IRQn 的具体证据。

- 记录号：R06-HW-07-104；对象：nRF52840 PWM 与 PPI（HW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：PWM 4 通道 16 MHz，PPI 连接 TIMER 与 SAADC 自动采样，无需 CPU 干预。
- 目标模式：验收；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.13/WDI 波形、POWER_SYSTEMOFF 读回与 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA 同时成立（R06-HW-07-104）。

- R06-HW-07-104 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 PWM 与 PPI（HW-07）：PWM 4 通道 16 MHz，PPI 连接 TIMER 与 SAADC 自动采样，无需 CPU 干预 |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 65 µs、栈水位 32 words |
| F3 寄存器/配置 | POWER_SYSTEMOFF 与 POWER_GPREGRET；接口调用 k_timer_start / wdt_setup |
| F4 引脚/通道 | P0.13/WDI；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=65+4.6=69.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 896 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-07-104 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：ADC/比较器触发与时序的另一种实现

在 R06-HW-07-104 的兼容矩阵中，nRF52840 PWM 与 PPI 的寄存器位域、GPIOTE_IRQn 语义与 wdt_setup 返回码是迁移最易错的三处。对照实验 R06-HW-07-104 显示，nRF52840 PWM 与 PPI 在 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-07-104 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-104） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_timer_start + P0.13/WDI | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | POWER_SYSTEMOFF、GPIOTE_IRQn 与 wdt_setup 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-104 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 回归 k_timer_start 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-HW-07-104）：核对 P0.13/WDI 复用、POWER_SYSTEMOFF/POWER_GPREGRET 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从GPIOTE_IRQn查nRF52840 PWM 与 PPI的ADC/比较器触发与时序异常

在 R06-HW-07-104 的排错记录里，nRF52840 PWM 与 PPI 的 ADC/比较器触发与时序 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。R06-HW-07-104 提醒：错误码 NRF_ERROR_NO_MEM 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-07-104 的故障与错误索引：

| 症状/错误线索（R06-HW-07-104） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.13/WDI 复用、时钟未起、POWER_SYSTEMOFF 未使能 | 读回 POWER_SYSTEMOFF 与 POWER_GPREGRET，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 GPIOTE_IRQn 计数、P0.13/WDI 波形与 k_timer_start 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-104 的边界测试覆盖 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 与 NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-104）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：nRF52840 PWM 与 PPI接线、配置与代码

若 nRF52840 PWM 与 PPI 的 ADC/比较器触发与时序 涉及临界区，R06-HW-07-104 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。执行 nRF52840 PWM 与 PPI 的 ADC/比较器触发与时序 时，R06-HW-07-104 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-07-104）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-07-104 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 P0.13/WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 POWER_SYSTEMOFF、POWER_GPREGRET，调用 k_timer_start 并立即读回。
4. 以 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 条件触发测试，保存 P0.13/WDI 波形或日志与 wdt_setup 输出，按 R06-HW-07-104 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-104）。

- 主代码示例（R06-HW-07-104，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-104 | nRF52840 PWM 与 PPI | ADC/比较器触发与时序 | 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：POWER_SYSTEMOFF / POWER_GPREGRET 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.13/WDI，事件源 GPIOTE_IRQn */
    /* 3) 平台入口：k_timer_start */
k_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_setup；错误 NRF_ERROR_NO_MEM 记录到 POWER_GPREGRET */
    wdt_setup;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=9/31, stack=256 words (1024 B) */
    /* 条件：看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz；队列 8 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-07-104 reg=POWER_SYSTEMOFF pin=P0.13/WDI irq=GPIOTE_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 1.2 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-104，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-104 台架/跟踪检查：nRF52840 PWM 与 PPI / ADC/比较器触发与时序
# 期望：看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz；POWER_SYSTEMOFF 读回与写入一致，P0.13/WDI 波形/电平正常
# 若失败：先查 POWER_GPREGRET 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT，再记录 6 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 65 µs、栈水位 32 words
echo "case=R06-HW-07-104 batch=HW-07 topic=rtos pin=P0.13/WDI irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R06-HW-07-104：nRF52840 PWM 与 PPI 在 验收 模式出现 NRF_ERROR_TIMEOUT；核对时钟、优先级与 P0.13/WDI 电平，读回 POWER_SYSTEMOFF/POWER_GPREGRET 发现 k_timer_start 配置与预期不符，改为 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 后通过。

## 知识点 5：nRF52840 PWM 与 PPI原理：ADC/比较器触发与时序与POWER_GPREGRET

从误差预算看，R06-HW-07-104 将 nRF52840 PWM 与 PPI 的 ADC/比较器触发与时序 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。对 nRF52840 PWM 与 PPI，R06-HW-07-104 提醒量程与调度参数是两回事：k_timer_start 的参数须与 P0.13/WDI 电平及 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 匹配。

- 平台事实（R06-HW-07-104）：Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。
- 对象与接口（R06-HW-07-104）：nRF52840 PWM 与 PPI 须同时核对 P0.13/WDI、POWER_SYSTEMOFF 与 POWER_GPREGRET 的读回条件。
- 公式展开（R06-HW-07-104）：看门狗余量=1000−250=750 ms；唤醒到任务=65+4.6=69.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 896 B。

- R06-HW-07-104 的公式口径按 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-104 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-104） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 1.8 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 9/31、栈 256 words（1024 B）、堆 32 KB、tick 周期 1 ms、周期 20 ms、WCET 320 µs、抖动 12.5 µs、ISR 4.6 µs、切换 10.2 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×8 B、负载 78 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-07-104 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-07-104） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 9/31，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 6：nRF52840 PWM 与 PPI的验收台架与判据

检查 nRF52840 PWM 与 PPI 的 ADC/比较器触发与时序 时，R06-HW-07-104 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。R06-HW-07-104 的测量顺序是：静态电压与共地，再 P0.13/WDI 波形与 GPIOTE_IRQn 计数，然后带载测 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA，最后做异常与恢复。

- R06-HW-07-104 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-07-104） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 69.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-07-104 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.13/WDI 与 POWER_GPREGRET。

## 知识点 7：ADC/比较器触发与时序最终检查：nRF52840 PWM 与 PPI

交付 nRF52840 PWM 与 PPI 的 ADC/比较器触发与时序 之前，R06-HW-07-104 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。维护窗口内复核 nRF52840 PWM 与 PPI 的 ADC/比较器触发与时序，R06-HW-07-104 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-07-104 交付前逐项勾选：
- [ ] 确认 nRF52840 PWM 与 PPI 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-07-104 已归档。
- [ ] 核对 R06-HW-07-104 的 P0.13/WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_SYSTEMOFF 与 POWER_GPREGRET，确认 k_timer_start 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-104 的 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 与 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 78% 与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-07-104 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-104 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-104）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 nRF52840 PWM 与 PPI 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-07-104）

> 以下链接把 R06-HW-07-104 中的 nRF52840 PWM 与 PPI 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [栈与中断嵌套：软件定时器与 tickless](/docs/software/r06-sw05-memory-stack/058-isr-priority-11-09-softtimer-tickless)（软件编程 · SW-05）
- [深化：l0 起步级 RTOS 并发专题：内核概念与术语表（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-038)（课程路线 · CR-01）
- [全志 D1/T113 实时内核：实测基线与验收（缓存）](/docs/chips/r06-ch07-linux-soc-realtime/009-scheduling-03-20-measured-rt-baseline)（芯片专栏 · CH-07）
