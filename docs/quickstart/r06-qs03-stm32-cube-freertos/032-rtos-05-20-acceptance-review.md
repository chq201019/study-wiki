---
category: quickstart
description: CubeIDE 调试与跟踪验证首例的验收自测与复盘：面向 QS-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-03-047）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- new
title: CubeIDE 调试与跟踪验证首例：验收自测与复盘（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CubeIDE 调试与跟踪验证首例：验收自测与复盘（优先级）

> 本页要点（R06-QS-03-047）：CubeIDE 调试与跟踪验证首例 在 优先级 模式下执行 验收自测与复盘，核心判据是 看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA，所有读数绑定 calculated 口径。

## 知识点 1：验收自测与复盘落点：CubeIDE 调试与跟踪验证首例判定口径

R06-QS-03-047 关注的不是孤立读数，而是 CubeIDE 调试与跟踪验证首例 从 PC13/WAKE_KEY 激励到 IWDG_KR 状态再到 HAL_IWDG_Refresh 返回值的证据链。若只保留一条 CubeIDE 调试与跟踪验证首例 的 验收自测与复盘 结论，R06-QS-03-047 认为是先量 PC13/WAKE_KEY 与 IWDG_KR 复位值，再谈调度参数调整。

- 记录号：R06-QS-03-047；对象：CubeIDE 调试与跟踪验证首例（QS-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：SWO 2 MHz，ITM 打印，Ozone 查看 FreeRTOS 任务列表与栈水位。
- 目标模式：优先级；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、IWDG_KR 读回与 看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA 同时成立（R06-QS-03-047）。

- R06-QS-03-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CubeIDE 调试与跟踪验证首例（QS-03）：SWO 2 MHz，ITM 打印，Ozone 查看 FreeRTOS 任务列表与栈水位 |
| F2 关键条件 | 4 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 5.0 µA、唤醒 5 µs、栈水位 24 words |
| F3 寄存器/配置 | IWDG_KR 与 IWDG_PR；接口调用 HAL_IWDG_Refresh / HAL_RTCEx_SetWakeUpTimer |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 IWDG_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=5+0.6=5.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 928 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-03-047 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：CubeIDE 调试与跟踪验证首例的验收自测与复盘

若将 CubeIDE 调试与跟踪验证首例 用于量产，R06-QS-03-047 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。跨平台移植检查（R06-QS-03-047）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-QS-03-047 的跨平台与替代方案对照：

| 对照维度（R06-QS-03-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Refresh + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_KR、IWDG_IRQn 与 HAL_RTCEx_SetWakeUpTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-03-047 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 回归 HAL_IWDG_Refresh 与 HAL_ERROR。

- 兼容提醒（R06-QS-03-047）：核对 PC13/WAKE_KEY 复用、IWDG_KR/IWDG_PR 位域与 IWDG_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：CubeIDE 调试与跟踪验证首例的优先级证据链与复盘（R06-QS-03-047）

在 R06-QS-03-047 的最终归档中，CubeIDE 调试与跟踪验证首例 的 验收自测与复盘 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。把 CubeIDE 调试与跟踪验证首例 交接给团队时，R06-QS-03-047 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-QS-03-047 交付前逐项勾选：
- [ ] 确认 CubeIDE 调试与跟踪验证首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-03-047 已归档。
- [ ] 核对 R06-QS-03-047 的 PC13/WAKE_KEY 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 IWDG_PR，确认 HAL_IWDG_Refresh 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-03-047 的 看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 与 看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 71% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-QS-03-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-03-047 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-03-047）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 CubeIDE 调试与跟踪验证首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：机制拆解：验收自测与复盘如何作用于CubeIDE 调试与跟踪验证首例

在 R06-QS-03-047 中，CubeIDE 调试与跟踪验证首例 的 验收自测与复盘 依赖 HAL_IWDG_Refresh 与 HAL_RTCEx_SetWakeUpTimer 的协作，任一返回错误都会让 看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA 偏离预期。在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上配置 CubeIDE 调试与跟踪验证首例，R06-QS-03-047 先经 HAL_IWDG_Refresh 初始化，再读回 IWDG_KR 确认时钟与优先级设置生效。

- 平台事实（R06-QS-03-047）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-QS-03-047）：CubeIDE 调试与跟踪验证首例 须同时核对 PC13/WAKE_KEY、IWDG_KR 与 IWDG_PR 的读回条件。
- 公式展开（R06-QS-03-047）：看门狗余量=100−25=75 ms；唤醒到任务=5+0.6=5.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 928 B。

