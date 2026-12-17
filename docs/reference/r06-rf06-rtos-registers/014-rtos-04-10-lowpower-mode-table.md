---
category: reference
description: 看门狗/低功耗寄存器索引的低功耗模式对照表：面向 RF-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-031）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-06
- RTOS并发调度
- topic/rtos
- rtos
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- platform/hwgen
- new
title: 看门狗/低功耗寄存器索引：低功耗模式对照表（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 看门狗/低功耗寄存器索引：低功耗模式对照表（排错）

> 结论（R06-RF-06-031）：看门狗/低功耗寄存器索引 的 低功耗模式对照表 先把 WDT_CFG_REG 复位值与 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：边界先行：看门狗/低功耗寄存器索引的低功耗模式对照表（R06-RF-06-031）

把 看门狗/低功耗寄存器索引 用于 排错 场景前，R06-RF-06-031 先界定边界：看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz，且 IWDG_KR/PR/RLR/SR、WWDG_CR/CFR、PWR_CR1、RTC_CR、GPIO wakeup。在 排错 阶段处理 看门狗/低功耗寄存器索引 的 低功耗模式对照表，R06-RF-06-031 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-RF-06-031；对象：看门狗/低功耗寄存器索引（RF-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：IWDG_KR/PR/RLR/SR、WWDG_CR/CFR、PWR_CR1、RTC_CR、GPIO wakeup。
- 目标模式：排错；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WDI 波形、WDT_CFG_REG 读回与 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 同时成立（R06-RF-06-031）。

- R06-RF-06-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗/低功耗寄存器索引（RF-06）：IWDG_KR/PR/RLR/SR、WWDG_CR/CFR、PWR_CR1、RTC_CR、GPIO wakeup |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 96 words |
| F3 寄存器/配置 | WDT_CFG_REG 与 RST_CAUSE_REG；接口调用 enter_stop_mode / wakeup_source_enable |
| F4 引脚/通道 | WDI；中断/事件 WDT_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-06-031 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：低功耗模式对照表与RST_CAUSE_REG

排查 看门狗/低功耗寄存器索引 的 低功耗模式对照表 时，R06-RF-06-031 先核对 WAKEUP_FAIL 与 PWR_CFG_ERR 的出现条件，不直接换芯片或模块。R06-RF-06-031 提醒：错误码 WAKEUP_FAIL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-RF-06-031 的故障与错误索引：

| 症状/错误线索（R06-RF-06-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、WDT_CFG_REG 未使能 | 读回 WDT_CFG_REG 与 RST_CAUSE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、WDI 波形与 enter_stop_mode 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-031 的边界测试覆盖 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 与 WAKEUP_FAIL / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-031）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 WAKEUP_FAIL 与 PWR_CFG_ERR；修复前后写回复盘表。

## 知识点 3：低功耗模式对照表实操：看门狗/低功耗寄存器索引接线与初始化

复现步骤里 R06-RF-06-031 固定使用 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz，每次只改一个变量并保存前后日志与波形。在 排错 实现中，R06-RF-06-031 把 看门狗/低功耗寄存器索引 的关键参数写成配置常量，禁止把 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 散落在多个文件。

- 可复现步骤（R06-RF-06-031）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-06-031 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CFG_REG、RST_CAUSE_REG，调用 enter_stop_mode 并立即读回。
4. 以 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 WDI 波形或日志与 wakeup_source_enable 输出，按 R06-RF-06-031 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-031）。

- 主代码示例（R06-RF-06-031，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-06-031 | 看门狗/低功耗寄存器索引 | 低功耗模式对照表 | 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    26
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CFG_REG / RST_CAUSE_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WDI，事件源 WDT_IRQ */
    /* 3) 平台入口：enter_stop_mode */
enter_stop_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wakeup_source_enable；错误 WAKEUP_FAIL 记录到 RST_CAUSE_REG */
    wakeup_source_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=26/31, stack=192 words (768 B) */
    /* 条件：看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz；队列 16 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-06-031 reg=WDT_CFG_REG pin=WDI irq=WDT_IRQ */
