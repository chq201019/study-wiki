---
category: software
description: 日志与时间戳对齐的竞态检测与临界区：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-168）。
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
title: 日志与时间戳对齐：竞态检测与临界区（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 日志与时间戳对齐：竞态检测与临界区（对照）

> 核心结论：日志与时间戳对齐 的 竞态检测与临界区 需同时核对 WAKE_PIN 波形、WDT_CTRL 读回与 WDT_IRQHandler 计数（R06-SW-07-168），缺一不可。

## 知识点 1：日志与时间戳对齐的竞态检测与临界区：对照适用条件

对 日志与时间戳对齐 的 竞态检测与临界区，R06-SW-07-168 先把 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 写进测试配置，再让日志与仪器共用同一时间基准。把 日志与时间戳对齐 用于 对照 场景前，R06-SW-07-168 先界定边界：看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz，且 RTT 时间戳 1 µs 分辨率，日志环 4 KB，ISR 不打印。

- 记录号：R06-SW-07-168；对象：日志与时间戳对齐（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RTT 时间戳 1 µs 分辨率，日志环 4 KB，ISR 不打印。
- 目标模式：对照；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WAKE_PIN 波形、WDT_CTRL 读回与 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA 同时成立（R06-SW-07-168）。

- R06-SW-07-168 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 日志与时间戳对齐（SW-07）：RTT 时间戳 1 µs 分辨率，日志环 4 KB，ISR 不打印 |
| F2 关键条件 | 6 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 3.0 µA、唤醒 12 µs、栈水位 24 words |
| F3 寄存器/配置 | WDT_CTRL 与 RTC_WAKE；接口调用 vTaskDelay / wdt_feed |
| F4 引脚/通道 | WAKE_PIN；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | WDT_RESET；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=12+1.8=13.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 416 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-168 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：日志与时间戳对齐在延迟、功耗与负载间的权衡

从选型看，R06-SW-07-168 认为 日志与时间戳对齐 适合 对照 场景的前提是 RTT 时间戳 1 µs 分辨率，日志环 4 KB，ISR 不打印；条件变化需重算 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA 余量。把 日志与时间戳对齐 的 竞态检测与临界区 与其他方案对照时，R06-SW-07-168 比较 WDT_CTRL、vTaskDelay、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-07-168 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-168） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + vTaskDelay + WAKE_PIN | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CTRL、WDT_IRQHandler 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-168 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 回归 vTaskDelay 与 WDT_RESET。

- 兼容提醒（R06-SW-07-168）：核对 WAKE_PIN 复用、WDT_CTRL/RTC_WAKE 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：从WDT_IRQHandler查日志与时间戳对齐的竞态检测与临界区异常

在 R06-SW-07-168 的排错记录里，日志与时间戳对齐 的 竞态检测与临界区 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。如果 日志与时间戳对齐 在低功耗唤醒后失效，R06-SW-07-168 检查 WDT_CTRL 是否掉电复位、时钟是否稳定与 WAKE_PIN 电平。

- R06-SW-07-168 的故障与错误索引：

| 症状/错误线索（R06-SW-07-168） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、WDT_CTRL 未使能 | 读回 WDT_CTRL 与 RTC_WAKE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WAKE_PIN 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-168 的边界测试覆盖 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 与 WDT_RESET / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-168）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 WDT_RESET 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 4：日志与时间戳对齐的对照台架与判据

在 R06-SW-07-168 的 对照 实测卡里，日志与时间戳对齐 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。验收 日志与时间戳对齐 的 竞态检测与临界区 时，R06-SW-07-168 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-07-168 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-168） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 13.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-168 的数值口径为 calculated，在 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 WAKE_PIN 与 RTC_WAKE。

## 知识点 5：日志与时间戳对齐原理与竞态检测与临界区机制

从机制看，configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠；这解释了 R06-SW-07-168 中 日志与时间戳对齐 的 竞态检测与临界区 为何要同时核对 WDT_CTRL 与 RTC_WAKE。在 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 上配置 日志与时间戳对齐，R06-SW-07-168 先经 vTaskDelay 初始化，再读回 WDT_CTRL 确认时钟与优先级设置生效。

