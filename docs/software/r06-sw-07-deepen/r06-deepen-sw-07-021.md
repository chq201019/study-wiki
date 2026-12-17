---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/006-shenhua-obj07-asp25.md
deepened_in: 第2层R06
description: 覆盖率分析的竞态检测与临界区：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-021）。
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
- platform/c
- extra_deepen
title: 深化：覆盖率分析：竞态检测与临界区（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：覆盖率分析：竞态检测与临界区（负载）

> 本页要点（R06-SW-07-021）：覆盖率分析 在 负载 模式下执行 竞态检测与临界区，核心判据是 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA，所有读数绑定 calculated 口径。

## 知识点 1：覆盖率分析：负载场景下的竞态检测与临界区结论

从工程判定看，覆盖率分析 的 竞态检测与临界区 在 R06-SW-07-021 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。对 覆盖率分析 做 竞态检测与临界区 时，R06-SW-07-021 要求记录对象型号、RTC_WAKE 复位值、WDT_TP 外围电路与 负载 条件。

- 记录号：R06-SW-07-021；对象：覆盖率分析（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：gcovr 行覆盖 86%，分支 72%，未覆盖错误路径清单。
- 目标模式：负载；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WDT_TP 波形、RTC_WAKE 读回与 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 同时成立（R06-SW-07-021）。

- R06-SW-07-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 覆盖率分析（SW-07）：gcovr 行覆盖 86%，分支 72%，未覆盖错误路径清单 |
| F2 关键条件 | 4 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 120 µs、栈水位 24 words |
| F3 寄存器/配置 | RTC_WAKE 与 configTOTAL_HEAP_SIZE；接口调用 vTaskDelay / xTaskGetTickCount |
| F4 引脚/通道 | WDT_TP；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 672 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-021 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：覆盖率分析在延迟、功耗与负载间的权衡

若把 覆盖率分析 迁移到其他平台，R06-SW-07-021 要求复用同一组 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 用例，比较 WDT_TP 时序与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 处理差异。在 R06-SW-07-021 的兼容矩阵中，覆盖率分析 的寄存器位域、WDT_IRQHandler 语义与 xTaskGetTickCount 返回码是迁移最易错的三处。

- R06-SW-07-021 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + vTaskDelay + WDT_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC_WAKE、WDT_IRQHandler 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-021 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 回归 vTaskDelay 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-07-021）：核对 WDT_TP 复用、RTC_WAKE/configTOTAL_HEAP_SIZE 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：覆盖率分析的负载台架与判据

验收 覆盖率分析 的 竞态检测与临界区 时，R06-SW-07-021 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。复核 覆盖率分析 的 竞态检测与临界区 时，R06-SW-07-021 对照 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-07-021 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 120.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-021 的数值口径为 calculated，在 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 WDT_TP 与 configTOTAL_HEAP_SIZE。

## 知识点 4：从RTC_WAKE看覆盖率分析的竞态检测与临界区

对 覆盖率分析 的 竞态检测与临界区，R06-SW-07-021 把执行链拆成时钟、RTC_WAKE 配置、xTaskGetTickCount 任务逻辑与 WDT_IRQHandler 通知四段。R06-SW-07-021 用公式把 覆盖率分析 的 竞态检测与临界区 落到数值：看门狗余量=1000−250=750 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 672 B。

- 平台事实（R06-SW-07-021）：configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。
- 对象与接口（R06-SW-07-021）：覆盖率分析 须同时核对 WDT_TP、RTC_WAKE 与 configTOTAL_HEAP_SIZE 的读回条件。
- 公式展开（R06-SW-07-021）：看门狗余量=1000−250=750 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 672 B。

- R06-SW-07-021 的公式口径按 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-021 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-021） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。 |
| 关键数值 | 1.8 V、400 MHz、tick 200 Hz（5000 µs）、优先级 9/15、栈 192 words（768 B）、堆 16 KB、tick 周期 5 ms、周期 1 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.8 µs、切换 2.8 µs、互斥 4.0 ms、临界区 3.5 µs、队列 32×32 B、负载 71 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-07-021 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-021） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 9/15，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 5：验收与来源：覆盖率分析的竞态检测与临界区

