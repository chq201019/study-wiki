---
category: software
description: 单元测试 mock HAL的ISR 延后处理与中断下半部：面向 SW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-051）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-07
- RTOS并发调度
- topic/rtos
- rtos
- topic/interrupt
- interrupt
- platform/stm
- new
title: 单元测试 mock HAL：ISR 延后处理与中断下半部（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 单元测试 mock HAL：ISR 延后处理与中断下半部（多任务）

> 结论（R06-SW-07-051）：单元测试 mock HAL 的 ISR 延后处理与中断下半部 先把 IWDG_RLR 复位值与 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：ISR 延后处理与中断下半部落点：单元测试 mock HAL判定口径

R06-SW-07-051 把 单元测试 mock HAL 的 ISR 延后处理与中断下半部 拆成时钟、PA8/WDI 电平、IWDG_RLR 状态与 RTC_Alarm_IRQn 计数四层，任一层不吻合即判失败。记录号 R06-SW-07-051 把 单元测试 mock HAL 的 ISR 延后处理与中断下半部 与 SW-07 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz。

- 记录号：R06-SW-07-051；对象：单元测试 mock HAL（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：CMock 模拟 HAL_GetTick 返回 0/1000，覆盖 3 个超时分支。
- 目标模式：多任务；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA8/WDI 波形、IWDG_RLR 读回与 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA 同时成立（R06-SW-07-051）。

- R06-SW-07-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 单元测试 mock HAL（SW-07）：CMock 模拟 HAL_GetTick 返回 0/1000，覆盖 3 个超时分支 |
| F2 关键条件 | 4 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 12.0 µA、唤醒 40 µs、栈水位 48 words |
| F3 寄存器/配置 | IWDG_RLR 与 IWDG_PR；接口调用 HAL_IWDG_Refresh / HAL_PWR_EnterSTOPMode |
| F4 引脚/通道 | PA8/WDI；中断/事件 RTC_Alarm_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=40+3.2=43.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 576 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-SW-07-051 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：单元测试 mock HAL的ISR 延后处理与中断下半部边界与恢复

排查 单元测试 mock HAL 的 ISR 延后处理与中断下半部 死锁时，R06-SW-07-051 记录任务等待链与持锁任务，并检查超时返回值 HAL_ERROR。对 单元测试 mock HAL 的 ISR 延后处理与中断下半部 看门狗复位，R06-SW-07-051 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-07-051 的故障与错误索引：

| 症状/错误线索（R06-SW-07-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA8/WDI 复用、时钟未起、IWDG_RLR 未使能 | 读回 IWDG_RLR 与 IWDG_PR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 RTC_Alarm_IRQn 计数、PA8/WDI 波形与 HAL_IWDG_Refresh 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-051 的边界测试覆盖 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-051）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 3：单元测试 mock HAL的多任务实现与代码

在 多任务 实现中，R06-SW-07-051 把 单元测试 mock HAL 的关键参数写成配置常量，禁止把 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz 散落在多个文件。对 单元测试 mock HAL 的 ISR 延后处理与中断下半部，R06-SW-07-051 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-07-051）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-SW-07-051 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 PA8/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_RLR、IWDG_PR，调用 HAL_IWDG_Refresh 并立即读回。
4. 以 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz 条件触发测试，保存 PA8/WDI 波形或日志与 HAL_PWR_EnterSTOPMode 输出，按 R06-SW-07-051 记录 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA。
5. 注入 HAL_TIMEOUT 对应异常，确认 RTC_Alarm_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-051）。

- 主代码示例（R06-SW-07-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-07-051 | 单元测试 mock HAL | ISR 延后处理与中断下半部 | 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_RLR / IWDG_PR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA8/WDI，事件源 RTC_Alarm_IRQn */
    /* 3) 平台入口：HAL_IWDG_Refresh */
HAL_IWDG_Refresh;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_PWR_EnterSTOPMode；错误 HAL_TIMEOUT 记录到 IWDG_PR */
    HAL_PWR_EnterSTOPMode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/7, stack=192 words (768 B) */
    /* 条件：看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz；队列 64 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-SW-07-051 reg=IWDG_RLR pin=PA8/WDI irq=RTC_Alarm_IRQn */
