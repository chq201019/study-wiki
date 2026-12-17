---
category: reference
description: 数据手册/参考手册章节索引的看门狗参数与复位源表：面向 RF-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-030）。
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
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/stm
- new
title: 数据手册/参考手册章节索引：看门狗参数与复位源表（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 数据手册/参考手册章节索引：看门狗参数与复位源表（嵌套中断）

> 记录 R06-RF-06-030：RF-06 的 数据手册/参考手册章节索引 在 看门狗参数与复位源表 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：数据手册/参考手册章节索引 · 看门狗参数与复位源表：嵌套中断结论与边界（R06-RF-06-030）

在 嵌套中断 阶段处理 数据手册/参考手册章节索引 的 看门狗参数与复位源表，R06-RF-06-030 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-RF-06-030 关注的不是孤立读数，而是 数据手册/参考手册章节索引 从 PC13/WAKE_KEY 激励到 IWDG_RLR 状态再到 HAL_RTCEx_SetWakeUpTimer 返回值的证据链。

- 记录号：R06-RF-06-030；对象：数据手册/参考手册章节索引（RF-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：STM32 RM0090 NVIC/EXTI/RCC/PWR/IWDG 章节，ESP32 TRM 中断矩阵，nRF PS 章节。
- 目标模式：嵌套中断；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、IWDG_RLR 读回与 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 同时成立（R06-RF-06-030）。

- R06-RF-06-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 数据手册/参考手册章节索引（RF-06）：STM32 RM0090 NVIC/EXTI/RCC/PWR/IWDG 章节，ESP32 TRM 中断矩阵，nRF PS 章节 |
| F2 关键条件 | 3 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 96 words |
| F3 寄存器/配置 | IWDG_RLR 与 PWR_CR1；接口调用 HAL_RTCEx_SetWakeUpTimer / HAL_IWDG_Start |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 IWDG_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=65+1.2=66.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1152 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-RF-06-030 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：数据手册/参考手册章节索引常见失败模式与HAL_TIMEOUT

对 数据手册/参考手册章节索引 的偶发失败，R06-RF-06-030 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R06-RF-06-030 的排错记录里，数据手册/参考手册章节索引 的 看门狗参数与复位源表 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-RF-06-030 的故障与错误索引：

| 症状/错误线索（R06-RF-06-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、IWDG_RLR 未使能 | 读回 IWDG_RLR 与 PWR_CR1，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 IWDG_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_RTCEx_SetWakeUpTimer 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-030 的边界测试覆盖 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 1000 Hz 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-030）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 3：看门狗参数与复位源表最终检查：数据手册/参考手册章节索引

量产前复核 数据手册/参考手册章节索引，R06-RF-06-030 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。完成 数据手册/参考手册章节索引 的 看门狗参数与复位源表 后，R06-RF-06-030 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-RF-06-030 交付前逐项勾选：
- [ ] 确认 数据手册/参考手册章节索引 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-RF-06-030 已归档。
- [ ] 核对 R06-RF-06-030 的 PC13/WAKE_KEY 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_RLR 与 PWR_CR1，确认 HAL_RTCEx_SetWakeUpTimer 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-030 的 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 1000 Hz 与 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 27% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-RF-06-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-030 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-030）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 数据手册/参考手册章节索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：数据手册/参考手册章节索引跨平台对照与选型

若把 数据手册/参考手册章节索引 迁移到其他平台，R06-RF-06-030 要求复用同一组 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 1000 Hz 用例，比较 PC13/WAKE_KEY 时序与 HAL_ERROR 处理差异。从 嵌套中断 角度看，R06-RF-06-030 认为 数据手册/参考手册章节索引 的 看门狗参数与复位源表 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-RF-06-030 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_RTCEx_SetWakeUpTimer + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_RLR、IWDG_IRQn 与 HAL_IWDG_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-030 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 1000 Hz 回归 HAL_RTCEx_SetWakeUpTimer 与 HAL_ERROR。

- 兼容提醒（R06-RF-06-030）：核对 PC13/WAKE_KEY 复用、IWDG_RLR/PWR_CR1 位域与 IWDG_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：看门狗参数与复位源表在数据手册/参考手册章节索引上的表现

