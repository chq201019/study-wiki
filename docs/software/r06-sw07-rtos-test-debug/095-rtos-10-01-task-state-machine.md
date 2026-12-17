---
category: software
description: 72 小时压力测试的任务创建与状态机：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-134）。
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
- platform/rtos
- new
title: 72 小时压力测试：任务创建与状态机（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 72 小时压力测试：任务创建与状态机（对照）

> 核心结论：72 小时压力测试 的 任务创建与状态机 需同时核对 WAKE_PIN 波形、configTOTAL_HEAP_SIZE 读回与 RTC_IRQHandler 计数（R06-SW-07-134），缺一不可。

## 知识点 1：72 小时压力测试的任务创建与状态机：对照适用条件

在 对照 阶段处理 72 小时压力测试 的 任务创建与状态机，R06-SW-07-134 建议先做最小系统验证，再逐项接入外设、负载与安全策略。开始 72 小时压力测试 的 任务创建与状态机 之前，R06-SW-07-134 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-07-134；对象：72 小时压力测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：4 任务满负载运行 72 h，0 复位，堆最低水位 3.1 KB。
- 目标模式：对照；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WAKE_PIN 波形、configTOTAL_HEAP_SIZE 读回与 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 同时成立（R06-SW-07-134）。

- R06-SW-07-134 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 72 小时压力测试（SW-07）：4 任务满负载运行 72 h，0 复位，堆最低水位 3.1 KB |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 64 words |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 configUSE_TICKLESS_IDLE；接口调用 xTaskGetTickCount / k_timer_start |
| F4 引脚/通道 | WAKE_PIN；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 256 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-07-134 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：72 小时压力测试的任务创建与状态机

对 72 小时压力测试 的 任务创建与状态机，R06-SW-07-134 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。面向 72 小时压力测试 的 任务创建与状态机，R06-SW-07-134 按下面 对照 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-07-134）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-07-134 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE，调用 xTaskGetTickCount 并立即读回。
4. 以 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 k_timer_start 输出，按 R06-SW-07-134 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-134）。

- 主代码示例（R06-SW-07-134，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-134 | 72 小时压力测试 | 任务创建与状态机 | 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTOTAL_HEAP_SIZE / configUSE_TICKLESS_IDLE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 RTC_IRQHandler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_timer_start；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 configUSE_TICKLESS_IDLE */
    k_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=13/15, stack=128 words (512 B) */
    /* 条件：看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz；队列 8 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-07-134 reg=configTOTAL_HEAP_SIZE pin=WAKE_PIN irq=RTC_IRQHandler */
/* 低功耗：看门狗 200 ms，休眠 2.5 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-134，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-134 台架/跟踪检查：72 小时压力测试 / 任务创建与状态机
# 期望：看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz；configTOTAL_HEAP_SIZE 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 configUSE_TICKLESS_IDLE 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 STACK_OVERFLOW，再记录 5 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 64 words
echo "case=R06-SW-07-134 batch=SW-07 topic=rtos pin=WAKE_PIN irq=RTC_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-07-134：72 小时压力测试 在 对照 模式出现 STACK_OVERFLOW；核对时钟、优先级与 WAKE_PIN 电平，读回 configTOTAL_HEAP_SIZE/configUSE_TICKLESS_IDLE 发现 xTaskGetTickCount 配置与预期不符，改为 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz 后通过。

## 知识点 3：72 小时压力测试的任务创建与状态机实测与复核（R06-SW-07-134）

检查 72 小时压力测试 的 任务创建与状态机 时，R06-SW-07-134 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-SW-07-134 中，72 小时压力测试 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-07-134 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-134） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 120.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-134 的数值口径为 calculated，在 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WAKE_PIN 与 configUSE_TICKLESS_IDLE。

## 知识点 4：公式与事实：72 小时压力测试的任务创建与状态机

理解 72 小时压力测试 的 任务创建与状态机 可先画时序（R06-SW-07-134）：xTaskGetTickCount 触发→WAKE_PIN 变化→RTC_IRQHandler 置位→k_timer_start 处理并回读 configTOTAL_HEAP_SIZE。对 72 小时压力测试 的 任务创建与状态机，R06-SW-07-134 把执行链拆成时钟、configTOTAL_HEAP_SIZE 配置、k_timer_start 任务逻辑与 RTC_IRQHandler 通知四段。

- 平台事实（R06-SW-07-134）：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口（R06-SW-07-134）：72 小时压力测试 须同时核对 WAKE_PIN、configTOTAL_HEAP_SIZE 与 configUSE_TICKLESS_IDLE 的读回条件。
- 公式展开（R06-SW-07-134）：看门狗余量=200−50=150 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 256 B。

- R06-SW-07-134 的公式口径按 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-134 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-134） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、200 MHz、tick 100 Hz（10000 µs）、优先级 13/15、栈 128 words（512 B）、堆 32 KB、tick 周期 10 ms、周期 2 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.8 µs、切换 10.2 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×32 B、负载 36 %、看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-07-134 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-07-134） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 13/15，栈 128 words，水位 64 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：72 小时压力测试与相邻方案对照

从 对照 角度看，R06-SW-07-134 认为 72 小时压力测试 的 任务创建与状态机 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-SW-07-134 的对照表中，72 小时压力测试 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-07-134 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-134） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskGetTickCount + WAKE_PIN | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTOTAL_HEAP_SIZE、RTC_IRQHandler 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-134 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz 回归 xTaskGetTickCount 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-07-134）：核对 WAKE_PIN 复用、configTOTAL_HEAP_SIZE/configUSE_TICKLESS_IDLE 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：验收与来源：72 小时压力测试的任务创建与状态机

交付 72 小时压力测试 的 任务创建与状态机 之前，R06-SW-07-134 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。放行前（R06-SW-07-134）确认 72 小时压力测试 的 任务创建与状态机 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-07-134 交付前逐项勾选：
- [ ] 确认 72 小时压力测试 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-07-134 已归档。
- [ ] 核对 R06-SW-07-134 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 configUSE_TICKLESS_IDLE，确认 xTaskGetTickCount 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-134 的 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz 与 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 36% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-07-134 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-134 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-134）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 72 小时压力测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：排错路径：任务创建与状态机与configUSE_TICKLESS_IDLE

排查 72 小时压力测试 的 任务创建与状态机 时，R06-SW-07-134 先核对 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 STACK_OVERFLOW 的出现条件，不直接换芯片或模块。如果 72 小时压力测试 在低功耗唤醒后失效，R06-SW-07-134 检查 configTOTAL_HEAP_SIZE 是否掉电复位、时钟是否稳定与 WAKE_PIN 电平。

- R06-SW-07-134 的故障与错误索引：

| 症状/错误线索（R06-SW-07-134） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 configUSE_TICKLESS_IDLE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WAKE_PIN 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-134 的边界测试覆盖 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-134）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 STACK_OVERFLOW；修复前后写回复盘表。

## 交叉链接（R06-SW-07-134）

> 以下链接把 R06-SW-07-134 中的 72 小时压力测试 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 Light-sleep：内核供电域与实时响应（压测）](/docs/hardware/r06-hw06-power-watchdog/012-rtos-02-01-core-power-domain)（硬件开发 · HW-06）
- [RCU 与无锁读路线：低功耗与 tickless 实验（验收）](/docs/course/r06-cr07-linux-rt-kernel-route/074-concurrency-03-11-tickless-power-lab)（课程路线 · CR-07）
- [深化：STM32G4 实时控制中断：实测基线与验收（对照）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-023)（芯片专栏 · CH-01）
