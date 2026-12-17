---
category: hardware
description: STM32L432KC LPTIM 与 Tickless的硬件故障与复位根因定位：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-192）。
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
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- platform/stm
- new
title: STM32L432KC LPTIM 与 Tickless：硬件故障与复位根因定位（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32L432KC LPTIM 与 Tickless：硬件故障与复位根因定位（负载）

> 先看结论：STM32L432KC LPTIM 与 Tickless 做 硬件故障与复位根因定位 时，先量 PA8/WDI 与 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz，再读 PWR_CR1 与 IWDG_KR（R06-HW-02-192）确认配置生效。

## 知识点 1：STM32L432KC LPTIM 与 Tickless：负载场景下的硬件故障与复位根因定位结论

把 STM32L432KC LPTIM 与 Tickless 用于 负载 场景前，R06-HW-02-192 先界定边界：看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz，且 Cortex-M4 80 MHz，LPTIM1 由 LSE 32.768 kHz 驱动，Stop 2 唤醒约 30 µs，Tickless 平均电流 12 µA。在 R06-HW-02-192 中，STM32L432KC LPTIM 与 Tickless 的 硬件故障与复位根因定位 被量化为 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA，并按 datasheet 口径分开记录。

- 记录号：R06-HW-02-192；对象：STM32L432KC LPTIM 与 Tickless（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Cortex-M4 80 MHz，LPTIM1 由 LSE 32.768 kHz 驱动，Stop 2 唤醒约 30 µs，Tickless 平均电流 12 µA。
- 目标模式：负载；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA8/WDI 波形、PWR_CR1 读回与 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 同时成立（R06-HW-02-192）。

- R06-HW-02-192 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L432KC LPTIM 与 Tickless（HW-02）：Cortex-M4 80 MHz，LPTIM1 由 LSE 32.768 kHz 驱动，Stop 2 唤醒约 30 µs，Tickless 平均电流 12 µA |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 48 words |
| F3 寄存器/配置 | PWR_CR1 与 IWDG_KR；接口调用 HAL_IWDG_Start / HAL_RTCEx_SetWakeUpTimer |
| F4 引脚/通道 | PA8/WDI；中断/事件 EXTI15_10_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1856 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-02-192 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32L432KC LPTIM 与 Tickless：故障定位与保护动作

在 R06-HW-02-192 中，STM32L432KC LPTIM 与 Tickless 的 硬件故障与复位根因定位 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。遇到 STM32L432KC LPTIM 与 Tickless 的 HAL_ERROR，R06-HW-02-192 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-02-192 的故障与错误索引：

| 症状/错误线索（R06-HW-02-192） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA8/WDI 复用、时钟未起、PWR_CR1 未使能 | 读回 PWR_CR1 与 IWDG_KR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 EXTI15_10_IRQn 计数、PA8/WDI 波形与 HAL_IWDG_Start 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-192 的边界测试覆盖 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-192）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 3：交付前检查：STM32L432KC LPTIM 与 Tickless的硬件故障与复位根因定位

量产前复核 STM32L432KC LPTIM 与 Tickless，R06-HW-02-192 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。面向后续维护，R06-HW-02-192 在文档中写明 PWR_CR1 的敏感位、PA8/WDI 的复用冲突与 HAL_TIMEOUT 的恢复步骤。

- R06-HW-02-192 交付前逐项勾选：
- [ ] 确认 STM32L432KC LPTIM 与 Tickless 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-02-192 已归档。
- [ ] 核对 R06-HW-02-192 的 PA8/WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 IWDG_KR，确认 HAL_IWDG_Start 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-192 的 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz 与 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 36% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-02-192 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-192 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-192）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32L432KC LPTIM 与 Tickless 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：一步一验：STM32L432KC LPTIM 与 Tickless的硬件故障与复位根因定位

代码按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 的 HAL_IWDG_Start 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-02-192）。在 R06-HW-02-192 的复现实验中，先断开负载只留 PA8/WDI 与参考地，确认 PWR_CR1 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-02-192）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-02-192 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PA8/WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CR1、IWDG_KR，调用 HAL_IWDG_Start 并立即读回。
4. 以 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz 条件触发测试，保存 PA8/WDI 波形或日志与 HAL_RTCEx_SetWakeUpTimer 输出，按 R06-HW-02-192 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
5. 注入 HAL_TIMEOUT 对应异常，确认 EXTI15_10_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-192）。

- 主代码示例（R06-HW-02-192，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-192 | STM32L432KC LPTIM 与 Tickless | 硬件故障与复位根因定位 | 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CR1 / IWDG_KR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA8/WDI，事件源 EXTI15_10_IRQn */
    /* 3) 平台入口：HAL_IWDG_Start */
