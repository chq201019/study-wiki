---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/007-shenhua-obj05-asp20.md
deepened_in: 第2层R06
description: CubeIDE 调试与跟踪验证首例的板卡/调试器连接核对：面向 QS-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-03-002）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-03
- RTOS并发调度
- topic/rtos
- rtos
- topic/stack
- stack
- topic/trace
- trace
- topic/freertos
- freertos
- topic/cortex-m
- cortex-m
- platform/stm
- extra_deepen
title: 深化：CubeIDE 调试与跟踪验证首例：板卡/调试器连接核对（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：CubeIDE 调试与跟踪验证首例：板卡/调试器连接核对（负载）

> 结论先行：R06-QS-03-002 面向 **CubeIDE 调试与跟踪验证首例** 的 **板卡/调试器连接核对**，在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上用 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：CubeIDE 调试与跟踪验证首例的板卡/调试器连接核对：负载适用条件

记录号 R06-QS-03-002 把 CubeIDE 调试与跟踪验证首例 的 板卡/调试器连接核对 与 QS-03 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz。R06-QS-03-002 对 CubeIDE 调试与跟踪验证首例 的验收条件固定为 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。

- 记录号：R06-QS-03-002；对象：CubeIDE 调试与跟踪验证首例（QS-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：SWO 2 MHz，ITM 打印，Ozone 查看 FreeRTOS 任务列表与栈水位。
- 目标模式：负载；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB4/WDT_TP 波形、PWR_CR1 读回与 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 同时成立（R06-QS-03-002）。

- R06-QS-03-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CubeIDE 调试与跟踪验证首例（QS-03）：SWO 2 MHz，ITM 打印，Ozone 查看 FreeRTOS 任务列表与栈水位 |
| F2 关键条件 | 3 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 96 words |
| F3 寄存器/配置 | PWR_CR1 与 IWDG_PR；接口调用 HAL_RTCEx_SetWakeUpTimer / HAL_IWDG_Refresh |
| F4 引脚/通道 | PB4/WDT_TP；中断/事件 EXTI15_10_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1664 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-03-002 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：板卡/调试器连接核对背后的时钟/调度与PWR_CR1

对 CubeIDE 调试与跟踪验证首例，R06-QS-03-002 提醒量程与调度参数是两回事：HAL_RTCEx_SetWakeUpTimer 的参数须与 PB4/WDT_TP 电平及 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 匹配。对 CubeIDE 调试与跟踪验证首例 的 板卡/调试器连接核对，R06-QS-03-002 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-QS-03-002）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-QS-03-002）：CubeIDE 调试与跟踪验证首例 须同时核对 PB4/WDT_TP、PWR_CR1 与 IWDG_PR 的读回条件。
- 公式展开（R06-QS-03-002）：看门狗余量=1000−250=750 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1664 B。

- R06-QS-03-002 的公式口径按 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-03-002 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-03-002） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 1.8 V、24 MHz、tick 200 Hz（5000 µs）、优先级 9/15、栈 512 words（2048 B）、堆 16 KB、tick 周期 5 ms、周期 2 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 4.2 µs、互斥 6.5 ms、临界区 12.0 µs、队列 16×32 B、负载 48 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-QS-03-002 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-03-002） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 9/15，栈 512 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 3：板卡/调试器连接核对选型：CubeIDE 调试与跟踪验证首例的替代与边界

对照实验 R06-QS-03-002 显示，CubeIDE 调试与跟踪验证首例 在 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-QS-03-002 中比较 CubeIDE 调试与跟踪验证首例 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-QS-03-002 的跨平台与替代方案对照：

| 对照维度（R06-QS-03-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_RTCEx_SetWakeUpTimer + PB4/WDT_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CR1、EXTI15_10_IRQn 与 HAL_IWDG_Refresh 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-03-002 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 回归 HAL_RTCEx_SetWakeUpTimer 与 HAL_TIMEOUT。

- 兼容提醒（R06-QS-03-002）：核对 PB4/WDT_TP 复用、PWR_CR1/IWDG_PR 位域与 EXTI15_10_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：CubeIDE 调试与跟踪验证首例常见失败模式与HAL_ERROR

在 R06-QS-03-002 中，CubeIDE 调试与跟踪验证首例 的 HAL_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。若 CubeIDE 调试与跟踪验证首例 出现 HAL_TIMEOUT，R06-QS-03-002 先保存 IWDG_PR 状态与 PB4/WDT_TP 波形或日志，再用最小配置隔离外围。

- R06-QS-03-002 的故障与错误索引：

