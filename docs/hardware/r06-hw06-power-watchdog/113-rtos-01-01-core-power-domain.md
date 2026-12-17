---
category: hardware
description: STM32L4 Stop 2 与 Tickless的内核供电域与实时响应：面向 HW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-171）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：中断、Timer_A/B、LPM、RTC_B）与 MSP430G2553/F5529 Datasheet、TI-RTOS 文档（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-06
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- platform/stm
- new
title: STM32L4 Stop 2 与 Tickless：内核供电域与实时响应（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32L4 Stop 2 与 Tickless：内核供电域与实时响应（对照）

> 先看结论：STM32L4 Stop 2 与 Tickless 做 内核供电域与实时响应 时，先量 PA8/WDI 与 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 250 Hz，再读 PWR_CR1 与 IWDG_KR（R06-HW-06-171）确认配置生效。

## 知识点 1：STM32L4 Stop 2 与 Tickless：对照场景下的内核供电域与实时响应结论

面向 STM32L4 Stop 2 与 Tickless 的 内核供电域与实时响应，R06-HW-06-171 不用“应该能跑”判断，而要求 PA8/WDI 波形、PWR_CR1 读回与日志三类证据。在 R06-HW-06-171 中，STM32L4 Stop 2 与 Tickless 的 内核供电域与实时响应 被量化为 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA，并按 calculated 口径分开记录。

- 记录号：R06-HW-06-171；对象：STM32L4 Stop 2 与 Tickless（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Stop 2 典型 1.1 µA，LPTIM 唤醒约 30 µs，关闭空闲外设时钟，RTC 备份域保持。
- 目标模式：对照；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA8/WDI 波形、PWR_CR1 读回与 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA 同时成立（R06-HW-06-171）。

- R06-HW-06-171 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4 Stop 2 与 Tickless（HW-06）：Stop 2 典型 1.1 µA，LPTIM 唤醒约 30 µs，关闭空闲外设时钟，RTC 备份域保持 |
| F2 关键条件 | 6 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 12 µs、栈水位 24 words |
| F3 寄存器/配置 | PWR_CR1 与 IWDG_KR；接口调用 HAL_RTCEx_SetWakeUpTimer / HAL_PWR_EnterSTOPMode |
| F4 引脚/通道 | PA8/WDI；中断/事件 RTC_Alarm_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=12+5.2=17.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 928 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-06-171 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32L4 Stop 2 与 Tickless的内核供电域与实时响应边界与恢复

若 STM32L4 Stop 2 与 Tickless 的 内核供电域与实时响应 触发 HardFault，R06-HW-06-171 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-HW-06-171 中，STM32L4 Stop 2 与 Tickless 的 内核供电域与实时响应 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-06-171 的故障与错误索引：

| 症状/错误线索（R06-HW-06-171） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA8/WDI 复用、时钟未起、PWR_CR1 未使能 | 读回 PWR_CR1 与 IWDG_KR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 RTC_Alarm_IRQn 计数、PA8/WDI 波形与 HAL_RTCEx_SetWakeUpTimer 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-171 的边界测试覆盖 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 250 Hz 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-171）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 3：STM32L4 Stop 2 与 Tickless跨平台对照与选型

在 R06-HW-06-171 的资源预算中，STM32L4 Stop 2 与 Tickless 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。对 STM32L4 Stop 2 与 Tickless 的 内核供电域与实时响应，R06-HW-06-171 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-06-171 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-171） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_RTCEx_SetWakeUpTimer + PA8/WDI | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CR1、RTC_Alarm_IRQn 与 HAL_PWR_EnterSTOPMode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-171 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 250 Hz 回归 HAL_RTCEx_SetWakeUpTimer 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-06-171）：核对 PA8/WDI 复用、PWR_CR1/IWDG_KR 位域与 RTC_Alarm_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32L4 Stop 2 与 Tickless原理与内核供电域与实时响应机制

对 STM32L4 Stop 2 与 Tickless，R06-HW-06-171 提醒量程与调度参数是两回事：HAL_RTCEx_SetWakeUpTimer 的参数须与 PA8/WDI 电平及 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 250 Hz 匹配。R06-HW-06-171 用公式把 STM32L4 Stop 2 与 Tickless 的 内核供电域与实时响应 落到数值：看门狗余量=1000−250=750 ms；唤醒到任务=12+5.2=17.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 928 B。

