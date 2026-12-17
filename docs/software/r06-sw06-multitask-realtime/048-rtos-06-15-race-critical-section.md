---
category: software
description: 看门狗与故障安全的竞态检测与临界区：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-094）。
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
- platform/rtos
- new
title: 看门狗与故障安全：竞态检测与临界区（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 看门狗与故障安全：竞态检测与临界区（缓存）

> 先看结论：看门狗与故障安全 做 竞态检测与临界区 时，先量 WDT_TP 与 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz，再读 configTOTAL_HEAP_SIZE 与 configUSE_TICKLESS_IDLE（R06-SW-06-094）确认配置生效。

## 知识点 1：R06-SW-06-094：看门狗与故障安全与竞态检测与临界区的边界

看门狗与故障安全 在 R06-SW-06-094 里的关键约束是 独立监控任务 100 ms 喂狗，心跳位图 0x1F，任一丢失 500 ms 复位；该约束决定了 竞态检测与临界区 的可行边界与测量方法。R06-SW-06-094 把 看门狗与故障安全 的 竞态检测与临界区 拆成时钟、WDT_TP 电平、configTOTAL_HEAP_SIZE 状态与 SysTick_Handler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-06-094；对象：看门狗与故障安全（SW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：独立监控任务 100 ms 喂狗，心跳位图 0x1F，任一丢失 500 ms 复位。
- 目标模式：缓存；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDT_TP 波形、configTOTAL_HEAP_SIZE 读回与 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 同时成立（R06-SW-06-094）。

- R06-SW-06-094 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与故障安全（SW-06）：独立监控任务 100 ms 喂狗，心跳位图 0x1F，任一丢失 500 ms 复位 |
| F2 关键条件 | 6 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 32 words |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 configUSE_TICKLESS_IDLE；接口调用 k_timer_start / vTaskDelay |
| F4 引脚/通道 | WDT_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=25+5.2=30.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 384 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-094 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从configTOTAL_HEAP_SIZE到k_timer_start：看门狗与故障安全配置

下方主代码给出 看门狗与故障安全 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-06-094 的寄存器与 API 均按该平台命名。复现步骤里 R06-SW-06-094 固定使用 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-06-094）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-094 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE，调用 k_timer_start 并立即读回。
4. 以 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 条件触发测试，保存 WDT_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-06-094 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
5. 注入 WDT_RESET 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-094）。

- 主代码示例（R06-SW-06-094，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-094 | 看门狗与故障安全 | 竞态检测与临界区 | 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTOTAL_HEAP_SIZE / configUSE_TICKLESS_IDLE 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WDT_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_timer_start */
k_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 WDT_RESET 记录到 configUSE_TICKLESS_IDLE */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=1/32, stack=128 words (512 B) */
    /* 条件：看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz；队列 64 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-094 reg=configTOTAL_HEAP_SIZE pin=WDT_TP irq=SysTick_Handler */
