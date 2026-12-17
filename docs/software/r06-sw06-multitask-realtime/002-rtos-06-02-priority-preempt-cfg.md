---
category: software
description: 看门狗与故障安全的优先级与抢占配置：面向 SW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-048）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-06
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
- platform/rtos
- new
title: 看门狗与故障安全：优先级与抢占配置
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 看门狗与故障安全：优先级与抢占配置

> 先看结论：看门狗与故障安全 做 优先级与抢占配置 时，先量 WAKE_PIN 与 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 100 Hz，再读 k_timer 与 configUSE_TICKLESS_IDLE（R06-SW-06-048）确认配置生效。

## 知识点 1：边界先行：看门狗与故障安全的优先级与抢占配置（R06-SW-06-048）

从工程判定看，看门狗与故障安全 的 优先级与抢占配置 在 R06-SW-06-048 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-SW-06-048 把 看门狗与故障安全 的 优先级与抢占配置 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-06-048；对象：看门狗与故障安全（SW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：独立监控任务 100 ms 喂狗，心跳位图 0x1F，任一丢失 500 ms 复位。
- 目标模式：基础；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WAKE_PIN 波形、k_timer 读回与 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA 同时成立（R06-SW-06-048）。

- R06-SW-06-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与故障安全（SW-06）：独立监控任务 100 ms 喂狗，心跳位图 0x1F，任一丢失 500 ms 复位 |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 5 µs、栈水位 96 words |
| F3 寄存器/配置 | k_timer 与 configUSE_TICKLESS_IDLE；接口调用 k_timer_start / vTaskDelay |
| F4 引脚/通道 | WAKE_PIN；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；WDT_RESET |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=5+1.2=6.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-048 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：优先级与抢占配置选型：看门狗与故障安全的替代与边界

把 看门狗与故障安全 的 优先级与抢占配置 与其他方案对照时，R06-SW-06-048 比较 k_timer、k_timer_start、延迟、功耗与物料成本，而非只看引脚数。从 基础 角度看，R06-SW-06-048 认为 看门狗与故障安全 的 优先级与抢占配置 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-06-048 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_timer_start + WAKE_PIN | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_timer、WDT_IRQHandler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-048 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 100 Hz 回归 k_timer_start 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-06-048）：核对 WAKE_PIN 复用、k_timer/configUSE_TICKLESS_IDLE 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：看门狗与故障安全的优先级与抢占配置

对 看门狗与故障安全 的 优先级与抢占配置 做稳定性测试，R06-SW-06-048 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-SW-06-048 的复核表里，看门狗与故障安全 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-06-048 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-06-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 6.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-06-048 的数值口径为 datasheet，在 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 100 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WAKE_PIN 与 configUSE_TICKLESS_IDLE。

## 知识点 4：看门狗与故障安全验收清单与归档

量产前复核 看门狗与故障安全，R06-SW-06-048 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。交付 看门狗与故障安全 的 优先级与抢占配置 之前，R06-SW-06-048 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-06-048 交付前逐项勾选：
- [ ] 确认 看门狗与故障安全 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-048 已归档。
- [ ] 核对 R06-SW-06-048 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 configUSE_TICKLESS_IDLE，确认 k_timer_start 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-048 的 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 100 Hz 与 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 48% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-SW-06-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-048 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-048）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 看门狗与故障安全 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：一步一验：看门狗与故障安全的优先级与抢占配置

在 基础 实现中，R06-SW-06-048 把 看门狗与故障安全 的关键参数写成配置常量，禁止把 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 100 Hz 散落在多个文件。R06-SW-06-048 将 看门狗与故障安全 的 优先级与抢占配置 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-06-048）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-048 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_timer、configUSE_TICKLESS_IDLE，调用 k_timer_start 并立即读回。
4. 以 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 100 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 vTaskDelay 输出，按 R06-SW-06-048 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-048）。

- 主代码示例（R06-SW-06-048，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-06-048 | 看门狗与故障安全 | 优先级与抢占配置 | 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 100 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    15
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_timer / configUSE_TICKLESS_IDLE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 WDT_IRQHandler */
    /* 3) 平台入口：k_timer_start */
k_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 configUSE_TICKLESS_IDLE */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=15/31, stack=192 words (768 B) */
    /* 条件：看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 100 Hz；队列 64 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-048 reg=k_timer pin=WAKE_PIN irq=WDT_IRQHandler */
/* 低功耗：看门狗 100 ms，休眠 8.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-SW-06-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-048 台架/跟踪检查：看门狗与故障安全 / 优先级与抢占配置
# 期望：看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 100 Hz；k_timer 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 configUSE_TICKLESS_IDLE 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET，再记录 5 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 5 µs、栈水位 96 words
echo "case=R06-SW-06-048 batch=SW-06 topic=rtos pin=WAKE_PIN irq=WDT_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-06-048：基础 验证中 看门狗与故障安全 触发“errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY”；现场先量 3.3 V 与 WAKE_PIN，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 WDT_IRQHandler 与日志，读回 k_timer 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 100 Hz。

## 知识点 6：看门狗与故障安全原理：优先级与抢占配置与configUSE_TICKLESS_IDLE

从误差预算看，R06-SW-06-048 将 看门狗与故障安全 的 优先级与抢占配置 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。在 基础 场景，R06-SW-06-048 把 看门狗与故障安全 的 优先级与抢占配置 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-06-048）：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口（R06-SW-06-048）：看门狗与故障安全 须同时核对 WAKE_PIN、k_timer 与 configUSE_TICKLESS_IDLE 的读回条件。
- 公式展开（R06-SW-06-048）：看门狗余量=100−25=75 ms；唤醒到任务=5+1.2=6.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B。

- R06-SW-06-048 的公式口径按 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-06-048 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-048） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、133 MHz、tick 100 Hz（10000 µs）、优先级 15/31、栈 192 words（768 B）、堆 32 KB、tick 周期 10 ms、周期 2 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.2 µs、切换 8.4 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×16 B、负载 48 %、看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-06-048 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-048） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 15/31，栈 192 words，水位 96 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 7：看门狗与故障安全故障树与优先级与抢占配置错误码

如果 看门狗与故障安全 在低功耗唤醒后失效，R06-SW-06-048 检查 k_timer 是否掉电复位、时钟是否稳定与 WAKE_PIN 电平。对 看门狗与故障安全 的偶发失败，R06-SW-06-048 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-06-048 的故障与错误索引：

| 症状/错误线索（R06-SW-06-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、k_timer 未使能 | 读回 k_timer 与 configUSE_TICKLESS_IDLE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WAKE_PIN 波形与 k_timer_start 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-048 的边界测试覆盖 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 100 Hz 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-048）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET；修复前后写回复盘表。

## 交叉链接（R06-SW-06-048）

> 以下链接把 R06-SW-06-048 中的 看门狗与故障安全 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [DWT 周期计数器剖析：硬件故障与复位根因定位（验收）](/docs/hardware/r06-hw08-debug-trace/007-scheduling-14-20-fault-reset-rootcause)（硬件开发 · HW-08）
- [l5–l7 系统与实时性导学：工具链与跟踪环境（Tickless）](/docs/course/r06-cr03-level-rtos-guides/033-scheduling-03-07-rtos-toolchain-trace)（课程路线 · CR-03）
- [ESP32-H2/P4 中断与多核：内核与中断控制器实例（量产）](/docs/chips/r06-ch02-esp-freertos/027-isr-priority-05-01-core-nvic-instances)（芯片专栏 · CH-02）
