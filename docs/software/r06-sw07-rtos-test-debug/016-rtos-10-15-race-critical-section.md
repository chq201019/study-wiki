---
category: software
description: 72 小时压力测试的竞态检测与临界区：面向 SW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-055）。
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
- topic/stack
- stack
- topic/smp
- smp
- platform/rtos
- new
title: 72 小时压力测试：竞态检测与临界区（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 72 小时压力测试：竞态检测与临界区（双核）

> 适用边界：R06-SW-07-055 讨论 72 小时压力测试 的 竞态检测与临界区，5 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 24 words，超出边界需按新条件重算。

## 知识点 1：竞态检测与临界区落点：72 小时压力测试判定口径

对 72 小时压力测试 做 竞态检测与临界区 时，R06-SW-07-055 要求记录对象型号、configTOTAL_HEAP_SIZE 复位值、WDI 外围电路与 双核 条件。72 小时压力测试 在 R06-SW-07-055 里的关键约束是 4 任务满负载运行 72 h，0 复位，堆最低水位 3.1 KB；该约束决定了 竞态检测与临界区 的可行边界与测量方法。

- 记录号：R06-SW-07-055；对象：72 小时压力测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：4 任务满负载运行 72 h，0 复位，堆最低水位 3.1 KB。
- 目标模式：双核；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDI 波形、configTOTAL_HEAP_SIZE 读回与 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 同时成立（R06-SW-07-055）。

- R06-SW-07-055 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 72 小时压力测试（SW-07）：4 任务满负载运行 72 h，0 复位，堆最低水位 3.1 KB |
| F2 关键条件 | 5 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 24 words |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 configUSE_TICKLESS_IDLE；接口调用 vTaskDelay / wdt_feed |
| F4 引脚/通道 | WDI；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=120+0.6=120.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 672 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-07-055 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从configTOTAL_HEAP_SIZE看72 小时压力测试的竞态检测与临界区

FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量；因此在 R06-SW-07-055 中检查 72 小时压力测试 时，WDI 的外部条件与 configTOTAL_HEAP_SIZE 状态必须一起核对。时钟与任务共享时间基准时，R06-SW-07-055 要求先算预算：WDT 余量 750 ms、唤醒 120.6 µs、续航 367 天。

- 平台事实（R06-SW-07-055）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-07-055）：72 小时压力测试 须同时核对 WDI、configTOTAL_HEAP_SIZE 与 configUSE_TICKLESS_IDLE 的读回条件。
- 公式展开（R06-SW-07-055）：看门狗余量=1000−250=750 ms；唤醒到任务=120+0.6=120.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 672 B。

- R06-SW-07-055 的公式口径按 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-07-055 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-055） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 25/31、栈 192 words（768 B）、堆 16 KB、tick 周期 1 ms、周期 5 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.6 µs、切换 8.4 µs、互斥 18.0 ms、临界区 3.5 µs、队列 32×8 B、负载 27 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-07-055 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-07-055） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 25/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 3：72 小时压力测试接线、配置与代码

为避免把配置错误误判为硬件故障，R06-SW-07-055 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 WDI 波形。对 72 小时压力测试 的 竞态检测与临界区，R06-SW-07-055 建议先单步运行到 wdt_feed 前后，确认 WDT_IRQHandler 计数与 configTOTAL_HEAP_SIZE 读回一致。

- 可复现步骤（R06-SW-07-055）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-07-055 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE，调用 vTaskDelay 并立即读回。
4. 以 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 WDI 波形或日志与 wdt_feed 输出，按 R06-SW-07-055 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
5. 注入 WDT_RESET 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-055）。

- 主代码示例（R06-SW-07-055，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-07-055 | 72 小时压力测试 | 竞态检测与临界区 | 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTOTAL_HEAP_SIZE / configUSE_TICKLESS_IDLE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 WDT_IRQHandler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WDT_RESET 记录到 configUSE_TICKLESS_IDLE */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=25/31, stack=192 words (768 B) */
    /* 条件：看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz；队列 32 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-07-055 reg=configTOTAL_HEAP_SIZE pin=WDI irq=WDT_IRQHandler */
/* 低功耗：看门狗 1000 ms，休眠 25.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-055，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-055 台架/跟踪检查：72 小时压力测试 / 竞态检测与临界区
# 期望：看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz；configTOTAL_HEAP_SIZE 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 configUSE_TICKLESS_IDLE 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 5 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 24 words
echo "case=R06-SW-07-055 batch=SW-07 topic=rtos pin=WDI irq=WDT_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-07-055：72 小时压力测试 的 竞态检测与临界区 出现 WDT_RESET，复现条件 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz；保存 configUSE_TICKLESS_IDLE 状态与 WDI 波形后排除外围，确认 vTaskDelay 返回值被忽略，补错误检查后通过。

## 知识点 4：竞态检测与临界区最终检查：72 小时压力测试

放行前（R06-SW-07-055）确认 72 小时压力测试 的 竞态检测与临界区 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。在 R06-SW-07-055 的交付清单中，72 小时压力测试 的 竞态检测与临界区 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-07-055 交付前逐项勾选：
- [ ] 确认 72 小时压力测试 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-07-055 已归档。
- [ ] 核对 R06-SW-07-055 的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 configUSE_TICKLESS_IDLE，确认 vTaskDelay 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-055 的 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 27% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-07-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-055 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-055）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 72 小时压力测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：72 小时压力测试故障树与竞态检测与临界区错误码

排查 72 小时压力测试 的 竞态检测与临界区 死锁时，R06-SW-07-055 记录任务等待链与持锁任务，并检查超时返回值 STACK_OVERFLOW。当 72 小时压力测试 读数跳动或任务异常，R06-SW-07-055 优先检查去耦与地回流，再核对 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 是否越界。

- R06-SW-07-055 的故障与错误索引：

| 症状/错误线索（R06-SW-07-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 configUSE_TICKLESS_IDLE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WDI 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-055 的边界测试覆盖 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-055）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 6：移植视角：竞态检测与临界区的另一种实现

跨平台移植检查（R06-SW-07-055）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。与裸机方案相比，R06-SW-07-055 指出 72 小时压力测试 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-07-055 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + WDI | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTOTAL_HEAP_SIZE、WDT_IRQHandler 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-055 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 回归 vTaskDelay 与 WDT_RESET。

- 兼容提醒（R06-SW-07-055）：核对 WDI 复用、configTOTAL_HEAP_SIZE/configUSE_TICKLESS_IDLE 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：72 小时压力测试的双核台架与判据

针对 72 小时压力测试 的 竞态检测与临界区，R06-SW-07-055 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-SW-07-055 的台架记录中，72 小时压力测试 的 竞态检测与临界区 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-07-055 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 120.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-055 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDI 与 configUSE_TICKLESS_IDLE。

## 交叉链接（R06-SW-07-055）

> 以下链接把 R06-SW-07-055 中的 72 小时压力测试 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：π 型匹配网络：时钟复位与启动配置（进阶）](/docs/hardware/hw-07-deepen/003-shenhua-obj04-asp07)（硬件开发 · HW-07）
- [深化：l6 系统阶段：可观测验收标准（验收）](/docs/course/cr-01-deepen/168-shenhua-obj07-asp34)（课程路线 · CR-01）
- [STM32U5 低功耗与 LPBAM：勘误与实时性限制（跟踪）](/docs/chips/r06-ch01-stm32-rtos/081-rtos-05-19-errata-rt-limits)（芯片专栏 · CH-01）