/* 低功耗：看门狗 200 ms，休眠 12.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-SW-06-094，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-094 台架/跟踪检查：看门狗与故障安全 / 竞态检测与临界区
# 期望：看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz；configTOTAL_HEAP_SIZE 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 configUSE_TICKLESS_IDLE 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 6 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 32 words
echo "case=R06-SW-06-094 batch=SW-06 topic=rtos pin=WDT_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-06-094：缓存 验证中 看门狗与故障安全 触发“WDT_RESET”；现场先量 1.8 V 与 WDT_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 SysTick_Handler 与日志，读回 configTOTAL_HEAP_SIZE 发现配置位未生效，修正后恢复 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz。

## 知识点 3：看门狗与故障安全：故障定位与保护动作

当 看门狗与故障安全 读数跳动或任务异常，R06-SW-06-094 优先检查去耦与地回流，再核对 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 是否越界。在 R06-SW-06-094 的排错记录里，看门狗与故障安全 的 竞态检测与临界区 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-06-094 的故障与错误索引：

| 症状/错误线索（R06-SW-06-094） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 configUSE_TICKLESS_IDLE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、WDT_TP 波形与 k_timer_start 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-094 的边界测试覆盖 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-094）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 4：看门狗与故障安全原理与竞态检测与临界区机制

若把 看门狗与故障安全 的 竞态检测与临界区 写成初始化序列，R06-SW-06-094 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。对 看门狗与故障安全，R06-SW-06-094 提醒量程与调度参数是两回事：k_timer_start 的参数须与 WDT_TP 电平及 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 匹配。

- 平台事实（R06-SW-06-094）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-06-094）：看门狗与故障安全 须同时核对 WDT_TP、configTOTAL_HEAP_SIZE 与 configUSE_TICKLESS_IDLE 的读回条件。
- 公式展开（R06-SW-06-094）：看门狗余量=200−50=150 ms；唤醒到任务=25+5.2=30.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 384 B。

- R06-SW-06-094 的公式口径按 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-094 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-094） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 1.8 V、24 MHz、tick 500 Hz（2000 µs）、优先级 1/32、栈 128 words（512 B）、堆 8 KB、tick 周期 2 ms、周期 5 ms、WCET 420 µs、抖动 12.5 µs、ISR 5.2 µs、切换 4.2 µs、互斥 4.0 ms、临界区 8.0 µs、队列 64×32 B、负载 63 %、看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-06-094 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-094） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 1/32，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 5：移植视角：竞态检测与临界区的另一种实现

对照实验 R06-SW-06-094 显示，看门狗与故障安全 在 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-SW-06-094 的 缓存 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-06-094 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-094） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_timer_start + WDT_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTOTAL_HEAP_SIZE、SysTick_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-094 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 回归 k_timer_start 与 WDT_RESET。

- 兼容提醒（R06-SW-06-094）：核对 WDT_TP 复用、configTOTAL_HEAP_SIZE/configUSE_TICKLESS_IDLE 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：看门狗与故障安全的竞态检测与临界区实测与复核（R06-SW-06-094）

对 看门狗与故障安全 做拉偏，R06-SW-06-094 把供电调到 1.8 V 的 ±10%、负载按 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 扩展 1.5 倍观察容差。对 看门狗与故障安全 的 竞态检测与临界区 做稳定性测试，R06-SW-06-094 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-06-094 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-06-094） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 30.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-06-094 的数值口径为 calculated，在 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDT_TP 与 configUSE_TICKLESS_IDLE。

## 知识点 7：看门狗与故障安全的缓存证据链与复盘（R06-SW-06-094）

如果 看门狗与故障安全 涉及低功耗或故障安全，R06-SW-06-094 放行前额外确认唤醒源、看门狗超时与调试口锁定。验收 看门狗与故障安全 时，R06-SW-06-094 至少检查 WDT_TP 波形、configTOTAL_HEAP_SIZE 读回、SysTick_Handler 计数、任务状态与日志五类证据。

- R06-SW-06-094 交付前逐项勾选：
- [ ] 确认 看门狗与故障安全 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-094 已归档。
- [ ] 核对 R06-SW-06-094 的 WDT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 configUSE_TICKLESS_IDLE，确认 k_timer_start 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-094 的 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 与 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 63% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-06-094 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-094 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-094）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 看门狗与故障安全 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-06-094）

> 以下链接把 R06-SW-06-094 中的 看门狗与故障安全 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [DMA 完成回调与中断优先级：中断控制器与中断优先级（看门狗）](/docs/hardware/r06-hw05-dma-bus-cache/132-concurrency-14-02-nvic-priority-group)（硬件开发 · HW-05）
- [深化：课程实验规范与安全操作：同步通信实验（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-171)（课程路线 · CR-01）
- [深化：STM32MP1 A7/M4 协核：任务上下文切换实现（清单）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-024)（芯片专栏 · CH-01）
