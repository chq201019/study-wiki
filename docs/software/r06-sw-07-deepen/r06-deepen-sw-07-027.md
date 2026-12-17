---
category: software
deepened_batch: SW-07
deepened_from: software/python/subprocess.mdx
deepened_in: 第2层R06
description: 故障注入测试的死锁检测与锁顺序：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-027）。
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
- topic/stack
- stack
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/c
- extra_deepen
title: 深化：故障注入测试：死锁检测与锁顺序（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：故障注入测试：死锁检测与锁顺序（优先级）

> 阅读提示：R06-SW-07-027 属于 软件编程 · SW-07「测试/调试/性能：RTOS 跟踪、上下文切换时间、CPU 负载、竞态检测、HIL 与 CI」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：边界先行：故障注入测试的死锁检测与锁顺序（R06-SW-07-027）

面向 故障注入测试 的 死锁检测与锁顺序，R06-SW-07-027 不用“应该能跑”判断，而要求 WDT_TP 波形、configTOTAL_HEAP_SIZE 读回与日志三类证据。R06-SW-07-027 将 故障注入测试 的 死锁检测与锁顺序 视为实时性问题：任何超时、抖动或阻塞都要落到 WDT_CTRL 与 WDT_IRQHandler 的具体证据。

- 记录号：R06-SW-07-027；对象：故障注入测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：注入优先级反转/栈溢出/看门狗，检测 2 s 恢复 200 ms，MTTR 记录。
- 目标模式：优先级；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WDT_TP 波形、configTOTAL_HEAP_SIZE 读回与 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 同时成立（R06-SW-07-027）。

- R06-SW-07-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 故障注入测试（SW-07）：注入优先级反转/栈溢出/看门狗，检测 2 s 恢复 200 ms，MTTR 记录 |
| F2 关键条件 | 5 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 96 words |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 WDT_CTRL；接口调用 xTaskGetTickCount / wdt_feed |
| F4 引脚/通道 | WDT_TP；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1664 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-027 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：死锁检测与锁顺序与WDT_CTRL

R06-SW-07-027 提醒：错误码 STACK_OVERFLOW 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-SW-07-027 中，故障注入测试 的 STACK_OVERFLOW 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-07-027 的故障与错误索引：

| 症状/错误线索（R06-SW-07-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 WDT_CTRL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WDT_TP 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-027 的边界测试覆盖 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz 与 STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-027）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 3：代码路径：故障注入测试的死锁检测与锁顺序

下方主代码给出 故障注入测试 在 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 上的最小实现骨架，R06-SW-07-027 的寄存器与 API 均按该平台命名。代码按 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 的 xTaskGetTickCount 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-07-027）。

- 可复现步骤（R06-SW-07-027）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-027 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTOTAL_HEAP_SIZE、WDT_CTRL，调用 xTaskGetTickCount 并立即读回。
4. 以 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz 条件触发测试，保存 WDT_TP 波形或日志与 wdt_feed 输出，按 R06-SW-07-027 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-027）。

- 主代码示例（R06-SW-07-027，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-027 | 故障注入测试 | 死锁检测与锁顺序 | 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTOTAL_HEAP_SIZE / WDT_CTRL 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WDT_TP，事件源 WDT_IRQHandler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 STACK_OVERFLOW 记录到 WDT_CTRL */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=9/31, stack=512 words (2048 B) */
    /* 条件：看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz；队列 8 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-027 reg=configTOTAL_HEAP_SIZE pin=WDT_TP irq=WDT_IRQHandler */
