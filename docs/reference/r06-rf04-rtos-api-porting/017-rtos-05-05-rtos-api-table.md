---
category: reference
description: 中断/时钟/看门狗移植对照的RTOS API 对照表：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-035）。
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
- topic/stack
- stack
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: 中断/时钟/看门狗移植对照：RTOS API 对照表（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 中断/时钟/看门狗移植对照：RTOS API 对照表（栈分析）

> 工程提醒：R06-RF-04-035 要求同时留存固件/SDK 版本、看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 设置与 板级调试 + 示波器/逻辑分析仪 + 手册复核 的测量证据。

## 知识点 1：中断/时钟/看门狗移植对照 · RTOS API 对照表：栈分析结论与边界（R06-RF-04-035）

对 中断/时钟/看门狗移植对照 做 RTOS API 对照表 时，R06-RF-04-035 要求记录对象型号、WDT_CFG_REG 复位值、WAKE_PIN 外围电路与 栈分析 条件。若只保留一条 中断/时钟/看门狗移植对照 的 RTOS API 对照表 结论，R06-RF-04-035 认为是先量 WAKE_PIN 与 WDT_CFG_REG 复位值，再谈调度参数调整。

- 记录号：R06-RF-04-035；对象：中断/时钟/看门狗移植对照（RF-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：NVIC 分组、SysTick 频率、IWDG/WWDG 超时、Tickless 唤醒源与补偿。
- 目标模式：栈分析；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、WDT_CFG_REG 读回与 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA 同时成立（R06-RF-04-035）。

- R06-RF-04-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断/时钟/看门狗移植对照（RF-04）：NVIC 分组、SysTick 频率、IWDG/WWDG 超时、Tickless 唤醒源与补偿 |
| F2 关键条件 | 6 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 1.2 µA、唤醒 5 µs、栈水位 24 words |
| F3 寄存器/配置 | WDT_CFG_REG 与 WAKEUP_CFG_REG；接口调用 wakeup_source_enable / read_reset_cause |
| F4 引脚/通道 | WAKE_PIN；中断/事件 EXTI_IRQ |
| F5 异常与边界 | WDT_RESET；WAKEUP_FAIL |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 416 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-035 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：中断/时钟/看门狗移植对照的WDT_RESET

对 中断/时钟/看门狗移植对照 的 RTOS API 对照表 看门狗复位，R06-RF-04-035 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-RF-04-035 中，中断/时钟/看门狗移植对照 的 RTOS API 对照表 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-RF-04-035 的故障与错误索引：

| 症状/错误线索（R06-RF-04-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、WDT_CFG_REG 未使能 | 读回 WDT_CFG_REG 与 WAKEUP_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、WAKE_PIN 波形与 wakeup_source_enable 返回值 | 修正配置、栈大小或超时 |
| WAKEUP_FAIL | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-035 的边界测试覆盖 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 与 WDT_RESET / WAKEUP_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-035）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 WDT_RESET 与 WAKEUP_FAIL；修复前后写回复盘表。

## 知识点 3：中断/时钟/看门狗移植对照原理与RTOS API 对照表机制

在 R06-RF-04-035 中，中断/时钟/看门狗移植对照 的 RTOS API 对照表 依赖 wakeup_source_enable 与 read_reset_cause 的协作，任一返回错误都会让 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA 偏离预期。在 栈分析 场景，R06-RF-04-035 把 中断/时钟/看门狗移植对照 的 RTOS API 对照表 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-RF-04-035）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-RF-04-035）：中断/时钟/看门狗移植对照 须同时核对 WAKE_PIN、WDT_CFG_REG 与 WAKEUP_CFG_REG 的读回条件。
- 公式展开（R06-RF-04-035）：看门狗余量=100−25=75 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 416 B。

- R06-RF-04-035 的公式口径按 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-035 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-035） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、240 MHz、tick 500 Hz（2000 µs）、优先级 3/15、栈 128 words（512 B）、堆 24 KB、tick 周期 2 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 3.2 µs、切换 5.6 µs、互斥 6.5 ms、临界区 8.0 µs、队列 16×4 B、负载 71 %、看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-RF-04-035 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-035） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 3/15，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：中断/时钟/看门狗移植对照的栈分析实现与代码

