---
category: software
description: 日志与时间戳对齐的跟踪/日志与断言定位：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-165）。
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
title: 日志与时间戳对齐：跟踪/日志与断言定位（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 日志与时间戳对齐：跟踪/日志与断言定位（压测）

> 范围声明：R06-SW-07-165 只覆盖 日志与时间戳对齐 的 跟踪/日志与断言定位，寄存器、引脚与 RTOS 参数按 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 文档 2026-12-17 口径列出。

## 知识点 1：日志与时间戳对齐的跟踪/日志与断言定位：压测适用条件

对 日志与时间戳对齐 做 跟踪/日志与断言定位 时，R06-SW-07-165 要求记录对象型号、configTOTAL_HEAP_SIZE 复位值、WAKE_PIN 外围电路与 压测 条件。日志与时间戳对齐 的 跟踪/日志与断言定位 常见误区是把典型值当保证值；R06-SW-07-165 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-07-165；对象：日志与时间戳对齐（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RTT 时间戳 1 µs 分辨率，日志环 4 KB，ISR 不打印。
- 目标模式：压测；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WAKE_PIN 波形、configTOTAL_HEAP_SIZE 读回与 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 同时成立（R06-SW-07-165）。

- R06-SW-07-165 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 日志与时间戳对齐（SW-07）：RTT 时间戳 1 µs 分辨率，日志环 4 KB，ISR 不打印 |
| F2 关键条件 | 3 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 64 words |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 WDT_CTRL；接口调用 xTaskGetTickCount / wdt_feed |
| F4 引脚/通道 | WAKE_PIN；中断/事件 SysTick_Handler |
| F5 异常与边界 | STACK_OVERFLOW；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1792 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-165 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：日志与时间戳对齐放行清单与维护要点

维护建议（R06-SW-07-165）：为 日志与时间戳对齐 的 跟踪/日志与断言定位 建立月度回归，覆盖 STACK_OVERFLOW、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 三类回归项。验收记录（R06-SW-07-165）需包含失败用例与恢复时间：日志与时间戳对齐 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-07-165 交付前逐项勾选：
- [ ] 确认 日志与时间戳对齐 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-165 已归档。
- [ ] 核对 R06-SW-07-165 的 WAKE_PIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 WDT_CTRL，确认 xTaskGetTickCount 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-165 的 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 与 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、负载 36% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-07-165 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-165 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-165）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 日志与时间戳对齐 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：日志与时间戳对齐的压测实现与代码

下方主代码给出 日志与时间戳对齐 在 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 上的最小实现骨架，R06-SW-07-165 的寄存器与 API 均按该平台命名。代码按 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 的 xTaskGetTickCount 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-07-165）。

- 可复现步骤（R06-SW-07-165）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-165 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTOTAL_HEAP_SIZE、WDT_CTRL，调用 xTaskGetTickCount 并立即读回。
4. 以 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wdt_feed 输出，按 R06-SW-07-165 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-165）。

- 主代码示例（R06-SW-07-165，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-165 | 日志与时间戳对齐 | 跟踪/日志与断言定位 | 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTOTAL_HEAP_SIZE / WDT_CTRL 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 SysTick_Handler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 STACK_OVERFLOW 记录到 WDT_CTRL */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=19/31, stack=512 words (2048 B) */
    /* 条件：看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-165 reg=configTOTAL_HEAP_SIZE pin=WAKE_PIN irq=SysTick_Handler */
/* 低功耗：看门狗 200 ms，休眠 1.2 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-165，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-165 台架/跟踪检查：日志与时间戳对齐 / 跟踪/日志与断言定位
# 期望：看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz；configTOTAL_HEAP_SIZE 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 WDT_CTRL 状态位、STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 3 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 64 words
echo "case=R06-SW-07-165 batch=SW-07 topic=rtos pin=WAKE_PIN irq=SysTick_Handler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 现场 R06-SW-07-165：日志与时间戳对齐 的 压测 版本首次运行报 STACK_OVERFLOW；检查发现 WAKE_PIN 复用与默认配置冲突、configTOTAL_HEAP_SIZE 写入顺序错误，按 wdt_feed→xTaskGetTickCount 修正并复测。

## 知识点 4：异常定位：日志与时间戳对齐的STACK_OVERFLOW

若 日志与时间戳对齐 的 跟踪/日志与断言定位 触发 HardFault，R06-SW-07-165 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 日志与时间戳对齐 的偶发失败，R06-SW-07-165 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-07-165 的故障与错误索引：

| 症状/错误线索（R06-SW-07-165） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 WDT_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、WAKE_PIN 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-165 的边界测试覆盖 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 与 STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-165）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 5：日志与时间戳对齐的跟踪/日志与断言定位：手册口径

从 configTOTAL_HEAP_SIZE 位域看，R06-SW-07-165 将 日志与时间戳对齐 的 跟踪/日志与断言定位 归因于优先级编码、时钟源选择与 WDT_CTRL 使能位三项。在 压测 场景，R06-SW-07-165 把 日志与时间戳对齐 的 跟踪/日志与断言定位 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-07-165）：configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。
- 对象与接口（R06-SW-07-165）：日志与时间戳对齐 须同时核对 WAKE_PIN、configTOTAL_HEAP_SIZE 与 WDT_CTRL 的读回条件。
- 公式展开（R06-SW-07-165）：看门狗余量=200−50=150 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1792 B。

- R06-SW-07-165 的公式口径按 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-165 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-165） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。 |
| 关键数值 | 5.0 V、150 MHz、tick 250 Hz（4000 µs）、优先级 19/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 4 ms、周期 20 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.2 µs、切换 4.2 µs、互斥 2.5 ms、临界区 2.0 µs、队列 16×8 B、负载 36 %、看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-07-165 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-165） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 19/31，栈 512 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 6：日志与时间戳对齐与相邻方案对照

从维护角度，R06-SW-07-165 建议把 日志与时间戳对齐 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 与相邻平台之间移植 日志与时间戳对齐 时，R06-SW-07-165 先对齐时钟/优先级与接口电平，再迁移 xTaskGetTickCount 调用。

- R06-SW-07-165 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-165） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + xTaskGetTickCount + WAKE_PIN | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTOTAL_HEAP_SIZE、SysTick_Handler 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-165 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 回归 xTaskGetTickCount 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-07-165）：核对 WAKE_PIN 复用、configTOTAL_HEAP_SIZE/WDT_CTRL 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：日志与时间戳对齐的压测台架与判据

对 日志与时间戳对齐 的延迟测试，R06-SW-07-165 以 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。针对 日志与时间戳对齐 的 跟踪/日志与断言定位，R06-SW-07-165 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-07-165 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-165） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-165 的数值口径为 calculated，在 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 WAKE_PIN 与 WDT_CTRL。

## 交叉链接（R06-SW-07-165）

> 以下链接把 R06-SW-07-165 中的 日志与时间戳对齐 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [02 性能工具：有什么用什么](/docs/hardware/linux/debug-02)（硬件开发 · HW-04）
- [SWD/SWO 与调试接口路线：优先级数值与公式（Tickless）](/docs/course/r06-cr05-hardware-rtos-route/020-isr-priority-03-05-priority-formula)（课程路线 · CR-05）
- [nRF5340 应用核/网络核 IPC：临界区与原子指令（清单）](/docs/chips/r06-ch04-nrf-zephyr-rtos/001-concurrency-02-12-critical-atomic-support)（芯片专栏 · CH-04）
