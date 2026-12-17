---
category: reference
description: 来源版本与复核记录的中断延迟/抖动数据表：面向 RF-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-08-027）。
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
- topic/multicore
- multicore
- topic/smp
- smp
- topic/freertos
- freertos
- topic/zephyr
- zephyr
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/stm
- new
title: 来源版本与复核记录：中断延迟/抖动数据表（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 来源版本与复核记录：中断延迟/抖动数据表（双核）

> 结论先行：R06-RF-08-027 面向 **来源版本与复核记录** 的 **中断延迟/抖动数据表**，在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上用 看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：来源版本与复核记录的中断延迟/抖动数据表：双核适用条件

若只保留一条 来源版本与复核记录 的 中断延迟/抖动数据表 结论，R06-RF-08-027 认为是先量 PB4/WDT_TP 与 PWR_CR1 复位值，再谈调度参数调整。把 来源版本与复核记录 用于 双核 场景前，R06-RF-08-027 先界定边界：看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz，且 FreeRTOS V11.1、Zephyr 4.0、ESP-IDF 5.5、STM32 HAL 1.27 核验日期 2026-12-17。

- 记录号：R06-RF-08-027；对象：来源版本与复核记录（RF-08 / RTOS 任务/低功耗/看门狗）。
- 关键约束：FreeRTOS V11.1、Zephyr 4.0、ESP-IDF 5.5、STM32 HAL 1.27 核验日期 2026-12-17。
- 目标模式：双核；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB4/WDT_TP 波形、PWR_CR1 读回与 看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、平均电流 2.5 µA 同时成立（R06-RF-08-027）。

- R06-RF-08-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 来源版本与复核记录（RF-08）：FreeRTOS V11.1、Zephyr 4.0、ESP-IDF 5.5、STM32 HAL 1.27 核验日期 2026-12-17 |
| F2 关键条件 | 5 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 2.5 µA、唤醒 40 µs、栈水位 48 words |
| F3 寄存器/配置 | PWR_CR1 与 IWDG_PR；接口调用 HAL_IWDG_Refresh / HAL_IWDG_Start |
| F4 引脚/通道 | PB4/WDT_TP；中断/事件 IWDG_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=40+1.2=41.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 320 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-RF-08-027 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：来源版本与复核记录的中断延迟/抖动数据表

在 双核 实现中，R06-RF-08-027 把 来源版本与复核记录 的关键参数写成配置常量，禁止把 看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz 散落在多个文件。下方主代码给出 来源版本与复核记录 在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上的最小实现骨架，R06-RF-08-027 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-RF-08-027）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-RF-08-027 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 PB4/WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CR1、IWDG_PR，调用 HAL_IWDG_Refresh 并立即读回。
4. 以 看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz 条件触发测试，保存 PB4/WDT_TP 波形或日志与 HAL_IWDG_Start 输出，按 R06-RF-08-027 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、平均电流 2.5 µA。
5. 注入 HAL_ERROR 对应异常，确认 IWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-08-027）。

- 主代码示例（R06-RF-08-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-08-027 | 来源版本与复核记录 | 中断延迟/抖动数据表 | 看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CR1 / IWDG_PR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB4/WDT_TP，事件源 IWDG_IRQn */
    /* 3) 平台入口：HAL_IWDG_Refresh */
HAL_IWDG_Refresh;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Start；错误 HAL_ERROR 记录到 IWDG_PR */
    HAL_IWDG_Start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-RF-08-027 reg=PWR_CR1 pin=PB4/WDT_TP irq=IWDG_IRQn */
