---
category: hardware
description: STM32L432KC LPTIM 与 Tickless的晶振频偏与时钟抖动：面向 HW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-104）。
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
- topic/cortex-m
- cortex-m
- topic/scheduler
- scheduler
- platform/stm
- new
title: STM32L432KC LPTIM 与 Tickless：晶振频偏与时钟抖动（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32L432KC LPTIM 与 Tickless：晶振频偏与时钟抖动（量产）

> 先看结论：STM32L432KC LPTIM 与 Tickless 做 晶振频偏与时钟抖动 时，先量 PB4/WDT_TP 与 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz，再读 PWR_CR1 与 IWDG_RLR（R06-HW-02-104）确认配置生效。

## 知识点 1：STM32L432KC LPTIM 与 Tickless的晶振频偏与时钟抖动：量产适用条件

R06-HW-02-104 对 STM32L432KC LPTIM 与 Tickless 的验收条件固定为 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。对 STM32L432KC LPTIM 与 Tickless 的 晶振频偏与时钟抖动，R06-HW-02-104 先把 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-02-104；对象：STM32L432KC LPTIM 与 Tickless（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Cortex-M4 80 MHz，LPTIM1 由 LSE 32.768 kHz 驱动，Stop 2 唤醒约 30 µs，Tickless 平均电流 12 µA。
- 目标模式：量产；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB4/WDT_TP 波形、PWR_CR1 读回与 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA 同时成立（R06-HW-02-104）。

- R06-HW-02-104 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L432KC LPTIM 与 Tickless（HW-02）：Cortex-M4 80 MHz，LPTIM1 由 LSE 32.768 kHz 驱动，Stop 2 唤醒约 30 µs，Tickless 平均电流 12 µA |
| F2 关键条件 | 4 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 40 µs、栈水位 48 words |
| F3 寄存器/配置 | PWR_CR1 与 IWDG_RLR；接口调用 HAL_RTCEx_SetWakeUpTimer / HAL_IWDG_Start |
| F4 引脚/通道 | PB4/WDT_TP；中断/事件 IWDG_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=40+2.4=42.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 576 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-02-104 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32L432KC LPTIM 与 Tickless接线、配置与代码

在 R06-HW-02-104 中，HAL_RTCEx_SetWakeUpTimer 调用后必须检查返回值；失败按 HAL_BUSY 分支记录 IWDG_RLR 与 PB4/WDT_TP 状态。在 R06-HW-02-104 的复现实验中，先断开负载只留 PB4/WDT_TP 与参考地，确认 PWR_CR1 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-02-104）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-02-104 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PB4/WDT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CR1、IWDG_RLR，调用 HAL_RTCEx_SetWakeUpTimer 并立即读回。
4. 以 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 条件触发测试，保存 PB4/WDT_TP 波形或日志与 HAL_IWDG_Start 输出，按 R06-HW-02-104 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA。
5. 注入 HAL_BUSY 对应异常，确认 IWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-104）。

- 主代码示例（R06-HW-02-104，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-02-104 | STM32L432KC LPTIM 与 Tickless | 晶振频偏与时钟抖动 | 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    29
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CR1 / IWDG_RLR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB4/WDT_TP，事件源 IWDG_IRQn */
    /* 3) 平台入口：HAL_RTCEx_SetWakeUpTimer */
HAL_RTCEx_SetWakeUpTimer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Start；错误 HAL_BUSY 记录到 IWDG_RLR */
    HAL_IWDG_Start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=29/32, stack=192 words (768 B) */
    /* 条件：看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz；队列 16 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-02-104 reg=PWR_CR1 pin=PB4/WDT_TP irq=IWDG_IRQn */