把 覆盖率分析 交接给团队时，R06-SW-07-021 附上接线图、物料清单、固件版本、GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 版本与 2026-12-17 核验日期。验收记录（R06-SW-07-021）需包含失败用例与恢复时间：覆盖率分析 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-07-021 交付前逐项勾选：
- [ ] 确认 覆盖率分析 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-021 已归档。
- [ ] 核对 R06-SW-07-021 的 WDT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RTC_WAKE 与 configTOTAL_HEAP_SIZE，确认 vTaskDelay 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-021 的 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 与 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 71% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-07-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-021 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-021）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 覆盖率分析 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：竞态检测与临界区实操：覆盖率分析接线与初始化

在 R06-SW-07-021 的 负载 版本里，参数按 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 写入，并在串口或 RTT 输出实际读数与状态字。下方主代码给出 覆盖率分析 在 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 上的最小实现骨架，R06-SW-07-021 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-07-021）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-021 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC_WAKE、configTOTAL_HEAP_SIZE，调用 vTaskDelay 并立即读回。
4. 以 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 WDT_TP 波形或日志与 xTaskGetTickCount 输出，按 R06-SW-07-021 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-021）。

- 主代码示例（R06-SW-07-021，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-021 | 覆盖率分析 | 竞态检测与临界区 | 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC_WAKE / configTOTAL_HEAP_SIZE 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WDT_TP，事件源 WDT_IRQHandler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 configTOTAL_HEAP_SIZE */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=9/15, stack=192 words (768 B) */
    /* 条件：看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz；队列 32 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-021 reg=RTC_WAKE pin=WDT_TP irq=WDT_IRQHandler */
/* 低功耗：看门狗 1000 ms，休眠 5.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-021 台架/跟踪检查：覆盖率分析 / 竞态检测与临界区
# 期望：看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz；RTC_WAKE 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 configTOTAL_HEAP_SIZE 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 STACK_OVERFLOW，再记录 4 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 120 µs、栈水位 24 words
echo "case=R06-SW-07-021 batch=SW-07 topic=rtos pin=WDT_TP irq=WDT_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 案例 R06-SW-07-021：负载 验证中 覆盖率分析 触发“errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY”；现场先量 1.8 V 与 WDT_TP，再用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 观察 WDT_IRQHandler 与日志，读回 RTC_WAKE 发现配置位未生效，修正后恢复 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz。

## 知识点 7：覆盖率分析故障树与竞态检测与临界区错误码

在 R06-SW-07-021 的故障树中，覆盖率分析 的 竞态检测与临界区 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。面对 覆盖率分析 的异常，R06-SW-07-021 按“供电 1.8 V→共地→WDT_TP→RTC_WAKE→WDT_IRQHandler→任务状态”六层排查。

- R06-SW-07-021 的故障与错误索引：

| 症状/错误线索（R06-SW-07-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、RTC_WAKE 未使能 | 读回 RTC_WAKE 与 configTOTAL_HEAP_SIZE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WDT_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-021 的边界测试覆盖 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-021）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 STACK_OVERFLOW；修复前后写回复盘表。

## 交叉链接（R06-SW-07-021）

> 以下链接把 R06-SW-07-021 中的 覆盖率分析 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 AON 定时器与 POWMAN：内核供电域与实时响应（嵌套中断）](/docs/hardware/r06-hw02-timer-clock-watchdog/148-rtos-06-01-core-power-domain)（硬件开发 · HW-02）
- [深化：l5 无线级并发协议栈专题：中英术语与文档阅读](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-123)（课程路线 · CR-01）
- [ESP32-H2/P4 中断与多核：内核与中断控制器实例（量产）](/docs/chips/r06-ch02-esp-freertos/027-isr-priority-05-01-core-nvic-instances)（芯片专栏 · CH-02）
- 原页互链：[深化：CPU 占用测量：常见错误码与误判（清单）](/docs/software/sw-07-deepen/006-shenhua-obj07-asp25)（同栏目基础页，R06 独立深化对应原页）
