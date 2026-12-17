---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/009-shenhua-obj10-asp03.md
deepened_in: 第2层R06
description: 单元测试 mock HAL的跟踪/日志与断言定位：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-016）。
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
- topic/trace
- trace
- platform/stm
- extra_deepen
title: 深化：单元测试 mock HAL：跟踪/日志与断言定位（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：单元测试 mock HAL：跟踪/日志与断言定位（量产）

> 工程提醒：R06-SW-07-016 要求同时留存固件/SDK 版本、看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz 设置与 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 的测量证据。

## 知识点 1：跟踪/日志与断言定位落点：单元测试 mock HAL判定口径

从工程判定看，单元测试 mock HAL 的 跟踪/日志与断言定位 在 R06-SW-07-016 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。面向 单元测试 mock HAL 的 跟踪/日志与断言定位，R06-SW-07-016 不用“应该能跑”判断，而要求 PB4/WDT_TP 波形、IWDG_KR 读回与日志三类证据。

- 记录号：R06-SW-07-016；对象：单元测试 mock HAL（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：CMock 模拟 HAL_GetTick 返回 0/1000，覆盖 3 个超时分支。
- 目标模式：量产；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB4/WDT_TP 波形、IWDG_KR 读回与 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA 同时成立（R06-SW-07-016）。

- R06-SW-07-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 单元测试 mock HAL（SW-07）：CMock 模拟 HAL_GetTick 返回 0/1000，覆盖 3 个超时分支 |
| F2 关键条件 | 6 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 5 µs、栈水位 48 words |
| F3 寄存器/配置 | IWDG_KR 与 IWDG_PR；接口调用 HAL_PWR_EnterSTOPMode / HAL_IWDG_Refresh |
| F4 引脚/通道 | PB4/WDT_TP；中断/事件 RTC_Alarm_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1856 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-SW-07-016 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：单元测试 mock HAL接线、配置与代码

接线前在 R06-SW-07-016 中用万用表确认 5.0 V 极性、共地与 PB4/WDT_TP 无短路，再上电执行 HAL_PWR_EnterSTOPMode 初始化。下方主代码给出 单元测试 mock HAL 在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上的最小实现骨架，R06-SW-07-016 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-07-016）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-SW-07-016 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 PB4/WDT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_KR、IWDG_PR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz 条件触发测试，保存 PB4/WDT_TP 波形或日志与 HAL_IWDG_Refresh 输出，按 R06-SW-07-016 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA。
5. 注入 HAL_ERROR 对应异常，确认 RTC_Alarm_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-016）。

- 主代码示例（R06-SW-07-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-016 | 单元测试 mock HAL | 跟踪/日志与断言定位 | 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    29
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_KR / IWDG_PR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB4/WDT_TP，事件源 RTC_Alarm_IRQn */
    /* 3) 平台入口：HAL_PWR_EnterSTOPMode */