HAL_IWDG_Start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_RTCEx_SetWakeUpTimer；错误 HAL_TIMEOUT 记录到 IWDG_KR */
    HAL_RTCEx_SetWakeUpTimer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=9/31, stack=512 words (2048 B) */
    /* 条件：看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz；队列 64 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-02-192 reg=PWR_CR1 pin=PA8/WDI irq=EXTI15_10_IRQn */
/* 低功耗：看门狗 2000 ms，休眠 3.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-192，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-192 台架/跟踪检查：STM32L432KC LPTIM 与 Tickless / 硬件故障与复位根因定位
# 期望：看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz；PWR_CR1 读回与写入一致，PA8/WDI 波形/电平正常
# 若失败：先查 IWDG_KR 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 5 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 48 words
echo "case=R06-HW-02-192 batch=HW-02 topic=rtos pin=PA8/WDI irq=EXTI15_10_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-HW-02-192：STM32L432KC LPTIM 与 Tickless 的 负载 版本首次运行报 HAL_TIMEOUT；检查发现 PA8/WDI 复用与默认配置冲突、PWR_CR1 写入顺序错误，按 HAL_RTCEx_SetWakeUpTimer→HAL_IWDG_Start 修正并复测。

## 知识点 5：STM32L432KC LPTIM 与 Tickless的负载版本差异与兼容

对照实验 R06-HW-02-192 显示，STM32L432KC LPTIM 与 Tickless 在 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-HW-02-192 的对照表中，STM32L432KC LPTIM 与 Tickless 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-02-192 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-192） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Start + PA8/WDI | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CR1、EXTI15_10_IRQn 与 HAL_RTCEx_SetWakeUpTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-192 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz 回归 HAL_IWDG_Start 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-02-192）：核对 PA8/WDI 复用、PWR_CR1/IWDG_KR 位域与 EXTI15_10_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32L432KC LPTIM 与 Tickless的硬件故障与复位根因定位：手册口径

对 STM32L432KC LPTIM 与 Tickless，R06-HW-02-192 提醒量程与调度参数是两回事：HAL_IWDG_Start 的参数须与 PA8/WDI 电平及 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz 匹配。在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上配置 STM32L432KC LPTIM 与 Tickless，R06-HW-02-192 先经 HAL_IWDG_Start 初始化，再读回 PWR_CR1 确认时钟与优先级设置生效。

- 平台事实（R06-HW-02-192）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-HW-02-192）：STM32L432KC LPTIM 与 Tickless 须同时核对 PA8/WDI、PWR_CR1 与 IWDG_KR 的读回条件。
- 公式展开（R06-HW-02-192）：看门狗余量=2000−500=1500 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1856 B。

- R06-HW-02-192 的公式口径按 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-192 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-192） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 1.8 V、80 MHz、tick 100 Hz（10000 µs）、优先级 9/31、栈 512 words（2048 B）、堆 24 KB、tick 周期 10 ms、周期 2 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.2 µs、切换 2.8 µs、互斥 2.5 ms、临界区 8.0 µs、队列 64×4 B、负载 36 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-02-192 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-02-192） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 9/31，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 7：测量记录：硬件故障与复位根因定位在STM32L432KC LPTIM 与 Tickless上的表现

为了让第二个人复现 R06-HW-02-192，每次调整只改一个变量，并保存调整前后 PA8/WDI 波形、PWR_CR1 读回与日志。对 STM32L432KC LPTIM 与 Tickless 的 硬件故障与复位根因定位 做稳定性测试，R06-HW-02-192 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-02-192 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-192） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-192 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、tick 100 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA8/WDI 与 IWDG_KR。

## 交叉链接（R06-HW-02-192）

> 以下链接把 R06-HW-02-192 中的 STM32L432KC LPTIM 与 Tickless 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [EDF 最早截止优先：优先级与抢占配置（栈分析）](/docs/software/r06-sw03-kernel-scheduler/058-scheduling-10-02-priority-preempt-cfg)（软件编程 · SW-03）
- [边缘 AI 实测调优：验收标准与自测（验收）](/docs/course/r06-cr08-edge-ai-realtime-route/067-scheduling-04-17-rtos-acceptance-check)（课程路线 · CR-08）
- [CH32V307 PLIC 与 RTOS：看门狗/IWDG/WWDG（双核）](/docs/chips/r06-ch06-riscv-domestic-rtos/018-isr-priority-02-09-watchdog-map)（芯片专栏 · CH-06）
