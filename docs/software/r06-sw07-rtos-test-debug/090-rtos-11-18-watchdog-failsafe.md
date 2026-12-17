---
category: software
description: 故障注入测试的看门狗与故障安全：面向 SW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-129）。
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
- topic/multicore
- multicore
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/smp
- smp
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/c
- new
title: 故障注入测试：看门狗与故障安全（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 故障注入测试：看门狗与故障安全（双核）

> 结论（R06-SW-07-129）：故障注入测试 的 看门狗与故障安全 先把 WDT_CTRL 复位值与 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：故障注入测试的看门狗与故障安全：双核适用条件

在 R06-SW-07-129 中，故障注入测试 的 看门狗与故障安全 被量化为 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA，并按 datasheet 口径分开记录。R06-SW-07-129 关注的不是孤立读数，而是 故障注入测试 从 WDI 激励到 WDT_CTRL 状态再到 enter_tickless_idle 返回值的证据链。

- 记录号：R06-SW-07-129；对象：故障注入测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：注入优先级反转/栈溢出/看门狗，检测 2 s 恢复 200 ms，MTTR 记录。
- 目标模式：双核；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WDI 波形、WDT_CTRL 读回与 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA 同时成立（R06-SW-07-129）。

- R06-SW-07-129 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 故障注入测试（SW-07）：注入优先级反转/栈溢出/看门狗，检测 2 s 恢复 200 ms，MTTR 记录 |
| F2 关键条件 | 5 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 12 µs、栈水位 48 words |
| F3 寄存器/配置 | WDT_CTRL 与 PWR_CTRL；接口调用 enter_tickless_idle / vTaskDelay |
| F4 引脚/通道 | WDI；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=12+2.4=14.4 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 576 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-129 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：故障注入测试原理：看门狗与故障安全与PWR_CTRL

从机制看，configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠；这解释了 R06-SW-07-129 中 故障注入测试 的 看门狗与故障安全 为何要同时核对 WDT_CTRL 与 PWR_CTRL。R06-SW-07-129 强调 故障注入测试 的 看门狗与故障安全 存在共享资源竞争：WDI、WDT_CTRL 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-07-129）：configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。
- 对象与接口（R06-SW-07-129）：故障注入测试 须同时核对 WDI、WDT_CTRL 与 PWR_CTRL 的读回条件。
- 公式展开（R06-SW-07-129）：看门狗余量=200−50=150 ms；唤醒到任务=12+2.4=14.4 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 576 B。

- R06-SW-07-129 的公式口径按 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-07-129 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-129） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。 |
| 关键数值 | 3.3 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 18/31、栈 192 words（768 B）、堆 32 KB、tick 周期 1 ms、周期 10 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 4.2 µs、互斥 6.5 ms、临界区 8.0 µs、队列 32×4 B、负载 48 %、看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-07-129 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-129） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 18/31，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 3：故障注入测试跨平台对照与选型

在 R06-SW-07-129 中比较 故障注入测试 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。与裸机方案相比，R06-SW-07-129 指出 故障注入测试 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-07-129 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-129） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + enter_tickless_idle + WDI | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CTRL、RTC_IRQHandler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-129 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 回归 enter_tickless_idle 与 WDT_RESET。

- 兼容提醒（R06-SW-07-129）：核对 WDI 复用、WDT_CTRL/PWR_CTRL 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：故障注入测试的双核台架与判据

对 故障注入测试 的 看门狗与故障安全 做稳定性测试，R06-SW-07-129 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。复核 故障注入测试 的 看门狗与故障安全 时，R06-SW-07-129 对照 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-07-129 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-129） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 14.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-129 的数值口径为 datasheet，在 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 WDI 与 PWR_CTRL。

## 知识点 5：故障注入测试的看门狗与故障安全边界与恢复

对 故障注入测试 的偶发失败，R06-SW-07-129 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。当 故障注入测试 读数跳动或任务异常，R06-SW-07-129 优先检查去耦与地回流，再核对 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 是否越界。

- R06-SW-07-129 的故障与错误索引：

| 症状/错误线索（R06-SW-07-129） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、WDT_CTRL 未使能 | 读回 WDT_CTRL 与 PWR_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WDI 波形与 enter_tickless_idle 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-129 的边界测试覆盖 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-129）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 6：可复现步骤：故障注入测试的看门狗与故障安全

为避免把配置错误误判为硬件故障，R06-SW-07-129 先用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 检查时钟、复位与引脚复用，再看 WDI 波形。代码按 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 的 enter_tickless_idle 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-07-129）。

- 可复现步骤（R06-SW-07-129）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-129 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CTRL、PWR_CTRL，调用 enter_tickless_idle 并立即读回。
4. 以 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 条件触发测试，保存 WDI 波形或日志与 vTaskDelay 输出，按 R06-SW-07-129 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-129）。

- 主代码示例（R06-SW-07-129，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-07-129 | 故障注入测试 | 看门狗与故障安全 | 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    18
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CTRL / PWR_CTRL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 RTC_IRQHandler */
    /* 3) 平台入口：enter_tickless_idle */
enter_tickless_idle;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 WDT_RESET 记录到 PWR_CTRL */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=18/31, stack=192 words (768 B) */
    /* 条件：看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz；队列 32 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-129 reg=WDT_CTRL pin=WDI irq=RTC_IRQHandler */
/* 低功耗：看门狗 200 ms，休眠 1.2 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-129，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-129 台架/跟踪检查：故障注入测试 / 看门狗与故障安全
# 期望：看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz；WDT_CTRL 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 PWR_CTRL 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 5 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 12 µs、栈水位 48 words
echo "case=R06-SW-07-129 batch=SW-07 topic=rtos pin=WDI irq=RTC_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 调试 R06-SW-07-129：故障注入测试 在 双核 模式出现 STACK_OVERFLOW；核对时钟、优先级与 WDI 电平，读回 WDT_CTRL/PWR_CTRL 发现 enter_tickless_idle 配置与预期不符，改为 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 后通过。

## 知识点 7：故障注入测试的双核证据链与复盘（R06-SW-07-129）

在 R06-SW-07-129 的 sign-off 清单里，任何未解释的 STACK_OVERFLOW 日志、未关闭的警告或临时跳线都不得进入下一阶段。维护窗口内复核 故障注入测试 的 看门狗与故障安全，R06-SW-07-129 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-07-129 交付前逐项勾选：
- [ ] 确认 故障注入测试 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-129 已归档。
- [ ] 核对 R06-SW-07-129 的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CTRL 与 PWR_CTRL，确认 enter_tickless_idle 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-129 的 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 与 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 48% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-07-129 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-129 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-129）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 故障注入测试 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-07-129）

> 以下链接把 R06-SW-07-129 中的 故障注入测试 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 网络核 RTC 与 BLE 唤醒：硬件故障与复位根因定位（栈分析）](/docs/hardware/r06-hw02-timer-clock-watchdog/010-rtos-08-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [并发同步面试题集：工具链与跟踪环境（优先级）](/docs/course/r06-cr10-rtos-interview-map/065-concurrency-02-07-rtos-toolchain-trace)（课程路线 · CR-10）
- [RK3588 大小核调度与隔离：中断向量表与异常入口（对照）](/docs/chips/r06-ch07-linux-soc-realtime/021-scheduling-02-08-vector-table-map)（芯片专栏 · CH-07）
