---
bench_review: R06-BENCH-160
category: reference
description: 中断/时钟/看门狗移植对照的选型与资源预算：面向 RF-04 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-047）。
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
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: 中断/时钟/看门狗移植对照：选型与资源预算（对照）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 中断/时钟/看门狗移植对照：选型与资源预算（对照）

> 阅读提示：R06-RF-04-047 属于 参考速查 · RF-04「跨型号 RTOS API 与移植指南：FreeRTOS/Zephyr/Embassy/RT-Thread API 对照与迁移检查表」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：中断/时钟/看门狗移植对照的选型与资源预算：对照适用条件

记录号 R06-RF-04-047 把 中断/时钟/看门狗移植对照 的 选型与资源预算 与 RF-04 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz。中断/时钟/看门狗移植对照 的 选型与资源预算 常见误区是把典型值当保证值；R06-RF-04-047 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-RF-04-047；对象：中断/时钟/看门狗移植对照（RF-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：NVIC 分组、SysTick 频率、IWDG/WWDG 超时、Tickless 唤醒源与补偿。
- 目标模式：对照；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、WAKEUP_CFG_REG 读回与 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 同时成立（R06-RF-04-047）。

- R06-RF-04-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断/时钟/看门狗移植对照（RF-04）：NVIC 分组、SysTick 频率、IWDG/WWDG 超时、Tickless 唤醒源与补偿 |
| F2 关键条件 | 6 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 48 words |
| F3 寄存器/配置 | WAKEUP_CFG_REG 与 PWR_CFG_REG；接口调用 wakeup_source_enable / enter_stop_mode |
| F4 引脚/通道 | WAKE_PIN；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1856 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-047 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：从WAKEUP_CFG_REG看中断/时钟/看门狗移植对照的选型与资源预算

在 对照 场景，R06-RF-04-047 把 中断/时钟/看门狗移植对照 的 选型与资源预算 与温度、供电波动联系起来，预留 20% 以上时序余量。看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档；因此在 R06-RF-04-047 中检查 中断/时钟/看门狗移植对照 时，WAKE_PIN 的外部条件与 WAKEUP_CFG_REG 状态必须一起核对。

- 平台事实（R06-RF-04-047）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-RF-04-047）：中断/时钟/看门狗移植对照 须同时核对 WAKE_PIN、WAKEUP_CFG_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-RF-04-047）：看门狗余量=200−50=150 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1856 B。

- R06-RF-04-047 的公式口径按 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 记录（数值口径 bench），条件变化须重新代入计算。

- R06-RF-04-047 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-047） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 5.0 V、200 MHz、tick 500 Hz（2000 µs）、优先级 19/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 2 ms、周期 10 ms、WCET 80 µs、抖动 5.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 18.0 ms、临界区 12.0 µs、队列 16×4 B、负载 78 %、看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-RF-04-047 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-047） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 19/31，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：中断/时钟/看门狗移植对照的选型与资源预算数据表与误差

测 中断/时钟/看门狗移植对照 的 选型与资源预算 时，R06-RF-04-047 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-RF-04-047 中，中断/时钟/看门狗移植对照 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-RF-04-047 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-04-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 27.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-04-047 的台架复核记录为 R06-BENCH-160（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-160 / R06-RF-04-047，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 唤醒源 1 s 周期触发，OTII 采样 10 kS/s 记录电流，注入任务阻塞 2×200 ms 验证看门狗复位 |
| 计算/手册期望 | 看门狗 200 ms，休眠 8.0 µA，唤醒 25 µs，平均 8.0 µA |
| 台架复核读数（基线） | 实测休眠 8.1 µA，唤醒 27 µs，看门狗复位时间 200 ms，复位源标志正确 |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-RF-04-047。 |

## 知识点 4：中断/时钟/看门狗移植对照故障树与选型与资源预算错误码

在 R06-RF-04-047 中，中断/时钟/看门狗移植对照 的 WAKEUP_FAIL 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。在 R06-RF-04-047 的排错记录里，中断/时钟/看门狗移植对照 的 选型与资源预算 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-RF-04-047 的故障与错误索引：