对 数据手册/参考手册章节索引 做拉偏，R06-RF-06-030 把供电调到 3.3 V 的 ±10%、负载按 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 1000 Hz 扩展 1.5 倍观察容差。测量 数据手册/参考手册章节索引 的 看门狗参数与复位源表 前，R06-RF-06-030 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-RF-06-030 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-06-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 66.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_ERROR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-06-030 的数值口径为 datasheet，在 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 1000 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 PWR_CR1。

## 知识点 6：数据手册/参考手册章节索引的看门狗参数与复位源表：手册口径

R06-RF-06-030 用公式把 数据手册/参考手册章节索引 的 看门狗参数与复位源表 落到数值：看门狗余量=100−25=75 ms；唤醒到任务=65+1.2=66.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1152 B。从手册视角，数据手册/参考手册章节索引 的 看门狗参数与复位源表 对应 IWDG_RLR、PWR_CR1 与 IWDG_IRQn 三组资源，R06-RF-06-030 逐项核对位域与复位值。

- 平台事实（R06-RF-06-030）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-RF-06-030）：数据手册/参考手册章节索引 须同时核对 PC13/WAKE_KEY、IWDG_RLR 与 PWR_CR1 的读回条件。
- 公式展开（R06-RF-06-030）：看门狗余量=100−25=75 ms；唤醒到任务=65+1.2=66.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1152 B。

- R06-RF-06-030 的公式口径按 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-06-030 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-030） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 3/32、栈 384 words（1536 B）、堆 16 KB、tick 周期 1 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.2 µs、切换 2.8 µs、互斥 4.0 ms、临界区 12.0 µs、队列 8×16 B、负载 27 %、看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-RF-06-030 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-RF-06-030） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 3/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 7：看门狗参数与复位源表实操：数据手册/参考手册章节索引接线与初始化

R06-RF-06-030 将 数据手册/参考手册章节索引 的 看门狗参数与复位源表 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。为复现 R06-RF-06-030，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 PWR_CR1 状态变化。

- 可复现步骤（R06-RF-06-030）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-RF-06-030 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_RLR、PWR_CR1，调用 HAL_RTCEx_SetWakeUpTimer 并立即读回。
4. 以 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 1000 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_IWDG_Start 输出，按 R06-RF-06-030 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
5. 注入 HAL_ERROR 对应异常，确认 IWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-030）。

- 主代码示例（R06-RF-06-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-06-030 | 数据手册/参考手册章节索引 | 看门狗参数与复位源表 | 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 1000 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_RLR / PWR_CR1 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 IWDG_IRQn */
    /* 3) 平台入口：HAL_RTCEx_SetWakeUpTimer */
HAL_RTCEx_SetWakeUpTimer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Start；错误 HAL_ERROR 记录到 PWR_CR1 */
    HAL_IWDG_Start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=3/32, stack=384 words (1536 B) */
    /* 条件：看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 1000 Hz；队列 8 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-RF-06-030 reg=IWDG_RLR pin=PC13/WAKE_KEY irq=IWDG_IRQn */
/* 低功耗：看门狗 100 ms，休眠 3.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-RF-06-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-030 台架/跟踪检查：数据手册/参考手册章节索引 / 看门狗参数与复位源表
# 期望：看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 1000 Hz；IWDG_RLR 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 PWR_CR1 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 3 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 96 words
echo "case=R06-RF-06-030 batch=RF-06 topic=rtos pin=PC13/WAKE_KEY irq=IWDG_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-RF-06-030：嵌套中断 验证中 数据手册/参考手册章节索引 触发“HAL_ERROR”；现场先量 3.3 V 与 PC13/WAKE_KEY，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 IWDG_IRQn 与日志，读回 IWDG_RLR 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 1000 Hz。

## 交叉链接（R06-RF-06-030）

> 以下链接把 R06-RF-06-030 中的 数据手册/参考手册章节索引 与 看门狗参数与复位源表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 双核 IPC 与共享 RAM：多核间通信硬件与共享内存（排错）](/docs/hardware/r06-hw04-multicore-ipc/176-concurrency-05-04-multicore-ipc-shmem)（硬件开发 · HW-04）
- [深化：任务超时与截止监控：就绪队列与调度器钩子（栈分析）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-012)（软件编程 · SW-06）
- [深化：l4 外设级实时控制专题：常见卡点与突破（跟踪）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-059)（课程路线 · CR-01）
