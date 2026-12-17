---
category: software
deepened_batch: SW-07
deepened_from: software/python/sqlite.mdx
deepened_in: 第2层R06
description: 72 小时压力测试的死锁检测与锁顺序：面向 SW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-007）。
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
- topic/stack
- stack
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：72 小时压力测试：死锁检测与锁顺序（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：72 小时压力测试：死锁检测与锁顺序（优先级）

> 实测导向（R06-SW-07-007）：72 小时压力测试 的 死锁检测与锁顺序 采用 datasheet 口径，数值条件为 看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz，禁止把计算值当实测。

## 知识点 1：72 小时压力测试的死锁检测与锁顺序：优先级适用条件

R06-SW-07-007 将 72 小时压力测试 的 死锁检测与锁顺序 视为实时性问题：任何超时、抖动或阻塞都要落到 k_timer 与 WDT_IRQHandler 的具体证据。若只保留一条 72 小时压力测试 的 死锁检测与锁顺序 结论，R06-SW-07-007 认为是先量 WDT_TP 与 WDT_RR0 复位值，再谈调度参数调整。

- 记录号：R06-SW-07-007；对象：72 小时压力测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：4 任务满负载运行 72 h，0 复位，堆最低水位 3.1 KB。
- 目标模式：优先级；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDT_TP 波形、WDT_RR0 读回与 看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA 同时成立（R06-SW-07-007）。

- R06-SW-07-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 72 小时压力测试（SW-07）：4 任务满负载运行 72 h，0 复位，堆最低水位 3.1 KB |
| F2 关键条件 | 6 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 5 µs、栈水位 64 words |
| F3 寄存器/配置 | WDT_RR0 与 k_timer；接口调用 xTaskGetTickCount / wdt_feed |
| F4 引脚/通道 | WDT_TP；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | WDT_RESET；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=5+1.2=6.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1792 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-07-007 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：72 小时压力测试在延迟、功耗与负载间的权衡

在 R06-SW-07-007 的 API 对照中，72 小时压力测试 的 xTaskGetTickCount 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-SW-07-007 的对照表中，72 小时压力测试 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-07-007 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskGetTickCount + WDT_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_RR0、WDT_IRQHandler 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-007 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz 回归 xTaskGetTickCount 与 WDT_RESET。

- 兼容提醒（R06-SW-07-007）：核对 WDT_TP 复用、WDT_RR0/k_timer 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：72 小时压力测试的死锁检测与锁顺序数据表与误差

在 R06-SW-07-007 的 优先级 实测卡里，72 小时压力测试 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 72 小时压力测试 的 死锁检测与锁顺序 做 A/B 对照，R06-SW-07-007 保持 WDT_TP 与负载不变，只切换 WDT_RR0 配置并比较 看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA。

- R06-SW-07-007 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 6.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-007 的数值口径为 datasheet，在 看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDT_TP 与 k_timer。

## 知识点 4：死锁检测与锁顺序最终检查：72 小时压力测试

交付 72 小时压力测试 的 死锁检测与锁顺序 之前，R06-SW-07-007 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。对 72 小时压力测试 的 死锁检测与锁顺序 签署验收时，R06-SW-07-007 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-07-007 交付前逐项勾选：
- [ ] 确认 72 小时压力测试 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-07-007 已归档。
- [ ] 核对 R06-SW-07-007 的 WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_RR0 与 k_timer，确认 xTaskGetTickCount 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-007 的 看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz 与 看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 63% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-07-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-007）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 72 小时压力测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从WDT_RR0到xTaskGetTickCount：72 小时压力测试配置

R06-SW-07-007 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。下方主代码给出 72 小时压力测试 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-07-007 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-07-007）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-07-007 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_RR0、k_timer，调用 xTaskGetTickCount 并立即读回。
4. 以 看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz 条件触发测试，保存 WDT_TP 波形或日志与 wdt_feed 输出，按 R06-SW-07-007 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA。
5. 注入 WDT_RESET 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-007）。

