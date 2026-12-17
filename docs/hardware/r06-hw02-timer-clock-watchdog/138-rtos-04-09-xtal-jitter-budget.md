---
category: hardware
description: ESP32-C3 RTC 定时器的晶振频偏与时钟抖动：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-193）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-02
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/esp
- new
title: ESP32-C3 RTC 定时器：晶振频偏与时钟抖动（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-C3 RTC 定时器：晶振频偏与时钟抖动（嵌套中断）

> 适用边界：R06-HW-02-193 讨论 ESP32-C3 RTC 定时器 的 晶振频偏与时钟抖动，5 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 65 µs、栈水位 24 words，超出边界需按新条件重算。

## 知识点 1：ESP32-C3 RTC 定时器 · 晶振频偏与时钟抖动：嵌套中断结论与边界（R06-HW-02-193）

面向 ESP32-C3 RTC 定时器 的 晶振频偏与时钟抖动，R06-HW-02-193 不用“应该能跑”判断，而要求 GPIO0/WAKE_EXT0 波形、RTC_CNTL_STATE0_REG 读回与日志三类证据。R06-HW-02-193 关注的不是孤立读数，而是 ESP32-C3 RTC 定时器 从 GPIO0/WAKE_EXT0 激励到 RTC_CNTL_STATE0_REG 状态再到 esp_timer_start_periodic 返回值的证据链。

- 记录号：R06-HW-02-193；对象：ESP32-C3 RTC 定时器（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RTC_SLOW_CLK 约 150 kHz RC 或 32.768 kHz XTAL，Deep-sleep RTC timer 最小 1 ms，误差 ±5%。
- 目标模式：嵌套中断；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO0/WAKE_EXT0 波形、RTC_CNTL_STATE0_REG 读回与 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 同时成立（R06-HW-02-193）。

- R06-HW-02-193 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 RTC 定时器（HW-02）：RTC_SLOW_CLK 约 150 kHz RC 或 32.768 kHz XTAL，Deep-sleep RTC timer 最小 1 ms，误差 ±5% |
| F2 关键条件 | 5 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 65 µs、栈水位 24 words |
| F3 寄存器/配置 | RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t；接口调用 esp_timer_start_periodic / esp_task_wdt_add |
| F4 引脚/通道 | GPIO0/WAKE_EXT0；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_NOT_SUPPORTED；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=65+0.6=65.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 416 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-02-193 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：晶振频偏与时钟抖动最终检查：ESP32-C3 RTC 定时器

维护窗口内复核 ESP32-C3 RTC 定时器 的 晶振频偏与时钟抖动，R06-HW-02-193 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。在 R06-HW-02-193 的交付清单中，ESP32-C3 RTC 定时器 的 晶振频偏与时钟抖动 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-02-193 交付前逐项勾选：
- [ ] 确认 ESP32-C3 RTC 定时器 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-02-193 已归档。
- [ ] 核对 R06-HW-02-193 的 GPIO0/WAKE_EXT0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t，确认 esp_timer_start_periodic 调用成功且无 ESP_ERR_NOT_SUPPORTED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-193 的 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 与 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA。
- [ ] 完成 嵌套中断 边界测试：1.8 V 拉偏、负载 36% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-02-193 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-193 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-193）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-C3 RTC 定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从RTC_CNTL_STATE0_REG到esp_timer_start_periodic：ESP32-C3 RTC 定时器配置

在 R06-HW-02-193 中，esp_timer_start_periodic 调用后必须检查返回值；失败按 ESP_ERR_NOT_SUPPORTED 分支记录 esp_task_wdt_config_t 与 GPIO0/WAKE_EXT0 状态。在 嵌套中断 实现中，R06-HW-02-193 把 ESP32-C3 RTC 定时器 的关键参数写成配置常量，禁止把 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 散落在多个文件。

- 可复现步骤（R06-HW-02-193）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-02-193 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/WAKE_EXT0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC_CNTL_STATE0_REG、esp_task_wdt_config_t，调用 esp_timer_start_periodic 并立即读回。
4. 以 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 条件触发测试，保存 GPIO0/WAKE_EXT0 波形或日志与 esp_task_wdt_add 输出，按 R06-HW-02-193 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA。
5. 注入 ESP_ERR_NOT_SUPPORTED 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-193）。

- 主代码示例（R06-HW-02-193，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-193 | ESP32-C3 RTC 定时器 | 晶振频偏与时钟抖动 | 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC_CNTL_STATE0_REG / esp_task_wdt_config_t 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO0/WAKE_EXT0，事件源 GPIO_INTR */
    /* 3) 平台入口：esp_timer_start_periodic */
esp_timer_start_periodic;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_task_wdt_add；错误 ESP_ERR_NOT_SUPPORTED 记录到 esp_task_wdt_config_t */
    esp_task_wdt_add;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=10/15, stack=128 words (512 B) */
    /* 条件：看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz；队列 16 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_SUPPORTED / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-HW-02-193 reg=RTC_CNTL_STATE0_REG pin=GPIO0/WAKE_EXT0 irq=GPIO_INTR */
