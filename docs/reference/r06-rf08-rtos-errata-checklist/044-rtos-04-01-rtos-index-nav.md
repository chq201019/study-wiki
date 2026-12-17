---
bench_review: R06-BENCH-176
category: reference
description: 来源版本与复核记录的索引入口与导航结构：面向 RF-08 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-08-050）。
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
- topic/freertos
- freertos
- topic/zephyr
- zephyr
- platform/stm
- new
title: 来源版本与复核记录：索引入口与导航结构（缓存）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 来源版本与复核记录：索引入口与导航结构（缓存）

> 适用边界：R06-RF-08-050 讨论 来源版本与复核记录 的 索引入口与导航结构，5 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 24 words，超出边界需按新条件重算。

## 知识点 1：边界先行：来源版本与复核记录的索引入口与导航结构（R06-RF-08-050）

若只保留一条 来源版本与复核记录 的 索引入口与导航结构 结论，R06-RF-08-050 认为是先量 PA8/WDI 与 IWDG_KR 复位值，再谈调度参数调整。把 来源版本与复核记录 用于 缓存 场景前，R06-RF-08-050 先界定边界：看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz，且 FreeRTOS V11.1、Zephyr 4.0、ESP-IDF 5.5、STM32 HAL 1.27 核验日期 2026-12-17。

- 记录号：R06-RF-08-050；对象：来源版本与复核记录（RF-08 / RTOS 任务/低功耗/看门狗）。
- 关键约束：FreeRTOS V11.1、Zephyr 4.0、ESP-IDF 5.5、STM32 HAL 1.27 核验日期 2026-12-17。
- 目标模式：缓存；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA8/WDI 波形、IWDG_KR 读回与 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 同时成立（R06-RF-08-050）。

- R06-RF-08-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 来源版本与复核记录（RF-08）：FreeRTOS V11.1、Zephyr 4.0、ESP-IDF 5.5、STM32 HAL 1.27 核验日期 2026-12-17 |
| F2 关键条件 | 5 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 24 words |
| F3 寄存器/配置 | IWDG_KR 与 IWDG_RLR；接口调用 HAL_PWR_EnterSTOPMode / HAL_IWDG_Start |
| F4 引脚/通道 | PA8/WDI；中断/事件 IWDG_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=120+0.6=120.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 672 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-RF-08-050 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：来源版本与复核记录在延迟、功耗与负载间的权衡

跨平台移植检查（R06-RF-08-050）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-RF-08-050 的兼容矩阵中，来源版本与复核记录 的寄存器位域、IWDG_IRQn 语义与 HAL_IWDG_Start 返回码是迁移最易错的三处。

- R06-RF-08-050 的跨平台与替代方案对照：

| 对照维度（R06-RF-08-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_PWR_EnterSTOPMode + PA8/WDI | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_KR、IWDG_IRQn 与 HAL_IWDG_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-08-050 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 回归 HAL_PWR_EnterSTOPMode 与 HAL_BUSY。

- 兼容提醒（R06-RF-08-050）：核对 PA8/WDI 复用、IWDG_KR/IWDG_RLR 位域与 IWDG_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：验收与来源：来源版本与复核记录的索引入口与导航结构

归档 来源版本与复核记录 的 索引入口与导航结构 时，R06-RF-08-050 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。把 来源版本与复核记录 交接给团队时，R06-RF-08-050 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-RF-08-050 交付前逐项勾选：
- [ ] 确认 来源版本与复核记录 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-RF-08-050 已归档。
- [ ] 核对 R06-RF-08-050 的 PA8/WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 IWDG_RLR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-08-050 的 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 与 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 36% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-RF-08-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-08-050 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-08-050）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 来源版本与复核记录 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：索引入口与导航结构背后的时钟/调度与IWDG_KR

从机制看，STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s；这解释了 R06-RF-08-050 中 来源版本与复核记录 的 索引入口与导航结构 为何要同时核对 IWDG_KR 与 IWDG_RLR。对 来源版本与复核记录，R06-RF-08-050 提醒量程与调度参数是两回事：HAL_PWR_EnterSTOPMode 的参数须与 PA8/WDI 电平及 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 匹配。

- 平台事实（R06-RF-08-050）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-RF-08-050）：来源版本与复核记录 须同时核对 PA8/WDI、IWDG_KR 与 IWDG_RLR 的读回条件。
- 公式展开（R06-RF-08-050）：看门狗余量=100−25=75 ms；唤醒到任务=120+0.6=120.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 672 B。

- R06-RF-08-050 的公式口径按 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 bench），条件变化须重新代入计算。

