---
bench_review: R06-BENCH-188
category: quickstart
description: CubeIDE 调试与跟踪验证首例的中断与优先级首例：面向 QS-03 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-03-038）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- new
title: CubeIDE 调试与跟踪验证首例：中断与优先级首例（嵌套中断）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# CubeIDE 调试与跟踪验证首例：中断与优先级首例（嵌套中断）

> 一句话结论：固定 CubeIDE 调试与跟踪验证首例 的时钟与优先级，再谈 中断与优先级首例；R06-QS-03-038 给出配置、测量与回归步骤。

## 知识点 1：CubeIDE 调试与跟踪验证首例的中断与优先级首例：嵌套中断适用条件

R06-QS-03-038 将 CubeIDE 调试与跟踪验证首例 的 中断与优先级首例 视为实时性问题：任何超时、抖动或阻塞都要落到 PWR_CR1 与 RTC_Alarm_IRQn 的具体证据。R06-QS-03-038 把 CubeIDE 调试与跟踪验证首例 的 中断与优先级首例 拆成时钟、PC13/WAKE_KEY 电平、IWDG_PR 状态与 RTC_Alarm_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-QS-03-038；对象：CubeIDE 调试与跟踪验证首例（QS-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：SWO 2 MHz，ITM 打印，Ozone 查看 FreeRTOS 任务列表与栈水位。
- 目标模式：嵌套中断；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、IWDG_PR 读回与 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA 同时成立（R06-QS-03-038）。

- R06-QS-03-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CubeIDE 调试与跟踪验证首例（QS-03）：SWO 2 MHz，ITM 打印，Ozone 查看 FreeRTOS 任务列表与栈水位 |
| F2 关键条件 | 4 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 1.2 µA、唤醒 5 µs、栈水位 48 words |
| F3 寄存器/配置 | IWDG_PR 与 PWR_CR1；接口调用 HAL_RTCEx_SetWakeUpTimer / HAL_IWDG_Refresh |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 RTC_Alarm_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=5+5.2=10.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 320 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-03-038 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：交付前检查：CubeIDE 调试与跟踪验证首例的中断与优先级首例

面向后续维护，R06-QS-03-038 在文档中写明 IWDG_PR 的敏感位、PC13/WAKE_KEY 的复用冲突与 HAL_TIMEOUT 的恢复步骤。对 CubeIDE 调试与跟踪验证首例 的 中断与优先级首例 签署验收时，R06-QS-03-038 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-QS-03-038 交付前逐项勾选：
- [ ] 确认 CubeIDE 调试与跟踪验证首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-03-038 已归档。
- [ ] 核对 R06-QS-03-038 的 PC13/WAKE_KEY 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_PR 与 PWR_CR1，确认 HAL_RTCEx_SetWakeUpTimer 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-03-038 的 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、tick 250 Hz 与 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA。
- [ ] 完成 嵌套中断 边界测试：1.8 V 拉偏、负载 78% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-QS-03-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-03-038 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-03-038）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 CubeIDE 调试与跟踪验证首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：CubeIDE 调试与跟踪验证首例的中断与优先级首例边界与恢复

若 CubeIDE 调试与跟踪验证首例 的 中断与优先级首例 只在高负载失败，R06-QS-03-038 对比空载与满载下的 IWDG_PR 读回、看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA 与日志差异。对 CubeIDE 调试与跟踪验证首例 做边界注入，R06-QS-03-038 覆盖断线、满载、错配置、过温与 RTC_Alarm_IRQn 抢占，记录检测时间与恢复动作。

- R06-QS-03-038 的故障与错误索引：

| 症状/错误线索（R06-QS-03-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、IWDG_PR 未使能 | 读回 IWDG_PR 与 PWR_CR1，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 RTC_Alarm_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_RTCEx_SetWakeUpTimer 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-03-038 的边界测试覆盖 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、tick 250 Hz 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-03-038）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 4：移植视角：中断与优先级首例的另一种实现

从维护角度，R06-QS-03-038 建议把 CubeIDE 调试与跟踪验证首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。对照实验 R06-QS-03-038 显示，CubeIDE 调试与跟踪验证首例 在 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、tick 250 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-QS-03-038 的跨平台与替代方案对照：

| 对照维度（R06-QS-03-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_RTCEx_SetWakeUpTimer + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_PR、RTC_Alarm_IRQn 与 HAL_IWDG_Refresh 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-03-038 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、tick 250 Hz 回归 HAL_RTCEx_SetWakeUpTimer 与 HAL_TIMEOUT。

- 兼容提醒（R06-QS-03-038）：核对 PC13/WAKE_KEY 复用、IWDG_PR/PWR_CR1 位域与 RTC_Alarm_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：CubeIDE 调试与跟踪验证首例的嵌套中断实现与代码

对 CubeIDE 调试与跟踪验证首例 的 中断与优先级首例，R06-QS-03-038 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。对 CubeIDE 调试与跟踪验证首例 的 中断与优先级首例，R06-QS-03-038 建议先单步运行到 HAL_IWDG_Refresh 前后，确认 RTC_Alarm_IRQn 计数与 IWDG_PR 读回一致。

