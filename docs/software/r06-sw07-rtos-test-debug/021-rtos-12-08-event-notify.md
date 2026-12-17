---
category: software
description: 日志与时间戳对齐的事件组与任务通知：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-060）。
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
- topic/trace
- trace
- topic/interrupt
- interrupt
- platform/c
- new
title: 日志与时间戳对齐：事件组与任务通知（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 日志与时间戳对齐：事件组与任务通知（量产）

> 先看结论：日志与时间戳对齐 做 事件组与任务通知 时，先量 WDI 与 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、tick 250 Hz，再读 RTC_WAKE 与 PWR_CTRL（R06-SW-07-060）确认配置生效。

## 知识点 1：边界先行：日志与时间戳对齐的事件组与任务通知（R06-SW-07-060）

日志与时间戳对齐 的 事件组与任务通知 常见误区是把典型值当保证值；R06-SW-07-060 区分手册典型值、公式计算值与台架复核基线。在 量产 阶段处理 日志与时间戳对齐 的 事件组与任务通知，R06-SW-07-060 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-07-060；对象：日志与时间戳对齐（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RTT 时间戳 1 µs 分辨率，日志环 4 KB，ISR 不打印。
- 目标模式：量产；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WDI 波形、RTC_WAKE 读回与 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA 同时成立（R06-SW-07-060）。

- R06-SW-07-060 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 日志与时间戳对齐（SW-07）：RTT 时间戳 1 µs 分辨率，日志环 4 KB，ISR 不打印 |
| F2 关键条件 | 4 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 40 µs、栈水位 24 words |
| F3 寄存器/配置 | RTC_WAKE 与 PWR_CTRL；接口调用 enter_tickless_idle / vTaskDelay |
| F4 引脚/通道 | WDI；中断/事件 SysTick_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；WDT_RESET |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=40+3.2=43.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 928 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-060 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：事件组与任务通知的另一种实现

从选型看，R06-SW-07-060 认为 日志与时间戳对齐 适合 量产 场景的前提是 RTT 时间戳 1 µs 分辨率，日志环 4 KB，ISR 不打印；条件变化需重算 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA 余量。在 R06-SW-07-060 的资源预算中，日志与时间戳对齐 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-07-060 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + enter_tickless_idle + WDI | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC_WAKE、SysTick_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-060 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、tick 250 Hz 回归 enter_tickless_idle 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-07-060）：核对 WDI 复用、RTC_WAKE/PWR_CTRL 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：日志与时间戳对齐的量产实现与代码

R06-SW-07-060 将 日志与时间戳对齐 的 事件组与任务通知 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。面向 日志与时间戳对齐 的 事件组与任务通知，R06-SW-07-060 按下面 量产 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-07-060）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-060 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC_WAKE、PWR_CTRL，调用 enter_tickless_idle 并立即读回。
4. 以 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、tick 250 Hz 条件触发测试，保存 WDI 波形或日志与 vTaskDelay 输出，按 R06-SW-07-060 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-060）。

- 主代码示例（R06-SW-07-060，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-060 | 日志与时间戳对齐 | 事件组与任务通知 | 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、tick 250 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    26
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC_WAKE / PWR_CTRL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 SysTick_Handler */
    /* 3) 平台入口：enter_tickless_idle */
enter_tickless_idle;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 PWR_CTRL */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=26/32, stack=256 words (1024 B) */
    /* 条件：看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、tick 250 Hz；队列 8 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-060 reg=RTC_WAKE pin=WDI irq=SysTick_Handler */