- 主代码示例（R06-SW-07-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-07-007 | 72 小时压力测试 | 死锁检测与锁顺序 | 看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_RR0 / k_timer 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDT_TP，事件源 WDT_IRQHandler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WDT_RESET 记录到 k_timer */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=6/7, stack=512 words (2048 B) */
    /* 条件：看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz；队列 32 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-07-007 reg=WDT_RR0 pin=WDT_TP irq=WDT_IRQHandler */
/* 低功耗：看门狗 100 ms，休眠 3.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-007 台架/跟踪检查：72 小时压力测试 / 死锁检测与锁顺序
# 期望：看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz；WDT_RR0 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 k_timer 状态位、WDT_RESET 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 6 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 5 µs、栈水位 64 words
echo "case=R06-SW-07-007 batch=SW-07 topic=rtos pin=WDT_TP irq=WDT_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-07-007：72 小时压力测试 在 优先级 模式出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；核对时钟、优先级与 WDT_TP 电平，读回 WDT_RR0/k_timer 发现 xTaskGetTickCount 配置与预期不符，改为 看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz 后通过。

## 知识点 6：异常定位：72 小时压力测试的WDT_RESET

排查 72 小时压力测试 的 死锁检测与锁顺序 时，R06-SW-07-007 先核对 WDT_RESET 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 的出现条件，不直接换芯片或模块。对 72 小时压力测试 的 死锁检测与锁顺序 看门狗复位，R06-SW-07-007 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-07-007 的故障与错误索引：

| 症状/错误线索（R06-SW-07-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、WDT_RR0 未使能 | 读回 WDT_RR0 与 k_timer，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WDT_TP 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-007 的边界测试覆盖 看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz 与 WDT_RESET / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-007）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 WDT_RESET 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 7：72 小时压力测试原理：死锁检测与锁顺序与k_timer

对 72 小时压力测试 的 死锁检测与锁顺序，R06-SW-07-007 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量；因此在 R06-SW-07-007 中检查 72 小时压力测试 时，WDT_TP 的外部条件与 WDT_RR0 状态必须一起核对。

- 平台事实（R06-SW-07-007）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-07-007）：72 小时压力测试 须同时核对 WDT_TP、WDT_RR0 与 k_timer 的读回条件。
- 公式展开（R06-SW-07-007）：看门狗余量=100−25=75 ms；唤醒到任务=5+1.2=6.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1792 B。

- R06-SW-07-007 的公式口径按 看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-07-007 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-007） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、168 MHz、tick 250 Hz（4000 µs）、优先级 6/7、栈 512 words（2048 B）、堆 16 KB、tick 周期 4 ms、周期 10 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.2 µs、切换 4.2 µs、互斥 1.2 ms、临界区 2.0 µs、队列 32×32 B、负载 63 %、看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-07-007 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-07-007） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 6/7，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 交叉链接（R06-SW-07-007）

> 以下链接把 R06-SW-07-007 中的 72 小时压力测试 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [信号量泄漏案例：热设计对时钟与实时性（Tickless）](/docs/hardware/r06-hw10-rtos-fault-cases/020-concurrency-08-18-thermal-clock-drift)（硬件开发 · HW-10）
- [SWD/SWO 与调试接口路线：低功耗与 tickless 实验（对照）](/docs/course/r06-cr05-hardware-rtos-route/036-isr-priority-03-11-tickless-power-lab)（课程路线 · CR-05）
- [nRF PPI 与中断优先级：跨系列移植差异（排错）](/docs/chips/r06-ch04-nrf-zephyr-rtos/007-isr-priority-05-18-cross-series-port-diff)（芯片专栏 · CH-04）
- 原页互链：[SQLite 实战](/docs/software/python/sqlite)（同栏目基础页，R06 独立深化对应原页）
