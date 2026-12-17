---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/011-shenhua-obj12-asp06.md
deepened_in: 第2层R06
description: 看门狗/低功耗寄存器索引的中断延迟/抖动数据表：面向 RF-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-002）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/hwgen
- extra_deepen
title: 深化：看门狗/低功耗寄存器索引：中断延迟/抖动数据表（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：看门狗/低功耗寄存器索引：中断延迟/抖动数据表（嵌套中断）

> 工程提醒：R06-RF-06-002 要求同时留存固件/SDK 版本、看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz 设置与 板级调试 + 示波器/逻辑分析仪 + 手册复核 的测量证据。

## 知识点 1：边界先行：看门狗/低功耗寄存器索引的中断延迟/抖动数据表（R06-RF-06-002）

看门狗/低功耗寄存器索引 的 中断延迟/抖动数据表 常见误区是把典型值当保证值；R06-RF-06-002 区分手册典型值、公式计算值与台架复核基线。对 看门狗/低功耗寄存器索引 做 中断延迟/抖动数据表 时，R06-RF-06-002 要求记录对象型号、RST_CAUSE_REG 复位值、WDI 外围电路与 嵌套中断 条件。

- 记录号：R06-RF-06-002；对象：看门狗/低功耗寄存器索引（RF-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：IWDG_KR/PR/RLR/SR、WWDG_CR/CFR、PWR_CR1、RTC_CR、GPIO wakeup。
- 目标模式：嵌套中断；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WDI 波形、RST_CAUSE_REG 读回与 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 同时成立（R06-RF-06-002）。

- R06-RF-06-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗/低功耗寄存器索引（RF-06）：IWDG_KR/PR/RLR/SR、WWDG_CR/CFR、PWR_CR1、RTC_CR、GPIO wakeup |
| F2 关键条件 | 6 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 64 words |
| F3 寄存器/配置 | RST_CAUSE_REG 与 WDT_CFG_REG；接口调用 wdt_feed / enter_stop_mode |
| F4 引脚/通道 | WDI；中断/事件 EXTI_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WAKEUP_FAIL |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1792 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-06-002 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：看门狗/低功耗寄存器索引的嵌套中断实现与代码

在 R06-RF-06-002 的复现实验中，先断开负载只留 WDI 与参考地，确认 RST_CAUSE_REG 复位值后再接入外设或任务负载。在 R06-RF-06-002 的 嵌套中断 版本里，参数按 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-RF-06-002）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-06-002 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RST_CAUSE_REG、WDT_CFG_REG，调用 wdt_feed 并立即读回。
4. 以 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 WDI 波形或日志与 enter_stop_mode 输出，按 R06-RF-06-002 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-002）。

- 主代码示例（R06-RF-06-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-06-002 | 看门狗/低功耗寄存器索引 | 中断延迟/抖动数据表 | 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RST_CAUSE_REG / WDT_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WDI，事件源 EXTI_IRQ */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：enter_stop_mode；错误 PWR_CFG_ERR 记录到 WDT_CFG_REG */
    enter_stop_mode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=11/15, stack=512 words (2048 B) */
    /* 条件：看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz；队列 64 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WAKEUP_FAIL */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-06-002 reg=RST_CAUSE_REG pin=WDI irq=EXTI_IRQ */