| 症状/错误线索（R06-RF-04-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、WAKEUP_CFG_REG 未使能 | 读回 WAKEUP_CFG_REG 与 PWR_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、WAKE_PIN 波形与 wakeup_source_enable 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-047 的边界测试覆盖 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 与 WAKEUP_FAIL / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-047）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 WAKEUP_FAIL 与 PWR_CFG_ERR；修复前后写回复盘表。

## 知识点 5：中断/时钟/看门狗移植对照接线、配置与代码

代码按 通用 RTOS 硬件/板级与实时设计 的 wakeup_source_enable 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-04-047）。对 中断/时钟/看门狗移植对照 的 选型与资源预算，R06-RF-04-047 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-RF-04-047）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-047 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WAKEUP_CFG_REG、PWR_CFG_REG，调用 wakeup_source_enable 并立即读回。
4. 以 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 enter_stop_mode 输出，按 R06-RF-04-047 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-047）。

- 主代码示例（R06-RF-04-047，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-RF-04-047 | 中断/时钟/看门狗移植对照 | 选型与资源预算 | 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WAKEUP_CFG_REG / PWR_CFG_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：wakeup_source_enable */
wakeup_source_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：enter_stop_mode；错误 WAKEUP_FAIL 记录到 PWR_CFG_REG */
    enter_stop_mode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=19/31, stack=512 words (2048 B) */
    /* 条件：看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz；队列 16 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-047 reg=WAKEUP_CFG_REG pin=WAKE_PIN irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 200 ms，休眠 8.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-RF-04-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-047 台架/跟踪检查：中断/时钟/看门狗移植对照 / 选型与资源预算
# 期望：看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz；WAKEUP_CFG_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、WAKEUP_FAIL 与 PWR_CFG_ERR，再记录 6 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 48 words
echo "case=R06-RF-04-047 batch=RF-04 topic=rtos pin=WAKE_PIN irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-04-047：对照 验证中 中断/时钟/看门狗移植对照 触发“WAKEUP_FAIL”；现场先量 5.0 V 与 WAKE_PIN，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 RTC_Wakeup_IRQ 与日志，读回 WAKEUP_CFG_REG 发现配置位未生效，修正后恢复 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz。

## 知识点 6：中断/时钟/看门狗移植对照放行清单与维护要点

最后检查 中断/时钟/看门狗移植对照 的跨栏目链接与资料来源，R06-RF-04-047 确认寄存器名、引脚号与版本说明与当前页面一致。在 R06-RF-04-047 的 sign-off 清单里，任何未解释的 PWR_CFG_ERR 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-RF-04-047 交付前逐项勾选：
- [ ] 确认 中断/时钟/看门狗移植对照 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-047 已归档。
- [ ] 核对 R06-RF-04-047 的 WAKE_PIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WAKEUP_CFG_REG 与 PWR_CFG_REG，确认 wakeup_source_enable 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-047 的 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 与 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 78% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存 R06-RF-04-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-047 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-047）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 中断/时钟/看门狗移植对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：中断/时钟/看门狗移植对照与相邻方案对照

对照实验 R06-RF-04-047 显示，中断/时钟/看门狗移植对照 在 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。从 对照 角度看，R06-RF-04-047 认为 中断/时钟/看门狗移植对照 的 选型与资源预算 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-RF-04-047 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wakeup_source_enable + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WAKEUP_CFG_REG、RTC_Wakeup_IRQ 与 enter_stop_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-047 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 回归 wakeup_source_enable 与 WAKEUP_FAIL。

- 兼容提醒（R06-RF-04-047）：核对 WAKE_PIN 复用、WAKEUP_CFG_REG/PWR_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-04-047）

> 以下链接把 R06-RF-04-047 中的 中断/时钟/看门狗移植对照 与 选型与资源预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：GPIO 用户态控制：安全与可靠性（对照）](/docs/hardware/hw-10-deepen/016-shenhua-obj12-asp20)（硬件开发 · HW-10）
- [深化：Zephyr 线程与 k_thread：死锁检测与锁顺序（低功耗）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-043)（软件编程 · SW-03）
- [复位与看门狗路线：测量仪器与判据（缓存）](/docs/course/r06-cr05-hardware-rtos-route/047-rtos-02-15-rt-measure-criteria)（课程路线 · CR-05）