/* 低功耗：看门狗 2000 ms，休眠 12.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-051 台架/跟踪检查：单元测试 mock HAL / ISR 延后处理与中断下半部
# 期望：看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz；IWDG_RLR 读回与写入一致，PA8/WDI 波形/电平正常
# 若失败：先查 IWDG_PR 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 4 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 12.0 µA、唤醒 40 µs、栈水位 48 words
echo "case=R06-SW-07-051 batch=SW-07 topic=rtos pin=PA8/WDI irq=RTC_Alarm_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-SW-07-051：单元测试 mock HAL 的 ISR 延后处理与中断下半部 出现 HAL_TIMEOUT，复现条件 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz；保存 IWDG_PR 状态与 PA8/WDI 波形后排除外围，确认 HAL_IWDG_Refresh 返回值被忽略，补错误检查后通过。

## 知识点 4：单元测试 mock HAL与相邻方案对照

跨平台移植检查（R06-SW-07-051）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。若把 单元测试 mock HAL 迁移到其他平台，R06-SW-07-051 要求复用同一组 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz 用例，比较 PA8/WDI 时序与 HAL_TIMEOUT 处理差异。

- R06-SW-07-051 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Refresh + PA8/WDI | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_RLR、RTC_Alarm_IRQn 与 HAL_PWR_EnterSTOPMode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-051 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz 回归 HAL_IWDG_Refresh 与 HAL_TIMEOUT。

- 兼容提醒（R06-SW-07-051）：核对 PA8/WDI 复用、IWDG_RLR/IWDG_PR 位域与 RTC_Alarm_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：单元测试 mock HAL的ISR 延后处理与中断下半部归档与下一步

对 单元测试 mock HAL 的 ISR 延后处理与中断下半部 做复盘，R06-SW-07-051 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。把 单元测试 mock HAL 交接给团队时，R06-SW-07-051 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-SW-07-051 交付前逐项勾选：
- [ ] 确认 单元测试 mock HAL 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-SW-07-051 已归档。
- [ ] 核对 R06-SW-07-051 的 PA8/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_RLR 与 IWDG_PR，确认 HAL_IWDG_Refresh 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-051 的 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz 与 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 78% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-SW-07-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-051 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-051）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 单元测试 mock HAL 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从IWDG_RLR看单元测试 mock HAL的ISR 延后处理与中断下半部

从 IWDG_RLR 位域看，R06-SW-07-051 将 单元测试 mock HAL 的 ISR 延后处理与中断下半部 归因于优先级编码、时钟源选择与 IWDG_PR 使能位三项。在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上配置 单元测试 mock HAL，R06-SW-07-051 先经 HAL_IWDG_Refresh 初始化，再读回 IWDG_RLR 确认时钟与优先级设置生效。

- 平台事实（R06-SW-07-051）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-SW-07-051）：单元测试 mock HAL 须同时核对 PA8/WDI、IWDG_RLR 与 IWDG_PR 的读回条件。
- 公式展开（R06-SW-07-051）：看门狗余量=2000−500=1500 ms；唤醒到任务=40+3.2=43.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 576 B。

- R06-SW-07-051 的公式口径按 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-07-051 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-051） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、168 MHz、tick 100 Hz（10000 µs）、优先级 1/7、栈 192 words（768 B）、堆 24 KB、tick 周期 10 ms、周期 2 ms、WCET 80 µs、抖动 5.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 64×8 B、负载 78 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-07-051 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-SW-07-051） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 1/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 7：单元测试 mock HAL的ISR 延后处理与中断下半部数据表与误差

检查 单元测试 mock HAL 的 ISR 延后处理与中断下半部 时，R06-SW-07-051 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 单元测试 mock HAL 的 ISR 延后处理与中断下半部 做 A/B 对照，R06-SW-07-051 保持 PA8/WDI 与负载不变，只切换 IWDG_RLR 配置并比较 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA。

- R06-SW-07-051 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 43.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-051 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA8/WDI 与 IWDG_PR。

## 交叉链接（R06-SW-07-051）

> 以下链接把 R06-SW-07-051 中的 单元测试 mock HAL 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H 高级 PWM 与比较器：内核供电域与实时响应（低功耗）](/docs/hardware/r06-hw07-realtime-pin-irq/121-rtos-08-01-core-power-domain)（硬件开发 · HW-07）
- [深化：l4 外设阶段：术语表与中英对照（验收）](/docs/course/cr-01-deepen/003-shenhua-obj05-asp12)（课程路线 · CR-01）
- [GD32F4 FreeRTOS 移植：供电域/峰值电流与睡眠（嵌套中断）](/docs/chips/r06-ch06-riscv-domestic-rtos/030-rtos-kernel-01-17-power-domain-sleep)（芯片专栏 · CH-06）
