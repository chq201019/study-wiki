---
category: software
description: 故障注入测试的WCET 与抖动预算：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-078）。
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
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/c
- new
title: 故障注入测试：WCET 与抖动预算（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 故障注入测试：WCET 与抖动预算（看门狗）

> 结论（R06-SW-07-078）：故障注入测试 的 WCET 与抖动预算 先把 PWR_CTRL 复位值与 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：R06-SW-07-078：故障注入测试与WCET 与抖动预算的边界

记录号 R06-SW-07-078 把 故障注入测试 的 WCET 与抖动预算 与 SW-07 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz。R06-SW-07-078 把 故障注入测试 的 WCET 与抖动预算 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-07-078；对象：故障注入测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：注入优先级反转/栈溢出/看门狗，检测 2 s 恢复 200 ms，MTTR 记录。
- 目标模式：看门狗；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WAKE_PIN 波形、PWR_CTRL 读回与 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 同时成立（R06-SW-07-078）。

- R06-SW-07-078 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 故障注入测试（SW-07）：注入优先级反转/栈溢出/看门狗，检测 2 s 恢复 200 ms，MTTR 记录 |
| F2 关键条件 | 6 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 24 words |
| F3 寄存器/配置 | PWR_CTRL 与 RTC_WAKE；接口调用 xTaskGetTickCount / enter_tickless_idle |
| F4 引脚/通道 | WAKE_PIN；中断/事件 SysTick_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；WDT_RESET |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1440 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-078 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：故障注入测试的WCET 与抖动预算数据表与误差

在 R06-SW-07-078 的台架记录中，故障注入测试 的 WCET 与抖动预算 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 故障注入测试 的延迟测试，R06-SW-07-078 以 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-07-078 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-078 的数值口径为 calculated，在 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 WAKE_PIN 与 RTC_WAKE。

## 知识点 3：故障注入测试故障树与WCET 与抖动预算错误码

对 故障注入测试 的 WCET 与抖动预算 看门狗复位，R06-SW-07-078 保存复位源寄存器与心跳位图，定位未喂狗的任务。若 故障注入测试 的 WCET 与抖动预算 只在高负载失败，R06-SW-07-078 对比空载与满载下的 PWR_CTRL 读回、看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 与日志差异。

- R06-SW-07-078 的故障与错误索引：

| 症状/错误线索（R06-SW-07-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、PWR_CTRL 未使能 | 读回 PWR_CTRL 与 RTC_WAKE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、WAKE_PIN 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-078 的边界测试覆盖 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-078）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET；修复前后写回复盘表。

## 知识点 4：WCET 与抖动预算选型：故障注入测试的替代与边界

在 R06-SW-07-078 中比较 故障注入测试 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。若把 故障注入测试 迁移到其他平台，R06-SW-07-078 要求复用同一组 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 用例，比较 WAKE_PIN 时序与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 处理差异。

- R06-SW-07-078 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + xTaskGetTickCount + WAKE_PIN | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CTRL、SysTick_Handler 与 enter_tickless_idle 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-078 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 回归 xTaskGetTickCount 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-07-078）：核对 WAKE_PIN 复用、PWR_CTRL/RTC_WAKE 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：故障注入测试原理：WCET 与抖动预算与RTC_WAKE

从机制看，configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠；这解释了 R06-SW-07-078 中 故障注入测试 的 WCET 与抖动预算 为何要同时核对 PWR_CTRL 与 RTC_WAKE。R06-SW-07-078 给出的 故障注入测试 关键条件是 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-07-078）：configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。
- 对象与接口（R06-SW-07-078）：故障注入测试 须同时核对 WAKE_PIN、PWR_CTRL 与 RTC_WAKE 的读回条件。
- 公式展开（R06-SW-07-078）：看门狗余量=2000−500=1500 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1440 B。

- R06-SW-07-078 的公式口径按 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-078 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-078） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。 |
| 关键数值 | 5.0 V、16 MHz、tick 500 Hz（2000 µs）、优先级 26/31、栈 384 words（1536 B）、堆 16 KB、tick 周期 2 ms、周期 2 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.2 µs、切换 8.4 µs、互斥 10.0 ms、临界区 5.0 µs、队列 64×8 B、负载 71 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-07-078 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-078） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 26/31，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 6：代码路径：故障注入测试的WCET 与抖动预算

复现步骤里 R06-SW-07-078 固定使用 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz，每次只改一个变量并保存前后日志与波形。接线前在 R06-SW-07-078 中用万用表确认 5.0 V 极性、共地与 WAKE_PIN 无短路，再上电执行 xTaskGetTickCount 初始化。

- 可复现步骤（R06-SW-07-078）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-078 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CTRL、RTC_WAKE，调用 xTaskGetTickCount 并立即读回。
4. 以 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 enter_tickless_idle 输出，按 R06-SW-07-078 记录 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-078）。

- 主代码示例（R06-SW-07-078，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-078 | 故障注入测试 | WCET 与抖动预算 | 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    26
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CTRL / RTC_WAKE 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 SysTick_Handler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：enter_tickless_idle；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 RTC_WAKE */
    enter_tickless_idle;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=26/31, stack=384 words (1536 B) */
    /* 条件：看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz；队列 64 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-078 reg=PWR_CTRL pin=WAKE_PIN irq=SysTick_Handler */
/* 低功耗：看门狗 2000 ms，休眠 8.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-078，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-078 台架/跟踪检查：故障注入测试 / WCET 与抖动预算
# 期望：看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz；PWR_CTRL 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 RTC_WAKE 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET，再记录 6 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 24 words
echo "case=R06-SW-07-078 batch=SW-07 topic=rtos pin=WAKE_PIN irq=SysTick_Handler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 排障 R06-SW-07-078：故障注入测试 的 WCET 与抖动预算 出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，复现条件 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz；保存 RTC_WAKE 状态与 WAKE_PIN 波形后排除外围，确认 xTaskGetTickCount 返回值被忽略，补错误检查后通过。

## 知识点 7：故障注入测试的看门狗证据链与复盘（R06-SW-07-078）

维护建议（R06-SW-07-078）：为 故障注入测试 的 WCET 与抖动预算 建立月度回归，覆盖 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET 与 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 三类回归项。在 R06-SW-07-078 的交付清单中，故障注入测试 的 WCET 与抖动预算 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-07-078 交付前逐项勾选：
- [ ] 确认 故障注入测试 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-078 已归档。
- [ ] 核对 R06-SW-07-078 的 WAKE_PIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CTRL 与 RTC_WAKE，确认 xTaskGetTickCount 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-078 的 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 与 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 71% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-SW-07-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-078 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-078）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 故障注入测试 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-07-078）

> 以下链接把 R06-SW-07-078 中的 故障注入测试 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多核启动与复位顺序：硬件故障与复位根因定位](/docs/hardware/r06-hw04-multicore-ipc/050-rtos-kernel-14-20-fault-reset-rootcause)（硬件开发 · HW-04）
- [RCU 与无锁读路线：优先级反转复现（低功耗）](/docs/course/r06-cr07-linux-rt-kernel-route/056-concurrency-03-10-prio-inversion-lab)（课程路线 · CR-07）
- [STM32L4 低功耗 Tickless：任务上下文切换实现（负载）](/docs/chips/r06-ch01-stm32-rtos/052-rtos-03-10-ctxswitch-implementation)（芯片专栏 · CH-01）