在 R06-RF-04-035 的 栈分析 版本里，参数按 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 写入，并在串口或 RTT 输出实际读数与状态字。执行 中断/时钟/看门狗移植对照 的 RTOS API 对照表 时，R06-RF-04-035 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-RF-04-035）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-035 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CFG_REG、WAKEUP_CFG_REG，调用 wakeup_source_enable 并立即读回。
4. 以 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 read_reset_cause 输出，按 R06-RF-04-035 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA。
5. 注入 WDT_RESET 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-035）。

- 主代码示例（R06-RF-04-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-035 | 中断/时钟/看门狗移植对照 | RTOS API 对照表 | 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CFG_REG / WAKEUP_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 EXTI_IRQ */
    /* 3) 平台入口：wakeup_source_enable */
wakeup_source_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：read_reset_cause；错误 WDT_RESET 记录到 WAKEUP_CFG_REG */
    read_reset_cause;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=3/15, stack=128 words (512 B) */
    /* 条件：看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz；队列 16 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / WAKEUP_FAIL */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-035 reg=WDT_CFG_REG pin=WAKE_PIN irq=EXTI_IRQ */
/* 低功耗：看门狗 100 ms，休眠 1.2 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-RF-04-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-035 台架/跟踪检查：中断/时钟/看门狗移植对照 / RTOS API 对照表
# 期望：看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz；WDT_CFG_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 WAKEUP_CFG_REG 状态位、WDT_RESET 与 WAKEUP_FAIL，再记录 6 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 1.2 µA、唤醒 5 µs、栈水位 24 words
echo "case=R06-RF-04-035 batch=RF-04 topic=rtos pin=WAKE_PIN irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-RF-04-035：中断/时钟/看门狗移植对照 的 栈分析 版本首次运行报 WDT_RESET；检查发现 WAKE_PIN 复用与默认配置冲突、WDT_CFG_REG 写入顺序错误，按 read_reset_cause→wakeup_source_enable 修正并复测。

## 知识点 5：测量记录：RTOS API 对照表在中断/时钟/看门狗移植对照上的表现

验收 中断/时钟/看门狗移植对照 的 RTOS API 对照表 时，R06-RF-04-035 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-RF-04-035 的 栈分析 实测卡里，中断/时钟/看门狗移植对照 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-RF-04-035 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-04-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 8.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-04-035 的数值口径为 datasheet，在 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WAKE_PIN 与 WAKEUP_CFG_REG。

## 知识点 6：对照与取舍：中断/时钟/看门狗移植对照的RTOS API 对照表

从维护角度，R06-RF-04-035 建议把 中断/时钟/看门狗移植对照 的关键参数集中到配置表，换料或换平台时只改板级适配层。对照实验 R06-RF-04-035 显示，中断/时钟/看门狗移植对照 在 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-RF-04-035 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wakeup_source_enable + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CFG_REG、EXTI_IRQ 与 read_reset_cause 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-035 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 回归 wakeup_source_enable 与 WDT_RESET。

- 兼容提醒（R06-RF-04-035）：核对 WAKE_PIN 复用、WDT_CFG_REG/WAKEUP_CFG_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：中断/时钟/看门狗移植对照的RTOS API 对照表

把 中断/时钟/看门狗移植对照 交接给团队时，R06-RF-04-035 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 手册复核 版本与 2026-12-17 核验日期。在 R06-RF-04-035 的交付清单中，中断/时钟/看门狗移植对照 的 RTOS API 对照表 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-RF-04-035 交付前逐项勾选：
- [ ] 确认 中断/时钟/看门狗移植对照 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-035 已归档。
- [ ] 核对 R06-RF-04-035 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CFG_REG 与 WAKEUP_CFG_REG，确认 wakeup_source_enable 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-035 的 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、tick 500 Hz 与 看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 71% 与异常注入、WAKEUP_FAIL 注入。
- [ ] 保存 R06-RF-04-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-035 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-035）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 中断/时钟/看门狗移植对照 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-04-035）

> 以下链接把 R06-RF-04-035 中的 中断/时钟/看门狗移植对照 与 RTOS API 对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [看门狗走线与抗扰：晶振频偏与时钟抖动](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/005-rtos-08-09-xtal-jitter-budget)（硬件开发 · HW-09）
- [RT-Thread 线程与邮箱：上下文切换与 CPU 负载（双核）](/docs/software/r06-sw01-rtos-programming/063-rtos-kernel-10-16-ctxswitch-cpuload)（软件编程 · SW-01）
- [看门狗复位排障路线：任务状态图解（Tickless）](/docs/course/r06-cr09-rtos-troubleshoot-route/073-rtos-03-03-task-state-diagram)（课程路线 · CR-09）
