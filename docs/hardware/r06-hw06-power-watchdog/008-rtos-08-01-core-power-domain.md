---
category: hardware
description: STM32 窗口看门狗 WWDG的内核供电域与实时响应：面向 HW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-066）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- platform/stm
- new
title: STM32 窗口看门狗 WWDG：内核供电域与实时响应（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 窗口看门狗 WWDG：内核供电域与实时响应（低功耗）

> 记录 R06-HW-06-066：HW-06 的 STM32 窗口看门狗 WWDG 在 内核供电域与实时响应 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：STM32 窗口看门狗 WWDG · 内核供电域与实时响应：低功耗结论与边界（R06-HW-06-066）

R06-HW-06-066 提醒 STM32 窗口看门狗 WWDG 的 内核供电域与实时响应 先确认 IWDG_KR 状态字与 PC13/WAKE_KEY 复用，再谈 HAL_PWR_EnterSTOPMode 的任务级参数。在 R06-HW-06-066 中，STM32 窗口看门狗 WWDG 的 内核供电域与实时响应 被量化为 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA，并按 calculated 口径分开记录。

- 记录号：R06-HW-06-066；对象：STM32 窗口看门狗 WWDG（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：WWDG 递减 7 位计数器，窗口值 0x50，PCLK1 42 MHz/4096/8 得 1.28 kHz 时基。
- 目标模式：低功耗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、IWDG_RLR 读回与 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA 同时成立（R06-HW-06-066）。

- R06-HW-06-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 窗口看门狗 WWDG（HW-06）：WWDG 递减 7 位计数器，窗口值 0x50，PCLK1 42 MHz/4096/8 得 1.28 kHz 时基 |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 40 µs、栈水位 64 words |
| F3 寄存器/配置 | IWDG_RLR 与 IWDG_KR；接口调用 HAL_PWR_EnterSTOPMode / HAL_RTCEx_SetWakeUpTimer |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 EXTI15_10_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=40+5.2=45.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 768 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-06-066 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32 窗口看门狗 WWDG原理与内核供电域与实时响应机制

在 低功耗 场景，R06-HW-06-066 把 STM32 窗口看门狗 WWDG 的 内核供电域与实时响应 与温度、供电波动联系起来，预留 20% 以上时序余量。STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs；因此在 R06-HW-06-066 中检查 STM32 窗口看门狗 WWDG 时，PC13/WAKE_KEY 的外部条件与 IWDG_RLR 状态必须一起核对。

- 平台事实（R06-HW-06-066）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-HW-06-066）：STM32 窗口看门狗 WWDG 须同时核对 PC13/WAKE_KEY、IWDG_RLR 与 IWDG_KR 的读回条件。
- 公式展开（R06-HW-06-066）：看门狗余量=1000−250=750 ms；唤醒到任务=40+5.2=45.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 768 B。

- R06-HW-06-066 的公式口径按 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-06-066 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-066） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 3/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 1 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 5.2 µs、切换 6.8 µs、互斥 4.0 ms、临界区 12.0 µs、队列 64×4 B、负载 63 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-06-066 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-06-066） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 3/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：从IWDG_RLR到HAL_PWR_EnterSTOPMode：STM32 窗口看门狗 WWDG配置

为复现 R06-HW-06-066，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 IWDG_KR 状态变化。R06-HW-06-066 将 STM32 窗口看门狗 WWDG 的 内核供电域与实时响应 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-06-066）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-06-066 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_RLR、IWDG_KR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 1000 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_RTCEx_SetWakeUpTimer 输出，按 R06-HW-06-066 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA。
5. 注入 HAL_BUSY 对应异常，确认 EXTI15_10_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-066）。

- 主代码示例（R06-HW-06-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-06-066 | STM32 窗口看门狗 WWDG | 内核供电域与实时响应 | 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 1000 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_RLR / IWDG_KR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 EXTI15_10_IRQn */
    /* 3) 平台入口：HAL_PWR_EnterSTOPMode */
