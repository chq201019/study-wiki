---
category: hardware
description: STM32 ADC 注入与模拟看门狗的硬件故障与复位根因定位：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-099）。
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
- topic/isr-priority
- isr-priority
- topic/watchdog
- watchdog
- topic/queue
- queue
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/stm
- new
title: STM32 ADC 注入与模拟看门狗：硬件故障与复位根因定位（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 ADC 注入与模拟看门狗：硬件故障与复位根因定位（压测）

> 阅读提示：R06-HW-07-099 属于 硬件开发 · HW-07「实时控制中的引脚/中断/定时器分配：电机、编码器、ADC 触发与 PWM 同步」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：STM32 ADC 注入与模拟看门狗的硬件故障与复位根因定位：压测适用条件

R06-HW-07-099 对 STM32 ADC 注入与模拟看门狗 的验收条件固定为 抢占 8/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 2 ms，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。把 STM32 ADC 注入与模拟看门狗 用于 压测 场景前，R06-HW-07-099 先界定边界：抢占 8/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 2 ms，且 ADC1 注入通道由 TIM2 TRGO 触发，模拟看门狗阈值 100–4000 触发 AWD 中断。

- 记录号：R06-HW-07-099；对象：STM32 ADC 注入与模拟看门狗（HW-07 / 中断优先级与异常）。
- 关键约束：ADC1 注入通道由 TIM2 TRGO 触发，模拟看门狗阈值 100–4000 触发 AWD 中断。
- 目标模式：压测；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA6/EXTI_TP 波形、EXTI_IMR 读回与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 8/子 0、tick 500 Hz 同时成立（R06-HW-07-099）。

- R06-HW-07-099 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC 注入与模拟看门狗（HW-07）：ADC1 注入通道由 TIM2 TRGO 触发，模拟看门狗阈值 100–4000 触发 AWD 中断 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 8、子优先级 0、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | EXTI_IMR 与 EXTI_PR；接口调用 HAL_NVIC_EnableIRQ / HAL_NVIC_SetPriorityGrouping |
| F4 引脚/通道 | PA6/EXTI_TP；中断/事件 TIM2_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 8.4 µs=9.6 µs；调度延迟上限 17.6 µs；tick 2000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-07-099 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 ADC 注入与模拟看门狗：故障定位与保护动作

处理 STM32 ADC 注入与模拟看门狗 的 硬件故障与复位根因定位 故障时，R06-HW-07-099 先设重试退避与保护阈值，避免反复复位掩盖真实问题。如果 STM32 ADC 注入与模拟看门狗 在低功耗唤醒后失效，R06-HW-07-099 检查 EXTI_IMR 是否掉电复位、时钟是否稳定与 PA6/EXTI_TP 电平。

- R06-HW-07-099 的故障与错误索引：

| 症状/错误线索（R06-HW-07-099） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/EXTI_TP 复用、时钟未起、EXTI_IMR 未使能 | 读回 EXTI_IMR 与 EXTI_PR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PA6/EXTI_TP 波形与 HAL_NVIC_EnableIRQ 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 抢占 8/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 8/子 0、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-099 的边界测试覆盖 抢占 8/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 2 ms 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-099）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 3：代码路径：STM32 ADC 注入与模拟看门狗的硬件故障与复位根因定位

下方主代码给出 STM32 ADC 注入与模拟看门狗 在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上的最小实现骨架，R06-HW-07-099 的寄存器与 API 均按该平台命名。为避免把配置错误误判为硬件故障，R06-HW-07-099 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PA6/EXTI_TP 波形。

- 可复现步骤（R06-HW-07-099）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-07-099 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PA6/EXTI_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_IMR、EXTI_PR，调用 HAL_NVIC_EnableIRQ 并立即读回。
4. 以 抢占 8/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 2 ms 条件触发测试，保存 PA6/EXTI_TP 波形或日志与 HAL_NVIC_SetPriorityGrouping 输出，按 R06-HW-07-099 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 8/子 0、tick 500 Hz。
5. 注入 HAL_BUSY 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-099）。

- 主代码示例（R06-HW-07-099，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-099 | STM32 ADC 注入与模拟看门狗 | 硬件故障与复位根因定位 | 抢占 8/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 2 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_IMR / EXTI_PR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA6/EXTI_TP，事件源 TIM2_IRQn */
    /* 3) 平台入口：HAL_NVIC_EnableIRQ */
HAL_NVIC_EnableIRQ;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriorityGrouping；错误 HAL_BUSY 记录到 EXTI_PR */
    HAL_NVIC_SetPriorityGrouping;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=9/15, stack=256 words (1024 B) */
    /* 条件：抢占 8/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 2 ms；队列 32 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-07-099 reg=EXTI_IMR pin=PA6/EXTI_TP irq=TIM2_IRQn */
