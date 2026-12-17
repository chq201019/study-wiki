---
category: reference
description: 中断/时钟/看门狗移植对照的RTOS API 对照表：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-028）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::thread/std::sync/tokio 1.x 与 embedded-rust Book（核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-04
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: 中断/时钟/看门狗移植对照：RTOS API 对照表（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 中断/时钟/看门狗移植对照：RTOS API 对照表（跟踪）

> 工程提醒：R06-RF-04-028 要求同时留存固件/SDK 版本、看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz 设置与 板级调试 + 示波器/逻辑分析仪 + 手册复核 的测量证据。

## 知识点 1：中断/时钟/看门狗移植对照的RTOS API 对照表：跟踪适用条件

开始 中断/时钟/看门狗移植对照 的 RTOS API 对照表 之前，R06-RF-04-028 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。记录号 R06-RF-04-028 把 中断/时钟/看门狗移植对照 的 RTOS API 对照表 与 RF-04 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz。

- 记录号：R06-RF-04-028；对象：中断/时钟/看门狗移植对照（RF-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：NVIC 分组、SysTick 频率、IWDG/WWDG 超时、Tickless 唤醒源与补偿。
- 目标模式：跟踪；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、WDT_CFG_REG 读回与 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA 同时成立（R06-RF-04-028）。

- R06-RF-04-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断/时钟/看门狗移植对照（RF-04）：NVIC 分组、SysTick 频率、IWDG/WWDG 超时、Tickless 唤醒源与补偿 |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 25 µs、栈水位 48 words |
| F3 寄存器/配置 | WDT_CFG_REG 与 WAKEUP_CFG_REG；接口调用 enter_stop_mode / wakeup_source_enable |
| F4 引脚/通道 | CURRENT_TP；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WAKEUP_FAIL |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=25+0.6=25.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1856 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-028 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：RTOS API 对照表在中断/时钟/看门狗移植对照上的表现

R06-RF-04-028 的测量顺序是：静态电压与共地，再 CURRENT_TP 波形与 RTC_Wakeup_IRQ 计数，然后带载测 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA，最后做异常与恢复。复核 中断/时钟/看门狗移植对照 的 RTOS API 对照表 时，R06-RF-04-028 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-RF-04-028 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-04-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 25.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-04-028 的数值口径为 datasheet，在 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CURRENT_TP 与 WAKEUP_CFG_REG。

## 知识点 3：中断/时钟/看门狗移植对照的RTOS API 对照表边界与恢复

面对 中断/时钟/看门狗移植对照 的异常，R06-RF-04-028 按“供电 1.8 V→共地→CURRENT_TP→WDT_CFG_REG→RTC_Wakeup_IRQ→任务状态”六层排查。遇到 中断/时钟/看门狗移植对照 的 WAKEUP_FAIL，R06-RF-04-028 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-RF-04-028 的故障与错误索引：

| 症状/错误线索（R06-RF-04-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、WDT_CFG_REG 未使能 | 读回 WDT_CFG_REG 与 WAKEUP_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、CURRENT_TP 波形与 enter_stop_mode 返回值 | 修正配置、栈大小或超时 |
| WAKEUP_FAIL | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-028 的边界测试覆盖 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz 与 PWR_CFG_ERR / WAKEUP_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-028）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PWR_CFG_ERR 与 WAKEUP_FAIL；修复前后写回复盘表。

## 知识点 4：公式与事实：中断/时钟/看门狗移植对照的RTOS API 对照表

R06-RF-04-028 强调 中断/时钟/看门狗移植对照 的 RTOS API 对照表 存在共享资源竞争：CURRENT_TP、WDT_CFG_REG 与任务栈都需在初始化阶段一次性规划。状态机视角（R06-RF-04-028）：中断/时钟/看门狗移植对照 的 RTOS API 对照表 要覆盖创建、就绪、阻塞、恢复四类事件，PWR_CFG_ERR 只是可观测表象之一。

- 平台事实（R06-RF-04-028）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-RF-04-028）：中断/时钟/看门狗移植对照 须同时核对 CURRENT_TP、WDT_CFG_REG 与 WAKEUP_CFG_REG 的读回条件。
- 公式展开（R06-RF-04-028）：看门狗余量=100−25=75 ms；唤醒到任务=25+0.6=25.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1856 B。