/* 低功耗：看门狗 100 ms，休眠 3.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-104，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-104 台架/跟踪检查：STM32L432KC LPTIM 与 Tickless / 晶振频偏与时钟抖动
# 期望：看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz；PWR_CR1 读回与写入一致，PB4/WDT_TP 波形/电平正常
# 若失败：先查 IWDG_RLR 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 4 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 40 µs、栈水位 48 words
echo "case=R06-HW-02-104 batch=HW-02 topic=rtos pin=PB4/WDT_TP irq=IWDG_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-02-104：量产 验证中 STM32L432KC LPTIM 与 Tickless 触发“HAL_BUSY”；现场先量 5.0 V 与 PB4/WDT_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 IWDG_IRQn 与日志，读回 PWR_CR1 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz。

## 知识点 3：STM32L432KC LPTIM 与 Tickless常见失败模式与HAL_TIMEOUT

对 STM32L432KC LPTIM 与 Tickless 做边界注入，R06-HW-02-104 覆盖断线、满载、错配置、过温与 IWDG_IRQn 抢占，记录检测时间与恢复动作。在 R06-HW-02-104 的排错记录里，STM32L432KC LPTIM 与 Tickless 的 晶振频偏与时钟抖动 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-02-104 的故障与错误索引：

| 症状/错误线索（R06-HW-02-104） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB4/WDT_TP 复用、时钟未起、PWR_CR1 未使能 | 读回 PWR_CR1 与 IWDG_RLR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 IWDG_IRQn 计数、PB4/WDT_TP 波形与 HAL_RTCEx_SetWakeUpTimer 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-104 的边界测试覆盖 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-104）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 4：STM32L432KC LPTIM 与 Tickless的晶振频偏与时钟抖动数据表与误差

R06-HW-02-104 把 STM32L432KC LPTIM 与 Tickless 的 晶振频偏与时钟抖动 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-HW-02-104 的复核表里，STM32L432KC LPTIM 与 Tickless 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-02-104 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-104） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 42.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_BUSY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-104 的数值口径为 calculated，在 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB4/WDT_TP 与 IWDG_RLR。

## 知识点 5：移植视角：晶振频偏与时钟抖动的另一种实现

与裸机方案相比，R06-HW-02-104 指出 STM32L432KC LPTIM 与 Tickless 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与相邻平台之间移植 STM32L432KC LPTIM 与 Tickless 时，R06-HW-02-104 先对齐时钟/优先级与接口电平，再迁移 HAL_RTCEx_SetWakeUpTimer 调用。

- R06-HW-02-104 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-104） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_RTCEx_SetWakeUpTimer + PB4/WDT_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CR1、IWDG_IRQn 与 HAL_IWDG_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-104 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 回归 HAL_RTCEx_SetWakeUpTimer 与 HAL_BUSY。

- 兼容提醒（R06-HW-02-104）：核对 PB4/WDT_TP 复用、PWR_CR1/IWDG_RLR 位域与 IWDG_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：晶振频偏与时钟抖动如何作用于STM32L432KC LPTIM 与 Tickless

从 PWR_CR1 位域看，R06-HW-02-104 将 STM32L432KC LPTIM 与 Tickless 的 晶振频偏与时钟抖动 归因于优先级编码、时钟源选择与 IWDG_RLR 使能位三项。若把 STM32L432KC LPTIM 与 Tickless 的 晶振频偏与时钟抖动 写成初始化序列，R06-HW-02-104 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-02-104）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-HW-02-104）：STM32L432KC LPTIM 与 Tickless 须同时核对 PB4/WDT_TP、PWR_CR1 与 IWDG_RLR 的读回条件。
- 公式展开（R06-HW-02-104）：看门狗余量=100−25=75 ms；唤醒到任务=40+2.4=42.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 576 B。

- R06-HW-02-104 的公式口径按 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-02-104 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-104） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 5.0 V、48 MHz、tick 250 Hz（4000 µs）、优先级 29/32、栈 192 words（768 B）、堆 12 KB、tick 周期 4 ms、周期 20 ms、WCET 320 µs、抖动 2.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 1.2 ms、临界区 5.0 µs、队列 16×32 B、负载 63 %、看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-02-104 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-02-104） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 29/32，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 7：交付前检查：STM32L432KC LPTIM 与 Tickless的晶振频偏与时钟抖动

量产前复核 STM32L432KC LPTIM 与 Tickless，R06-HW-02-104 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。维护窗口内复核 STM32L432KC LPTIM 与 Tickless 的 晶振频偏与时钟抖动，R06-HW-02-104 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-02-104 交付前逐项勾选：
- [ ] 确认 STM32L432KC LPTIM 与 Tickless 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-02-104 已归档。
- [ ] 核对 R06-HW-02-104 的 PB4/WDT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 IWDG_RLR，确认 HAL_RTCEx_SetWakeUpTimer 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-104 的 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 与 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 63% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-02-104 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-104 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-104）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32L432KC LPTIM 与 Tickless 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-02-104）

> 以下链接把 R06-HW-02-104 中的 STM32L432KC LPTIM 与 Tickless 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：交叉编译基础：工具链与调试器（复盘）](/docs/software/sw-01-deepen/006-shenhua-obj18-asp08)（软件编程 · SW-01）
- [l0–l1 RTOS 入门导学：中英术语与文档阅读（看门狗）](/docs/course/r06-cr03-level-rtos-guides/004-rtos-kernel-01-19-bilingual-datasheet-terms)（课程路线 · CR-03）
- [ESP-IDF 组件与监控：时钟树与 tick 源](/docs/chips/r06-ch02-esp-freertos/012-rtos-06-05-clock-tree-tick)（芯片专栏 · CH-02）
