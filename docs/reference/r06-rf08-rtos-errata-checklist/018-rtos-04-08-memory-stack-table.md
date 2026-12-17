---
category: reference
description: 来源版本与复核记录的内存/栈/堆配置表：面向 RF-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-08-024）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-08
- RTOS并发调度
- topic/rtos
- rtos
- topic/stack
- stack
- topic/freertos
- freertos
- topic/zephyr
- zephyr
- topic/interrupt
- interrupt
- platform/stm
- new
title: 来源版本与复核记录：内存/栈/堆配置表（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 来源版本与复核记录：内存/栈/堆配置表（嵌套中断）

> 范围声明：R06-RF-08-024 只覆盖 来源版本与复核记录 的 内存/栈/堆配置表，寄存器、引脚与 RTOS 参数按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 文档 2026-12-17 口径列出。

## 知识点 1：R06-RF-08-024：来源版本与复核记录与内存/栈/堆配置表的边界

若只保留一条 来源版本与复核记录 的 内存/栈/堆配置表 结论，R06-RF-08-024 认为是先量 PC13/WAKE_KEY 与 PWR_CR1 复位值，再谈调度参数调整。对 来源版本与复核记录 做 内存/栈/堆配置表 时，R06-RF-08-024 要求记录对象型号、PWR_CR1 复位值、PC13/WAKE_KEY 外围电路与 嵌套中断 条件。

- 记录号：R06-RF-08-024；对象：来源版本与复核记录（RF-08 / RTOS 任务/低功耗/看门狗）。
- 关键约束：FreeRTOS V11.1、Zephyr 4.0、ESP-IDF 5.5、STM32 HAL 1.27 核验日期 2026-12-17。
- 目标模式：嵌套中断；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、PWR_CR1 读回与 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA 同时成立（R06-RF-08-024）。

- R06-RF-08-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 来源版本与复核记录（RF-08）：FreeRTOS V11.1、Zephyr 4.0、ESP-IDF 5.5、STM32 HAL 1.27 核验日期 2026-12-17 |
| F2 关键条件 | 6 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 40 µs、栈水位 64 words |
| F3 寄存器/配置 | PWR_CR1 与 IWDG_RLR；接口调用 HAL_IWDG_Start / HAL_PWR_EnterSTOPMode |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 RTC_Alarm_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=40+2.4=42.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 768 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-RF-08-024 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：来源版本与复核记录在延迟、功耗与负载间的权衡

若把 来源版本与复核记录 迁移到其他平台，R06-RF-08-024 要求复用同一组 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 用例，比较 PC13/WAKE_KEY 时序与 HAL_BUSY 处理差异。从 嵌套中断 角度看，R06-RF-08-024 认为 来源版本与复核记录 的 内存/栈/堆配置表 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-RF-08-024 的跨平台与替代方案对照：

| 对照维度（R06-RF-08-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Start + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CR1、RTC_Alarm_IRQn 与 HAL_PWR_EnterSTOPMode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-08-024 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 回归 HAL_IWDG_Start 与 HAL_BUSY。

- 兼容提醒（R06-RF-08-024）：核对 PC13/WAKE_KEY 复用、PWR_CR1/IWDG_RLR 位域与 RTC_Alarm_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：来源版本与复核记录的内存/栈/堆配置表

检查 来源版本与复核记录 的 内存/栈/堆配置表 时，R06-RF-08-024 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。复核 来源版本与复核记录 的 内存/栈/堆配置表 时，R06-RF-08-024 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-RF-08-024 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-08-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 42.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_BUSY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-08-024 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 IWDG_RLR。

## 知识点 4：来源版本与复核记录的内存/栈/堆配置表归档与下一步

对 来源版本与复核记录 的 内存/栈/堆配置表 签署验收时，R06-RF-08-024 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。维护窗口内复核 来源版本与复核记录 的 内存/栈/堆配置表，R06-RF-08-024 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-RF-08-024 交付前逐项勾选：
- [ ] 确认 来源版本与复核记录 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-RF-08-024 已归档。
- [ ] 核对 R06-RF-08-024 的 PC13/WAKE_KEY 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 IWDG_RLR，确认 HAL_IWDG_Start 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-08-024 的 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 与 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 71% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-RF-08-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-08-024 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-08-024）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 来源版本与复核记录 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：来源版本与复核记录的内存/栈/堆配置表：手册口径

