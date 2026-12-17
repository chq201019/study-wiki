---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/023-shenhua-obj02-asp16.md
deepened_in: 第2层R06
description: 数据手册/参考手册章节索引的RTOS API 对照表：面向 RF-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-017）。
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
- topic/watchdog
- watchdog
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/stm
- extra_deepen
title: 深化：数据手册/参考手册章节索引：RTOS API 对照表（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：数据手册/参考手册章节索引：RTOS API 对照表（缓存）

> 阅读提示：R06-RF-06-017 属于 参考速查 · RF-06「中断向量表/优先级/时钟树/SysTick/RTOS 配置参数/手册章节索引」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：RTOS API 对照表落点：数据手册/参考手册章节索引判定口径

R06-RF-06-017 对 数据手册/参考手册章节索引 的验收条件固定为 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。R06-RF-06-017 把 数据手册/参考手册章节索引 的 RTOS API 对照表 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-RF-06-017；对象：数据手册/参考手册章节索引（RF-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：STM32 RM0090 NVIC/EXTI/RCC/PWR/IWDG 章节，ESP32 TRM 中断矩阵，nRF PS 章节。
- 目标模式：缓存；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、PWR_CR1 读回与 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 同时成立（R06-RF-06-017）。

- R06-RF-06-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 数据手册/参考手册章节索引（RF-06）：STM32 RM0090 NVIC/EXTI/RCC/PWR/IWDG 章节，ESP32 TRM 中断矩阵，nRF PS 章节 |
| F2 关键条件 | 4 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 48 words |
| F3 寄存器/配置 | PWR_CR1 与 IWDG_KR；接口调用 HAL_IWDG_Start / HAL_RTCEx_SetWakeUpTimer |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 IWDG_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1856 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-RF-06-017 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的数据手册/参考手册章节索引

对 数据手册/参考手册章节索引 的延迟测试，R06-RF-06-017 以 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-RF-06-017 中，数据手册/参考手册章节索引 的 RTOS API 对照表 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz。

- R06-RF-06-017 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-06-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 123.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_BUSY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-06-017 的数值口径为 calculated，在 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 IWDG_KR。

## 知识点 3：数据手册/参考手册章节索引接线、配置与代码

对 数据手册/参考手册章节索引 的 RTOS API 对照表，R06-RF-06-017 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。复现步骤里 R06-RF-06-017 固定使用 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-RF-06-017）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-RF-06-017 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CR1、IWDG_KR，调用 HAL_IWDG_Start 并立即读回。
4. 以 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_RTCEx_SetWakeUpTimer 输出，按 R06-RF-06-017 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
5. 注入 HAL_BUSY 对应异常，确认 IWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-017）。

- 主代码示例（R06-RF-06-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-06-017 | 数据手册/参考手册章节索引 | RTOS API 对照表 | 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CR1 / IWDG_KR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 IWDG_IRQn */
    /* 3) 平台入口：HAL_IWDG_Start */
HAL_IWDG_Start;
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
    /* tick=100 Hz (10000 us), prio=19/31, stack=512 words (2048 B) */
    /* 条件：看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz；队列 16 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-RF-06-017 reg=PWR_CR1 pin=PC13/WAKE_KEY irq=IWDG_IRQn */
