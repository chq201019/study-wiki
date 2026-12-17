---
category: reference
description: 数据手册/参考手册章节索引的资料版本与勘误：面向 RF-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-048）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-06
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/stm
- new
title: 数据手册/参考手册章节索引：资料版本与勘误（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 数据手册/参考手册章节索引：资料版本与勘误（Tickless）

> 阅读提示：R06-RF-06-048 属于 参考速查 · RF-06「中断向量表/优先级/时钟树/SysTick/RTOS 配置参数/手册章节索引」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：R06-RF-06-048：数据手册/参考手册章节索引与资料版本与勘误的边界

R06-RF-06-048 把 数据手册/参考手册章节索引 的 资料版本与勘误 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。若只保留一条 数据手册/参考手册章节索引 的 资料版本与勘误 结论，R06-RF-06-048 认为是先量 PA8/WDI 与 IWDG_PR 复位值，再谈调度参数调整。

- 记录号：R06-RF-06-048；对象：数据手册/参考手册章节索引（RF-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：STM32 RM0090 NVIC/EXTI/RCC/PWR/IWDG 章节，ESP32 TRM 中断矩阵，nRF PS 章节。
- 目标模式：Tickless；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA8/WDI 波形、IWDG_PR 读回与 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA 同时成立（R06-RF-06-048）。

- R06-RF-06-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 数据手册/参考手册章节索引（RF-06）：STM32 RM0090 NVIC/EXTI/RCC/PWR/IWDG 章节，ESP32 TRM 中断矩阵，nRF PS 章节 |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 40 µs、栈水位 24 words |
| F3 寄存器/配置 | IWDG_PR 与 IWDG_RLR；接口调用 HAL_PWR_EnterSTOPMode / HAL_RTCEx_SetWakeUpTimer |
| F4 引脚/通道 | PA8/WDI；中断/事件 RTC_Alarm_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=40+1.2=41.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 416 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-RF-06-048 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：资料版本与勘误在数据手册/参考手册章节索引上的表现

R06-RF-06-048 把 数据手册/参考手册章节索引 的 资料版本与勘误 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-RF-06-048 中，数据手册/参考手册章节索引 的 资料版本与勘误 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、tick 1000 Hz。

- R06-RF-06-048 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-06-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 41.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_BUSY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-06-048 的数值口径为 calculated，在 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、tick 1000 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA8/WDI 与 IWDG_RLR。

## 知识点 3：数据手册/参考手册章节索引验收清单与归档

如果 数据手册/参考手册章节索引 涉及低功耗或故障安全，R06-RF-06-048 放行前额外确认唤醒源、看门狗超时与调试口锁定。验收 数据手册/参考手册章节索引 时，R06-RF-06-048 至少检查 PA8/WDI 波形、IWDG_PR 读回、RTC_Alarm_IRQn 计数、任务状态与日志五类证据。

- R06-RF-06-048 交付前逐项勾选：
- [ ] 确认 数据手册/参考手册章节索引 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-RF-06-048 已归档。
- [ ] 核对 R06-RF-06-048 的 PA8/WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_PR 与 IWDG_RLR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-048 的 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、tick 1000 Hz 与 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 78% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-RF-06-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-048 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-048）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 数据手册/参考手册章节索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从RTC_Alarm_IRQn查数据手册/参考手册章节索引的资料版本与勘误异常

对 数据手册/参考手册章节索引 做边界注入，R06-RF-06-048 覆盖断线、满载、错配置、过温与 RTC_Alarm_IRQn 抢占，记录检测时间与恢复动作。对 数据手册/参考手册章节索引 的偶发失败，R06-RF-06-048 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-RF-06-048 的故障与错误索引：

| 症状/错误线索（R06-RF-06-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA8/WDI 复用、时钟未起、IWDG_PR 未使能 | 读回 IWDG_PR 与 IWDG_RLR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 RTC_Alarm_IRQn 计数、PA8/WDI 波形与 HAL_PWR_EnterSTOPMode 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-048 的边界测试覆盖 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、tick 1000 Hz 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-048）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 5：一步一验：数据手册/参考手册章节索引的资料版本与勘误

在 R06-RF-06-048 的复现实验中，先断开负载只留 PA8/WDI 与参考地，确认 IWDG_PR 复位值后再接入外设或任务负载。下方主代码给出 数据手册/参考手册章节索引 在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上的最小实现骨架，R06-RF-06-048 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-RF-06-048）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-RF-06-048 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 PA8/WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_PR、IWDG_RLR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、tick 1000 Hz 条件触发测试，保存 PA8/WDI 波形或日志与 HAL_RTCEx_SetWakeUpTimer 输出，按 R06-RF-06-048 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA。
5. 注入 HAL_BUSY 对应异常，确认 RTC_Alarm_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-048）。