- R06-QS-03-047 的公式口径按 看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-03-047 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-03-047） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 1.8 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 21/31、栈 256 words（1024 B）、堆 16 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.6 µs、切换 10.2 µs、互斥 4.0 ms、临界区 8.0 µs、队列 32×4 B、负载 71 %、看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-QS-03-047 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-03-047） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 21/31，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 5：CubeIDE 调试与跟踪验证首例的优先级台架与判据

复核 CubeIDE 调试与跟踪验证首例 的 验收自测与复盘 时，R06-QS-03-047 对照 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。对 CubeIDE 调试与跟踪验证首例 做拉偏，R06-QS-03-047 把供电调到 1.8 V 的 ±10%、负载按 看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 扩展 1.5 倍观察容差。

- R06-QS-03-047 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-03-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 5.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_ERROR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-03-047 的数值口径为 calculated，在 看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 IWDG_PR。

## 知识点 6：验收自测与复盘实操：CubeIDE 调试与跟踪验证首例接线与初始化

R06-QS-03-047 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址误用。R06-QS-03-047 将 CubeIDE 调试与跟踪验证首例 的 验收自测与复盘 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-QS-03-047）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-03-047 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_KR、IWDG_PR，调用 HAL_IWDG_Refresh 并立即读回。
4. 以 看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_RTCEx_SetWakeUpTimer 输出，按 R06-QS-03-047 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA。
5. 注入 HAL_ERROR 对应异常，确认 IWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-03-047）。

- 主代码示例（R06-QS-03-047，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-03-047 | CubeIDE 调试与跟踪验证首例 | 验收自测与复盘 | 看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    21
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_KR / IWDG_PR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 IWDG_IRQn */
    /* 3) 平台入口：HAL_IWDG_Refresh */
HAL_IWDG_Refresh;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_RTCEx_SetWakeUpTimer；错误 HAL_ERROR 记录到 IWDG_PR */
    HAL_RTCEx_SetWakeUpTimer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=21/31, stack=256 words (1024 B) */
    /* 条件：看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz；队列 32 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-QS-03-047 reg=IWDG_KR pin=PC13/WAKE_KEY irq=IWDG_IRQn */
/* 低功耗：看门狗 100 ms，休眠 5.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-QS-03-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-03-047 台架/跟踪检查：CubeIDE 调试与跟踪验证首例 / 验收自测与复盘
# 期望：看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz；IWDG_KR 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 IWDG_PR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 4 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 5.0 µA、唤醒 5 µs、栈水位 24 words
echo "case=R06-QS-03-047 batch=QS-03 topic=rtos pin=PC13/WAKE_KEY irq=IWDG_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-QS-03-047：CubeIDE 调试与跟踪验证首例 的 优先级 版本首次运行报 HAL_ERROR；检查发现 PC13/WAKE_KEY 复用与默认配置冲突、IWDG_KR 写入顺序错误，按 HAL_RTCEx_SetWakeUpTimer→HAL_IWDG_Refresh 修正并复测。

## 知识点 7：异常定位：CubeIDE 调试与跟踪验证首例的HAL_ERROR

排查 CubeIDE 调试与跟踪验证首例 的 验收自测与复盘 时，R06-QS-03-047 先核对 HAL_ERROR 与 HAL_TIMEOUT 的出现条件，不直接换芯片或模块。在 R06-QS-03-047 的排错记录里，CubeIDE 调试与跟踪验证首例 的 验收自测与复盘 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-QS-03-047 的故障与错误索引：

| 症状/错误线索（R06-QS-03-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、IWDG_KR 未使能 | 读回 IWDG_KR 与 IWDG_PR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 IWDG_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_IWDG_Refresh 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-03-047 的边界测试覆盖 看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-03-047）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-QS-03-047）

> 以下链接把 R06-QS-03-047 中的 CubeIDE 调试与跟踪验证首例 与 验收自测与复盘 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32G4 实时控制中断：SysTick/系统定时器（跟踪）](/docs/chips/r06-ch01-stm32-rtos/039-isr-priority-04-04-systick-timer-map)（芯片专栏 · CH-01）
- [EXTI 标志未清案例：内核供电域与实时响应（验收）](/docs/hardware/r06-hw10-rtos-fault-cases/051-isr-priority-10-01-core-power-domain)（硬件开发 · HW-10）
- [mpsc 通道：堆/内存池与静态分配（Tickless）](/docs/software/r06-sw02-rust-concurrency-rtos/032-concurrency-04-12-heap-pool-static)（软件编程 · SW-02）