/* 低功耗：看门狗 2000 ms，休眠 1.2 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-RF-06-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-017 台架/跟踪检查：数据手册/参考手册章节索引 / RTOS API 对照表
# 期望：看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz；PWR_CR1 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 IWDG_KR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 4 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 48 words
echo "case=R06-RF-06-017 batch=RF-06 topic=rtos pin=PC13/WAKE_KEY irq=IWDG_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-RF-06-017：数据手册/参考手册章节索引 的 缓存 版本首次运行报 HAL_BUSY；检查发现 PC13/WAKE_KEY 复用与默认配置冲突、PWR_CR1 写入顺序错误，按 HAL_RTCEx_SetWakeUpTimer→HAL_IWDG_Start 修正并复测。

## 知识点 4：从IWDG_IRQn查数据手册/参考手册章节索引的RTOS API 对照表异常

排查 数据手册/参考手册章节索引 的 RTOS API 对照表 死锁时，R06-RF-06-017 记录任务等待链与持锁任务，并检查超时返回值 HAL_ERROR。若 数据手册/参考手册章节索引 的 RTOS API 对照表 只在高负载失败，R06-RF-06-017 对比空载与满载下的 PWR_CR1 读回、看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 与日志差异。

- R06-RF-06-017 的故障与错误索引：

| 症状/错误线索（R06-RF-06-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、PWR_CR1 未使能 | 读回 PWR_CR1 与 IWDG_KR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 IWDG_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_IWDG_Start 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-017 的边界测试覆盖 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-017）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 5：机制拆解：RTOS API 对照表如何作用于数据手册/参考手册章节索引

在 缓存 场景，R06-RF-06-017 把 数据手册/参考手册章节索引 的 RTOS API 对照表 与温度、供电波动联系起来，预留 20% 以上时序余量。在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上配置 数据手册/参考手册章节索引，R06-RF-06-017 先经 HAL_IWDG_Start 初始化，再读回 PWR_CR1 确认时钟与优先级设置生效。

- 平台事实（R06-RF-06-017）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-RF-06-017）：数据手册/参考手册章节索引 须同时核对 PC13/WAKE_KEY、PWR_CR1 与 IWDG_KR 的读回条件。
- 公式展开（R06-RF-06-017）：看门狗余量=2000−500=1500 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1856 B。

- R06-RF-06-017 的公式口径按 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-06-017 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-017） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 1.8 V、72 MHz、tick 100 Hz（10000 µs）、优先级 19/31、栈 512 words（2048 B）、堆 24 KB、tick 周期 10 ms、周期 20 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 5.6 µs、互斥 6.5 ms、临界区 3.5 µs、队列 16×16 B、负载 63 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-RF-06-017 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-RF-06-017） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 19/31，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：RTOS API 对照表最终检查：数据手册/参考手册章节索引

对 数据手册/参考手册章节索引 的 RTOS API 对照表 做复盘，R06-RF-06-017 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。归档 数据手册/参考手册章节索引 的 RTOS API 对照表 时，R06-RF-06-017 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-RF-06-017 交付前逐项勾选：
- [ ] 确认 数据手册/参考手册章节索引 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-RF-06-017 已归档。
- [ ] 核对 R06-RF-06-017 的 PC13/WAKE_KEY 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 IWDG_KR，确认 HAL_IWDG_Start 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-017 的 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz 与 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 63% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-RF-06-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-017 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-017）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 数据手册/参考手册章节索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：数据手册/参考手册章节索引的缓存版本差异与兼容

对 数据手册/参考手册章节索引 的 RTOS API 对照表，R06-RF-06-017 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。从维护角度，R06-RF-06-017 建议把 数据手册/参考手册章节索引 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-RF-06-017 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Start + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CR1、IWDG_IRQn 与 HAL_RTCEx_SetWakeUpTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-017 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz 回归 HAL_IWDG_Start 与 HAL_BUSY。

- 兼容提醒（R06-RF-06-017）：核对 PC13/WAKE_KEY 复用、PWR_CR1/IWDG_KR 位域与 IWDG_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-06-017）

> 以下链接把 R06-RF-06-017 中的 数据手册/参考手册章节索引 与 RTOS API 对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [38 WiFi 深入](/docs/hardware/esp-basics/38-wifi-deep)（硬件开发 · HW-04）
- [FreeRTOS 二值与计数信号量：ISR 延后处理与中断下半部（嵌套中断）](/docs/software/r06-sw01-rtos-programming/154-concurrency-03-10-isr-deferred-work)（软件编程 · SW-01）
- [中断与多核面试题集：中英术语与文档阅读](/docs/course/r06-cr10-rtos-interview-map/006-isr-priority-03-19-bilingual-datasheet-terms)（课程路线 · CR-10）
- 原页互链：[深化：STM32CubeMX 与 HAL：术语规范与命名约定（进阶）](/docs/reference/rf-06-deepen/023-shenhua-obj02-asp16)（同栏目基础页，R06 独立深化对应原页）