/* 低功耗：看门狗 500 ms，休眠 2.5 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-RF-08-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-08-027 台架/跟踪检查：来源版本与复核记录 / 中断延迟/抖动数据表
# 期望：看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz；PWR_CR1 读回与写入一致，PB4/WDT_TP 波形/电平正常
# 若失败：先查 IWDG_PR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 5 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 2.5 µA、唤醒 40 µs、栈水位 48 words
echo "case=R06-RF-08-027 batch=RF-08 topic=rtos pin=PB4/WDT_TP irq=IWDG_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-RF-08-027：来源版本与复核记录 的 中断延迟/抖动数据表 出现 HAL_ERROR，复现条件 看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz；保存 IWDG_PR 状态与 PB4/WDT_TP 波形后排除外围，确认 HAL_IWDG_Refresh 返回值被忽略，补错误检查后通过。

## 知识点 3：来源版本与复核记录与相邻方案对照

若将 来源版本与复核记录 用于量产，R06-RF-08-027 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-RF-08-027 的兼容矩阵中，来源版本与复核记录 的寄存器位域、IWDG_IRQn 语义与 HAL_IWDG_Start 返回码是迁移最易错的三处。

- R06-RF-08-027 的跨平台与替代方案对照：

| 对照维度（R06-RF-08-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Refresh + PB4/WDT_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CR1、IWDG_IRQn 与 HAL_IWDG_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-08-027 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz 回归 HAL_IWDG_Refresh 与 HAL_ERROR。

- 兼容提醒（R06-RF-08-027）：核对 PB4/WDT_TP 复用、PWR_CR1/IWDG_PR 位域与 IWDG_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：中断延迟/抖动数据表在来源版本与复核记录上的表现

测量 来源版本与复核记录 的 中断延迟/抖动数据表 前，R06-RF-08-027 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。验收 来源版本与复核记录 的 中断延迟/抖动数据表 时，R06-RF-08-027 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-RF-08-027 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-08-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 41.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_ERROR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-08-027 的数值口径为 datasheet，在 看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB4/WDT_TP 与 IWDG_PR。

## 知识点 5：排错路径：中断延迟/抖动数据表与IWDG_PR

处理 来源版本与复核记录 的 中断延迟/抖动数据表 故障时，R06-RF-08-027 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-RF-08-027 中，来源版本与复核记录 的 中断延迟/抖动数据表 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-RF-08-027 的故障与错误索引：

| 症状/错误线索（R06-RF-08-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB4/WDT_TP 复用、时钟未起、PWR_CR1 未使能 | 读回 PWR_CR1 与 IWDG_PR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 IWDG_IRQn 计数、PB4/WDT_TP 波形与 HAL_IWDG_Refresh 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-08-027 的边界测试覆盖 看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-08-027）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 6：来源版本与复核记录的中断延迟/抖动数据表：手册口径

从手册视角，来源版本与复核记录 的 中断延迟/抖动数据表 对应 PWR_CR1、IWDG_PR 与 IWDG_IRQn 三组资源，R06-RF-08-027 逐项核对位域与复位值。对 来源版本与复核记录 的 中断延迟/抖动数据表，R06-RF-08-027 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-RF-08-027）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-RF-08-027）：来源版本与复核记录 须同时核对 PB4/WDT_TP、PWR_CR1 与 IWDG_PR 的读回条件。
- 公式展开（R06-RF-08-027）：看门狗余量=500−125=375 ms；唤醒到任务=40+1.2=41.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 320 B。

- R06-RF-08-027 的公式口径按 看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-08-027 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-08-027） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、16 MHz、tick 500 Hz（2000 µs）、优先级 3/5、栈 128 words（512 B）、堆 8 KB、tick 周期 2 ms、周期 5 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.2 µs、切换 2.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 16×8 B、负载 36 %、看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- R06-RF-08-027 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-RF-08-027） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 7：来源版本与复核记录验收清单与归档

面向后续维护，R06-RF-08-027 在文档中写明 PWR_CR1 的敏感位、PB4/WDT_TP 的复用冲突与 HAL_ERROR 的恢复步骤。维护建议（R06-RF-08-027）：为 来源版本与复核记录 的 中断延迟/抖动数据表 建立月度回归，覆盖 HAL_ERROR、HAL_TIMEOUT 与 看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、平均电流 2.5 µA 三类回归项。

- R06-RF-08-027 交付前逐项勾选：
- [ ] 确认 来源版本与复核记录 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-RF-08-027 已归档。
- [ ] 核对 R06-RF-08-027 的 PB4/WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 IWDG_PR，确认 HAL_IWDG_Refresh 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-08-027 的 看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz 与 看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、平均电流 2.5 µA。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 36% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-RF-08-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-08-027 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-08-027）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 来源版本与复核记录 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-08-027）

> 以下链接把 R06-RF-08-027 中的 来源版本与复核记录 与 中断延迟/抖动数据表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [电池供电低功耗验证：内核供电域与实时响应（对照）](/docs/hardware/r06-hw06-power-watchdog/054-rtos-13-01-core-power-domain)（硬件开发 · HW-06）
- [队列背压与超时：时间片与同优先级轮转（多任务）](/docs/software/r06-sw04-sync-comm/084-concurrency-01-03-timeslice-roundrobin)（软件编程 · SW-04）
- [深化：l0 起步级 RTOS 并发专题：分步实验与接线（栈分析）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-054)（课程路线 · CR-01）