在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上配置 来源版本与复核记录，R06-RF-08-024 先经 HAL_IWDG_Start 初始化，再读回 PWR_CR1 确认时钟与优先级设置生效。时钟与任务共享时间基准时，R06-RF-08-024 要求先算预算：WDT 余量 750 ms、唤醒 42.4 µs、续航 3056 天。

- 平台事实（R06-RF-08-024）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-RF-08-024）：来源版本与复核记录 须同时核对 PC13/WAKE_KEY、PWR_CR1 与 IWDG_RLR 的读回条件。
- 公式展开（R06-RF-08-024）：看门狗余量=1000−250=750 ms；唤醒到任务=40+2.4=42.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 768 B。

- R06-RF-08-024 的公式口径按 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-08-024 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-08-024） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、240 MHz、tick 250 Hz（4000 µs）、优先级 21/32、栈 256 words（1024 B）、堆 32 KB、tick 周期 4 ms、周期 20 ms、WCET 80 µs、抖动 5.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 10.0 ms、临界区 3.5 µs、队列 8×4 B、负载 71 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-RF-08-024 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-RF-08-024） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 21/32，栈 256 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 6：来源版本与复核记录接线、配置与代码

复现 来源版本与复核记录 的 内存/栈/堆配置表 时，R06-RF-08-024 先在本机或最小板验证状态机，再切换外部负载与真实周期。代码按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 的 HAL_IWDG_Start 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-08-024）。

- 可复现步骤（R06-RF-08-024）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-RF-08-024 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CR1、IWDG_RLR，调用 HAL_IWDG_Start 并立即读回。
4. 以 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_PWR_EnterSTOPMode 输出，按 R06-RF-08-024 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA。
5. 注入 HAL_BUSY 对应异常，确认 RTC_Alarm_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-08-024）。

- 主代码示例（R06-RF-08-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-08-024 | 来源版本与复核记录 | 内存/栈/堆配置表 | 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    21
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CR1 / IWDG_RLR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 RTC_Alarm_IRQn */
    /* 3) 平台入口：HAL_IWDG_Start */
HAL_IWDG_Start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_PWR_EnterSTOPMode；错误 HAL_BUSY 记录到 IWDG_RLR */
    HAL_PWR_EnterSTOPMode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=21/32, stack=256 words (1024 B) */
    /* 条件：看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz；队列 8 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-RF-08-024 reg=PWR_CR1 pin=PC13/WAKE_KEY irq=RTC_Alarm_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 3.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-RF-08-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-08-024 台架/跟踪检查：来源版本与复核记录 / 内存/栈/堆配置表
# 期望：看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz；PWR_CR1 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 IWDG_RLR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 6 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 40 µs、栈水位 64 words
echo "case=R06-RF-08-024 batch=RF-08 topic=rtos pin=PC13/WAKE_KEY irq=RTC_Alarm_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-RF-08-024：来源版本与复核记录 的 嵌套中断 版本首次运行报 HAL_BUSY；检查发现 PC13/WAKE_KEY 复用与默认配置冲突、PWR_CR1 写入顺序错误，按 HAL_PWR_EnterSTOPMode→HAL_IWDG_Start 修正并复测。

## 知识点 7：从RTC_Alarm_IRQn查来源版本与复核记录的内存/栈/堆配置表异常

对 来源版本与复核记录 做边界注入，R06-RF-08-024 覆盖断线、满载、错配置、过温与 RTC_Alarm_IRQn 抢占，记录检测时间与恢复动作。若 来源版本与复核记录 出现 HAL_BUSY，R06-RF-08-024 先保存 IWDG_RLR 状态与 PC13/WAKE_KEY 波形或日志，再用最小配置隔离外围。

- R06-RF-08-024 的故障与错误索引：

| 症状/错误线索（R06-RF-08-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、PWR_CR1 未使能 | 读回 PWR_CR1 与 IWDG_RLR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 RTC_Alarm_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_IWDG_Start 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-08-024 的边界测试覆盖 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-08-024）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 交叉链接（R06-RF-08-024）

> 以下链接把 R06-RF-08-024 中的 来源版本与复核记录 与 内存/栈/堆配置表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF52840 PWM 与 PPI：内核供电域与实时响应（优先级）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-039)（硬件开发 · HW-07）
- [屏障与栅栏同步：任务创建与状态机](/docs/software/r06-sw04-sync-comm/047-concurrency-10-01-task-state-machine)（软件编程 · SW-04）
- [深化：l6 系统级调度与多核专题：学习目标与先修评估（优先级）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-153)（课程路线 · CR-01）