- 平台事实（R06-SW-07-168）：configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。
- 对象与接口（R06-SW-07-168）：日志与时间戳对齐 须同时核对 WAKE_PIN、WDT_CTRL 与 RTC_WAKE 的读回条件。
- 公式展开（R06-SW-07-168）：看门狗余量=200−50=150 ms；唤醒到任务=12+1.8=13.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 416 B。

- R06-SW-07-168 的公式口径按 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-168 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-168） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。 |
| 关键数值 | 3.3 V、72 MHz、tick 200 Hz（5000 µs）、优先级 6/7、栈 128 words（512 B）、堆 16 KB、tick 周期 5 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 8.4 µs、互斥 1.2 ms、临界区 8.0 µs、队列 16×8 B、负载 71 %、看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-07-168 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-168） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 6/7，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 6：日志与时间戳对齐接线、配置与代码

R06-SW-07-168 将 日志与时间戳对齐 的 竞态检测与临界区 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 R06-SW-07-168 的复现实验中，先断开负载只留 WAKE_PIN 与参考地，确认 WDT_CTRL 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-07-168）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-168 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CTRL、RTC_WAKE，调用 vTaskDelay 并立即读回。
4. 以 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wdt_feed 输出，按 R06-SW-07-168 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA。
5. 注入 WDT_RESET 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-168）。

- 主代码示例（R06-SW-07-168，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-168 | 日志与时间戳对齐 | 竞态检测与临界区 | 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CTRL / RTC_WAKE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 WDT_IRQHandler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WDT_RESET 记录到 RTC_WAKE */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=6/7, stack=128 words (512 B) */
    /* 条件：看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-168 reg=WDT_CTRL pin=WAKE_PIN irq=WDT_IRQHandler */
/* 低功耗：看门狗 200 ms，休眠 3.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-168，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-168 台架/跟踪检查：日志与时间戳对齐 / 竞态检测与临界区
# 期望：看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz；WDT_CTRL 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 RTC_WAKE 状态位、WDT_RESET 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 6 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 3.0 µA、唤醒 12 µs、栈水位 24 words
echo "case=R06-SW-07-168 batch=SW-07 topic=rtos pin=WAKE_PIN irq=WDT_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 案例 R06-SW-07-168：对照 验证中 日志与时间戳对齐 触发“WDT_RESET”；现场先量 3.3 V 与 WAKE_PIN，再用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 观察 WDT_IRQHandler 与日志，读回 WDT_CTRL 发现配置位未生效，修正后恢复 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz。

## 知识点 7：竞态检测与临界区最终检查：日志与时间戳对齐

在 R06-SW-07-168 的交付清单中，日志与时间戳对齐 的 竞态检测与临界区 需注明测试温度、供电电压与固件/SDK 精确版本号。对 日志与时间戳对齐 的 竞态检测与临界区 签署验收时，R06-SW-07-168 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-07-168 交付前逐项勾选：
- [ ] 确认 日志与时间戳对齐 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-168 已归档。
- [ ] 核对 R06-SW-07-168 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CTRL 与 RTC_WAKE，确认 vTaskDelay 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-168 的 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 与 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 71% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-07-168 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-168 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-168）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 日志与时间戳对齐 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-07-168）

> 以下链接把 R06-SW-07-168 中的 日志与时间戳对齐 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [电流探头与功耗测量：低功耗模式与唤醒延迟（嵌套中断）](/docs/hardware/r06-hw08-debug-trace/010-rtos-08-08-lowpower-wake-latency)（硬件开发 · HW-08）
- [栈溢出与 HardFault 路线：任务状态图解（优先级）](/docs/course/r06-cr09-rtos-troubleshoot-route/088-rtos-kernel-02-03-task-state-diagram)（课程路线 · CR-09）
- [深化：DMA 控制器：GPIO与引脚复用](/docs/chips/ch-03-deepen/015-shenhua-obj15-asp06)（芯片专栏 · CH-03）