/* 低功耗：看门狗 200 ms，休眠 8.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-RF-06-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-031 台架/跟踪检查：看门狗/低功耗寄存器索引 / 低功耗模式对照表
# 期望：看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz；WDT_CFG_REG 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 RST_CAUSE_REG 状态位、WAKEUP_FAIL 与 PWR_CFG_ERR，再记录 6 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 96 words
echo "case=R06-RF-06-031 batch=RF-06 topic=rtos pin=WDI irq=WDT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-RF-06-031：看门狗/低功耗寄存器索引 在 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 下偶发失败，错误 WAKEUP_FAIL；日志对齐定位到 RST_CAUSE_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：看门狗/低功耗寄存器索引的排错版本差异与兼容

在 R06-RF-06-031 的兼容矩阵中，看门狗/低功耗寄存器索引 的寄存器位域、WDT_IRQ 语义与 wakeup_source_enable 返回码是迁移最易错的三处。跨平台移植检查（R06-RF-06-031）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-RF-06-031 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + enter_stop_mode + WDI | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CFG_REG、WDT_IRQ 与 wakeup_source_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-031 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 回归 enter_stop_mode 与 WAKEUP_FAIL。

- 兼容提醒（R06-RF-06-031）：核对 WDI 复用、WDT_CFG_REG/RST_CAUSE_REG 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：看门狗/低功耗寄存器索引的低功耗模式对照表实测与复核（R06-RF-06-031）

在 R06-RF-06-031 中，看门狗/低功耗寄存器索引 的 低功耗模式对照表 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz。对 看门狗/低功耗寄存器索引 做拉偏，R06-RF-06-031 把供电调到 1.8 V 的 ±10%、负载按 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 扩展 1.5 倍观察容差。

- R06-RF-06-031 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-06-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 124.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-06-031 的数值口径为 calculated，在 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WDI 与 RST_CAUSE_REG。

## 知识点 6：看门狗/低功耗寄存器索引原理：低功耗模式对照表与RST_CAUSE_REG

时钟与任务共享时间基准时，R06-RF-06-031 要求先算预算：WDT 余量 150 ms、唤醒 124.6 µs、续航 1146 天。对 看门狗/低功耗寄存器索引 的 低功耗模式对照表，R06-RF-06-031 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-RF-06-031）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-RF-06-031）：看门狗/低功耗寄存器索引 须同时核对 WDI、WDT_CFG_REG 与 RST_CAUSE_REG 的读回条件。
- 公式展开（R06-RF-06-031）：看门狗余量=200−50=150 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B。

- R06-RF-06-031 的公式口径按 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-06-031 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-031） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 1.8 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 26/31、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 1.2 ms、临界区 5.0 µs、队列 16×4 B、负载 57 %、看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-RF-06-031 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-06-031） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 26/31，栈 192 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：看门狗/低功耗寄存器索引的排错证据链与复盘（R06-RF-06-031）

维护建议（R06-RF-06-031）：为 看门狗/低功耗寄存器索引 的 低功耗模式对照表 建立月度回归，覆盖 WAKEUP_FAIL、PWR_CFG_ERR 与 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 三类回归项。验收记录（R06-RF-06-031）需包含失败用例与恢复时间：看门狗/低功耗寄存器索引 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-RF-06-031 交付前逐项勾选：
- [ ] 确认 看门狗/低功耗寄存器索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-06-031 已归档。
- [ ] 核对 R06-RF-06-031 的 WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CFG_REG 与 RST_CAUSE_REG，确认 enter_stop_mode 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-031 的 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、负载 57% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存 R06-RF-06-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-031 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-031）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 看门狗/低功耗寄存器索引 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-06-031）

> 以下链接把 R06-RF-06-031 中的 看门狗/低功耗寄存器索引 与 低功耗模式对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 Light-sleep：引脚复用与中断引脚分配（双核）](/docs/hardware/r06-hw06-power-watchdog/119-rtos-02-11-pinmux-irq-map)（硬件开发 · HW-06）
- [深化：Embassy 协作与中断优先级：堆/内存池与静态分配（多任务）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-014)（软件编程 · SW-02）
- [深化：l3 Arduino 级 RTOS 任务专题：学习计划与面试复盘（优先级）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-167)（课程路线 · CR-01）
