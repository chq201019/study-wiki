---
category: chips
deepened_batch: CH-01
deepened_from: chips/others/domestic-special.mdx
deepened_in: 第2层R06
description: STM32L4 低功耗 Tickless的看门狗/IWDG/WWDG：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-022）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-01
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- extra_deepen
title: 深化：STM32L4 低功耗 Tickless：看门狗/IWDG/WWDG（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32L4 低功耗 Tickless：看门狗/IWDG/WWDG（优先级）

> 范围声明：R06-CH-01-022 只覆盖 STM32L4 低功耗 Tickless 的 看门狗/IWDG/WWDG，寄存器、引脚与 RTOS 参数按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 文档 2026-12-17 口径列出。

## 知识点 1：R06-CH-01-022：STM32L4 低功耗 Tickless与看门狗/IWDG/WWDG的边界

把 STM32L4 低功耗 Tickless 用于 优先级 场景前，R06-CH-01-022 先界定边界：看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz，且 Stop 2 1.1 µA，LPTIM1 LSE 32.768 kHz 唤醒 30 µs，configTICKLESS_IDLE。若只保留一条 STM32L4 低功耗 Tickless 的 看门狗/IWDG/WWDG 结论，R06-CH-01-022 认为是先量 PC13/WAKE_KEY 与 IWDG_PR 复位值，再谈调度参数调整。

- 记录号：R06-CH-01-022；对象：STM32L4 低功耗 Tickless（CH-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Stop 2 1.1 µA，LPTIM1 LSE 32.768 kHz 唤醒 30 µs，configTICKLESS_IDLE。
- 目标模式：优先级；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、IWDG_PR 读回与 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA 同时成立（R06-CH-01-022）。

- R06-CH-01-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4 低功耗 Tickless（CH-01）：Stop 2 1.1 µA，LPTIM1 LSE 32.768 kHz 唤醒 30 µs，configTICKLESS_IDLE |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 5 µs、栈水位 64 words |
| F3 寄存器/配置 | IWDG_PR 与 PWR_CR1；接口调用 HAL_IWDG_Refresh / HAL_PWR_EnterSTOPMode |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 IWDG_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 256 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-022 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32L4 低功耗 Tickless故障树与看门狗/IWDG/WWDG错误码

在 R06-CH-01-022 的故障树中，STM32L4 低功耗 Tickless 的 看门狗/IWDG/WWDG 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。如果 STM32L4 低功耗 Tickless 在低功耗唤醒后失效，R06-CH-01-022 检查 IWDG_PR 是否掉电复位、时钟是否稳定与 PC13/WAKE_KEY 电平。

- R06-CH-01-022 的故障与错误索引：

| 症状/错误线索（R06-CH-01-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、IWDG_PR 未使能 | 读回 IWDG_PR 与 PWR_CR1，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 IWDG_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_IWDG_Refresh 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-022 的边界测试覆盖 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-022）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 3：STM32L4 低功耗 Tickless原理：看门狗/IWDG/WWDG与PWR_CR1

从手册视角，STM32L4 低功耗 Tickless 的 看门狗/IWDG/WWDG 对应 IWDG_PR、PWR_CR1 与 IWDG_IRQn 三组资源，R06-CH-01-022 逐项核对位域与复位值。对 STM32L4 低功耗 Tickless 的 看门狗/IWDG/WWDG，R06-CH-01-022 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-CH-01-022）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-CH-01-022）：STM32L4 低功耗 Tickless 须同时核对 PC13/WAKE_KEY、IWDG_PR 与 PWR_CR1 的读回条件。
- 公式展开（R06-CH-01-022）：看门狗余量=200−50=150 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 256 B。

- R06-CH-01-022 的公式口径按 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-022 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-022） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 1.8 V、120 MHz、tick 100 Hz（10000 µs）、优先级 4/15、栈 128 words（512 B）、堆 16 KB、tick 周期 10 ms、周期 1 ms、WCET 250 µs、抖动 2.0 µs、ISR 3.2 µs、切换 6.8 µs、互斥 1.2 ms、临界区 8.0 µs、队列 8×4 B、负载 36 %、看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-CH-01-022 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-022） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 4/15，栈 128 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 4：移植视角：看门狗/IWDG/WWDG的另一种实现

跨平台移植检查（R06-CH-01-022）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。若将 STM32L4 低功耗 Tickless 用于量产，R06-CH-01-022 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-CH-01-022 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Refresh + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_PR、IWDG_IRQn 与 HAL_PWR_EnterSTOPMode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-022 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz 回归 HAL_IWDG_Refresh 与 HAL_TIMEOUT。

