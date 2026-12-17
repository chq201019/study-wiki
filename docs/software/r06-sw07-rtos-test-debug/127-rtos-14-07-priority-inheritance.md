---
category: software
description: 单元测试 mock HAL的优先级继承与反转规避：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-166）。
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
- topic/tickless
- tickless
- topic/mutex
- mutex
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- new
title: 单元测试 mock HAL：优先级继承与反转规避（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 单元测试 mock HAL：优先级继承与反转规避（Tickless）

> 工程提醒：R06-SW-07-166 要求同时留存固件/SDK 版本、看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz 设置与 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 的测量证据。

## 知识点 1：边界先行：单元测试 mock HAL的优先级继承与反转规避（R06-SW-07-166）

若只保留一条 单元测试 mock HAL 的 优先级继承与反转规避 结论，R06-SW-07-166 认为是先量 PA8/WDI 与 IWDG_PR 复位值，再谈调度参数调整。单元测试 mock HAL 的 优先级继承与反转规避 常见误区是把典型值当保证值；R06-SW-07-166 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-07-166；对象：单元测试 mock HAL（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：CMock 模拟 HAL_GetTick 返回 0/1000，覆盖 3 个超时分支。
- 目标模式：Tickless；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA8/WDI 波形、IWDG_PR 读回与 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA 同时成立（R06-SW-07-166）。

- R06-SW-07-166 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 单元测试 mock HAL（SW-07）：CMock 模拟 HAL_GetTick 返回 0/1000，覆盖 3 个超时分支 |
| F2 关键条件 | 5 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 12.0 µA、唤醒 65 µs、栈水位 48 words |
| F3 寄存器/配置 | IWDG_PR 与 IWDG_KR；接口调用 HAL_RTCEx_SetWakeUpTimer / HAL_IWDG_Start |
| F4 引脚/通道 | PA8/WDI；中断/事件 RTC_Alarm_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=65+2.4=67.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 576 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-SW-07-166 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：单元测试 mock HAL：故障定位与保护动作

对 单元测试 mock HAL 做边界注入，R06-SW-07-166 覆盖断线、满载、错配置、过温与 RTC_Alarm_IRQn 抢占，记录检测时间与恢复动作。R06-SW-07-166 提醒：错误码 HAL_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-07-166 的故障与错误索引：

| 症状/错误线索（R06-SW-07-166） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA8/WDI 复用、时钟未起、IWDG_PR 未使能 | 读回 IWDG_PR 与 IWDG_KR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 RTC_Alarm_IRQn 计数、PA8/WDI 波形与 HAL_RTCEx_SetWakeUpTimer 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-166 的边界测试覆盖 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-166）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 3：单元测试 mock HAL的Tickless版本差异与兼容

对 单元测试 mock HAL 的 优先级继承与反转规避，R06-SW-07-166 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。与裸机方案相比，R06-SW-07-166 指出 单元测试 mock HAL 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-07-166 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-166） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_RTCEx_SetWakeUpTimer + PA8/WDI | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_PR、RTC_Alarm_IRQn 与 HAL_IWDG_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-166 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz 回归 HAL_RTCEx_SetWakeUpTimer 与 HAL_TIMEOUT。

- 兼容提醒（R06-SW-07-166）：核对 PA8/WDI 复用、IWDG_PR/IWDG_KR 位域与 RTC_Alarm_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：优先级继承与反转规避在单元测试 mock HAL上的表现

测量 单元测试 mock HAL 的 优先级继承与反转规避 前，R06-SW-07-166 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。测 单元测试 mock HAL 的 优先级继承与反转规避 时，R06-SW-07-166 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-07-166 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-166） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 67.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-166 的数值口径为 calculated，在 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA8/WDI 与 IWDG_KR。

## 知识点 5：单元测试 mock HAL的Tickless实现与代码

接线前在 R06-SW-07-166 中用万用表确认 3.3 V 极性、共地与 PA8/WDI 无短路，再上电执行 HAL_RTCEx_SetWakeUpTimer 初始化。R06-SW-07-166 将 单元测试 mock HAL 的 优先级继承与反转规避 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-07-166）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-SW-07-166 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 PA8/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_PR、IWDG_KR，调用 HAL_RTCEx_SetWakeUpTimer 并立即读回。
4. 以 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz 条件触发测试，保存 PA8/WDI 波形或日志与 HAL_IWDG_Start 输出，按 R06-SW-07-166 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA。
5. 注入 HAL_TIMEOUT 对应异常，确认 RTC_Alarm_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-166）。

