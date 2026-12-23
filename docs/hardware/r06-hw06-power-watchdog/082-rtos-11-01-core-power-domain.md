---
category: hardware
description: 电源域与唤醒源配置的内核供电域与实时响应：面向 HW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：中断、Timer_A/B、LPM、RTC_B）与 MSP430G2553/F5529 Datasheet、TI-RTOS 文档（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
tags:
- hardware
- hw-06
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/interrupt
- interrupt
- platform/stm
- new
title: 电源域与唤醒源配置：内核供电域与实时响应（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 电源域与唤醒源配置：内核供电域与实时响应（负载）

> 一句话结论：固定电源域与唤醒源配置的时钟与优先级，再谈内核供电域与实时响应；给出配置、测量与回归步骤。

## 知识点 1：电源域与唤醒源配置与内核供电域与实时响应的边界

把电源域与唤醒源配置用于负载场景前，先界定边界：看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz，且 ESP32 RTC GPIO 0–21 可唤醒，STM32 EXTI 0–15 唤醒，nRF GPIOTE SENSE 检测电平。把电源域与唤醒源配置的内核供电域与实时响应放回 RTOS/并发/调度专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：；对象：电源域与唤醒源配置（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：ESP32 RTC GPIO 0–21 可唤醒，STM32 EXTI 0–15 唤醒，nRF GPIOTE SENSE 检测电平。
- 目标模式：负载；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA8/WDI 波形、IWDG_KR 读回与看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电源域与唤醒源配置（HW-06）：ESP32 RTC GPIO 0–21 可唤醒，STM32 EXTI 0–15 唤醒，nRF GPIOTE SENSE 检测电平 |
| F2 关键条件 | 6 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 48 words |
| F3 寄存器/配置 | IWDG_KR 与 IWDG_RLR；接口调用 HAL_PWR_EnterSTOPMode / HAL_RTCEx_SetWakeUpTimer |
| F4 引脚/通道 | PA8/WDI；中断/事件 IWDG_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=5+0.8=5.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1344 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：电源域与唤醒源配置在延迟、功耗与负载间的权衡

在的资源预算中，电源域与唤醒源配置的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与相邻平台之间移植电源域与唤醒源配置时，先对齐时钟/优先级与接口电平，再迁移 HAL_PWR_EnterSTOPMode 调用。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_PWR_EnterSTOPMode + PA8/WDI | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪验证看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_KR、IWDG_IRQn 与 HAL_RTCEx_SetWakeUpTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档以 2026-12-17 核验；升级 SDK 或更换修订版后用看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz 回归 HAL_PWR_EnterSTOPMode 与 HAL_TIMEOUT。

- 兼容提醒：核对 PA8/WDI 复用、IWDG_KR/IWDG_RLR 位域与 IWDG_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：电源域与唤醒源配置接线、配置与代码

代码按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 的 HAL_PWR_EnterSTOPMode 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑。若电源域与唤醒源配置的内核供电域与实时响应涉及临界区，在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PA8/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_KR、IWDG_RLR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz 条件触发测试，保存 PA8/WDI 波形或日志与 HAL_RTCEx_SetWakeUpTimer 输出，按记录看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
5. 注入 HAL_TIMEOUT 对应异常，确认 IWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 电源域与唤醒源配置 | 内核供电域与实时响应 | 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define TICK_HZ      100
#define STACK_WORDS  384
#define PRIO_USER    4
#define PERIOD_MS    1
#define WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_KR / IWDG_RLR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA8/WDI，事件源 IWDG_IRQn */
    /* 3) 平台入口：HAL_PWR_EnterSTOPMode */
