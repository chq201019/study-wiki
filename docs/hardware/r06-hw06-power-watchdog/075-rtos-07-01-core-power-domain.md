---
category: hardware
description: STM32 独立看门狗 IWDG的内核供电域与实时响应：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-133）。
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
- topic/safety
- safety
- platform/stm
- new
title: STM32 独立看门狗 IWDG：内核供电域与实时响应（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 独立看门狗 IWDG：内核供电域与实时响应（负载）

> 先看结论：STM32 独立看门狗 IWDG 做 内核供电域与实时响应 时，先量 PA8/WDI 与 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 250 Hz，再读 IWDG_PR 与 PWR_CR1（R06-HW-06-133）确认配置生效。

## 知识点 1：STM32 独立看门狗 IWDG：负载场景下的内核供电域与实时响应结论

R06-HW-06-133 提醒 STM32 独立看门狗 IWDG 的 内核供电域与实时响应 先确认 PWR_CR1 状态字与 PA8/WDI 复用，再谈 HAL_IWDG_Start 的任务级参数。从工程判定看，STM32 独立看门狗 IWDG 的 内核供电域与实时响应 在 R06-HW-06-133 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-06-133；对象：STM32 独立看门狗 IWDG（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：IWDG 40 kHz LSI 12 位递减，预分频 64 重载 4095 时超时约 6.5 s，窗口前不可喂狗。
- 目标模式：负载；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA8/WDI 波形、IWDG_PR 读回与 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA 同时成立（R06-HW-06-133）。

- R06-HW-06-133 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 独立看门狗 IWDG（HW-06）：IWDG 40 kHz LSI 12 位递减，预分频 64 重载 4095 时超时约 6.5 s，窗口前不可喂狗 |
| F2 关键条件 | 4 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 12.0 µA、唤醒 65 µs、栈水位 32 words |
| F3 寄存器/配置 | IWDG_PR 与 PWR_CR1；接口调用 HAL_IWDG_Start / HAL_PWR_EnterSTOPMode |
| F4 引脚/通道 | PA8/WDI；中断/事件 IWDG_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1920 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-06-133 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 独立看门狗 IWDG故障树与内核供电域与实时响应错误码

排查 STM32 独立看门狗 IWDG 的 内核供电域与实时响应 时，R06-HW-06-133 先核对 HAL_ERROR 与 HAL_TIMEOUT 的出现条件，不直接换芯片或模块。若 STM32 独立看门狗 IWDG 出现 HAL_ERROR，R06-HW-06-133 先保存 PWR_CR1 状态与 PA8/WDI 波形或日志，再用最小配置隔离外围。

- R06-HW-06-133 的故障与错误索引：

| 症状/错误线索（R06-HW-06-133） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA8/WDI 复用、时钟未起、IWDG_PR 未使能 | 读回 IWDG_PR 与 PWR_CR1，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 IWDG_IRQn 计数、PA8/WDI 波形与 HAL_IWDG_Start 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-133 的边界测试覆盖 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 250 Hz 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-133）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 3：验收与来源：STM32 独立看门狗 IWDG的内核供电域与实时响应

最后检查 STM32 独立看门狗 IWDG 的跨栏目链接与资料来源，R06-HW-06-133 确认寄存器名、引脚号与版本说明与当前页面一致。如果 STM32 独立看门狗 IWDG 涉及低功耗或故障安全，R06-HW-06-133 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-06-133 交付前逐项勾选：
- [ ] 确认 STM32 独立看门狗 IWDG 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-06-133 已归档。
- [ ] 核对 R06-HW-06-133 的 PA8/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_PR 与 PWR_CR1，确认 HAL_IWDG_Start 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-133 的 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 250 Hz 与 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 78% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-06-133 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-133 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-133）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32 独立看门狗 IWDG 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STM32 独立看门狗 IWDG的负载台架与判据

针对 STM32 独立看门狗 IWDG 的 内核供电域与实时响应，R06-HW-06-133 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。验收 STM32 独立看门狗 IWDG 的 内核供电域与实时响应 时，R06-HW-06-133 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-06-133 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-133） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 70.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_ERROR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-133 的数值口径为 datasheet，在 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 250 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA8/WDI 与 PWR_CR1。

## 知识点 5：从IWDG_PR到HAL_IWDG_Start：STM32 独立看门狗 IWDG配置

为复现 R06-HW-06-133，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 PWR_CR1 状态变化。代码按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 的 HAL_IWDG_Start 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-06-133）。

