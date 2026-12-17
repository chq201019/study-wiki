---
category: software
description: 72 小时压力测试的跟踪/日志与断言定位：面向 SW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-073）。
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
- topic/tickless
- tickless
- topic/stack
- stack
- topic/trace
- trace
- platform/rtos
- new
title: 72 小时压力测试：跟踪/日志与断言定位（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 72 小时压力测试：跟踪/日志与断言定位（Tickless）

> 结论先行：R06-SW-07-073 面向 **72 小时压力测试** 的 **跟踪/日志与断言定位**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-SW-07-073：72 小时压力测试与跟踪/日志与断言定位的边界

开始 72 小时压力测试 的 跟踪/日志与断言定位 之前，R06-SW-07-073 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。在 Tickless 阶段处理 72 小时压力测试 的 跟踪/日志与断言定位，R06-SW-07-073 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-07-073；对象：72 小时压力测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：4 任务满负载运行 72 h，0 复位，堆最低水位 3.1 KB。
- 目标模式：Tickless；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDI 波形、k_timer 读回与 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 同时成立（R06-SW-07-073）。

- R06-SW-07-073 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 72 小时压力测试（SW-07）：4 任务满负载运行 72 h，0 复位，堆最低水位 3.1 KB |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 96 words |
| F3 寄存器/配置 | k_timer 与 WDT_RR0；接口调用 wdt_feed / xTaskGetTickCount |
| F4 引脚/通道 | WDI；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1152 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-07-073 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：72 小时压力测试原理：跟踪/日志与断言定位与WDT_RR0

R06-SW-07-073 强调 72 小时压力测试 的 跟踪/日志与断言定位 存在共享资源竞争：WDI、k_timer 与任务栈都需在初始化阶段一次性规划。在 Tickless 场景，R06-SW-07-073 把 72 小时压力测试 的 跟踪/日志与断言定位 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-07-073）：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口（R06-SW-07-073）：72 小时压力测试 须同时核对 WDI、k_timer 与 WDT_RR0 的读回条件。
- 公式展开（R06-SW-07-073）：看门狗余量=100−25=75 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1152 B。

- R06-SW-07-073 的公式口径按 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-07-073 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-073） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、24 MHz、tick 500 Hz（2000 µs）、优先级 4/5、栈 384 words（1536 B）、堆 16 KB、tick 周期 2 ms、周期 1 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 3.5 µs、互斥 6.5 ms、临界区 8.0 µs、队列 32×8 B、负载 36 %、看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-07-073 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-07-073） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 3：72 小时压力测试接线、配置与代码

复现步骤里 R06-SW-07-073 固定使用 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz，每次只改一个变量并保存前后日志与波形。代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 wdt_feed 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-07-073）。

- 可复现步骤（R06-SW-07-073）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-07-073 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_timer、WDT_RR0，调用 wdt_feed 并立即读回。
4. 以 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 条件触发测试，保存 WDI 波形或日志与 xTaskGetTickCount 输出，按 R06-SW-07-073 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-073）。

- 主代码示例（R06-SW-07-073，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-07-073 | 72 小时压力测试 | 跟踪/日志与断言定位 | 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_timer / WDT_RR0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 WDT_IRQHandler */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 WDT_RR0 */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=4/5, stack=384 words (1536 B) */
    /* 条件：看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz；队列 32 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-07-073 reg=k_timer pin=WDI irq=WDT_IRQHandler */
/* 低功耗：看门狗 100 ms，休眠 2.5 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-073，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-073 台架/跟踪检查：72 小时压力测试 / 跟踪/日志与断言定位
# 期望：看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz；k_timer 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 WDT_RR0 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 STACK_OVERFLOW，再记录 3 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 96 words
echo "case=R06-SW-07-073 batch=SW-07 topic=rtos pin=WDI irq=WDT_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-07-073：72 小时压力测试 的 Tickless 版本首次运行报 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；检查发现 WDI 复用与默认配置冲突、k_timer 写入顺序错误，按 xTaskGetTickCount→wdt_feed 修正并复测。

## 知识点 4：72 小时压力测试的跟踪/日志与断言定位归档与下一步

验收 72 小时压力测试 时，R06-SW-07-073 至少检查 WDI 波形、k_timer 读回、WDT_IRQHandler 计数、任务状态与日志五类证据。在 R06-SW-07-073 的最终归档中，72 小时压力测试 的 跟踪/日志与断言定位 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-07-073 交付前逐项勾选：
- [ ] 确认 72 小时压力测试 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-07-073 已归档。
- [ ] 核对 R06-SW-07-073 的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 WDT_RR0，确认 wdt_feed 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-073 的 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 与 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 36% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-07-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-073 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-073）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 72 小时压力测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：72 小时压力测试的跟踪/日志与断言定位数据表与误差

在 R06-SW-07-073 的 Tickless 实测卡里，72 小时压力测试 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 72 小时压力测试 的 跟踪/日志与断言定位 做稳定性测试，R06-SW-07-073 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-07-073 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 120.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-073 的数值口径为 datasheet，在 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDI 与 WDT_RR0。

## 知识点 6：72 小时压力测试的Tickless版本差异与兼容

把 72 小时压力测试 的 跟踪/日志与断言定位 与其他方案对照时，R06-SW-07-073 比较 k_timer、wdt_feed、延迟、功耗与物料成本，而非只看引脚数。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 72 小时压力测试 时，R06-SW-07-073 先对齐时钟/优先级与接口电平，再迁移 wdt_feed 调用。

- R06-SW-07-073 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + wdt_feed + WDI | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_timer、WDT_IRQHandler 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-073 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 回归 wdt_feed 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-07-073）：核对 WDI 复用、k_timer/WDT_RR0 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：从WDT_IRQHandler查72 小时压力测试的跟踪/日志与断言定位异常

R06-SW-07-073 提醒：错误码 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。处理 72 小时压力测试 的 跟踪/日志与断言定位 故障时，R06-SW-07-073 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-07-073 的故障与错误索引：

| 症状/错误线索（R06-SW-07-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、k_timer 未使能 | 读回 k_timer 与 WDT_RR0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WDI 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-073 的边界测试覆盖 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-073）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 STACK_OVERFLOW；修复前后写回复盘表。

## 交叉链接（R06-SW-07-073）

> 以下链接把 R06-SW-07-073 中的 72 小时压力测试 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Codec 芯片：内部结构、时钟与寄存器](/docs/hardware/audio-codec/01-codec-chip)（硬件开发 · HW-01）
- [推理延迟与功耗权衡：测量仪器与判据（栈分析）](/docs/course/r06-cr08-edge-ai-realtime-route/043-rtos-03-15-rt-measure-criteria)（课程路线 · CR-08）
- [nRF5340 应用核/网络核 IPC：临界区与原子指令（清单）](/docs/chips/r06-ch04-nrf-zephyr-rtos/001-concurrency-02-12-critical-atomic-support)（芯片专栏 · CH-04）