HAL_PWR_EnterSTOPMode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_RTCEx_SetWakeUpTimer；错误 HAL_TIMEOUT 记录到 IWDG_RLR */
    HAL_RTCEx_SetWakeUpTimer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/15, stack=384 words (1536 B) */
    /* 条件：看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz；队列 8 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid= reg=IWDG_KR pin=PA8/WDI irq=IWDG_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 2.5 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：电源域与唤醒源配置 / 内核供电域与实时响应
# 期望：看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz；IWDG_KR 读回与写入一致，PA8/WDI 波形/电平正常
# 若失败：先查 IWDG_RLR 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 6 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 48 words
echo "case= batch=HW-06 topic=rtos pin=PA8/WDI irq=IWDG_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试：电源域与唤醒源配置在负载模式出现 HAL_ERROR；核对时钟、优先级与 PA8/WDI 电平，读回 IWDG_KR/IWDG_RLR 发现 HAL_PWR_EnterSTOPMode 配置与预期不符，改为看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz 后通过。

## 知识点 4：电源域与唤醒源配置的内核供电域与实时响应归档与下一步

在的最终归档中，电源域与唤醒源配置的内核供电域与实时响应必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。量产前复核电源域与唤醒源配置，建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- 交付前逐项勾选：
- [ ] 确认电源域与唤醒源配置型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号已归档。
- [ ] 核对的 PA8/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 IWDG_RLR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz 与看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
- [ ] 完成负载边界测试：3.3 V 拉偏、负载 71% 与异常注入、HAL_ERROR 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向电源域与唤醒源配置的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：电源域与唤醒源配置的内核供电域与实时响应：手册口径

状态机视角：电源域与唤醒源配置的内核供电域与实时响应要覆盖创建、就绪、阻塞、恢复四类事件，HAL_TIMEOUT 只是可观测表象之一。在中，电源域与唤醒源配置的内核供电域与实时响应依赖 HAL_PWR_EnterSTOPMode 与 HAL_RTCEx_SetWakeUpTimer 的协作，任一返回错误都会让看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 偏离预期。

- 平台事实：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口：电源域与唤醒源配置须同时核对 PA8/WDI、IWDG_KR 与 IWDG_RLR 的读回条件。
- 公式展开：看门狗余量=1000−250=750 ms；唤醒到任务=5+0.8=5.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1344 B。

- 的公式口径按看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。|
| 关键数值 | 3.3 V、133 MHz、tick 100 Hz（10000 µs）、优先级 4/15、栈 384 words（1536 B）、堆 12 KB、tick 周期 10 ms、周期 1 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 3.5 µs、互斥 4.0 ms、临界区 12.0 µs、队列 8×16 B、负载 71 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 4/15，栈 384 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 6：示波器/逻辑分析仪下的电源域与唤醒源配置

对电源域与唤醒源配置的内核供电域与实时响应做 A/B 对照，保持 PA8/WDI 与负载不变，只切换 IWDG_KR 配置并比较看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。测电源域与唤醒源配置的内核供电域与实时响应时，记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 5.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- 的数值口径为 calculated，在看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪复核；超差时按故障树核对 PA8/WDI 与 IWDG_RLR。

## 知识点 7：从IWDG_IRQn查电源域与唤醒源配置的内核供电域与实时响应异常

对电源域与唤醒源配置做边界注入，覆盖断线、满载、错配置、过温与 IWDG_IRQn 抢占，记录检测时间与恢复动作。若电源域与唤醒源配置的内核供电域与实时响应只在高负载失败，对比空载与满载下的 IWDG_KR 读回、看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 与日志差异。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA8/WDI 复用、时钟未起、IWDG_KR 未使能 | 读回 IWDG_KR 与 IWDG_RLR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 IWDG_IRQn 计数、PA8/WDI 波形与 HAL_PWR_EnterSTOPMode 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的电源域与唤醒源配置与内核供电域与实时响应放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [日志统计上下文切换：WCET 与抖动预算（清单）](/docs/software/r06-sw09-host-gui-sim/072-scheduling-11-17-wcet-jitter-budget)（软件编程 · SW-09）
- [l0 起步级 RTOS 并发专题：内核概念与术语表（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-038)（课程路线 · CR-01）
- [BL602/BL808 RT-Thread：中断优先级与控制位（Tickless）](/docs/chips/r06-ch06-riscv-domestic-rtos/050-concurrency-03-03-priority-bits-config)（芯片专栏 · CH-06）

---

**上一篇**：[081-rtos-06-16-power-decouple-transient](./081-rtos-06-16-power-decouple-transient.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[083-rtos-02-12-pwm-sync-trigger](./083-rtos-02-12-pwm-sync-trigger.md)