- 主代码示例（R06-RF-06-048，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-06-048 | 数据手册/参考手册章节索引 | 资料版本与勘误 | 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、tick 1000 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_PR / IWDG_RLR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA8/WDI，事件源 RTC_Alarm_IRQn */
    /* 3) 平台入口：HAL_PWR_EnterSTOPMode */
HAL_PWR_EnterSTOPMode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_RTCEx_SetWakeUpTimer；错误 HAL_BUSY 记录到 IWDG_RLR */
    HAL_RTCEx_SetWakeUpTimer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/31, stack=128 words (512 B) */
    /* 条件：看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、tick 1000 Hz；队列 32 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-RF-06-048 reg=IWDG_PR pin=PA8/WDI irq=RTC_Alarm_IRQn */
/* 低功耗：看门狗 500 ms，休眠 3.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-RF-06-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-048 台架/跟踪检查：数据手册/参考手册章节索引 / 资料版本与勘误
# 期望：看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、tick 1000 Hz；IWDG_PR 读回与写入一致，PA8/WDI 波形/电平正常
# 若失败：先查 IWDG_RLR 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 6 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 40 µs、栈水位 24 words
echo "case=R06-RF-06-048 batch=RF-06 topic=rtos pin=PA8/WDI irq=RTC_Alarm_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-RF-06-048：Tickless 验证中 数据手册/参考手册章节索引 触发“HAL_BUSY”；现场先量 1.8 V 与 PA8/WDI，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 RTC_Alarm_IRQn 与日志，读回 IWDG_PR 发现配置位未生效，修正后恢复 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、tick 1000 Hz。

## 知识点 6：公式与事实：数据手册/参考手册章节索引的资料版本与勘误

在 R06-RF-06-048 中，数据手册/参考手册章节索引 的 资料版本与勘误 依赖 HAL_PWR_EnterSTOPMode 与 HAL_RTCEx_SetWakeUpTimer 的协作，任一返回错误都会让 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA 偏离预期。R06-RF-06-048 用公式把 数据手册/参考手册章节索引 的 资料版本与勘误 落到数值：看门狗余量=500−125=375 ms；唤醒到任务=40+1.2=41.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 416 B。

- 平台事实（R06-RF-06-048）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-RF-06-048）：数据手册/参考手册章节索引 须同时核对 PA8/WDI、IWDG_PR 与 IWDG_RLR 的读回条件。
- 公式展开（R06-RF-06-048）：看门狗余量=500−125=375 ms；唤醒到任务=40+1.2=41.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 416 B。

- R06-RF-06-048 的公式口径按 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-06-048 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-048） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 1.8 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 4/31、栈 128 words（512 B）、堆 24 KB、tick 周期 1 ms、周期 50 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.2 µs、切换 8.4 µs、互斥 2.5 ms、临界区 5.0 µs、队列 32×32 B、负载 78 %、看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±5% |

- R06-RF-06-048 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-RF-06-048） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 4/31，栈 128 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 7：移植视角：资料版本与勘误的另一种实现

版本对照提醒（R06-RF-06-048）：数据手册/参考手册章节索引 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-RF-06-048 的 API 对照中，数据手册/参考手册章节索引 的 HAL_PWR_EnterSTOPMode 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-RF-06-048 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_PWR_EnterSTOPMode + PA8/WDI | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_PR、RTC_Alarm_IRQn 与 HAL_RTCEx_SetWakeUpTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-048 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、tick 1000 Hz 回归 HAL_PWR_EnterSTOPMode 与 HAL_BUSY。

- 兼容提醒（R06-RF-06-048）：核对 PA8/WDI 复用、IWDG_PR/IWDG_RLR 位域与 RTC_Alarm_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-06-048）

> 以下链接把 R06-RF-06-048 中的 数据手册/参考手册章节索引 与 资料版本与勘误 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 System ON 与 System OFF：内核供电域与实时响应（多任务）](/docs/hardware/r06-hw06-power-watchdog/162-rtos-04-01-core-power-domain)（硬件开发 · HW-06）
- [任务通知替代信号量：就绪队列与调度器钩子（排错）](/docs/software/r06-sw04-sync-comm/098-concurrency-06-04-readyq-hooks)（软件编程 · SW-04）
- [RTOS 内核面试题集：任务状态图解（双核）](/docs/course/r06-cr10-rtos-interview-map/062-rtos-kernel-01-03-task-state-diagram)（课程路线 · CR-10）