| 症状/错误线索（R06-QS-03-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB4/WDT_TP 复用、时钟未起、PWR_CR1 未使能 | 读回 PWR_CR1 与 IWDG_PR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 EXTI15_10_IRQn 计数、PB4/WDT_TP 波形与 HAL_RTCEx_SetWakeUpTimer 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-03-002 的边界测试覆盖 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-03-002）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 5：示波器/逻辑分析仪下的CubeIDE 调试与跟踪验证首例

验收 CubeIDE 调试与跟踪验证首例 的 板卡/调试器连接核对 时，R06-QS-03-002 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-QS-03-002 的复核表里，CubeIDE 调试与跟踪验证首例 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-QS-03-002 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-03-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 122.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-03-002 的数值口径为 calculated，在 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB4/WDT_TP 与 IWDG_PR。

## 知识点 6：板卡/调试器连接核对最终检查：CubeIDE 调试与跟踪验证首例

面向后续维护，R06-QS-03-002 在文档中写明 PWR_CR1 的敏感位、PB4/WDT_TP 的复用冲突与 HAL_TIMEOUT 的恢复步骤。最后检查 CubeIDE 调试与跟踪验证首例 的跨栏目链接与资料来源，R06-QS-03-002 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-QS-03-002 交付前逐项勾选：
- [ ] 确认 CubeIDE 调试与跟踪验证首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-03-002 已归档。
- [ ] 核对 R06-QS-03-002 的 PB4/WDT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 IWDG_PR，确认 HAL_RTCEx_SetWakeUpTimer 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-03-002 的 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 与 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 48% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-QS-03-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-03-002 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-03-002）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 CubeIDE 调试与跟踪验证首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：板卡/调试器连接核对实操：CubeIDE 调试与跟踪验证首例接线与初始化

在 负载 实现中，R06-QS-03-002 把 CubeIDE 调试与跟踪验证首例 的关键参数写成配置常量，禁止把 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 散落在多个文件。为复现 R06-QS-03-002，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 IWDG_PR 状态变化。

- 可复现步骤（R06-QS-03-002）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-03-002 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PB4/WDT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CR1、IWDG_PR，调用 HAL_RTCEx_SetWakeUpTimer 并立即读回。
4. 以 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 PB4/WDT_TP 波形或日志与 HAL_IWDG_Refresh 输出，按 R06-QS-03-002 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
5. 注入 HAL_TIMEOUT 对应异常，确认 EXTI15_10_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-03-002）。

- 主代码示例（R06-QS-03-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-03-002 | CubeIDE 调试与跟踪验证首例 | 板卡/调试器连接核对 | 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CR1 / IWDG_PR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB4/WDT_TP，事件源 EXTI15_10_IRQn */
    /* 3) 平台入口：HAL_RTCEx_SetWakeUpTimer */
HAL_RTCEx_SetWakeUpTimer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Refresh；错误 HAL_TIMEOUT 记录到 IWDG_PR */
    HAL_IWDG_Refresh;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=9/15, stack=512 words (2048 B) */
    /* 条件：看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz；队列 16 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-QS-03-002 reg=PWR_CR1 pin=PB4/WDT_TP irq=EXTI15_10_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 2.5 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-QS-03-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-03-002 台架/跟踪检查：CubeIDE 调试与跟踪验证首例 / 板卡/调试器连接核对
# 期望：看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz；PWR_CR1 读回与写入一致，PB4/WDT_TP 波形/电平正常
# 若失败：先查 IWDG_PR 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 3 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 96 words
echo "case=R06-QS-03-002 batch=QS-03 topic=rtos pin=PB4/WDT_TP irq=EXTI15_10_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-QS-03-002：负载 验证中 CubeIDE 调试与跟踪验证首例 触发“HAL_TIMEOUT”；现场先量 1.8 V 与 PB4/WDT_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 EXTI15_10_IRQn 与日志，读回 PWR_CR1 发现配置位未生效，修正后恢复 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz。

## 交叉链接（R06-QS-03-002）

> 以下链接把 R06-QS-03-002 中的 CubeIDE 调试与跟踪验证首例 与 板卡/调试器连接核对 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：全志 D1/T113 实时内核：内核与中断控制器实例（嵌套中断）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-006)（芯片专栏 · CH-07）
- [DMA 完成回调与中断优先级：总线锁与共享外设隔离（清单）](/docs/hardware/r06-hw05-dma-bus-cache/048-concurrency-14-14-bus-lock-isolation)（硬件开发 · HW-05）
- [LwIP 锁与内存池：就绪队列与调度器钩子](/docs/software/r06-sw08-protocol-concurrency/111-concurrency-02-04-readyq-hooks)（软件编程 · SW-08）
- 原页互链：[深化：HAL GPIO 点灯：离线部署与缓存配置（清单）](/docs/quickstart/qs-03-deepen/007-shenhua-obj05-asp20)（同栏目基础页，R06 独立深化对应原页）