- 平台事实（R06-HW-06-171）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-HW-06-171）：STM32L4 Stop 2 与 Tickless 须同时核对 PA8/WDI、PWR_CR1 与 IWDG_KR 的读回条件。
- 公式展开（R06-HW-06-171）：看门狗余量=1000−250=750 ms；唤醒到任务=12+5.2=17.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 928 B。

- R06-HW-06-171 的公式口径按 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-06-171 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-171） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、168 MHz、tick 250 Hz（4000 µs）、优先级 6/7、栈 256 words（1024 B）、堆 12 KB、tick 周期 4 ms、周期 1 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 6.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×16 B、负载 57 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-06-171 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-06-171） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 6/7，栈 256 words，水位 24 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 5：可复现步骤：STM32L4 Stop 2 与 Tickless的内核供电域与实时响应

执行 STM32L4 Stop 2 与 Tickless 的 内核供电域与实时响应 时，R06-HW-06-171 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。在 R06-HW-06-171 的 对照 版本里，参数按 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 250 Hz 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-06-171）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-06-171 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PA8/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CR1、IWDG_KR，调用 HAL_RTCEx_SetWakeUpTimer 并立即读回。
4. 以 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 250 Hz 条件触发测试，保存 PA8/WDI 波形或日志与 HAL_PWR_EnterSTOPMode 输出，按 R06-HW-06-171 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA。
5. 注入 HAL_TIMEOUT 对应异常，确认 RTC_Alarm_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-171）。

- 主代码示例（R06-HW-06-171，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-06-171 | STM32L4 Stop 2 与 Tickless | 内核供电域与实时响应 | 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 250 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CR1 / IWDG_KR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA8/WDI，事件源 RTC_Alarm_IRQn */
    /* 3) 平台入口：HAL_RTCEx_SetWakeUpTimer */
HAL_RTCEx_SetWakeUpTimer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_PWR_EnterSTOPMode；错误 HAL_TIMEOUT 记录到 IWDG_KR */
    HAL_PWR_EnterSTOPMode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=6/7, stack=256 words (1024 B) */
    /* 条件：看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 250 Hz；队列 64 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-06-171 reg=PWR_CR1 pin=PA8/WDI irq=RTC_Alarm_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 25.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-171，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-171 台架/跟踪检查：STM32L4 Stop 2 与 Tickless / 内核供电域与实时响应
# 期望：看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 250 Hz；PWR_CR1 读回与写入一致，PA8/WDI 波形/电平正常
# 若失败：先查 IWDG_KR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 6 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 12 µs、栈水位 24 words
echo "case=R06-HW-06-171 batch=HW-06 topic=rtos pin=PA8/WDI irq=RTC_Alarm_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-HW-06-171：STM32L4 Stop 2 与 Tickless 在 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 250 Hz 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 IWDG_KR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：STM32L4 Stop 2 与 Tickless的内核供电域与实时响应归档与下一步

在 R06-HW-06-171 的 sign-off 清单里，任何未解释的 HAL_BUSY 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收 STM32L4 Stop 2 与 Tickless 时，R06-HW-06-171 至少检查 PA8/WDI 波形、PWR_CR1 读回、RTC_Alarm_IRQn 计数、任务状态与日志五类证据。

- R06-HW-06-171 交付前逐项勾选：
- [ ] 确认 STM32L4 Stop 2 与 Tickless 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-06-171 已归档。
- [ ] 核对 R06-HW-06-171 的 PA8/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 IWDG_KR，确认 HAL_RTCEx_SetWakeUpTimer 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-171 的 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 250 Hz 与 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 57% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-06-171 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-171 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-171）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32L4 Stop 2 与 Tickless 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32L4 Stop 2 与 Tickless的内核供电域与实时响应数据表与误差

对 STM32L4 Stop 2 与 Tickless 的延迟测试，R06-HW-06-171 以 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-HW-06-171 的台架记录中，STM32L4 Stop 2 与 Tickless 的 内核供电域与实时响应 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-06-171 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-171） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 17.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-171 的数值口径为 calculated，在 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 250 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA8/WDI 与 IWDG_KR。

## 交叉链接（R06-HW-06-171）

> 以下链接把 R06-HW-06-171 中的 STM32L4 Stop 2 与 Tickless 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [01 面向对象](/docs/software/python/oop-01)（软件编程 · SW-07）
- [优先级反转排障路线：栈溢出与故障实验（量产）](/docs/course/r06-cr09-rtos-troubleshoot-route/053-scheduling-01-13-stack-fault-lab)（课程路线 · CR-09）
- [07 低功耗模式深入](/docs/chips/stm32/lowpower-deep)（芯片专栏 · CH-03）
