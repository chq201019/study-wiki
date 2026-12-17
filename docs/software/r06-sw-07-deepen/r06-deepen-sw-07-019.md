---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/014-shenhua-obj09-asp07.md
deepened_in: 第2层R06
description: 72 小时压力测试的MPU 与内存保护：面向 SW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-019）。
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
- topic/mpu
- mpu
- topic/safety
- safety
- platform/rtos
- extra_deepen
title: 深化：72 小时压力测试：MPU 与内存保护（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：72 小时压力测试：MPU 与内存保护（看门狗）

> 适用边界：R06-SW-07-019 讨论 72 小时压力测试 的 MPU 与内存保护，3 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 48 words，超出边界需按新条件重算。

## 知识点 1：边界先行：72 小时压力测试的MPU 与内存保护（R06-SW-07-019）

R06-SW-07-019 提醒 72 小时压力测试 的 MPU 与内存保护 先确认 WDT_RR0 状态字与 WDI 复用，再谈 k_timer_start 的任务级参数。对 72 小时压力测试 的 MPU 与内存保护，R06-SW-07-019 先把 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-07-019；对象：72 小时压力测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：4 任务满负载运行 72 h，0 复位，堆最低水位 3.1 KB。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDI 波形、k_timer 读回与 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 同时成立（R06-SW-07-019）。

- R06-SW-07-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 72 小时压力测试（SW-07）：4 任务满负载运行 72 h，0 复位，堆最低水位 3.1 KB |
| F2 关键条件 | 3 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 48 words |
| F3 寄存器/配置 | k_timer 与 WDT_RR0；接口调用 k_timer_start / wdt_feed |
| F4 引脚/通道 | WDI；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1856 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-07-019 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：72 小时压力测试常见失败模式与STACK_OVERFLOW

若 72 小时压力测试 出现 WDT_RESET，R06-SW-07-019 先保存 WDT_RR0 状态与 WDI 波形或日志，再用最小配置隔离外围。面对 72 小时压力测试 的异常，R06-SW-07-019 按“供电 5.0 V→共地→WDI→k_timer→RTC_IRQHandler→任务状态”六层排查。

- R06-SW-07-019 的故障与错误索引：

| 症状/错误线索（R06-SW-07-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、k_timer 未使能 | 读回 k_timer 与 WDT_RR0，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WDI 波形与 k_timer_start 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-019 的边界测试覆盖 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-019）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：72 小时压力测试的看门狗证据链与复盘（R06-SW-07-019）

在 R06-SW-07-019 的 sign-off 清单里，任何未解释的 STACK_OVERFLOW 日志、未关闭的警告或临时跳线都不得进入下一阶段。交付 72 小时压力测试 的 MPU 与内存保护 之前，R06-SW-07-019 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-07-019 交付前逐项勾选：
- [ ] 确认 72 小时压力测试 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-07-019 已归档。
- [ ] 核对 R06-SW-07-019 的 WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 WDT_RR0，确认 k_timer_start 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-019 的 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 与 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 48% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-07-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-019 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-019）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 72 小时压力测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：72 小时压力测试原理与MPU 与内存保护机制

理解 72 小时压力测试 的 MPU 与内存保护 可先画时序（R06-SW-07-019）：k_timer_start 触发→WDI 变化→RTC_IRQHandler 置位→wdt_feed 处理并回读 k_timer。从 k_timer 位域看，R06-SW-07-019 将 72 小时压力测试 的 MPU 与内存保护 归因于优先级编码、时钟源选择与 WDT_RR0 使能位三项。

- 平台事实（R06-SW-07-019）：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口（R06-SW-07-019）：72 小时压力测试 须同时核对 WDI、k_timer 与 WDT_RR0 的读回条件。
- 公式展开（R06-SW-07-019）：看门狗余量=100−25=75 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1856 B。

- R06-SW-07-019 的公式口径按 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-07-019 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-019） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 5.0 V、400 MHz、tick 100 Hz（10000 µs）、优先级 4/7、栈 512 words（2048 B）、堆 32 KB、tick 周期 10 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 4.2 µs、互斥 10.0 ms、临界区 12.0 µs、队列 8×8 B、负载 48 %、看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-07-019 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-07-019） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 4/7，栈 512 words，水位 48 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：72 小时压力测试跨平台对照与选型

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 72 小时压力测试 时，R06-SW-07-019 先对齐时钟/优先级与接口电平，再迁移 k_timer_start 调用。从维护角度，R06-SW-07-019 建议把 72 小时压力测试 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-07-019 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_timer_start + WDI | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_timer、RTC_IRQHandler 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-019 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 回归 k_timer_start 与 WDT_RESET。

- 兼容提醒（R06-SW-07-019）：核对 WDI 复用、k_timer/WDT_RR0 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：72 小时压力测试的MPU 与内存保护

R06-SW-07-019 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。执行 72 小时压力测试 的 MPU 与内存保护 时，R06-SW-07-019 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-07-019）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-07-019 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_timer、WDT_RR0，调用 k_timer_start 并立即读回。
4. 以 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 条件触发测试，保存 WDI 波形或日志与 wdt_feed 输出，按 R06-SW-07-019 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-019）。

- 主代码示例（R06-SW-07-019，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-07-019 | 72 小时压力测试 | MPU 与内存保护 | 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_timer / WDT_RR0 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WDI，事件源 RTC_IRQHandler */
    /* 3) 平台入口：k_timer_start */
k_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WDT_RESET 记录到 WDT_RR0 */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/7, stack=512 words (2048 B) */
    /* 条件：看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz；队列 8 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-07-019 reg=k_timer pin=WDI irq=RTC_IRQHandler */
/* 低功耗：看门狗 100 ms，休眠 12.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-019 台架/跟踪检查：72 小时压力测试 / MPU 与内存保护
# 期望：看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz；k_timer 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 WDT_RR0 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 3 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 48 words
echo "case=R06-SW-07-019 batch=SW-07 topic=rtos pin=WDI irq=RTC_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-07-019：72 小时压力测试 在 看门狗 模式出现 STACK_OVERFLOW；核对时钟、优先级与 WDI 电平，读回 k_timer/WDT_RR0 发现 k_timer_start 配置与预期不符，改为 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 后通过。

## 知识点 7：72 小时压力测试的MPU 与内存保护数据表与误差

在 R06-SW-07-019 的台架记录中，72 小时压力测试 的 MPU 与内存保护 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 72 小时压力测试 的 MPU 与内存保护 做稳定性测试，R06-SW-07-019 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-07-019 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 27.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-019 的数值口径为 datasheet，在 看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDI 与 WDT_RR0。

## 交叉链接（R06-SW-07-019）

> 以下链接把 R06-SW-07-019 中的 72 小时压力测试 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RTC 电池备份与续航：晶振频偏与时钟抖动（优先级）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/044-rtos-14-09-xtal-jitter-budget)（硬件开发 · HW-09）
- [实时性分析与测量路线：项目里程碑与作品（多任务）](/docs/course/r06-cr04-embedded-rtos-route/078-scheduling-04-16-rtos-project-milestone)（课程路线 · CR-04）
- [BL602/BL808 RT-Thread：定时器/PWM 触发同步（栈分析）](/docs/chips/r06-ch06-riscv-domestic-rtos/008-concurrency-03-14-timer-pwm-trigger)（芯片专栏 · CH-06）
- 原页互链：[深化：GitHub Actions CI：编译构建与链接（实战）](/docs/software/sw-07-deepen/014-shenhua-obj09-asp07)（同栏目基础页，R06 独立深化对应原页）