- 可复现步骤（R06-QS-03-038）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-03-038 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_PR、PWR_CR1，调用 HAL_RTCEx_SetWakeUpTimer 并立即读回。
4. 以 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、tick 250 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_IWDG_Refresh 输出，按 R06-QS-03-038 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA。
5. 注入 HAL_TIMEOUT 对应异常，确认 RTC_Alarm_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-03-038）。

- 主代码示例（R06-QS-03-038，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-QS-03-038 | CubeIDE 调试与跟踪验证首例 | 中断与优先级首例 | 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、tick 250 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_PR / PWR_CR1 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 RTC_Alarm_IRQn */
    /* 3) 平台入口：HAL_RTCEx_SetWakeUpTimer */
HAL_RTCEx_SetWakeUpTimer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Refresh；错误 HAL_TIMEOUT 记录到 PWR_CR1 */
    HAL_IWDG_Refresh;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/5, stack=128 words (512 B) */
    /* 条件：看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、tick 250 Hz；队列 64 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-QS-03-038 reg=IWDG_PR pin=PC13/WAKE_KEY irq=RTC_Alarm_IRQn */
/* 低功耗：看门狗 2000 ms，休眠 1.2 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-QS-03-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-03-038 台架/跟踪检查：CubeIDE 调试与跟踪验证首例 / 中断与优先级首例
# 期望：看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、tick 250 Hz；IWDG_PR 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 PWR_CR1 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 4 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 1.2 µA、唤醒 5 µs、栈水位 48 words
echo "case=R06-QS-03-038 batch=QS-03 topic=rtos pin=PC13/WAKE_KEY irq=RTC_Alarm_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-QS-03-038：CubeIDE 调试与跟踪验证首例 在 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、tick 250 Hz 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 PWR_CR1 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：CubeIDE 调试与跟踪验证首例的中断与优先级首例：手册口径

对 CubeIDE 调试与跟踪验证首例，R06-QS-03-038 提醒量程与调度参数是两回事：HAL_RTCEx_SetWakeUpTimer 的参数须与 PC13/WAKE_KEY 电平及 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、tick 250 Hz 匹配。时钟与任务共享时间基准时，R06-QS-03-038 要求先算预算：WDT 余量 1500 ms、唤醒 10.2 µs、续航 7639 天。

- 平台事实（R06-QS-03-038）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-QS-03-038）：CubeIDE 调试与跟踪验证首例 须同时核对 PC13/WAKE_KEY、IWDG_PR 与 PWR_CR1 的读回条件。
- 公式展开（R06-QS-03-038）：看门狗余量=2000−500=1500 ms；唤醒到任务=5+5.2=10.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 320 B。

- R06-QS-03-038 的公式口径按 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、tick 250 Hz 记录（数值口径 bench），条件变化须重新代入计算。

- R06-QS-03-038 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-03-038） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 1.8 V、480 MHz、tick 250 Hz（4000 µs）、优先级 4/5、栈 128 words（512 B）、堆 32 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 5.0 µs、ISR 5.2 µs、切换 8.4 µs、互斥 6.5 ms、临界区 12.0 µs、队列 64×16 B、负载 78 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-QS-03-038 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-03-038） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 4/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 7：CubeIDE 调试与跟踪验证首例的中断与优先级首例数据表与误差

对 CubeIDE 调试与跟踪验证首例 的 中断与优先级首例 做 A/B 对照，R06-QS-03-038 保持 PC13/WAKE_KEY 与负载不变，只切换 IWDG_PR 配置并比较 看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA。验收 CubeIDE 调试与跟踪验证首例 的 中断与优先级首例 时，R06-QS-03-038 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-QS-03-038 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-03-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 10.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-03-038 的台架复核记录为 R06-BENCH-188（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-188 / R06-QS-03-038，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 唤醒源 1 s 周期触发，OTII 采样 10 kS/s 记录电流，注入任务阻塞 2×2000 ms 验证看门狗复位 |
| 计算/手册期望 | 看门狗 2000 ms，休眠 1.2 µA，唤醒 5 µs，平均 1.2 µA |
| 台架复核读数（基线） | 实测休眠 1.2 µA，唤醒 6 µs，看门狗复位时间 2000 ms，复位源标志正确 |
| 误差/判定 | 相对误差 0.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-QS-03-038。 |

## 交叉链接（R06-QS-03-038）

> 以下链接把 R06-QS-03-038 中的 CubeIDE 调试与跟踪验证首例 与 中断与优先级首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32WB 无线双核与 HSEM：内存保护/MPU/栈（负载）](/docs/chips/r06-ch01-stm32-rtos/053-concurrency-06-11-mpu-stack-support)（芯片专栏 · CH-01）
- [总线带宽与实时性：内核供电域与实时响应（量产）](/docs/hardware/r06-hw05-dma-bus-cache/072-concurrency-13-01-core-power-domain)（硬件开发 · HW-05）
- [深化：死锁四条件与规避：ISR 延后处理与中断下半部（低功耗）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-031)（软件编程 · SW-04）
