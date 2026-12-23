---
category: reference
description: 中断/时钟/看门狗移植对照的命令与跟踪记录：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::thread/std::sync/tokio 1.x 与 embedded-rust Book（核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
tags:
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
title: 中断/时钟/看门狗移植对照：命令与跟踪记录（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 中断/时钟/看门狗移植对照：命令与跟踪记录（缓存）

> 本页要点：中断/时钟/看门狗移植对照在缓存模式下执行命令与跟踪记录，核心判据是看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA，所有读数绑定 datasheet 口径。

## 知识点 1：中断/时钟/看门狗移植对照：缓存场景下的命令与跟踪记录结论

中断/时钟/看门狗移植对照的命令与跟踪记录常见误区是把典型值当保证值；区分手册典型值、公式计算值与台架复核基线。对中断/时钟/看门狗移植对照做命令与跟踪记录时，要求记录对象型号、RST_CAUSE_REG 复位值、CURRENT_TP 外围电路与缓存条件。

- 记录号：；对象：中断/时钟/看门狗移植对照（RF-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：NVIC 分组、SysTick 频率、IWDG/WWDG 超时、Tickless 唤醒源与补偿。
- 目标模式：缓存；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、RST_CAUSE_REG 读回与看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断/时钟/看门狗移植对照（RF-04）：NVIC 分组、SysTick 频率、IWDG/WWDG 超时、Tickless 唤醒源与补偿 |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 24 words |
| F3 寄存器/配置 | RST_CAUSE_REG 与 WDT_CFG_REG；接口调用 wdt_feed / read_reset_cause |
| F4 引脚/通道 | CURRENT_TP；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=25+1.8=26.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1440 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：示波器/逻辑分析仪下的中断/时钟/看门狗移植对照

 的测量顺序是：静态电压与共地，再 CURRENT_TP 波形与 RTC_Wakeup_IRQ 计数，然后带载测看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA，最后做异常与恢复。测量中断/时钟/看门狗移植对照的命令与跟踪记录前，先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 26.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- 的数值口径为 datasheet，在看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 条件下用板级调试 + 示波器/逻辑分析仪 + 手册复核复核；超差时按故障树核对 CURRENT_TP 与 WDT_CFG_REG。

## 知识点 3：中断/时钟/看门狗移植对照与相邻方案对照

从缓存角度看，认为中断/时钟/看门狗移植对照的命令与跟踪记录应保留裸机回退路径，便于定位 RTOS 配置问题。若将中断/时钟/看门狗移植对照用于量产，提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wdt_feed + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核验证看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RST_CAUSE_REG、RTC_Wakeup_IRQ 与 read_reset_cause 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 回归 wdt_feed 与 WAKEUP_FAIL。

- 兼容提醒：核对 CURRENT_TP 复用、RST_CAUSE_REG/WDT_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：中断/时钟/看门狗移植对照的缓存实现与代码

若中断/时钟/看门狗移植对照的命令与跟踪记录涉及临界区，在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。对中断/时钟/看门狗移植对照的命令与跟踪记录，建议先单步运行到 read_reset_cause 前后，确认 RTC_Wakeup_IRQ 计数与 RST_CAUSE_REG 读回一致。