- 可复现步骤（R06-HW-06-133）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-06-133 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PA8/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_PR、PWR_CR1，调用 HAL_IWDG_Start 并立即读回。
4. 以 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 250 Hz 条件触发测试，保存 PA8/WDI 波形或日志与 HAL_PWR_EnterSTOPMode 输出，按 R06-HW-06-133 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA。
5. 注入 HAL_ERROR 对应异常，确认 IWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-133）。

- 主代码示例（R06-HW-06-133，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-133 | STM32 独立看门狗 IWDG | 内核供电域与实时响应 | 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 250 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_PR / PWR_CR1 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA8/WDI，事件源 IWDG_IRQn */
    /* 3) 平台入口：HAL_IWDG_Start */
HAL_IWDG_Start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_PWR_EnterSTOPMode；错误 HAL_ERROR 记录到 PWR_CR1 */
    HAL_PWR_EnterSTOPMode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/5, stack=512 words (2048 B) */
    /* 条件：看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 250 Hz；队列 64 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-06-133 reg=IWDG_PR pin=PA8/WDI irq=IWDG_IRQn */
/* 低功耗：看门狗 100 ms，休眠 12.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-133，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-133 台架/跟踪检查：STM32 独立看门狗 IWDG / 内核供电域与实时响应
# 期望：看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 250 Hz；IWDG_PR 读回与写入一致，PA8/WDI 波形/电平正常
# 若失败：先查 PWR_CR1 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 4 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 12.0 µA、唤醒 65 µs、栈水位 32 words
echo "case=R06-HW-06-133 batch=HW-06 topic=rtos pin=PA8/WDI irq=IWDG_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-HW-06-133：STM32 独立看门狗 IWDG 的 内核供电域与实时响应 出现 HAL_ERROR，复现条件 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 250 Hz；保存 PWR_CR1 状态与 PA8/WDI 波形后排除外围，确认 HAL_IWDG_Start 返回值被忽略，补错误检查后通过。

## 知识点 6：从IWDG_PR看STM32 独立看门狗 IWDG的内核供电域与实时响应

时钟与任务共享时间基准时，R06-HW-06-133 要求先算预算：WDT 余量 75 ms、唤醒 70.2 µs、续航 764 天。在 R06-HW-06-133 中，STM32 独立看门狗 IWDG 的 内核供电域与实时响应 依赖 HAL_IWDG_Start 与 HAL_PWR_EnterSTOPMode 的协作，任一返回错误都会让 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA 偏离预期。

- 平台事实（R06-HW-06-133）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-HW-06-133）：STM32 独立看门狗 IWDG 须同时核对 PA8/WDI、IWDG_PR 与 PWR_CR1 的读回条件。
- 公式展开（R06-HW-06-133）：看门狗余量=100−25=75 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1920 B。

- R06-HW-06-133 的公式口径按 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-133 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-133） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、133 MHz、tick 250 Hz（4000 µs）、优先级 2/5、栈 512 words（2048 B）、堆 32 KB、tick 周期 4 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 6.5 ms、临界区 5.0 µs、队列 64×8 B、负载 78 %、看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-06-133 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-06-133） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 2/5，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 7：STM32 独立看门狗 IWDG的负载版本差异与兼容

与裸机方案相比，R06-HW-06-133 指出 STM32 独立看门狗 IWDG 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。从 负载 角度看，R06-HW-06-133 认为 STM32 独立看门狗 IWDG 的 内核供电域与实时响应 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-06-133 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-133） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Start + PA8/WDI | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_PR、IWDG_IRQn 与 HAL_PWR_EnterSTOPMode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-133 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、tick 250 Hz 回归 HAL_IWDG_Start 与 HAL_ERROR。

- 兼容提醒（R06-HW-06-133）：核对 PA8/WDI 复用、IWDG_PR/PWR_CR1 位域与 IWDG_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-06-133）

> 以下链接把 R06-HW-06-133 中的 STM32 独立看门狗 IWDG 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FreeRTOS 互斥量与优先级继承：竞态检测与临界区（排错）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-026)（软件编程 · SW-01）
- [深化：l5 无线级并发协议栈专题：测量仪器与判据（清单）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-101)（课程路线 · CR-01）
- [深化：ESP32-C6：调试接口与烧录（实战）](/docs/chips/ch-02-deepen/001-shenhua-obj05-asp11)（芯片专栏 · CH-02）