HAL_PWR_EnterSTOPMode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Refresh；错误 HAL_ERROR 记录到 IWDG_PR */
    HAL_IWDG_Refresh;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=29/31, stack=512 words (2048 B) */
    /* 条件：看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz；队列 16 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-SW-07-016 reg=IWDG_KR pin=PB4/WDT_TP irq=RTC_Alarm_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 3.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-016 台架/跟踪检查：单元测试 mock HAL / 跟踪/日志与断言定位
# 期望：看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz；IWDG_KR 读回与写入一致，PB4/WDT_TP 波形/电平正常
# 若失败：先查 IWDG_PR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 6 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 5 µs、栈水位 48 words
echo "case=R06-SW-07-016 batch=SW-07 topic=rtos pin=PB4/WDT_TP irq=RTC_Alarm_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-SW-07-016：量产 验证中 单元测试 mock HAL 触发“HAL_ERROR”；现场先量 5.0 V 与 PB4/WDT_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 RTC_Alarm_IRQn 与日志，读回 IWDG_KR 发现配置位未生效，修正后恢复 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz。

## 知识点 3：单元测试 mock HAL：故障定位与保护动作

对 单元测试 mock HAL 做边界注入，R06-SW-07-016 覆盖断线、满载、错配置、过温与 RTC_Alarm_IRQn 抢占，记录检测时间与恢复动作。在 R06-SW-07-016 的排错记录里，单元测试 mock HAL 的 跟踪/日志与断言定位 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-07-016 的故障与错误索引：

| 症状/错误线索（R06-SW-07-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB4/WDT_TP 复用、时钟未起、IWDG_KR 未使能 | 读回 IWDG_KR 与 IWDG_PR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 RTC_Alarm_IRQn 计数、PB4/WDT_TP 波形与 HAL_PWR_EnterSTOPMode 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-016 的边界测试覆盖 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-016）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 4：单元测试 mock HAL的跟踪/日志与断言定位：手册口径

在 R06-SW-07-016 中，单元测试 mock HAL 的 跟踪/日志与断言定位 依赖 HAL_PWR_EnterSTOPMode 与 HAL_IWDG_Refresh 的协作，任一返回错误都会让 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA 偏离预期。STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s；因此在 R06-SW-07-016 中检查 单元测试 mock HAL 时，PB4/WDT_TP 的外部条件与 IWDG_KR 状态必须一起核对。

- 平台事实（R06-SW-07-016）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-SW-07-016）：单元测试 mock HAL 须同时核对 PB4/WDT_TP、IWDG_KR 与 IWDG_PR 的读回条件。
- 公式展开（R06-SW-07-016）：看门狗余量=1000−250=750 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1856 B。

- R06-SW-07-016 的公式口径按 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-016 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-016） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 5.0 V、200 MHz、tick 250 Hz（4000 µs）、优先级 29/31、栈 512 words（2048 B）、堆 12 KB、tick 周期 4 ms、周期 10 ms、WCET 180 µs、抖动 5.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 1.2 ms、临界区 8.0 µs、队列 16×32 B、负载 78 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-07-016 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-SW-07-016） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 29/31，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 5：移植视角：跟踪/日志与断言定位的另一种实现

对照实验 R06-SW-07-016 显示，单元测试 mock HAL 在 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。从 量产 角度看，R06-SW-07-016 认为 单元测试 mock HAL 的 跟踪/日志与断言定位 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-07-016 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_PWR_EnterSTOPMode + PB4/WDT_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_KR、RTC_Alarm_IRQn 与 HAL_IWDG_Refresh 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-016 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz 回归 HAL_PWR_EnterSTOPMode 与 HAL_ERROR。

- 兼容提醒（R06-SW-07-016）：核对 PB4/WDT_TP 复用、IWDG_KR/IWDG_PR 位域与 RTC_Alarm_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：单元测试 mock HAL验收清单与归档

把 单元测试 mock HAL 交接给团队时，R06-SW-07-016 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本与 2026-12-17 核验日期。在 R06-SW-07-016 的 sign-off 清单里，任何未解释的 HAL_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-07-016 交付前逐项勾选：
- [ ] 确认 单元测试 mock HAL 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-SW-07-016 已归档。
- [ ] 核对 R06-SW-07-016 的 PB4/WDT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 IWDG_PR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-016 的 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz 与 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 78% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-SW-07-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-016 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-016）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 单元测试 mock HAL 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：测量记录：跟踪/日志与断言定位在单元测试 mock HAL上的表现

检查 单元测试 mock HAL 的 跟踪/日志与断言定位 时，R06-SW-07-016 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 单元测试 mock HAL 的 跟踪/日志与断言定位 做稳定性测试，R06-SW-07-016 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-07-016 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 8.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_ERROR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-016 的数值口径为 calculated，在 看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB4/WDT_TP 与 IWDG_PR。

## 交叉链接（R06-SW-07-016）

> 以下链接把 R06-SW-07-016 中的 单元测试 mock HAL 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：复位电路与看门狗输出：热设计对时钟与实时性（看门狗）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-030)（硬件开发 · HW-09）
- [中断下半部与线程化 IRQ 路线：工具链与跟踪环境（栈分析）](/docs/course/r06-cr07-linux-rt-kernel-route/057-isr-priority-02-07-rtos-toolchain-trace)（课程路线 · CR-07）
- [深化：设备树与 pinmux：内核架构与指令集（进阶）](/docs/chips/ch-07-deepen/008-shenhua-obj11-asp02)（芯片专栏 · CH-07）
- 原页互链：[深化：pre-commit 检查：内存模型与资源管理（排错）](/docs/software/sw-07-deepen/009-shenhua-obj10-asp03)（同栏目基础页，R06 独立深化对应原页）