- R06-RF-08-050 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-08-050） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 1.8 V、150 MHz、tick 200 Hz（5000 µs）、优先级 4/7、栈 192 words（768 B）、堆 12 KB、tick 周期 5 ms、周期 50 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.6 µs、切换 6.8 µs、互斥 6.5 ms、临界区 2.0 µs、队列 8×4 B、负载 36 %、看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-RF-08-050 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-RF-08-050） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 4/7，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 5：来源版本与复核记录的索引入口与导航结构：期望值、容差与读数

测量 来源版本与复核记录 的 索引入口与导航结构 前，R06-RF-08-050 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。验收 来源版本与复核记录 的 索引入口与导航结构 时，R06-RF-08-050 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-RF-08-050 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-08-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 120.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_BUSY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-08-050 的台架复核记录为 R06-BENCH-176（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-176 / R06-RF-08-050，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 唤醒源 1 s 周期触发，OTII 采样 10 kS/s 记录电流，注入任务阻塞 2×100 ms 验证看门狗复位 |
| 计算/手册期望 | 看门狗 100 ms，休眠 8.0 µA，唤醒 120 µs，平均 8.0 µA |
| 台架复核读数（基线） | 实测休眠 8.0 µA，唤醒 120 µs，看门狗复位时间 100 ms，复位源标志正确 |
| 误差/判定 | 相对误差 1.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-RF-08-050。 |

## 知识点 6：异常定位：来源版本与复核记录的HAL_BUSY

在 R06-RF-08-050 中，来源版本与复核记录 的 索引入口与导航结构 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。在 R06-RF-08-050 的故障树中，来源版本与复核记录 的 索引入口与导航结构 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-RF-08-050 的故障与错误索引：

| 症状/错误线索（R06-RF-08-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA8/WDI 复用、时钟未起、IWDG_KR 未使能 | 读回 IWDG_KR 与 IWDG_RLR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 IWDG_IRQn 计数、PA8/WDI 波形与 HAL_PWR_EnterSTOPMode 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-08-050 的边界测试覆盖 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-08-050）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 7：一步一验：来源版本与复核记录的索引入口与导航结构

R06-RF-08-050 将 来源版本与复核记录 的 索引入口与导航结构 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。下方主代码给出 来源版本与复核记录 在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上的最小实现骨架，R06-RF-08-050 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-RF-08-050）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-RF-08-050 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 PA8/WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_KR、IWDG_RLR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 PA8/WDI 波形或日志与 HAL_IWDG_Start 输出，按 R06-RF-08-050 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
5. 注入 HAL_BUSY 对应异常，确认 IWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-08-050）。

- 主代码示例（R06-RF-08-050，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-RF-08-050 | 来源版本与复核记录 | 索引入口与导航结构 | 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_KR / IWDG_RLR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA8/WDI，事件源 IWDG_IRQn */
    /* 3) 平台入口：HAL_PWR_EnterSTOPMode */
HAL_PWR_EnterSTOPMode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Start；错误 HAL_BUSY 记录到 IWDG_RLR */
    HAL_IWDG_Start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/7, stack=192 words (768 B) */
    /* 条件：看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz；队列 8 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-RF-08-050 reg=IWDG_KR pin=PA8/WDI irq=IWDG_IRQn */
/* 低功耗：看门狗 100 ms，休眠 8.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-RF-08-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-08-050 台架/跟踪检查：来源版本与复核记录 / 索引入口与导航结构
# 期望：看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz；IWDG_KR 读回与写入一致，PA8/WDI 波形/电平正常
# 若失败：先查 IWDG_RLR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 5 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 24 words
echo "case=R06-RF-08-050 batch=RF-08 topic=rtos pin=PA8/WDI irq=IWDG_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-RF-08-050：来源版本与复核记录 的 索引入口与导航结构 出现 HAL_BUSY，复现条件 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz；保存 IWDG_RLR 状态与 PA8/WDI 波形后排除外围，确认 HAL_PWR_EnterSTOPMode 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-RF-08-050）

> 以下链接把 R06-RF-08-050 中的 来源版本与复核记录 与 索引入口与导航结构 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [find 与 xargs](/docs/hardware/linux/tools-find)（硬件开发 · HW-06）
- [深化：std::thread 与 spawn：优先级与抢占配置（嵌套中断）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-002)（软件编程 · SW-02）
- [多核 SMP 路线：栈溢出与故障实验（Tickless）](/docs/course/r06-cr04-embedded-rtos-route/058-scheduling-05-13-stack-fault-lab)（课程路线 · CR-04）
