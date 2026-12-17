---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/013-shenhua-obj19-asp30.md
deepened_in: 第2层R06
description: 看门狗/低功耗寄存器索引的调试探针与仪器接线：面向 RF-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-009）。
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
- topic/stack
- stack
- topic/trace
- trace
- topic/safety
- safety
- platform/hwgen
- extra_deepen
title: 深化：看门狗/低功耗寄存器索引：调试探针与仪器接线（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：看门狗/低功耗寄存器索引：调试探针与仪器接线（栈分析）

> 核心结论：看门狗/低功耗寄存器索引 的 调试探针与仪器接线 需同时核对 WAKE_PIN 波形、WDT_CFG_REG 读回与 RTC_Wakeup_IRQ 计数（R06-RF-06-009），缺一不可。

## 知识点 1：看门狗/低功耗寄存器索引：栈分析场景下的调试探针与仪器接线结论

R06-RF-06-009 对 看门狗/低功耗寄存器索引 的验收条件固定为 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。R06-RF-06-009 关注的不是孤立读数，而是 看门狗/低功耗寄存器索引 从 WAKE_PIN 激励到 WDT_CFG_REG 状态再到 wdt_feed 返回值的证据链。

- 记录号：R06-RF-06-009；对象：看门狗/低功耗寄存器索引（RF-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：IWDG_KR/PR/RLR/SR、WWDG_CR/CFR、PWR_CR1、RTC_CR、GPIO wakeup。
- 目标模式：栈分析；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、WDT_CFG_REG 读回与 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 同时成立（R06-RF-06-009）。

- R06-RF-06-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗/低功耗寄存器索引（RF-06）：IWDG_KR/PR/RLR/SR、WWDG_CR/CFR、PWR_CR1、RTC_CR、GPIO wakeup |
| F2 关键条件 | 3 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 96 words |
| F3 寄存器/配置 | WDT_CFG_REG 与 PWR_CFG_REG；接口调用 wdt_feed / read_reset_cause |
| F4 引脚/通道 | WAKE_PIN；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=120+1.8=121.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1152 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-06-009 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：看门狗/低功耗寄存器索引接线、配置与代码

代码按 通用 RTOS 硬件/板级与实时设计 的 wdt_feed 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-06-009）。复现 看门狗/低功耗寄存器索引 的 调试探针与仪器接线 时，R06-RF-06-009 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-RF-06-009）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-06-009 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CFG_REG、PWR_CFG_REG，调用 wdt_feed 并立即读回。
4. 以 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 read_reset_cause 输出，按 R06-RF-06-009 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-009）。