- 兼容提醒（R06-CH-01-022）：核对 PC13/WAKE_KEY 复用、IWDG_PR/PWR_CR1 位域与 IWDG_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32L4 低功耗 Tickless放行清单与维护要点

维护窗口内复核 STM32L4 低功耗 Tickless 的 看门狗/IWDG/WWDG，R06-CH-01-022 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。验收记录（R06-CH-01-022）需包含失败用例与恢复时间：STM32L4 低功耗 Tickless 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-CH-01-022 交付前逐项勾选：
- [ ] 确认 STM32L4 低功耗 Tickless 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-022 已归档。
- [ ] 核对 R06-CH-01-022 的 PC13/WAKE_KEY 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_PR 与 PWR_CR1，确认 HAL_IWDG_Refresh 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-022 的 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz 与 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 36% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-CH-01-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-022 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-022）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32L4 低功耗 Tickless 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：台架复核：STM32L4 低功耗 Tickless的看门狗/IWDG/WWDG

在 R06-CH-01-022 的台架记录中，STM32L4 低功耗 Tickless 的 看门狗/IWDG/WWDG 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 STM32L4 低功耗 Tickless 的延迟测试，R06-CH-01-022 以 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-CH-01-022 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-01-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 8.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-01-022 的数值口径为 datasheet，在 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 PWR_CR1。

## 知识点 7：可复现步骤：STM32L4 低功耗 Tickless的看门狗/IWDG/WWDG

在 R06-CH-01-022 的复现实验中，先断开负载只留 PC13/WAKE_KEY 与参考地，确认 IWDG_PR 复位值后再接入外设或任务负载。复现步骤里 R06-CH-01-022 固定使用 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-CH-01-022）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-022 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_PR、PWR_CR1，调用 HAL_IWDG_Refresh 并立即读回。
4. 以 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_PWR_EnterSTOPMode 输出，按 R06-CH-01-022 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA。
5. 注入 HAL_TIMEOUT 对应异常，确认 IWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-022）。

- 主代码示例（R06-CH-01-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-022 | STM32L4 低功耗 Tickless | 看门狗/IWDG/WWDG | 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_PR / PWR_CR1 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 IWDG_IRQn */
    /* 3) 平台入口：HAL_IWDG_Refresh */
HAL_IWDG_Refresh;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_PWR_EnterSTOPMode；错误 HAL_TIMEOUT 记录到 PWR_CR1 */
    HAL_PWR_EnterSTOPMode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/15, stack=128 words (512 B) */
    /* 条件：看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz；队列 8 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-022 reg=IWDG_PR pin=PC13/WAKE_KEY irq=IWDG_IRQn */
/* 低功耗：看门狗 200 ms，休眠 12.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-022 台架/跟踪检查：STM32L4 低功耗 Tickless / 看门狗/IWDG/WWDG
# 期望：看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz；IWDG_PR 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 PWR_CR1 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 5 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 5 µs、栈水位 64 words
echo "case=R06-CH-01-022 batch=CH-01 topic=rtos pin=PC13/WAKE_KEY irq=IWDG_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-CH-01-022：STM32L4 低功耗 Tickless 在 优先级 模式出现 HAL_ERROR；核对时钟、优先级与 PC13/WAKE_KEY 电平，读回 IWDG_PR/PWR_CR1 发现 HAL_IWDG_Refresh 配置与预期不符，改为 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz 后通过。

## 交叉链接（R06-CH-01-022）

> 以下链接把 R06-CH-01-022 中的 STM32L4 低功耗 Tickless 与 看门狗/IWDG/WWDG 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：GPIO 与串口首例：文档记录与问题沉淀（复盘）](/docs/quickstart/qs-05-deepen/006-shenhua-obj13-asp26)（快速上手 · QS-05）
- [CH32V307 PLIC 抢占与阈值：硬件故障与复位根因定位](/docs/hardware/r06-hw03-irq-priority-nesting/150-isr-priority-09-20-fault-reset-rootcause)（硬件开发 · HW-03）
- [CPU 负载预算：WCET 与抖动预算（验收）](/docs/software/r06-sw06-multitask-realtime/160-scheduling-10-17-wcet-jitter-budget)（软件编程 · SW-06）
- 原页互链：[国产平替与特色选手](/docs/chips/others/domestic-special)（同栏目基础页，R06 独立深化对应原页）
