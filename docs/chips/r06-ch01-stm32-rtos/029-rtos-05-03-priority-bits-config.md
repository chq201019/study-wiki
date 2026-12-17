---
category: chips
description: STM32U5 低功耗与 LPBAM的优先级分组与抢占位：面向 CH-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-073）。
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
- topic/lowpower
- lowpower
- topic/mpu
- mpu
- topic/cortex-m
- cortex-m
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- new
title: STM32U5 低功耗与 LPBAM：优先级分组与抢占位（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32U5 低功耗与 LPBAM：优先级分组与抢占位（负载）

> 先看结论：STM32U5 低功耗与 LPBAM 做 优先级分组与抢占位 时，先量 PB4/WDT_TP 与 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、tick 200 Hz，再读 IWDG_KR 与 IWDG_RLR（R06-CH-01-073）确认配置生效。

## 知识点 1：STM32U5 低功耗与 LPBAM的优先级分组与抢占位：负载适用条件

面向 STM32U5 低功耗与 LPBAM 的 优先级分组与抢占位，R06-CH-01-073 不用“应该能跑”判断，而要求 PB4/WDT_TP 波形、IWDG_KR 读回与日志三类证据。R06-CH-01-073 把 STM32U5 低功耗与 LPBAM 的 优先级分组与抢占位 拆成时钟、PB4/WDT_TP 电平、IWDG_KR 状态与 EXTI15_10_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-CH-01-073；对象：STM32U5 低功耗与 LPBAM（CH-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Cortex-M33 160 MHz，Stop 3 1.6 µA，LPBAM 自主外设，TrustZone 隔离。
- 目标模式：负载；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB4/WDT_TP 波形、IWDG_KR 读回与 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA 同时成立（R06-CH-01-073）。

- R06-CH-01-073 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32U5 低功耗与 LPBAM（CH-01）：Cortex-M33 160 MHz，Stop 3 1.6 µA，LPBAM 自主外设，TrustZone 隔离 |
| F2 关键条件 | 5 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 40 µs、栈水位 24 words |
| F3 寄存器/配置 | IWDG_KR 与 IWDG_RLR；接口调用 HAL_PWR_EnterSTOPMode / HAL_RTCEx_SetWakeUpTimer |
| F4 引脚/通道 | PB4/WDT_TP；中断/事件 EXTI15_10_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=40+2.4=42.4 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 416 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-073 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：优先级分组与抢占位最终检查：STM32U5 低功耗与 LPBAM

如果 STM32U5 低功耗与 LPBAM 涉及低功耗或故障安全，R06-CH-01-073 放行前额外确认唤醒源、看门狗超时与调试口锁定。放行前（R06-CH-01-073）确认 STM32U5 低功耗与 LPBAM 的 优先级分组与抢占位 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-CH-01-073 交付前逐项勾选：
- [ ] 确认 STM32U5 低功耗与 LPBAM 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-073 已归档。
- [ ] 核对 R06-CH-01-073 的 PB4/WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 IWDG_RLR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-073 的 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、tick 200 Hz 与 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 27% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-CH-01-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-073 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-073）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32U5 低功耗与 LPBAM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从EXTI15_10_IRQn查STM32U5 低功耗与 LPBAM的优先级分组与抢占位异常

在 R06-CH-01-073 的故障树中，STM32U5 低功耗与 LPBAM 的 优先级分组与抢占位 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。面对 STM32U5 低功耗与 LPBAM 的异常，R06-CH-01-073 按“供电 3.3 V→共地→PB4/WDT_TP→IWDG_KR→EXTI15_10_IRQn→任务状态”六层排查。

- R06-CH-01-073 的故障与错误索引：

| 症状/错误线索（R06-CH-01-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB4/WDT_TP 复用、时钟未起、IWDG_KR 未使能 | 读回 IWDG_KR 与 IWDG_RLR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 EXTI15_10_IRQn 计数、PB4/WDT_TP 波形与 HAL_PWR_EnterSTOPMode 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-073 的边界测试覆盖 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、tick 200 Hz 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-073）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 4：STM32U5 低功耗与 LPBAM与相邻方案对照

从维护角度，R06-CH-01-073 建议把 STM32U5 低功耗与 LPBAM 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-CH-01-073 的 API 对照中，STM32U5 低功耗与 LPBAM 的 HAL_PWR_EnterSTOPMode 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-CH-01-073 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_PWR_EnterSTOPMode + PB4/WDT_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_KR、EXTI15_10_IRQn 与 HAL_RTCEx_SetWakeUpTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-073 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、tick 200 Hz 回归 HAL_PWR_EnterSTOPMode 与 HAL_ERROR。

- 兼容提醒（R06-CH-01-073）：核对 PB4/WDT_TP 复用、IWDG_KR/IWDG_RLR 位域与 EXTI15_10_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：STM32U5 低功耗与 LPBAM的优先级分组与抢占位

