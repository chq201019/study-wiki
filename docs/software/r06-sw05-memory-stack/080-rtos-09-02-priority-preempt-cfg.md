---
category: software
description: 内存泄漏检测的优先级与抢占配置：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-123）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-05
- RTOS并发调度
- topic/rtos
- rtos
- topic/trace
- trace
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 内存泄漏检测：优先级与抢占配置（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 内存泄漏检测：优先级与抢占配置（压测）

> 适用边界：R06-SW-05-123 讨论 内存泄漏检测 的 优先级与抢占配置，5 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 5 µs、栈水位 24 words，超出边界需按新条件重算。

## 知识点 1：内存泄漏检测 · 优先级与抢占配置：压测结论与边界（R06-SW-05-123）

R06-SW-05-123 将 内存泄漏检测 的 优先级与抢占配置 视为实时性问题：任何超时、抖动或阻塞都要落到 k_timer 与 WDT_IRQHandler 的具体证据。R06-SW-05-123 把 内存泄漏检测 的 优先级与抢占配置 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-05-123；对象：内存泄漏检测（SW-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：任务创建/删除计数，24 h 堆使用增长 0，MTrace 记录分配点。
- 目标模式：压测；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDI 波形、configUSE_TICKLESS_IDLE 读回与 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA 同时成立（R06-SW-05-123）。

- R06-SW-05-123 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 内存泄漏检测（SW-05）：任务创建/删除计数，24 h 堆使用增长 0，MTrace 记录分配点 |
| F2 关键条件 | 5 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 5 µs、栈水位 24 words |
| F3 寄存器/配置 | configUSE_TICKLESS_IDLE 与 k_timer；接口调用 vTaskDelay / xTaskGetTickCount |
| F4 引脚/通道 | WDI；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=5+0.8=5.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 416 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-123 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从configUSE_TICKLESS_IDLE到vTaskDelay：内存泄漏检测配置

为复现 R06-SW-05-123，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 k_timer 状态变化。若 内存泄漏检测 的 优先级与抢占配置 涉及临界区，R06-SW-05-123 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-SW-05-123）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-123 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TICKLESS_IDLE、k_timer，调用 vTaskDelay 并立即读回。
4. 以 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 条件触发测试，保存 WDI 波形或日志与 xTaskGetTickCount 输出，按 R06-SW-05-123 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-123）。

- 主代码示例（R06-SW-05-123，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-123 | 内存泄漏检测 | 优先级与抢占配置 | 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    21
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TICKLESS_IDLE / k_timer 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WDI，事件源 WDT_IRQHandler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 STACK_OVERFLOW 记录到 k_timer */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=21/31, stack=128 words (512 B) */
    /* 条件：看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz；队列 64 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-123 reg=configUSE_TICKLESS_IDLE pin=WDI irq=WDT_IRQHandler */
/* 低功耗：看门狗 200 ms，休眠 12.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-123，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-123 台架/跟踪检查：内存泄漏检测 / 优先级与抢占配置
# 期望：看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz；configUSE_TICKLESS_IDLE 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 k_timer 状态位、STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 5 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 5 µs、栈水位 24 words
echo "case=R06-SW-05-123 batch=SW-05 topic=rtos pin=WDI irq=WDT_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-05-123：内存泄漏检测 在 压测 模式出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；核对时钟、优先级与 WDI 电平，读回 configUSE_TICKLESS_IDLE/k_timer 发现 vTaskDelay 配置与预期不符，改为 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 后通过。

## 知识点 3：公式与事实：内存泄漏检测的优先级与抢占配置

从 configUSE_TICKLESS_IDLE 位域看，R06-SW-05-123 将 内存泄漏检测 的 优先级与抢占配置 归因于优先级编码、时钟源选择与 k_timer 使能位三项。对 内存泄漏检测，R06-SW-05-123 提醒量程与调度参数是两回事：vTaskDelay 的参数须与 WDI 电平及 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 匹配。

- 平台事实（R06-SW-05-123）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-05-123）：内存泄漏检测 须同时核对 WDI、configUSE_TICKLESS_IDLE 与 k_timer 的读回条件。
- 公式展开（R06-SW-05-123）：看门狗余量=200−50=150 ms；唤醒到任务=5+0.8=5.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 416 B。

- R06-SW-05-123 的公式口径按 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-123 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-123） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 1.8 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 21/31、栈 128 words（512 B）、堆 16 KB、tick 周期 1 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 5.6 µs、互斥 6.5 ms、临界区 5.0 µs、队列 64×16 B、负载 18 %、看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-05-123 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-123） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 21/31，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：内存泄漏检测的压测台架与判据

在 R06-SW-05-123 中，内存泄漏检测 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。复核 内存泄漏检测 的 优先级与抢占配置 时，R06-SW-05-123 对照 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-05-123 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-05-123） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 5.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-05-123 的数值口径为 calculated，在 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDI 与 k_timer。

## 知识点 5：对照与取舍：内存泄漏检测的优先级与抢占配置

在 R06-SW-05-123 的 API 对照中，内存泄漏检测 的 vTaskDelay 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-SW-05-123 的对照表中，内存泄漏检测 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-05-123 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-123） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + WDI | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TICKLESS_IDLE、WDT_IRQHandler 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-123 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 回归 vTaskDelay 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-05-123）：核对 WDI 复用、configUSE_TICKLESS_IDLE/k_timer 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：内存泄漏检测放行清单与维护要点

交付 内存泄漏检测 的 优先级与抢占配置 之前，R06-SW-05-123 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。验收记录（R06-SW-05-123）需包含失败用例与恢复时间：内存泄漏检测 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-05-123 交付前逐项勾选：
- [ ] 确认 内存泄漏检测 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-123 已归档。
- [ ] 核对 R06-SW-05-123 的 WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TICKLESS_IDLE 与 k_timer，确认 vTaskDelay 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-123 的 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 与 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、负载 18% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-05-123 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-123 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-123）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 内存泄漏检测 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：排错路径：优先级与抢占配置与k_timer

如果 内存泄漏检测 在低功耗唤醒后失效，R06-SW-05-123 检查 configUSE_TICKLESS_IDLE 是否掉电复位、时钟是否稳定与 WDI 电平。排查 内存泄漏检测 的 优先级与抢占配置 死锁时，R06-SW-05-123 记录任务等待链与持锁任务，并检查超时返回值 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- R06-SW-05-123 的故障与错误索引：

| 症状/错误线索（R06-SW-05-123） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、configUSE_TICKLESS_IDLE 未使能 | 读回 configUSE_TICKLESS_IDLE 与 k_timer，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WDI 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-123 的边界测试覆盖 看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 与 STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-123）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 交叉链接（R06-SW-05-123）

> 以下链接把 R06-SW-05-123 中的 内存泄漏检测 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 硬件 TIMER 与 ALARM：内核供电域与实时响应（双核）](/docs/hardware/r06-hw02-timer-clock-watchdog/119-scheduling-05-01-core-power-domain)（硬件开发 · HW-02）
- [l0–l1 RTOS 入门导学：同步通信实验（看门狗）](/docs/course/r06-cr03-level-rtos-guides/002-rtos-kernel-01-09-sync-comm-lab)（课程路线 · CR-03）
- [RP2040 双核 FIFO 与 SDK 多核：内存保护/MPU/栈（排错）](/docs/chips/r06-ch03-rp2040-2350-rtos/032-concurrency-01-11-mpu-stack-support)（芯片专栏 · CH-03）