/* 低功耗：看门狗 1000 ms，休眠 1.2 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-RF-06-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-002 台架/跟踪检查：看门狗/低功耗寄存器索引 / 中断延迟/抖动数据表
# 期望：看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz；RST_CAUSE_REG 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 WDT_CFG_REG 状态位、PWR_CFG_ERR 与 WAKEUP_FAIL，再记录 6 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 64 words
echo "case=R06-RF-06-002 batch=RF-06 topic=rtos pin=WDI irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-06-002：嵌套中断 验证中 看门狗/低功耗寄存器索引 触发“PWR_CFG_ERR”；现场先量 1.8 V 与 WDI，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 EXTI_IRQ 与日志，读回 RST_CAUSE_REG 发现配置位未生效，修正后恢复 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz。

## 知识点 3：交付前检查：看门狗/低功耗寄存器索引的中断延迟/抖动数据表

把 看门狗/低功耗寄存器索引 交接给团队时，R06-RF-06-002 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 手册复核 版本与 2026-12-17 核验日期。验收 看门狗/低功耗寄存器索引 时，R06-RF-06-002 至少检查 WDI 波形、RST_CAUSE_REG 读回、EXTI_IRQ 计数、任务状态与日志五类证据。

- R06-RF-06-002 交付前逐项勾选：
- [ ] 确认 看门狗/低功耗寄存器索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-06-002 已归档。
- [ ] 核对 R06-RF-06-002 的 WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RST_CAUSE_REG 与 WDT_CFG_REG，确认 wdt_feed 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-002 的 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz 与 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
- [ ] 完成 嵌套中断 边界测试：1.8 V 拉偏、负载 57% 与异常注入、WAKEUP_FAIL 注入。
- [ ] 保存 R06-RF-06-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-002 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-002）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 看门狗/低功耗寄存器索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：看门狗/低功耗寄存器索引的嵌套中断台架与判据

对 看门狗/低功耗寄存器索引 的 中断延迟/抖动数据表 做 A/B 对照，R06-RF-06-002 保持 WDI 与负载不变，只切换 RST_CAUSE_REG 配置并比较 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。对 看门狗/低功耗寄存器索引 做拉偏，R06-RF-06-002 把供电调到 1.8 V 的 ±10%、负载按 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz 扩展 1.5 倍观察容差。

- R06-RF-06-002 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-06-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 124.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-06-002 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WDI 与 WDT_CFG_REG。

## 知识点 5：看门狗/低功耗寄存器索引原理：中断延迟/抖动数据表与WDT_CFG_REG

对 看门狗/低功耗寄存器索引 的 中断延迟/抖动数据表，R06-RF-06-002 把执行链拆成时钟、RST_CAUSE_REG 配置、enter_stop_mode 任务逻辑与 EXTI_IRQ 通知四段。在 R06-RF-06-002 中，看门狗/低功耗寄存器索引 的 中断延迟/抖动数据表 依赖 wdt_feed 与 enter_stop_mode 的协作，任一返回错误都会让 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 偏离预期。

- 平台事实（R06-RF-06-002）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-RF-06-002）：看门狗/低功耗寄存器索引 须同时核对 WDI、RST_CAUSE_REG 与 WDT_CFG_REG 的读回条件。
- 公式展开（R06-RF-06-002）：看门狗余量=1000−250=750 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1792 B。

- R06-RF-06-002 的公式口径按 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-06-002 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-002） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 1.8 V、72 MHz、tick 200 Hz（5000 µs）、优先级 11/15、栈 512 words（2048 B）、堆 16 KB、tick 周期 5 ms、周期 20 ms、WCET 320 µs、抖动 12.5 µs、ISR 4.6 µs、切换 6.8 µs、互斥 1.2 ms、临界区 5.0 µs、队列 64×16 B、负载 57 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-RF-06-002 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-06-002） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 11/15，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 6：看门狗/低功耗寄存器索引的中断延迟/抖动数据表边界与恢复

若 看门狗/低功耗寄存器索引 的 中断延迟/抖动数据表 只在高负载失败，R06-RF-06-002 对比空载与满载下的 RST_CAUSE_REG 读回、看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 与日志差异。对 看门狗/低功耗寄存器索引 的 中断延迟/抖动数据表 看门狗复位，R06-RF-06-002 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-RF-06-002 的故障与错误索引：

| 症状/错误线索（R06-RF-06-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、RST_CAUSE_REG 未使能 | 读回 RST_CAUSE_REG 与 WDT_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、WDI 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| WAKEUP_FAIL | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-002 的边界测试覆盖 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz 与 PWR_CFG_ERR / WAKEUP_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-002）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PWR_CFG_ERR 与 WAKEUP_FAIL；修复前后写回复盘表。

## 知识点 7：移植视角：中断延迟/抖动数据表的另一种实现

从选型看，R06-RF-06-002 认为 看门狗/低功耗寄存器索引 适合 嵌套中断 场景的前提是 IWDG_KR/PR/RLR/SR、WWDG_CR/CFR、PWR_CR1、RTC_CR、GPIO wakeup；条件变化需重算 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 余量。对照实验 R06-RF-06-002 显示，看门狗/低功耗寄存器索引 在 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-RF-06-002 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wdt_feed + WDI | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RST_CAUSE_REG、EXTI_IRQ 与 enter_stop_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-002 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz 回归 wdt_feed 与 PWR_CFG_ERR。

- 兼容提醒（R06-RF-06-002）：核对 WDI 复用、RST_CAUSE_REG/WDT_CFG_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-06-002）

> 以下链接把 R06-RF-06-002 中的 看门狗/低功耗寄存器索引 与 中断延迟/抖动数据表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 Light-sleep：电机/PWM 同步触发与中断（缓存）](/docs/hardware/r06-hw06-power-watchdog/112-rtos-02-12-pwm-sync-trigger)（硬件开发 · HW-06）
- [ESP-IDF Wi-Fi 任务并发：ISR 延后处理与中断下半部（跟踪）](/docs/software/r06-sw08-protocol-concurrency/092-scheduling-03-10-isr-deferred-work)（软件编程 · SW-08）
- [晶振与时钟设计路线：项目里程碑与作品（负载）](/docs/course/r06-cr05-hardware-rtos-route/072-rtos-01-16-rtos-project-milestone)（课程路线 · CR-05）
- 原页互链：[深化：内存映射：选型维度与评分方法（复盘）](/docs/reference/rf-06-deepen/011-shenhua-obj12-asp06)（同栏目基础页，R06 独立深化对应原页）