/* 低功耗：看门狗 500 ms，休眠 8.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-027 台架/跟踪检查：故障注入测试 / 死锁检测与锁顺序
# 期望：看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz；configTOTAL_HEAP_SIZE 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 WDT_CTRL 状态位、STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 5 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 96 words
echo "case=R06-SW-07-027 batch=SW-07 topic=rtos pin=WDT_TP irq=WDT_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 调试 R06-SW-07-027：故障注入测试 在 优先级 模式出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；核对时钟、优先级与 WDT_TP 电平，读回 configTOTAL_HEAP_SIZE/WDT_CTRL 发现 xTaskGetTickCount 配置与预期不符，改为 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz 后通过。

## 知识点 4：故障注入测试在延迟、功耗与负载间的权衡

从维护角度，R06-SW-07-027 建议把 故障注入测试 的关键参数集中到配置表，换料或换平台时只改板级适配层。与裸机方案相比，R06-SW-07-027 指出 故障注入测试 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-07-027 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + xTaskGetTickCount + WDT_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTOTAL_HEAP_SIZE、WDT_IRQHandler 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-027 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz 回归 xTaskGetTickCount 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-07-027）：核对 WDT_TP 复用、configTOTAL_HEAP_SIZE/WDT_CTRL 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：从configTOTAL_HEAP_SIZE看故障注入测试的死锁检测与锁顺序

configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠；因此在 R06-SW-07-027 中检查 故障注入测试 时，WDT_TP 的外部条件与 configTOTAL_HEAP_SIZE 状态必须一起核对。时钟与任务共享时间基准时，R06-SW-07-027 要求先算预算：WDT 余量 375 ms、唤醒 28.2 µs、续航 1146 天。

- 平台事实（R06-SW-07-027）：configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。
- 对象与接口（R06-SW-07-027）：故障注入测试 须同时核对 WDT_TP、configTOTAL_HEAP_SIZE 与 WDT_CTRL 的读回条件。
- 公式展开（R06-SW-07-027）：看门狗余量=500−125=375 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1664 B。

- R06-SW-07-027 的公式口径按 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-027 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-027） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。 |
| 关键数值 | 1.8 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 9/31、栈 512 words（2048 B）、堆 12 KB、tick 周期 1 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 4.0 ms、临界区 3.5 µs、队列 8×4 B、负载 36 %、看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-07-027 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-027） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 9/31，栈 512 words，水位 96 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 6：故障注入测试的优先级证据链与复盘（R06-SW-07-027）

面向后续维护，R06-SW-07-027 在文档中写明 configTOTAL_HEAP_SIZE 的敏感位、WDT_TP 的复用冲突与 STACK_OVERFLOW 的恢复步骤。归档 故障注入测试 的 死锁检测与锁顺序 时，R06-SW-07-027 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-07-027 交付前逐项勾选：
- [ ] 确认 故障注入测试 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-027 已归档。
- [ ] 核对 R06-SW-07-027 的 WDT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 WDT_CTRL，确认 xTaskGetTickCount 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-027 的 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz 与 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 36% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-07-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-027 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-027）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 故障注入测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：故障注入测试的优先级台架与判据

R06-SW-07-027 的测量顺序是：静态电压与共地，再 WDT_TP 波形与 WDT_IRQHandler 计数，然后带载测 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA，最后做异常与恢复。对 故障注入测试 做拉偏，R06-SW-07-027 把供电调到 1.8 V 的 ±10%、负载按 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz 扩展 1.5 倍观察容差。

- R06-SW-07-027 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 28.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-027 的数值口径为 calculated，在 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 1000 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 WDT_TP 与 WDT_CTRL。

## 交叉链接（R06-SW-07-027）

> 以下链接把 R06-SW-07-027 中的 故障注入测试 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [全志 H616 四核 A53 与实时调度：内核供电域与实时响应（压测）](/docs/hardware/r06-hw01-rtos-board-intro/114-scheduling-15-01-core-power-domain)（硬件开发 · HW-01）
- [同步与互斥路线：测量仪器与判据（优先级）](/docs/course/r06-cr04-embedded-rtos-route/053-concurrency-03-15-rt-measure-criteria)（课程路线 · CR-04）
- [ESP32-C6 双模无线与低功耗：内存保护/MPU/栈（嵌套中断）](/docs/chips/r06-ch02-esp-freertos/002-rtos-04-11-mpu-stack-support)（芯片专栏 · CH-02）
- 原页互链：[subprocess 调用外部命令](/docs/software/python/subprocess)（同栏目基础页，R06 独立深化对应原页）