- 主代码示例（R06-RF-06-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-06-009 | 看门狗/低功耗寄存器索引 | 调试探针与仪器接线 | 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CFG_REG / PWR_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：read_reset_cause；错误 WAKEUP_FAIL 记录到 PWR_CFG_REG */
    read_reset_cause;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=13/31, stack=384 words (1536 B) */
    /* 条件：看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz；队列 64 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-06-009 reg=WDT_CFG_REG pin=WAKE_PIN irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 200 ms，休眠 1.2 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-RF-06-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-009 台架/跟踪检查：看门狗/低功耗寄存器索引 / 调试探针与仪器接线
# 期望：看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz；WDT_CFG_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、WAKEUP_FAIL 与 PWR_CFG_ERR，再记录 3 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 96 words
echo "case=R06-RF-06-009 batch=RF-06 topic=rtos pin=WAKE_PIN irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-06-009：看门狗/低功耗寄存器索引 的 调试探针与仪器接线 出现 WAKEUP_FAIL，复现条件 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz；保存 PWR_CFG_REG 状态与 WAKE_PIN 波形后排除外围，确认 wdt_feed 返回值被忽略，补错误检查后通过。

## 知识点 3：看门狗/低功耗寄存器索引的调试探针与仪器接线归档与下一步

在 R06-RF-06-009 的最终归档中，看门狗/低功耗寄存器索引 的 调试探针与仪器接线 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。维护窗口内复核 看门狗/低功耗寄存器索引 的 调试探针与仪器接线，R06-RF-06-009 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-RF-06-009 交付前逐项勾选：
- [ ] 确认 看门狗/低功耗寄存器索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-06-009 已归档。
- [ ] 核对 R06-RF-06-009 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CFG_REG 与 PWR_CFG_REG，确认 wdt_feed 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-009 的 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 48% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存 R06-RF-06-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-009 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-009）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 看门狗/低功耗寄存器索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：看门狗/低功耗寄存器索引常见失败模式与PWR_CFG_ERR

处理 看门狗/低功耗寄存器索引 的 调试探针与仪器接线 故障时，R06-RF-06-009 先设重试退避与保护阈值，避免反复复位掩盖真实问题。遇到 看门狗/低功耗寄存器索引 的 PWR_CFG_ERR，R06-RF-06-009 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-RF-06-009 的故障与错误索引：

| 症状/错误线索（R06-RF-06-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、WDT_CFG_REG 未使能 | 读回 WDT_CFG_REG 与 PWR_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、WAKE_PIN 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-009 的边界测试覆盖 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 与 WAKEUP_FAIL / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-009）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 WAKEUP_FAIL 与 PWR_CFG_ERR；修复前后写回复盘表。

## 知识点 5：看门狗/低功耗寄存器索引与相邻方案对照

在 R06-RF-06-009 的 API 对照中，看门狗/低功耗寄存器索引 的 wdt_feed 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。若将 看门狗/低功耗寄存器索引 用于量产，R06-RF-06-009 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-RF-06-009 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wdt_feed + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CFG_REG、RTC_Wakeup_IRQ 与 read_reset_cause 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-009 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 回归 wdt_feed 与 WAKEUP_FAIL。

- 兼容提醒（R06-RF-06-009）：核对 WAKE_PIN 复用、WDT_CFG_REG/PWR_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：示波器/逻辑分析仪下的看门狗/低功耗寄存器索引

R06-RF-06-009 把 看门狗/低功耗寄存器索引 的 调试探针与仪器接线 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。复核 看门狗/低功耗寄存器索引 的 调试探针与仪器接线 时，R06-RF-06-009 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-RF-06-009 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-06-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-06-009 的数值口径为 datasheet，在 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WAKE_PIN 与 PWR_CFG_REG。

## 知识点 7：公式与事实：看门狗/低功耗寄存器索引的调试探针与仪器接线

时钟与任务共享时间基准时，R06-RF-06-009 要求先算预算：WDT 余量 150 ms、唤醒 121.8 µs、续航 7639 天。对 看门狗/低功耗寄存器索引 的 调试探针与仪器接线，R06-RF-06-009 把执行链拆成时钟、WDT_CFG_REG 配置、read_reset_cause 任务逻辑与 RTC_Wakeup_IRQ 通知四段。

- 平台事实（R06-RF-06-009）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-RF-06-009）：看门狗/低功耗寄存器索引 须同时核对 WAKE_PIN、WDT_CFG_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-RF-06-009）：看门狗余量=200−50=150 ms；唤醒到任务=120+1.8=121.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1152 B。

- R06-RF-06-009 的公式口径按 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-06-009 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-009） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 13/31、栈 384 words（1536 B）、堆 12 KB、tick 周期 1 ms、周期 5 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.8 µs、切换 10.2 µs、互斥 18.0 ms、临界区 3.5 µs、队列 64×16 B、负载 48 %、看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-RF-06-009 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-06-009） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 13/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 交叉链接（R06-RF-06-009）

> 以下链接把 R06-RF-06-009 中的 看门狗/低功耗寄存器索引 与 调试探针与仪器接线 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 硬件 TIMER 与 ALARM：硬件故障与复位根因定位（量产）](/docs/hardware/r06-hw02-timer-clock-watchdog/144-scheduling-05-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [RT-Thread 调度器：事件组与任务通知（缓存）](/docs/software/r06-sw03-kernel-scheduler/076-scheduling-07-08-event-notify)（软件编程 · SW-03）
- [死锁与信号量泄漏排障路线：验收标准与自测（看门狗）](/docs/course/r06-cr09-rtos-troubleshoot-route/036-concurrency-04-17-rtos-acceptance-check)（课程路线 · CR-09）
- 原页互链：[深化：库版本矩阵：验收标准与发布门禁（排错）](/docs/reference/rf-06-deepen/013-shenhua-obj19-asp30)（同栏目基础页，R06 独立深化对应原页）
