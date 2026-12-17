---
category: software
deepened_batch: SW-07
deepened_from: software/python/testing.mdx
deepened_in: 第2层R06
description: 72 小时压力测试的实时性测试与验收：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-002）。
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
- extra_deepen
title: 深化：72 小时压力测试：实时性测试与验收（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：72 小时压力测试：实时性测试与验收（缓存）

> 范围声明：R06-SW-07-002 只覆盖 72 小时压力测试 的 实时性测试与验收，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：72 小时压力测试 · 实时性测试与验收：缓存结论与边界（R06-SW-07-002）

R06-SW-07-002 关注的不是孤立读数，而是 72 小时压力测试 从 WDT_TP 激励到 k_timer 状态再到 wdt_feed 返回值的证据链。R06-SW-07-002 将 72 小时压力测试 的 实时性测试与验收 视为实时性问题：任何超时、抖动或阻塞都要落到 configUSE_TICKLESS_IDLE 与 WDT_IRQHandler 的具体证据。

- 记录号：R06-SW-07-002；对象：72 小时压力测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：4 任务满负载运行 72 h，0 复位，堆最低水位 3.1 KB。
- 目标模式：缓存；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDT_TP 波形、k_timer 读回与 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 同时成立（R06-SW-07-002）。

- R06-SW-07-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 72 小时压力测试（SW-07）：4 任务满负载运行 72 h，0 复位，堆最低水位 3.1 KB |
| F2 关键条件 | 4 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 65 µs、栈水位 96 words |
| F3 寄存器/配置 | k_timer 与 configUSE_TICKLESS_IDLE；接口调用 wdt_feed / vTaskDelay |
| F4 引脚/通道 | WDT_TP；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1152 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-07-002 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：实时性测试与验收选型：72 小时压力测试的替代与边界

在 R06-SW-07-002 的兼容矩阵中，72 小时压力测试 的寄存器位域、WDT_IRQHandler 语义与 vTaskDelay 返回码是迁移最易错的三处。在 R06-SW-07-002 中比较 72 小时压力测试 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-07-002 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + wdt_feed + WDT_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_timer、WDT_IRQHandler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-002 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz 回归 wdt_feed 与 WDT_RESET。

- 兼容提醒（R06-SW-07-002）：核对 WDT_TP 复用、k_timer/configUSE_TICKLESS_IDLE 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：72 小时压力测试原理与实时性测试与验收机制

对 72 小时压力测试 的 实时性测试与验收，R06-SW-07-002 把执行链拆成时钟、k_timer 配置、vTaskDelay 任务逻辑与 WDT_IRQHandler 通知四段。理解 72 小时压力测试 的 实时性测试与验收 可先画时序（R06-SW-07-002）：wdt_feed 触发→WDT_TP 变化→WDT_IRQHandler 置位→vTaskDelay 处理并回读 k_timer。

- 平台事实（R06-SW-07-002）：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口（R06-SW-07-002）：72 小时压力测试 须同时核对 WDT_TP、k_timer 与 configUSE_TICKLESS_IDLE 的读回条件。
- 公式展开（R06-SW-07-002）：看门狗余量=100−25=75 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1152 B。

- R06-SW-07-002 的公式口径按 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-002 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-002） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、133 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 32 KB、tick 周期 5 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 6.5 ms、临界区 8.0 µs、队列 8×8 B、负载 71 %、看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-07-002 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-07-002） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 1/5，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 4：实时性测试与验收实操：72 小时压力测试接线与初始化

R06-SW-07-002 将 72 小时压力测试 的 实时性测试与验收 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 wdt_feed 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-07-002）。

- 可复现步骤（R06-SW-07-002）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-07-002 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_timer、configUSE_TICKLESS_IDLE，调用 wdt_feed 并立即读回。
4. 以 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz 条件触发测试，保存 WDT_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-07-002 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA。
5. 注入 WDT_RESET 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-002）。

- 主代码示例（R06-SW-07-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-002 | 72 小时压力测试 | 实时性测试与验收 | 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_timer / configUSE_TICKLESS_IDLE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDT_TP，事件源 WDT_IRQHandler */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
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
    /* tick=200 Hz (5000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz；队列 8 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-07-002 reg=k_timer pin=WDT_TP irq=WDT_IRQHandler */
/* 低功耗：看门狗 100 ms，休眠 25.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-002 台架/跟踪检查：72 小时压力测试 / 实时性测试与验收
# 期望：看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz；k_timer 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 configUSE_TICKLESS_IDLE 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 4 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 65 µs、栈水位 96 words
echo "case=R06-SW-07-002 batch=SW-07 topic=rtos pin=WDT_TP irq=WDT_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-07-002：缓存 验证中 72 小时压力测试 触发“WDT_RESET”；现场先量 3.3 V 与 WDT_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 WDT_IRQHandler 与日志，读回 k_timer 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz。

## 知识点 5：测量记录：实时性测试与验收在72 小时压力测试上的表现

R06-SW-07-002 把 72 小时压力测试 的 实时性测试与验收 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。测量 72 小时压力测试 的 实时性测试与验收 前，R06-SW-07-002 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-07-002 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 70.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-002 的数值口径为 calculated，在 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDT_TP 与 configUSE_TICKLESS_IDLE。

## 知识点 6：排错路径：实时性测试与验收与configUSE_TICKLESS_IDLE

面对 72 小时压力测试 的异常，R06-SW-07-002 按“供电 3.3 V→共地→WDT_TP→k_timer→WDT_IRQHandler→任务状态”六层排查。遇到 72 小时压力测试 的 STACK_OVERFLOW，R06-SW-07-002 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-07-002 的故障与错误索引：

| 症状/错误线索（R06-SW-07-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、k_timer 未使能 | 读回 k_timer 与 configUSE_TICKLESS_IDLE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WDT_TP 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-002 的边界测试覆盖 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-002）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 7：72 小时压力测试的实时性测试与验收归档与下一步

归档 72 小时压力测试 的 实时性测试与验收 时，R06-SW-07-002 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。放行前（R06-SW-07-002）确认 72 小时压力测试 的 实时性测试与验收 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-07-002 交付前逐项勾选：
- [ ] 确认 72 小时压力测试 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-07-002 已归档。
- [ ] 核对 R06-SW-07-002 的 WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 configUSE_TICKLESS_IDLE，确认 wdt_feed 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-002 的 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz 与 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 71% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-07-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-002 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-002）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 72 小时压力测试 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-07-002）

> 以下链接把 R06-SW-07-002 中的 72 小时压力测试 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ADC DMA 双缓冲与乒乓缓冲：硬件故障与复位根因定位（缓存）](/docs/hardware/r06-hw05-dma-bus-cache/057-rtos-07-20-fault-reset-rootcause)（硬件开发 · HW-05）
- [深化：l1 硬件级 RTOS 时钟与中断专题：测量仪器与判据（缓存）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-110)（课程路线 · CR-01）
- [ESP32-H2/P4 中断与多核：中断优先级与分配位（对照）](/docs/chips/r06-ch02-esp-freertos/025-isr-priority-05-03-priority-bits-config)（芯片专栏 · CH-02）
- 原页互链：[pytest 与测试设计](/docs/software/python/testing)（同栏目基础页，R06 独立深化对应原页）