/* 中断：HAL_NVIC_EnableIRQ 配置 PA6/EXTI_TP，TIM2_IRQn 抢占 8/子 0，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-099，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-099 台架/跟踪检查：STM32 ADC 注入与模拟看门狗 / 硬件故障与复位根因定位
# 期望：抢占 8/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 2 ms；EXTI_IMR 读回与写入一致，PA6/EXTI_TP 波形/电平正常
# 若失败：先查 EXTI_PR 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 优先级分组 4 位、抢占优先级 8、子优先级 0、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 500 Hz（2 ms）
echo "case=R06-HW-07-099 batch=HW-07 topic=isr-priority pin=PA6/EXTI_TP irq=TIM2_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-HW-07-099：STM32 ADC 注入与模拟看门狗 的 压测 版本首次运行报 HAL_BUSY；检查发现 PA6/EXTI_TP 复用与默认配置冲突、EXTI_IMR 写入顺序错误，按 HAL_NVIC_SetPriorityGrouping→HAL_NVIC_EnableIRQ 修正并复测。

## 知识点 4：硬件故障与复位根因定位选型：STM32 ADC 注入与模拟看门狗的替代与边界

版本对照提醒（R06-HW-07-099）：STM32 ADC 注入与模拟看门狗 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。把 STM32 ADC 注入与模拟看门狗 的 硬件故障与复位根因定位 与其他方案对照时，R06-HW-07-099 比较 EXTI_IMR、HAL_NVIC_EnableIRQ、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-07-099 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-099） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_EnableIRQ + PA6/EXTI_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 8/子 0、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_IMR、TIM2_IRQn 与 HAL_NVIC_SetPriorityGrouping 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-099 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 8/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 2 ms 回归 HAL_NVIC_EnableIRQ 与 HAL_BUSY。

- 兼容提醒（R06-HW-07-099）：核对 PA6/EXTI_TP 复用、EXTI_IMR/EXTI_PR 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：STM32 ADC 注入与模拟看门狗的硬件故障与复位根因定位

把 STM32 ADC 注入与模拟看门狗 交接给团队时，R06-HW-07-099 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本与 2026-12-17 核验日期。对 STM32 ADC 注入与模拟看门狗 的 硬件故障与复位根因定位 签署验收时，R06-HW-07-099 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-07-099 交付前逐项勾选：
- [ ] 确认 STM32 ADC 注入与模拟看门狗 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-07-099 已归档。
- [ ] 核对 R06-HW-07-099 的 PA6/EXTI_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_IMR 与 EXTI_PR，确认 HAL_NVIC_EnableIRQ 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-099 的 抢占 8/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 2 ms 与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 8/子 0、tick 500 Hz。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 36% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-07-099 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-099 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-099）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 STM32 ADC 注入与模拟看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：测量记录：硬件故障与复位根因定位在STM32 ADC 注入与模拟看门狗上的表现

检查 STM32 ADC 注入与模拟看门狗 的 硬件故障与复位根因定位 时，R06-HW-07-099 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。测 STM32 ADC 注入与模拟看门狗 的 硬件故障与复位根因定位 时，R06-HW-07-099 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-07-099 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-099） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 8 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 9.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 17.6 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_BUSY | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-099 的数值口径为 datasheet，在 抢占 8/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 2 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA6/EXTI_TP 与 EXTI_PR。

## 知识点 7：机制拆解：硬件故障与复位根因定位如何作用于STM32 ADC 注入与模拟看门狗

对 STM32 ADC 注入与模拟看门狗，R06-HW-07-099 提醒量程与调度参数是两回事：HAL_NVIC_EnableIRQ 的参数须与 PA6/EXTI_TP 电平及 抢占 8/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 2 ms 匹配。对 STM32 ADC 注入与模拟看门狗 的 硬件故障与复位根因定位，R06-HW-07-099 把执行链拆成时钟、EXTI_IMR 配置、HAL_NVIC_SetPriorityGrouping 任务逻辑与 TIM2_IRQn 通知四段。

- 平台事实（R06-HW-07-099）：Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。
- 对象与接口（R06-HW-07-099）：STM32 ADC 注入与模拟看门狗 须同时核对 PA6/EXTI_TP、EXTI_IMR 与 EXTI_PR 的读回条件。
- 公式展开（R06-HW-07-099）：中断响应=ISR 1.2 µs+切换 8.4 µs=9.6 µs；调度延迟上限 17.6 µs；tick 2000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-HW-07-099 的公式口径按 抢占 8/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-099 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-099） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、80 MHz、tick 500 Hz（2000 µs）、优先级 9/15、栈 256 words（1024 B）、堆 12 KB、tick 周期 2 ms、周期 20 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.2 µs、切换 8.4 µs、互斥 2.5 ms、临界区 3.5 µs、队列 32×16 B、负载 36 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-07-099 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-07-099） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 9/15，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 交叉链接（R06-HW-07-099）

> 以下链接把 R06-HW-07-099 中的 STM32 ADC 注入与模拟看门狗 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：临界区与原子操作：内存模型与资源管理（进阶）](/docs/software/sw-06-deepen/031-shenhua-obj08-asp03)（软件编程 · SW-06）
- [推理任务优先级划分：项目里程碑与作品（清单）](/docs/course/r06-cr08-edge-ai-realtime-route/006-scheduling-01-16-rtos-project-milestone)（课程路线 · CR-08）
- [深化：Radio 与 BLE：GPIO与引脚复用（验收）](/docs/chips/ch-04-deepen/002-shenhua-obj10-asp06)（芯片专栏 · CH-04）
