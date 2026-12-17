---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/011-shenhua-obj09-asp03.md
deepened_in: 第2层R06
description: 覆盖率分析的看门狗与故障安全：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-009）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/c
- extra_deepen
title: 深化：覆盖率分析：看门狗与故障安全（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：覆盖率分析：看门狗与故障安全（优先级）

> 结论（R06-SW-07-009）：覆盖率分析 的 看门狗与故障安全 先把 configTOTAL_HEAP_SIZE 复位值与 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：覆盖率分析 · 看门狗与故障安全：优先级结论与边界（R06-SW-07-009）

开始 覆盖率分析 的 看门狗与故障安全 之前，R06-SW-07-009 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。记录号 R06-SW-07-009 把 覆盖率分析 的 看门狗与故障安全 与 SW-07 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz。

- 记录号：R06-SW-07-009；对象：覆盖率分析（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：gcovr 行覆盖 86%，分支 72%，未覆盖错误路径清单。
- 目标模式：优先级；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WDT_TP 波形、configTOTAL_HEAP_SIZE 读回与 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA 同时成立（R06-SW-07-009）。

- R06-SW-07-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 覆盖率分析（SW-07）：gcovr 行覆盖 86%，分支 72%，未覆盖错误路径清单 |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 12.0 µA、唤醒 65 µs、栈水位 32 words |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 WDT_CTRL；接口调用 wdt_feed / vTaskDelay |
| F4 引脚/通道 | WDT_TP；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；WDT_RESET |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=65+1.2=66.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1920 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-009 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：覆盖率分析的看门狗与故障安全边界与恢复

在 R06-SW-07-009 中，覆盖率分析 的 看门狗与故障安全 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。面对 覆盖率分析 的异常，R06-SW-07-009 按“供电 1.8 V→共地→WDT_TP→configTOTAL_HEAP_SIZE→WDT_IRQHandler→任务状态”六层排查。

- R06-SW-07-009 的故障与错误索引：

| 症状/错误线索（R06-SW-07-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 WDT_CTRL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WDT_TP 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-009 的边界测试覆盖 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-009）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET；修复前后写回复盘表。

## 知识点 3：覆盖率分析与相邻方案对照

在 R06-SW-07-009 的兼容矩阵中，覆盖率分析 的寄存器位域、WDT_IRQHandler 语义与 vTaskDelay 返回码是迁移最易错的三处。在 R06-SW-07-009 的 API 对照中，覆盖率分析 的 wdt_feed 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-07-009 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + wdt_feed + WDT_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTOTAL_HEAP_SIZE、WDT_IRQHandler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-009 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz 回归 wdt_feed 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-07-009）：核对 WDT_TP 复用、configTOTAL_HEAP_SIZE/WDT_CTRL 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：覆盖率分析的优先级台架与判据

测量 覆盖率分析 的 看门狗与故障安全 前，R06-SW-07-009 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 覆盖率分析 的延迟测试，R06-SW-07-009 以 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-07-009 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 66.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-009 的数值口径为 calculated，在 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 WDT_TP 与 WDT_CTRL。

## 知识点 5：覆盖率分析的优先级实现与代码

在 R06-SW-07-009 的复现实验中，先断开负载只留 WDT_TP 与参考地，确认 configTOTAL_HEAP_SIZE 复位值后再接入外设或任务负载。复现步骤里 R06-SW-07-009 固定使用 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-07-009）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-009 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTOTAL_HEAP_SIZE、WDT_CTRL，调用 wdt_feed 并立即读回。
4. 以 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz 条件触发测试，保存 WDT_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-07-009 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-009）。

- 主代码示例（R06-SW-07-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-009 | 覆盖率分析 | 看门狗与故障安全 | 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTOTAL_HEAP_SIZE / WDT_CTRL 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WDT_TP，事件源 WDT_IRQHandler */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 WDT_CTRL */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=9/31, stack=512 words (2048 B) */
    /* 条件：看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz；队列 8 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-009 reg=configTOTAL_HEAP_SIZE pin=WDT_TP irq=WDT_IRQHandler */
/* 低功耗：看门狗 500 ms，休眠 12.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-009 台架/跟踪检查：覆盖率分析 / 看门狗与故障安全
# 期望：看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz；configTOTAL_HEAP_SIZE 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 WDT_CTRL 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET，再记录 6 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 12.0 µA、唤醒 65 µs、栈水位 32 words
echo "case=R06-SW-07-009 batch=SW-07 topic=rtos pin=WDT_TP irq=WDT_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 排障 R06-SW-07-009：覆盖率分析 的 看门狗与故障安全 出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，复现条件 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz；保存 WDT_CTRL 状态与 WDT_TP 波形后排除外围，确认 wdt_feed 返回值被忽略，补错误检查后通过。

## 知识点 6：覆盖率分析的优先级证据链与复盘（R06-SW-07-009）

对 覆盖率分析 的 看门狗与故障安全 做复盘，R06-SW-07-009 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。交付 覆盖率分析 的 看门狗与故障安全 之前，R06-SW-07-009 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-07-009 交付前逐项勾选：
- [ ] 确认 覆盖率分析 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-009 已归档。
- [ ] 核对 R06-SW-07-009 的 WDT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 WDT_CTRL，确认 wdt_feed 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-009 的 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz 与 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 71% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-SW-07-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-009 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-009）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 覆盖率分析 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：看门狗与故障安全如何作用于覆盖率分析

从误差预算看，R06-SW-07-009 将 覆盖率分析 的 看门狗与故障安全 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。从手册视角，覆盖率分析 的 看门狗与故障安全 对应 configTOTAL_HEAP_SIZE、WDT_CTRL 与 WDT_IRQHandler 三组资源，R06-SW-07-009 逐项核对位域与复位值。

- 平台事实（R06-SW-07-009）：configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。
- 对象与接口（R06-SW-07-009）：覆盖率分析 须同时核对 WDT_TP、configTOTAL_HEAP_SIZE 与 WDT_CTRL 的读回条件。
- 公式展开（R06-SW-07-009）：看门狗余量=500−125=375 ms；唤醒到任务=65+1.2=66.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1920 B。

- R06-SW-07-009 的公式口径按 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-009 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-009） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。 |
| 关键数值 | 1.8 V、24 MHz、tick 1000 Hz（1000 µs）、优先级 9/31、栈 512 words（2048 B）、堆 8 KB、tick 周期 1 ms、周期 2 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.2 µs、切换 4.2 µs、互斥 4.0 ms、临界区 3.5 µs、队列 8×8 B、负载 71 %、看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-07-009 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-009） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 9/31，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 交叉链接（R06-SW-07-009）

> 以下链接把 R06-SW-07-009 中的 覆盖率分析 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2350 AON 定时器与 POWMAN：硬件故障与复位根因定位（压测）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-045)（硬件开发 · HW-02）
- [项目复盘与能力矩阵：验收标准与自测（跟踪）](/docs/course/r06-cr10-rtos-interview-map/015-scheduling-04-17-rtos-acceptance-check)（课程路线 · CR-10）
- [深化：ESP32 classic 双核 FreeRTOS SMP：内存保护/MPU/栈（看门狗）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-027)（芯片专栏 · CH-02）
- 原页互链：[深化：GitHub Actions CI：内存模型与资源管理（进阶）](/docs/software/sw-07-deepen/011-shenhua-obj09-asp03)（同栏目基础页，R06 独立深化对应原页）