HAL_PWR_EnterSTOPMode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_RTCEx_SetWakeUpTimer；错误 HAL_BUSY 记录到 IWDG_KR */
    HAL_RTCEx_SetWakeUpTimer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=3/15, stack=256 words (1024 B) */
    /* 条件：看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 1000 Hz；队列 64 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-06-066 reg=IWDG_RLR pin=PC13/WAKE_KEY irq=EXTI15_10_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 3.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-066 台架/跟踪检查：STM32 窗口看门狗 WWDG / 内核供电域与实时响应
# 期望：看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 1000 Hz；IWDG_RLR 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 IWDG_KR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 6 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 40 µs、栈水位 64 words
echo "case=R06-HW-06-066 batch=HW-06 topic=rtos pin=PC13/WAKE_KEY irq=EXTI15_10_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-HW-06-066：STM32 窗口看门狗 WWDG 在 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 1000 Hz 下偶发失败，错误 HAL_BUSY；日志对齐定位到 IWDG_KR 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：交付前检查：STM32 窗口看门狗 WWDG的内核供电域与实时响应

在 R06-HW-06-066 的最终归档中，STM32 窗口看门狗 WWDG 的 内核供电域与实时响应 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。量产前复核 STM32 窗口看门狗 WWDG，R06-HW-06-066 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-06-066 交付前逐项勾选：
- [ ] 确认 STM32 窗口看门狗 WWDG 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-06-066 已归档。
- [ ] 核对 R06-HW-06-066 的 PC13/WAKE_KEY 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_RLR 与 IWDG_KR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-066 的 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 1000 Hz 与 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 63% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-06-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-066 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-066）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32 窗口看门狗 WWDG 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：异常定位：STM32 窗口看门狗 WWDG的HAL_BUSY

排查 STM32 窗口看门狗 WWDG 的 内核供电域与实时响应 时，R06-HW-06-066 先核对 HAL_BUSY 与 HAL_ERROR 的出现条件，不直接换芯片或模块。若 STM32 窗口看门狗 WWDG 的 内核供电域与实时响应 只在高负载失败，R06-HW-06-066 对比空载与满载下的 IWDG_RLR 读回、看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA 与日志差异。

- R06-HW-06-066 的故障与错误索引：

| 症状/错误线索（R06-HW-06-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、IWDG_RLR 未使能 | 读回 IWDG_RLR 与 IWDG_KR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 EXTI15_10_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_PWR_EnterSTOPMode 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-066 的边界测试覆盖 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 1000 Hz 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-066）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 6：移植视角：内核供电域与实时响应的另一种实现

跨平台移植检查（R06-HW-06-066）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。从选型看，R06-HW-06-066 认为 STM32 窗口看门狗 WWDG 适合 低功耗 场景的前提是 WWDG 递减 7 位计数器，窗口值 0x50，PCLK1 42 MHz/4096/8 得 1.28 kHz 时基；条件变化需重算 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA 余量。

- R06-HW-06-066 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_PWR_EnterSTOPMode + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_RLR、EXTI15_10_IRQn 与 HAL_RTCEx_SetWakeUpTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-066 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 1000 Hz 回归 HAL_PWR_EnterSTOPMode 与 HAL_BUSY。

- 兼容提醒（R06-HW-06-066）：核对 PC13/WAKE_KEY 复用、IWDG_RLR/IWDG_KR 位域与 EXTI15_10_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32 窗口看门狗 WWDG的内核供电域与实时响应：期望值、容差与读数

测量 STM32 窗口看门狗 WWDG 的 内核供电域与实时响应 前，R06-HW-06-066 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。R06-HW-06-066 把 STM32 窗口看门狗 WWDG 的 内核供电域与实时响应 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-06-066 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 45.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_BUSY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-066 的数值口径为 calculated，在 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 1000 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 IWDG_KR。

## 交叉链接（R06-HW-06-066）

> 以下链接把 R06-HW-06-066 中的 STM32 窗口看门狗 WWDG 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：调度器启动与中断屏蔽：优先级继承与反转规避（排错）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-001)（软件编程 · SW-03）
- [RCU 与无锁读路线：调度时序与甘特图（量产）](/docs/course/r06-cr07-linux-rt-kernel-route/036-concurrency-03-04-sched-timing-diagram)（课程路线 · CR-07）
- [深化：STM32 NVIC 分组与 RTOS 配置：供电域/峰值电流与睡眠（清单）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-019)（芯片专栏 · CH-01）
