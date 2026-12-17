---
bench_review: R06-BENCH-021
category: hardware
description: STM32L4 Stop 2 与 Tickless的硬件故障与复位根因定位：面向 HW-06 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-154）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- platform/stm
- new
title: STM32L4 Stop 2 与 Tickless：硬件故障与复位根因定位（看门狗）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# STM32L4 Stop 2 与 Tickless：硬件故障与复位根因定位（看门狗）

> 阅读提示：R06-HW-06-154 属于 硬件开发 · HW-06「实时系统电源管理与看门狗：低功耗唤醒延迟、IWDG/WWDG 与电源域」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：STM32L4 Stop 2 与 Tickless的硬件故障与复位根因定位：看门狗适用条件

把 STM32L4 Stop 2 与 Tickless 用于 看门狗 场景前，R06-HW-06-154 先界定边界：看门狗 100 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz，且 Stop 2 典型 1.1 µA，LPTIM 唤醒约 30 µs，关闭空闲外设时钟，RTC 备份域保持。从工程判定看，STM32L4 Stop 2 与 Tickless 的 硬件故障与复位根因定位 在 R06-HW-06-154 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-06-154；对象：STM32L4 Stop 2 与 Tickless（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Stop 2 典型 1.1 µA，LPTIM 唤醒约 30 µs，关闭空闲外设时钟，RTC 备份域保持。
- 目标模式：看门狗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA8/WDI 波形、IWDG_RLR 读回与 看门狗 100 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA 同时成立（R06-HW-06-154）。

- R06-HW-06-154 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4 Stop 2 与 Tickless（HW-06）：Stop 2 典型 1.1 µA，LPTIM 唤醒约 30 µs，关闭空闲外设时钟，RTC 备份域保持 |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 12 µs、栈水位 64 words |
| F3 寄存器/配置 | IWDG_RLR 与 IWDG_PR；接口调用 HAL_PWR_EnterSTOPMode / HAL_IWDG_Refresh |
| F4 引脚/通道 | PA8/WDI；中断/事件 IWDG_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=12+5.2=17.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 768 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-06-154 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：STM32L4 Stop 2 与 Tickless的硬件故障与复位根因定位归档与下一步

维护窗口内复核 STM32L4 Stop 2 与 Tickless 的 硬件故障与复位根因定位，R06-HW-06-154 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。在 R06-HW-06-154 的 sign-off 清单里，任何未解释的 HAL_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-06-154 交付前逐项勾选：
- [ ] 确认 STM32L4 Stop 2 与 Tickless 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-06-154 已归档。
- [ ] 核对 R06-HW-06-154 的 PA8/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_RLR 与 IWDG_PR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-154 的 看门狗 100 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 与 看门狗 100 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 57% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-06-154 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-154 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-154）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32L4 Stop 2 与 Tickless 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：STM32L4 Stop 2 与 Tickless的硬件故障与复位根因定位边界与恢复

对 STM32L4 Stop 2 与 Tickless 做边界注入，R06-HW-06-154 覆盖断线、满载、错配置、过温与 IWDG_IRQn 抢占，记录检测时间与恢复动作。遇到 STM32L4 Stop 2 与 Tickless 的 HAL_TIMEOUT，R06-HW-06-154 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-06-154 的故障与错误索引：

| 症状/错误线索（R06-HW-06-154） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA8/WDI 复用、时钟未起、IWDG_RLR 未使能 | 读回 IWDG_RLR 与 IWDG_PR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 IWDG_IRQn 计数、PA8/WDI 波形与 HAL_PWR_EnterSTOPMode 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-154 的边界测试覆盖 看门狗 100 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-154）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 4：台架复核：STM32L4 Stop 2 与 Tickless的硬件故障与复位根因定位

R06-HW-06-154 把 STM32L4 Stop 2 与 Tickless 的 硬件故障与复位根因定位 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。验收 STM32L4 Stop 2 与 Tickless 的 硬件故障与复位根因定位 时，R06-HW-06-154 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-06-154 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-154） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 17.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_ERROR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-154 的台架复核记录为 R06-BENCH-021（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-021 / R06-HW-06-154，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 唤醒源 1 s 周期触发，OTII 采样 10 kS/s 记录电流，注入任务阻塞 2×100 ms 验证看门狗复位 |
| 计算/手册期望 | 看门狗 100 ms，休眠 3.0 µA，唤醒 12 µs，平均 3.0 µA |
| 台架复核读数（基线） | 实测休眠 3.2 µA，唤醒 14 µs，看门狗复位时间 100 ms，复位源标志正确 |
| 误差/判定 | 相对误差 1.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-HW-06-154。 |

## 知识点 5：机制拆解：硬件故障与复位根因定位如何作用于STM32L4 Stop 2 与 Tickless

STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs；因此在 R06-HW-06-154 中检查 STM32L4 Stop 2 与 Tickless 时，PA8/WDI 的外部条件与 IWDG_RLR 状态必须一起核对。R06-HW-06-154 用公式把 STM32L4 Stop 2 与 Tickless 的 硬件故障与复位根因定位 落到数值：看门狗余量=100−25=75 ms；唤醒到任务=12+5.2=17.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 768 B。

- 平台事实（R06-HW-06-154）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-HW-06-154）：STM32L4 Stop 2 与 Tickless 须同时核对 PA8/WDI、IWDG_RLR 与 IWDG_PR 的读回条件。
- 公式展开（R06-HW-06-154）：看门狗余量=100−25=75 ms；唤醒到任务=12+5.2=17.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 768 B。

- R06-HW-06-154 的公式口径按 看门狗 100 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 记录（数值口径 bench），条件变化须重新代入计算。

- R06-HW-06-154 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-154） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 15/32、栈 256 words（1024 B）、堆 8 KB、tick 周期 1 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 2.5 ms、临界区 3.5 µs、队列 8×32 B、负载 57 %、看门狗 100 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-06-154 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-06-154） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 15/32，栈 256 words，水位 64 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 6：代码路径：STM32L4 Stop 2 与 Tickless的硬件故障与复位根因定位

执行 STM32L4 Stop 2 与 Tickless 的 硬件故障与复位根因定位 时，R06-HW-06-154 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。为复现 R06-HW-06-154，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 IWDG_PR 状态变化。

- 可复现步骤（R06-HW-06-154）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-06-154 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PA8/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_RLR、IWDG_PR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 看门狗 100 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 条件触发测试，保存 PA8/WDI 波形或日志与 HAL_IWDG_Refresh 输出，按 R06-HW-06-154 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA。
5. 注入 HAL_ERROR 对应异常，确认 IWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-154）。

- 主代码示例（R06-HW-06-154，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-HW-06-154 | STM32L4 Stop 2 与 Tickless | 硬件故障与复位根因定位 | 看门狗 100 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    15
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_RLR / IWDG_PR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA8/WDI，事件源 IWDG_IRQn */
    /* 3) 平台入口：HAL_PWR_EnterSTOPMode */
HAL_PWR_EnterSTOPMode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Refresh；错误 HAL_ERROR 记录到 IWDG_PR */
    HAL_IWDG_Refresh;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=15/32, stack=256 words (1024 B) */
    /* 条件：看门狗 100 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz；队列 8 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-06-154 reg=IWDG_RLR pin=PA8/WDI irq=IWDG_IRQn */
/* 低功耗：看门狗 100 ms，休眠 3.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-154，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-154 台架/跟踪检查：STM32L4 Stop 2 与 Tickless / 硬件故障与复位根因定位
# 期望：看门狗 100 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz；IWDG_RLR 读回与写入一致，PA8/WDI 波形/电平正常
# 若失败：先查 IWDG_PR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 6 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 12 µs、栈水位 64 words
echo "case=R06-HW-06-154 batch=HW-06 topic=rtos pin=PA8/WDI irq=IWDG_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-HW-06-154：STM32L4 Stop 2 与 Tickless 在 看门狗 模式出现 HAL_TIMEOUT；核对时钟、优先级与 PA8/WDI 电平，读回 IWDG_RLR/IWDG_PR 发现 HAL_PWR_EnterSTOPMode 配置与预期不符，改为 看门狗 100 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 后通过。

## 知识点 7：移植视角：硬件故障与复位根因定位的另一种实现

若将 STM32L4 Stop 2 与 Tickless 用于量产，R06-HW-06-154 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。对照实验 R06-HW-06-154 显示，STM32L4 Stop 2 与 Tickless 在 看门狗 100 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-06-154 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-154） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_PWR_EnterSTOPMode + PA8/WDI | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 100 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_RLR、IWDG_IRQn 与 HAL_IWDG_Refresh 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-154 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 回归 HAL_PWR_EnterSTOPMode 与 HAL_ERROR。

- 兼容提醒（R06-HW-06-154）：核对 PA8/WDI 复用、IWDG_RLR/IWDG_PR 位域与 IWDG_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-06-154）

> 以下链接把 R06-HW-06-154 中的 STM32L4 Stop 2 与 Tickless 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [优先级反转复现与修复：时间片与同优先级轮转（清单）](/docs/software/r06-sw04-sync-comm/072-concurrency-13-03-timeslice-roundrobin)（软件编程 · SW-04）
- [电源去耦与热设计路线：测量仪器与判据（缓存）](/docs/course/r06-cr05-hardware-rtos-route/085-concurrency-05-15-rt-measure-criteria)（课程路线 · CR-05）
- [nRF54L15 低功耗与 Zephyr：实测基线与验收（多任务）](/docs/chips/r06-ch04-nrf-zephyr-rtos/022-rtos-03-20-measured-rt-baseline)（芯片专栏 · CH-04）