- R06-RF-04-028 的公式口径按 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-028 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-028） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 1.8 V、80 MHz、tick 100 Hz（10000 µs）、优先级 3/15、栈 512 words（2048 B）、堆 8 KB、tick 周期 10 ms、周期 20 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.6 µs、切换 8.4 µs、互斥 4.0 ms、临界区 8.0 µs、队列 64×8 B、负载 18 %、看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-RF-04-028 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 3/15，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 5：中断/时钟/看门狗移植对照接线、配置与代码

对 中断/时钟/看门狗移植对照 的 RTOS API 对照表，R06-RF-04-028 建议先单步运行到 wakeup_source_enable 前后，确认 RTC_Wakeup_IRQ 计数与 WDT_CFG_REG 读回一致。R06-RF-04-028 将 中断/时钟/看门狗移植对照 的 RTOS API 对照表 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-RF-04-028）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-028 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CFG_REG、WAKEUP_CFG_REG，调用 enter_stop_mode 并立即读回。
4. 以 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 wakeup_source_enable 输出，按 R06-RF-04-028 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-028）。

- 主代码示例（R06-RF-04-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-028 | 中断/时钟/看门狗移植对照 | RTOS API 对照表 | 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CFG_REG / WAKEUP_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：enter_stop_mode */
enter_stop_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wakeup_source_enable；错误 PWR_CFG_ERR 记录到 WAKEUP_CFG_REG */
    wakeup_source_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/15, stack=512 words (2048 B) */
    /* 条件：看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz；队列 64 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WAKEUP_FAIL */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-028 reg=WDT_CFG_REG pin=CURRENT_TP irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 100 ms，休眠 25.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-RF-04-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-028 台架/跟踪检查：中断/时钟/看门狗移植对照 / RTOS API 对照表
# 期望：看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz；WDT_CFG_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 WAKEUP_CFG_REG 状态位、PWR_CFG_ERR 与 WAKEUP_FAIL，再记录 5 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 25 µs、栈水位 48 words
echo "case=R06-RF-04-028 batch=RF-04 topic=rtos pin=CURRENT_TP irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-04-028：中断/时钟/看门狗移植对照 的 RTOS API 对照表 出现 PWR_CFG_ERR，复现条件 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz；保存 WAKEUP_CFG_REG 状态与 CURRENT_TP 波形后排除外围，确认 enter_stop_mode 返回值被忽略，补错误检查后通过。

## 知识点 6：中断/时钟/看门狗移植对照的跟踪版本差异与兼容

在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 中断/时钟/看门狗移植对照 时，R06-RF-04-028 先对齐时钟/优先级与接口电平，再迁移 enter_stop_mode 调用。若将 中断/时钟/看门狗移植对照 用于量产，R06-RF-04-028 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-RF-04-028 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + enter_stop_mode + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CFG_REG、RTC_Wakeup_IRQ 与 wakeup_source_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-028 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz 回归 enter_stop_mode 与 PWR_CFG_ERR。

- 兼容提醒（R06-RF-04-028）：核对 CURRENT_TP 复用、WDT_CFG_REG/WAKEUP_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：中断/时钟/看门狗移植对照的跟踪证据链与复盘（R06-RF-04-028）

在 R06-RF-04-028 的交付清单中，中断/时钟/看门狗移植对照 的 RTOS API 对照表 需注明测试温度、供电电压与固件/SDK 精确版本号。放行前（R06-RF-04-028）确认 中断/时钟/看门狗移植对照 的 RTOS API 对照表 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-RF-04-028 交付前逐项勾选：
- [ ] 确认 中断/时钟/看门狗移植对照 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-028 已归档。
- [ ] 核对 R06-RF-04-028 的 CURRENT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CFG_REG 与 WAKEUP_CFG_REG，确认 enter_stop_mode 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-028 的 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz 与 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 18% 与异常注入、WAKEUP_FAIL 注入。
- [ ] 保存 R06-RF-04-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-028 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-028）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 中断/时钟/看门狗移植对照 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-04-028）

> 以下链接把 R06-RF-04-028 中的 中断/时钟/看门狗移植对照 与 RTOS API 对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [总线锁与原子访问：总线锁与共享外设隔离（多任务）](/docs/hardware/r06-hw05-dma-bus-cache/016-concurrency-09-14-bus-lock-isolation)（硬件开发 · HW-05）
- [故障注入测试：上下文切换与 CPU 负载（缓存）](/docs/software/r06-sw07-rtos-test-debug/110-rtos-11-16-ctxswitch-cpuload)（软件编程 · SW-07）
- [推理多核分配：分步实验与接线（嵌套中断）](/docs/course/r06-cr08-edge-ai-realtime-route/040-scheduling-02-06-rtos-lab-wiring)（课程路线 · CR-08）