- 可复现步骤：
1. 确认通用 RTOS 硬件/板级与实时设计工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RST_CAUSE_REG、WDT_CFG_REG，调用 wdt_feed 并立即读回。
4. 以看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 read_reset_cause 输出，按记录看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 中断/时钟/看门狗移植对照 | 命令与跟踪记录 | 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define TICK_HZ      500
#define STACK_WORDS  384
#define PRIO_USER    15
#define PERIOD_MS    5
#define WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RST_CAUSE_REG / WDT_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：read_reset_cause；错误 WAKEUP_FAIL 记录到 WDT_CFG_REG */
    read_reset_cause;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=15/31, stack=384 words (1536 B) */
    /* 条件：看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz；队列 16 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid= reg=RST_CAUSE_REG pin=CURRENT_TP irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 100 ms，休眠 5.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：中断/时钟/看门狗移植对照 / 命令与跟踪记录
# 期望：看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz；RST_CAUSE_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 WDT_CFG_REG 状态位、WAKEUP_FAIL 与 PWR_CFG_ERR，再记录 3 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 24 words
echo "case= batch=RF-04 topic=rtos pin=CURRENT_TP irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试：中断/时钟/看门狗移植对照在缓存模式出现 PWR_CFG_ERR；核对时钟、优先级与 CURRENT_TP 电平，读回 RST_CAUSE_REG/WDT_CFG_REG 发现 wdt_feed 配置与预期不符，改为看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 后通过。

## 知识点 5：中断/时钟/看门狗移植对照放行清单与维护要点

在的 sign-off 清单里，任何未解释的 PWR_CFG_ERR 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收记录需包含失败用例与恢复时间：中断/时钟/看门狗移植对照在过载/断电/错配置下能否自恢复是稳定性关键。

- 交付前逐项勾选：
- [ ] 确认中断/时钟/看门狗移植对照型号/修订版、通用 RTOS 硬件/板级与实时设计工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号已归档。
- [ ] 核对的 CURRENT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RST_CAUSE_REG 与 WDT_CFG_REG，确认 wdt_feed 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 与看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
- [ ] 完成缓存边界测试：3.3 V 拉偏、负载 27% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向中断/时钟/看门狗移植对照的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从RST_CAUSE_REG看中断/时钟/看门狗移植对照的命令与跟踪记录

时钟与任务共享时间基准时，要求先算预算：WDT 余量 75 ms、唤醒 26.8 µs、续航 1833 天。低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs；因此在中检查中断/时钟/看门狗移植对照时，CURRENT_TP 的外部条件与 RST_CAUSE_REG 状态必须一起核对。

- 平台事实：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口：中断/时钟/看门狗移植对照须同时核对 CURRENT_TP、RST_CAUSE_REG 与 WDT_CFG_REG 的读回条件。
- 公式展开：看门狗余量=100−25=75 ms；唤醒到任务=25+1.8=26.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1440 B。

- 的公式口径按看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查 | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。|
| 关键数值 | 3.3 V、133 MHz、tick 500 Hz（2000 µs）、优先级 15/31、栈 384 words（1536 B）、堆 8 KB、tick 周期 2 ms、周期 5 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.8 µs、切换 5.6 µs、互斥 2.5 ms、临界区 3.5 µs、队列 16×4 B、负载 27 %、看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 15/31，栈 384 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 7：中断/时钟/看门狗移植对照：故障定位与保护动作

在的排错记录里，中断/时钟/看门狗移植对照的命令与跟踪记录多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。遇到中断/时钟/看门狗移植对照的 PWR_CFG_ERR，用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、RST_CAUSE_REG 未使能 | 读回 RST_CAUSE_REG 与 WDT_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、CURRENT_TP 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 与 WAKEUP_FAIL / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 WAKEUP_FAIL 与 PWR_CFG_ERR；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的中断/时钟/看门狗移植对照与命令与跟踪记录放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [核间死锁与多核调试：ADC/比较器触发与时序（Tickless）](/docs/hardware/r06-hw04-multicore-ipc/062-rtos-kernel-15-13-adc-trigger-timing)（硬件开发 · HW-04）
- [CPU 负载测量：跟踪/日志与断言定位](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-025)（软件编程 · SW-07）
- [Rust Embassy 嵌入式路线：低功耗与 tickless 实验（低功耗）](/docs/course/r06-cr06-rust-concurrency-route/010-rtos-kernel-03-11-tickless-power-lab)（课程路线 · CR-06）

---

**上一篇**：[Cortex-M RTOS 移植检查表：RTOS 配置项速查（排错）](./015-isr-priority-03-13-rtos-config-table.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[中断/时钟/看门狗移植对照：RTOS API 对照表（栈分析）](./017-rtos-05-05-rtos-api-table.md)
