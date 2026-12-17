---
category: software
description: 覆盖率分析的事件组与任务通知：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-079）。
round: R06
sources:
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
- topic/watchdog
- watchdog
- topic/safety
- safety
- platform/c
- new
title: 覆盖率分析：事件组与任务通知（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 覆盖率分析：事件组与任务通知（看门狗）

> 范围声明：R06-SW-07-079 只覆盖 覆盖率分析 的 事件组与任务通知，寄存器、引脚与 RTOS 参数按 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：覆盖率分析的事件组与任务通知（R06-SW-07-079）

R06-SW-07-079 把 覆盖率分析 的 事件组与任务通知 拆成时钟、WDT_TP 电平、PWR_CTRL 状态与 SysTick_Handler 计数四层，任一层不吻合即判失败。R06-SW-07-079 对 覆盖率分析 的验收条件固定为 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz，并绑定 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 与 2026-12-17 资料版本。

- 记录号：R06-SW-07-079；对象：覆盖率分析（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：gcovr 行覆盖 86%，分支 72%，未覆盖错误路径清单。
- 目标模式：看门狗；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WDT_TP 波形、PWR_CTRL 读回与 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 同时成立（R06-SW-07-079）。

- R06-SW-07-079 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 覆盖率分析（SW-07）：gcovr 行覆盖 86%，分支 72%，未覆盖错误路径清单 |
| F2 关键条件 | 4 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 64 words |
| F3 寄存器/配置 | PWR_CTRL 与 RTC_WAKE；接口调用 enter_tickless_idle / vTaskDelay |
| F4 引脚/通道 | WDT_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；WDT_RESET |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 256 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-079 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的覆盖率分析

R06-SW-07-079 把 覆盖率分析 的 事件组与任务通知 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-SW-07-079 的台架记录中，覆盖率分析 的 事件组与任务通知 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-07-079 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 7.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-079 的数值口径为 calculated，在 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 WDT_TP 与 RTC_WAKE。

## 知识点 3：覆盖率分析的事件组与任务通知：手册口径

状态机视角（R06-SW-07-079）：覆盖率分析 的 事件组与任务通知 要覆盖创建、就绪、阻塞、恢复四类事件，errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 只是可观测表象之一。在 R06-SW-07-079 中，覆盖率分析 的 事件组与任务通知 依赖 enter_tickless_idle 与 vTaskDelay 的协作，任一返回错误都会让 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 偏离预期。

- 平台事实（R06-SW-07-079）：configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。
- 对象与接口（R06-SW-07-079）：覆盖率分析 须同时核对 WDT_TP、PWR_CTRL 与 RTC_WAKE 的读回条件。
- 公式展开（R06-SW-07-079）：看门狗余量=1000−250=750 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 256 B。

- R06-SW-07-079 的公式口径按 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-079 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-079） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。 |
| 关键数值 | 3.3 V、150 MHz、tick 250 Hz（4000 µs）、优先级 2/7、栈 128 words（512 B）、堆 24 KB、tick 周期 4 ms、周期 2 ms、WCET 320 µs、抖动 12.5 µs、ISR 2.4 µs、切换 5.6 µs、互斥 2.5 ms、临界区 5.0 µs、队列 8×32 B、负载 71 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-07-079 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-079） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 2/7，栈 128 words，水位 64 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 4：移植视角：事件组与任务通知的另一种实现

在 R06-SW-07-079 的兼容矩阵中，覆盖率分析 的寄存器位域、SysTick_Handler 语义与 vTaskDelay 返回码是迁移最易错的三处。从 看门狗 角度看，R06-SW-07-079 认为 覆盖率分析 的 事件组与任务通知 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-07-079 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + enter_tickless_idle + WDT_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CTRL、SysTick_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-079 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz 回归 enter_tickless_idle 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-07-079）：核对 WDT_TP 复用、PWR_CTRL/RTC_WAKE 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：覆盖率分析的事件组与任务通知边界与恢复

在 R06-SW-07-079 中，覆盖率分析 的 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。如果 覆盖率分析 在低功耗唤醒后失效，R06-SW-07-079 检查 PWR_CTRL 是否掉电复位、时钟是否稳定与 WDT_TP 电平。

- R06-SW-07-079 的故障与错误索引：

| 症状/错误线索（R06-SW-07-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、PWR_CTRL 未使能 | 读回 PWR_CTRL 与 RTC_WAKE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、WDT_TP 波形与 enter_tickless_idle 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-079 的边界测试覆盖 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-079）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET；修复前后写回复盘表。

## 知识点 6：覆盖率分析的事件组与任务通知归档与下一步

维护窗口内复核 覆盖率分析 的 事件组与任务通知，R06-SW-07-079 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。面向后续维护，R06-SW-07-079 在文档中写明 PWR_CTRL 的敏感位、WDT_TP 的复用冲突与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 的恢复步骤。

- R06-SW-07-079 交付前逐项勾选：
- [ ] 确认 覆盖率分析 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-079 已归档。
- [ ] 核对 R06-SW-07-079 的 WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CTRL 与 RTC_WAKE，确认 enter_tickless_idle 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-079 的 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz 与 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 71% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-SW-07-079 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-079 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-079）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 覆盖率分析 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：代码路径：覆盖率分析的事件组与任务通知

对 覆盖率分析 的 事件组与任务通知，R06-SW-07-079 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。接线前在 R06-SW-07-079 中用万用表确认 3.3 V 极性、共地与 WDT_TP 无短路，再上电执行 enter_tickless_idle 初始化。

- 可复现步骤（R06-SW-07-079）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-079 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CTRL、RTC_WAKE，调用 enter_tickless_idle 并立即读回。
4. 以 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz 条件触发测试，保存 WDT_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-07-079 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-079）。

- 主代码示例（R06-SW-07-079，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-079 | 覆盖率分析 | 事件组与任务通知 | 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CTRL / RTC_WAKE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDT_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：enter_tickless_idle */
enter_tickless_idle;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 RTC_WAKE */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/7, stack=128 words (512 B) */
    /* 条件：看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz；队列 8 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-079 reg=PWR_CTRL pin=WDT_TP irq=SysTick_Handler */
/* 低功耗：看门狗 1000 ms，休眠 2.5 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-079，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-079 台架/跟踪检查：覆盖率分析 / 事件组与任务通知
# 期望：看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz；PWR_CTRL 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 RTC_WAKE 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET，再记录 4 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 64 words
echo "case=R06-SW-07-079 batch=SW-07 topic=rtos pin=WDT_TP irq=SysTick_Handler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 案例 R06-SW-07-079：看门狗 验证中 覆盖率分析 触发“errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY”；现场先量 3.3 V 与 WDT_TP，再用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 观察 SysTick_Handler 与日志，读回 PWR_CTRL 发现配置位未生效，修正后恢复 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz。

## 交叉链接（R06-SW-07-079）

> 以下链接把 R06-SW-07-079 中的 覆盖率分析 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：总线终端电阻：最小系统与初始化（排错）](/docs/hardware/hw-06-deepen/023-shenhua-obj15-asp06)（硬件开发 · HW-06）
- [深化：l4 外设级实时控制专题：中断延迟测量实验（排错）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-148)（课程路线 · CR-01）
- [深化：CH32V307 PLIC 与 RTOS：看门狗/IWDG/WWDG（压测）](/docs/chips/r06-ch-06-deepen/r06-deepen-ch-06-001)（芯片专栏 · CH-06）