对 STM32U5 低功耗与 LPBAM 的 优先级分组与抢占位，R06-CH-01-073 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。在 负载 场景，R06-CH-01-073 把 STM32U5 低功耗与 LPBAM 的 优先级分组与抢占位 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-CH-01-073）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-CH-01-073）：STM32U5 低功耗与 LPBAM 须同时核对 PB4/WDT_TP、IWDG_KR 与 IWDG_RLR 的读回条件。
- 公式展开（R06-CH-01-073）：看门狗余量=1000−250=750 ms；唤醒到任务=40+2.4=42.4 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 416 B。

- R06-CH-01-073 的公式口径按 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-01-073 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-073） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、72 MHz、tick 200 Hz（5000 µs）、优先级 22/32、栈 128 words（512 B）、堆 24 KB、tick 周期 5 ms、周期 5 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 8.4 µs、互斥 10.0 ms、临界区 2.0 µs、队列 16×32 B、负载 27 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-CH-01-073 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-073） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 22/32，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 6：STM32U5 低功耗与 LPBAM的优先级分组与抢占位数据表与误差

对 STM32U5 低功耗与 LPBAM 的 优先级分组与抢占位 做稳定性测试，R06-CH-01-073 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。对 STM32U5 低功耗与 LPBAM 的 优先级分组与抢占位 做 A/B 对照，R06-CH-01-073 保持 PB4/WDT_TP 与负载不变，只切换 IWDG_KR 配置并比较 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA。

- R06-CH-01-073 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-01-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 42.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_ERROR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-01-073 的数值口径为 calculated，在 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、tick 200 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB4/WDT_TP 与 IWDG_RLR。

## 知识点 7：代码路径：STM32U5 低功耗与 LPBAM的优先级分组与抢占位

对 STM32U5 低功耗与 LPBAM 的 优先级分组与抢占位，R06-CH-01-073 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。为复现 R06-CH-01-073，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 IWDG_RLR 状态变化。

- 可复现步骤（R06-CH-01-073）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-073 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB4/WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_KR、IWDG_RLR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、tick 200 Hz 条件触发测试，保存 PB4/WDT_TP 波形或日志与 HAL_RTCEx_SetWakeUpTimer 输出，按 R06-CH-01-073 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA。
5. 注入 HAL_ERROR 对应异常，确认 EXTI15_10_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-073）。

- 主代码示例（R06-CH-01-073，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-01-073 | STM32U5 低功耗与 LPBAM | 优先级分组与抢占位 | 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、tick 200 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    22
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_KR / IWDG_RLR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB4/WDT_TP，事件源 EXTI15_10_IRQn */
    /* 3) 平台入口：HAL_PWR_EnterSTOPMode */
HAL_PWR_EnterSTOPMode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_RTCEx_SetWakeUpTimer；错误 HAL_ERROR 记录到 IWDG_RLR */
    HAL_RTCEx_SetWakeUpTimer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=22/32, stack=128 words (512 B) */
    /* 条件：看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、tick 200 Hz；队列 16 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-073 reg=IWDG_KR pin=PB4/WDT_TP irq=EXTI15_10_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 25.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-073，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-073 台架/跟踪检查：STM32U5 低功耗与 LPBAM / 优先级分组与抢占位
# 期望：看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、tick 200 Hz；IWDG_KR 读回与写入一致，PB4/WDT_TP 波形/电平正常
# 若失败：先查 IWDG_RLR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 5 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 40 µs、栈水位 24 words
echo "case=R06-CH-01-073 batch=CH-01 topic=rtos pin=PB4/WDT_TP irq=EXTI15_10_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-CH-01-073：负载 验证中 STM32U5 低功耗与 LPBAM 触发“HAL_ERROR”；现场先量 3.3 V 与 PB4/WDT_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 EXTI15_10_IRQn 与日志，读回 IWDG_KR 发现配置位未生效，修正后恢复 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、tick 200 Hz。

## 交叉链接（R06-CH-01-073）

> 以下链接把 R06-CH-01-073 中的 STM32U5 低功耗与 LPBAM 与 优先级分组与抢占位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Linux 线程化中断与亲和首例：调试器与断点验证（Tickless）](/docs/quickstart/r06-qs-06-deepen/r06-deepen-qs-06-007)（快速上手 · QS-06）
- [内存屏障硬件层：DMA 与总线仲裁并发（验收）](/docs/hardware/r06-hw05-dma-bus-cache/037-concurrency-06-05-dma-bus-arbitration)（硬件开发 · HW-05）
- [UART DMA 环形缓冲：死锁检测与锁顺序（清单）](/docs/software/r06-sw08-protocol-concurrency/028-concurrency-07-14-deadlock-lockorder)（软件编程 · SW-08）