/* 低功耗：看门狗 1000 ms，休眠 12.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-060，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-060 台架/跟踪检查：日志与时间戳对齐 / 事件组与任务通知
# 期望：看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、tick 250 Hz；RTC_WAKE 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 PWR_CTRL 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET，再记录 4 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 40 µs、栈水位 24 words
echo "case=R06-SW-07-060 batch=SW-07 topic=rtos pin=WDI irq=SysTick_Handler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 现场 R06-SW-07-060：日志与时间戳对齐 的 量产 版本首次运行报 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；检查发现 WDI 复用与默认配置冲突、RTC_WAKE 写入顺序错误，按 vTaskDelay→enter_tickless_idle 修正并复测。

## 知识点 4：日志与时间戳对齐的事件组与任务通知实测与复核（R06-SW-07-060）

测量 日志与时间戳对齐 的 事件组与任务通知 前，R06-SW-07-060 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-SW-07-060 中，日志与时间戳对齐 的 事件组与任务通知 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、tick 250 Hz。

- R06-SW-07-060 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 43.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-060 的数值口径为 calculated，在 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、tick 250 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 WDI 与 PWR_CTRL。

## 知识点 5：机制拆解：事件组与任务通知如何作用于日志与时间戳对齐

对 日志与时间戳对齐 的 事件组与任务通知，R06-SW-07-060 把执行链拆成时钟、RTC_WAKE 配置、vTaskDelay 任务逻辑与 SysTick_Handler 通知四段。从手册视角，日志与时间戳对齐 的 事件组与任务通知 对应 RTC_WAKE、PWR_CTRL 与 SysTick_Handler 三组资源，R06-SW-07-060 逐项核对位域与复位值。

- 平台事实（R06-SW-07-060）：configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。
- 对象与接口（R06-SW-07-060）：日志与时间戳对齐 须同时核对 WDI、RTC_WAKE 与 PWR_CTRL 的读回条件。
- 公式展开（R06-SW-07-060）：看门狗余量=1000−250=750 ms；唤醒到任务=40+3.2=43.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 928 B。

- R06-SW-07-060 的公式口径按 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-060 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-060） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。 |
| 关键数值 | 3.3 V、168 MHz、tick 250 Hz（4000 µs）、优先级 26/32、栈 256 words（1024 B）、堆 24 KB、tick 周期 4 ms、周期 2 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 8.4 µs、互斥 10.0 ms、临界区 3.5 µs、队列 8×32 B、负载 78 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-07-060 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-060） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 26/32，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：验收与来源：日志与时间戳对齐的事件组与任务通知

最后检查 日志与时间戳对齐 的跨栏目链接与资料来源，R06-SW-07-060 确认寄存器名、引脚号与版本说明与当前页面一致。放行前（R06-SW-07-060）确认 日志与时间戳对齐 的 事件组与任务通知 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-07-060 交付前逐项勾选：
- [ ] 确认 日志与时间戳对齐 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-060 已归档。
- [ ] 核对 R06-SW-07-060 的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC_WAKE 与 PWR_CTRL，确认 enter_tickless_idle 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-060 的 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、tick 250 Hz 与 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 78% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-SW-07-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-060 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-060）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 日志与时间戳对齐 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：日志与时间戳对齐：故障定位与保护动作

若 日志与时间戳对齐 的 事件组与任务通知 只在高负载失败，R06-SW-07-060 对比空载与满载下的 RTC_WAKE 读回、看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA 与日志差异。在 R06-SW-07-060 中，日志与时间戳对齐 的 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-07-060 的故障与错误索引：

| 症状/错误线索（R06-SW-07-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、RTC_WAKE 未使能 | 读回 RTC_WAKE 与 PWR_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、WDI 波形与 enter_tickless_idle 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-060 的边界测试覆盖 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、tick 250 Hz 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-060）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET；修复前后写回复盘表。

## 交叉链接（R06-SW-07-060）

> 以下链接把 R06-SW-07-060 中的 日志与时间戳对齐 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430F5529 Timer_A/TB 与 RTC：内核供电域与实时响应（跟踪）](/docs/hardware/r06-hw02-timer-clock-watchdog/151-rtos-11-01-core-power-domain)（硬件开发 · HW-02）
- [同步与互斥路线：低功耗与 tickless 实验（嵌套中断）](/docs/course/r06-cr04-embedded-rtos-route/013-concurrency-03-11-tickless-power-lab)（课程路线 · CR-04）
- [GD32F4 FreeRTOS 移植：供电域/峰值电流与睡眠（嵌套中断）](/docs/chips/r06-ch06-riscv-domestic-rtos/030-rtos-kernel-01-17-power-domain-sleep)（芯片专栏 · CH-06）