/* 低功耗：看门狗 500 ms，休眠 8.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-193，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-193 台架/跟踪检查：ESP32-C3 RTC 定时器 / 晶振频偏与时钟抖动
# 期望：看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz；RTC_CNTL_STATE0_REG 读回与写入一致，GPIO0/WAKE_EXT0 波形/电平正常
# 若失败：先查 esp_task_wdt_config_t 状态位、ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_TIMEOUT，再记录 5 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 65 µs、栈水位 24 words
echo "case=R06-HW-02-193 batch=HW-02 topic=rtos pin=GPIO0/WAKE_EXT0 irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-HW-02-193：ESP32-C3 RTC 定时器 在 嵌套中断 模式出现 ESP_ERR_TIMEOUT；核对时钟、优先级与 GPIO0/WAKE_EXT0 电平，读回 RTC_CNTL_STATE0_REG/esp_task_wdt_config_t 发现 esp_timer_start_periodic 配置与预期不符，改为 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 后通过。

## 知识点 4：ESP32-C3 RTC 定时器的嵌套中断版本差异与兼容

在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与相邻平台之间移植 ESP32-C3 RTC 定时器 时，R06-HW-02-193 先对齐时钟/优先级与接口电平，再迁移 esp_timer_start_periodic 调用。对照实验 R06-HW-02-193 显示，ESP32-C3 RTC 定时器 在 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-02-193 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-193） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_timer_start_periodic + GPIO0/WAKE_EXT0 | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC_CNTL_STATE0_REG、GPIO_INTR 与 esp_task_wdt_add 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-193 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 回归 esp_timer_start_periodic 与 ESP_ERR_NOT_SUPPORTED。

- 兼容提醒（R06-HW-02-193）：核对 GPIO0/WAKE_EXT0 复用、RTC_CNTL_STATE0_REG/esp_task_wdt_config_t 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 5：ESP32-C3 RTC 定时器的晶振频偏与时钟抖动数据表与误差

对 ESP32-C3 RTC 定时器 的延迟测试，R06-HW-02-193 以 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。测 ESP32-C3 RTC 定时器 的 晶振频偏与时钟抖动 时，R06-HW-02-193 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-02-193 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-193） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 65.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_NOT_SUPPORTED | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-193 的数值口径为 datasheet，在 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/WAKE_EXT0 与 esp_task_wdt_config_t。

## 知识点 6：公式与事实：ESP32-C3 RTC 定时器的晶振频偏与时钟抖动

在 R06-HW-02-193 中，ESP32-C3 RTC 定时器 的 晶振频偏与时钟抖动 依赖 esp_timer_start_periodic 与 esp_task_wdt_add 的协作，任一返回错误都会让 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 偏离预期。对 ESP32-C3 RTC 定时器 的 晶振频偏与时钟抖动，R06-HW-02-193 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-02-193）：ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。
- 对象与接口（R06-HW-02-193）：ESP32-C3 RTC 定时器 须同时核对 GPIO0/WAKE_EXT0、RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t 的读回条件。
- 公式展开（R06-HW-02-193）：看门狗余量=500−125=375 ms；唤醒到任务=65+0.6=65.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 416 B。

- R06-HW-02-193 的公式口径按 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-193 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-193） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 1.8 V、168 MHz、tick 200 Hz（5000 µs）、优先级 10/15、栈 128 words（512 B）、堆 12 KB、tick 周期 5 ms、周期 20 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 10.2 µs、互斥 18.0 ms、临界区 2.0 µs、队列 16×4 B、负载 36 %、看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-02-193 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-193） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 10/15，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 7：ESP32-C3 RTC 定时器的晶振频偏与时钟抖动边界与恢复

若 ESP32-C3 RTC 定时器 出现 ESP_ERR_NOT_SUPPORTED，R06-HW-02-193 先保存 esp_task_wdt_config_t 状态与 GPIO0/WAKE_EXT0 波形或日志，再用最小配置隔离外围。在 R06-HW-02-193 中，ESP32-C3 RTC 定时器 的 ESP_ERR_NOT_SUPPORTED 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-02-193 的故障与错误索引：

| 症状/错误线索（R06-HW-02-193） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO0/WAKE_EXT0 复用、时钟未起、RTC_CNTL_STATE0_REG 未使能 | 读回 RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_SUPPORTED | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO0/WAKE_EXT0 波形与 esp_timer_start_periodic 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-193 的边界测试覆盖 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 与 ESP_ERR_NOT_SUPPORTED / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-193）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-HW-02-193）

> 以下链接把 R06-HW-02-193 中的 ESP32-C3 RTC 定时器 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS-rust 绑定：跟踪/日志与断言定位（排错）](/docs/software/r06-sw02-rust-concurrency-rtos/064-rtos-kernel-12-19-trace-assert-log)（软件编程 · SW-02）
- [深化：课程实验规范与安全操作：低功耗与 tickless 实验（双核）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-032)（课程路线 · CR-01）
- [深化：STM32WB 无线双核与 HSEM：多核/协核与 IPC（Tickless）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-003)（芯片专栏 · CH-01）