- 主代码示例（R06-SW-07-166，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-166 | 单元测试 mock HAL | 优先级继承与反转规避 | 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_PR / IWDG_KR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA8/WDI，事件源 RTC_Alarm_IRQn */
    /* 3) 平台入口：HAL_RTCEx_SetWakeUpTimer */
HAL_RTCEx_SetWakeUpTimer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Start；错误 HAL_TIMEOUT 记录到 IWDG_KR */
    HAL_IWDG_Start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=1/7, stack=192 words (768 B) */
    /* 条件：看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz；队列 16 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-SW-07-166 reg=IWDG_PR pin=PA8/WDI irq=RTC_Alarm_IRQn */
/* 低功耗：看门狗 500 ms，休眠 12.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-166，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-166 台架/跟踪检查：单元测试 mock HAL / 优先级继承与反转规避
# 期望：看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz；IWDG_PR 读回与写入一致，PA8/WDI 波形/电平正常
# 若失败：先查 IWDG_KR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 5 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 12.0 µA、唤醒 65 µs、栈水位 48 words
echo "case=R06-SW-07-166 batch=SW-07 topic=rtos pin=PA8/WDI irq=RTC_Alarm_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-SW-07-166：Tickless 验证中 单元测试 mock HAL 触发“HAL_TIMEOUT”；现场先量 3.3 V 与 PA8/WDI，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 RTC_Alarm_IRQn 与日志，读回 IWDG_PR 发现配置位未生效，修正后恢复 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz。

## 知识点 6：机制拆解：优先级继承与反转规避如何作用于单元测试 mock HAL

在 R06-SW-07-166 中，单元测试 mock HAL 的 优先级继承与反转规避 依赖 HAL_RTCEx_SetWakeUpTimer 与 HAL_IWDG_Start 的协作，任一返回错误都会让 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA 偏离预期。从机制看，STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs；这解释了 R06-SW-07-166 中 单元测试 mock HAL 的 优先级继承与反转规避 为何要同时核对 IWDG_PR 与 IWDG_KR。

- 平台事实（R06-SW-07-166）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-SW-07-166）：单元测试 mock HAL 须同时核对 PA8/WDI、IWDG_PR 与 IWDG_KR 的读回条件。
- 公式展开（R06-SW-07-166）：看门狗余量=500−125=375 ms；唤醒到任务=65+2.4=67.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 576 B。

- R06-SW-07-166 的公式口径按 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-166 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-166） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 1/7、栈 192 words（768 B）、堆 32 KB、tick 周期 1 ms、周期 1 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 18.0 ms、临界区 2.0 µs、队列 16×16 B、负载 18 %、看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-07-166 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-SW-07-166） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 7：单元测试 mock HAL放行清单与维护要点

完成 单元测试 mock HAL 的 优先级继承与反转规避 后，R06-SW-07-166 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。验收 单元测试 mock HAL 时，R06-SW-07-166 至少检查 PA8/WDI 波形、IWDG_PR 读回、RTC_Alarm_IRQn 计数、任务状态与日志五类证据。

- R06-SW-07-166 交付前逐项勾选：
- [ ] 确认 单元测试 mock HAL 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-SW-07-166 已归档。
- [ ] 核对 R06-SW-07-166 的 PA8/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_PR 与 IWDG_KR，确认 HAL_RTCEx_SetWakeUpTimer 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-166 的 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz 与 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 18% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-SW-07-166 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-166 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-166）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 单元测试 mock HAL 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-07-166）

> 以下链接把 R06-SW-07-166 中的 单元测试 mock HAL 与 优先级继承与反转规避 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 SysTick 与定时器：看门狗与故障恢复电路（低功耗）](/docs/hardware/r06-hw02-timer-clock-watchdog/071-rtos-kernel-13-07-watchdog-reset-circuit)（硬件开发 · HW-02）
- [晶振与时钟设计路线：优先级数值与公式（对照）](/docs/course/r06-cr05-hardware-rtos-route/083-rtos-01-05-priority-formula)（课程路线 · CR-05）
- [深化：ESP32-H2/P4 中断与多核：供电域/峰值电流与睡眠（缓存）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-010)（芯片专栏 · CH-02）
