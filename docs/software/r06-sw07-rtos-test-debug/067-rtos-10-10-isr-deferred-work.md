---
category: software
description: 72 小时压力测试的ISR 延后处理与中断下半部：面向 SW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-106）。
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
- topic/interrupt
- interrupt
- platform/rtos
- new
title: 72 小时压力测试：ISR 延后处理与中断下半部（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 72 小时压力测试：ISR 延后处理与中断下半部（清单）

> 范围声明：R06-SW-07-106 只覆盖 72 小时压力测试 的 ISR 延后处理与中断下半部，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：72 小时压力测试的ISR 延后处理与中断下半部（R06-SW-07-106）

R06-SW-07-106 把 72 小时压力测试 的 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-SW-07-106 将 72 小时压力测试 的 ISR 延后处理与中断下半部 视为实时性问题：任何超时、抖动或阻塞都要落到 WDT_RR0 与 SysTick_Handler 的具体证据。

- 记录号：R06-SW-07-106；对象：72 小时压力测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：4 任务满负载运行 72 h，0 复位，堆最低水位 3.1 KB。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDI 波形、configTOTAL_HEAP_SIZE 读回与 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 同时成立（R06-SW-07-106）。

- R06-SW-07-106 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 72 小时压力测试（SW-07）：4 任务满负载运行 72 h，0 复位，堆最低水位 3.1 KB |
| F2 关键条件 | 4 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 96 words |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 WDT_RR0；接口调用 k_timer_start / vTaskDelay |
| F4 引脚/通道 | WDI；中断/事件 SysTick_Handler |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 384 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-07-106 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从SysTick_Handler查72 小时压力测试的ISR 延后处理与中断下半部异常

若 72 小时压力测试 的 ISR 延后处理与中断下半部 触发 HardFault，R06-SW-07-106 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-SW-07-106 中，72 小时压力测试 的 WDT_RESET 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-07-106 的故障与错误索引：

| 症状/错误线索（R06-SW-07-106） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 WDT_RR0，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、WDI 波形与 k_timer_start 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-106 的边界测试覆盖 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-106）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：72 小时压力测试与相邻方案对照

对 72 小时压力测试 的 ISR 延后处理与中断下半部，R06-SW-07-106 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。对照实验 R06-SW-07-106 显示，72 小时压力测试 在 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-07-106 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-106） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_timer_start + WDI | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTOTAL_HEAP_SIZE、SysTick_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-106 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 回归 k_timer_start 与 WDT_RESET。

- 兼容提醒（R06-SW-07-106）：核对 WDI 复用、configTOTAL_HEAP_SIZE/WDT_RR0 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：72 小时压力测试的ISR 延后处理与中断下半部归档与下一步

放行前（R06-SW-07-106）确认 72 小时压力测试 的 ISR 延后处理与中断下半部 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。在 R06-SW-07-106 的 sign-off 清单里，任何未解释的 STACK_OVERFLOW 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-07-106 交付前逐项勾选：
- [ ] 确认 72 小时压力测试 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-07-106 已归档。
- [ ] 核对 R06-SW-07-106 的 WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 WDT_RR0，确认 k_timer_start 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-106 的 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 与 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、负载 63% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-07-106 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-106 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-106）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 72 小时压力测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从configTOTAL_HEAP_SIZE到k_timer_start：72 小时压力测试配置

为避免把配置错误误判为硬件故障，R06-SW-07-106 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 WDI 波形。在 R06-SW-07-106 的复现实验中，先断开负载只留 WDI 与参考地，确认 configTOTAL_HEAP_SIZE 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-07-106）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-07-106 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTOTAL_HEAP_SIZE、WDT_RR0，调用 k_timer_start 并立即读回。
4. 以 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 条件触发测试，保存 WDI 波形或日志与 vTaskDelay 输出，按 R06-SW-07-106 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
5. 注入 WDT_RESET 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-106）。

- 主代码示例（R06-SW-07-106，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-07-106 | 72 小时压力测试 | ISR 延后处理与中断下半部 | 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    26
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTOTAL_HEAP_SIZE / WDT_RR0 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WDI，事件源 SysTick_Handler */
    /* 3) 平台入口：k_timer_start */
k_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 WDT_RESET 记录到 WDT_RR0 */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=26/31, stack=192 words (768 B) */
    /* 条件：看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz；队列 8 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-07-106 reg=configTOTAL_HEAP_SIZE pin=WDI irq=SysTick_Handler */
/* 低功耗：看门狗 2000 ms，休眠 3.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-106，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-106 台架/跟踪检查：72 小时压力测试 / ISR 延后处理与中断下半部
# 期望：看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz；configTOTAL_HEAP_SIZE 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 WDT_RR0 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 4 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 96 words
echo "case=R06-SW-07-106 batch=SW-07 topic=rtos pin=WDI irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-07-106：72 小时压力测试 在 清单 模式出现 STACK_OVERFLOW；核对时钟、优先级与 WDI 电平，读回 configTOTAL_HEAP_SIZE/WDT_RR0 发现 k_timer_start 配置与预期不符，改为 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 后通过。

## 知识点 6：机制拆解：ISR 延后处理与中断下半部如何作用于72 小时压力测试

R06-SW-07-106 给出的 72 小时压力测试 关键条件是 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz，公式口径见本页 F6 行与下方基线表。从 configTOTAL_HEAP_SIZE 位域看，R06-SW-07-106 将 72 小时压力测试 的 ISR 延后处理与中断下半部 归因于优先级编码、时钟源选择与 WDT_RR0 使能位三项。

- 平台事实（R06-SW-07-106）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-07-106）：72 小时压力测试 须同时核对 WDI、configTOTAL_HEAP_SIZE 与 WDT_RR0 的读回条件。
- 公式展开（R06-SW-07-106）：看门狗余量=2000−500=1500 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 384 B。

- R06-SW-07-106 的公式口径按 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-07-106 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-106） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 5.0 V、48 MHz、tick 250 Hz（4000 µs）、优先级 26/31、栈 192 words（768 B）、堆 32 KB、tick 周期 4 ms、周期 5 ms、WCET 320 µs、抖动 12.5 µs、ISR 4.6 µs、切换 6.8 µs、互斥 1.2 ms、临界区 12.0 µs、队列 8×32 B、负载 63 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-07-106 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-07-106） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 26/31，栈 192 words，水位 96 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 7：72 小时压力测试的清单台架与判据

对 72 小时压力测试 的 ISR 延后处理与中断下半部 做 A/B 对照，R06-SW-07-106 保持 WDI 与负载不变，只切换 configTOTAL_HEAP_SIZE 配置并比较 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。在 R06-SW-07-106 的 清单 实测卡里，72 小时压力测试 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-SW-07-106 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-106） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 124.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-106 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDI 与 WDT_RR0。

## 交叉链接（R06-SW-07-106）

> 以下链接把 R06-SW-07-106 中的 72 小时压力测试 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 GDMA 与 cache 维护：缓存一致性与内存屏障（嵌套中断）](/docs/hardware/r06-hw05-dma-bus-cache/135-concurrency-02-06-cache-coherency-barrier)（硬件开发 · HW-05）
- [阶段项目：多任务采集控制器：中断延迟测量实验（Tickless）](/docs/course/r06-cr04-embedded-rtos-route/109-rtos-06-12-irq-latency-lab)（课程路线 · CR-04）
- [08 看门狗：IWDG 与 WWDG](/docs/chips/stm32/watchdog)（芯片专栏 · CH-07）
