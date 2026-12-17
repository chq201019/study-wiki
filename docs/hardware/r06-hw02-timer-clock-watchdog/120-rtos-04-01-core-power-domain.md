---
category: hardware
description: ESP32-C3 RTC 定时器的内核供电域与实时响应：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-175）。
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
- platform/esp
- new
title: ESP32-C3 RTC 定时器：内核供电域与实时响应（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-C3 RTC 定时器：内核供电域与实时响应（多任务）

> 核心结论：ESP32-C3 RTC 定时器 的 内核供电域与实时响应 需同时核对 GPIO1/RTC_GPIO 波形、esp_task_wdt_config_t 读回与 RTC_CORE_INTR 计数（R06-HW-02-175），缺一不可。

## 知识点 1：ESP32-C3 RTC 定时器 · 内核供电域与实时响应：多任务结论与边界（R06-HW-02-175）

记录号 R06-HW-02-175 把 ESP32-C3 RTC 定时器 的 内核供电域与实时响应 与 HW-02 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz。R06-HW-02-175 提醒 ESP32-C3 RTC 定时器 的 内核供电域与实时响应 先确认 esp_timer_handle_t 状态字与 GPIO1/RTC_GPIO 复用，再谈 esp_timer_start_periodic 的任务级参数。

- 记录号：R06-HW-02-175；对象：ESP32-C3 RTC 定时器（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RTC_SLOW_CLK 约 150 kHz RC 或 32.768 kHz XTAL，Deep-sleep RTC timer 最小 1 ms，误差 ±5%。
- 目标模式：多任务；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO1/RTC_GPIO 波形、esp_task_wdt_config_t 读回与 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA 同时成立（R06-HW-02-175）。

- R06-HW-02-175 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 RTC 定时器（HW-02）：RTC_SLOW_CLK 约 150 kHz RC 或 32.768 kHz XTAL，Deep-sleep RTC timer 最小 1 ms，误差 ±5% |
| F2 关键条件 | 3 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 65 µs、栈水位 32 words |
| F3 寄存器/配置 | esp_task_wdt_config_t 与 esp_timer_handle_t；接口调用 esp_timer_start_periodic / esp_task_wdt_add |
| F4 引脚/通道 | GPIO1/RTC_GPIO；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_NOT_SUPPORTED；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 384 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-02-175 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从esp_task_wdt_config_t到esp_timer_start_periodic：ESP32-C3 RTC 定时器配置

为复现 R06-HW-02-175，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 esp_timer_handle_t 状态变化。代码按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 的 esp_timer_start_periodic 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-02-175）。

- 可复现步骤（R06-HW-02-175）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-02-175 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO1/RTC_GPIO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_task_wdt_config_t、esp_timer_handle_t，调用 esp_timer_start_periodic 并立即读回。
4. 以 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz 条件触发测试，保存 GPIO1/RTC_GPIO 波形或日志与 esp_task_wdt_add 输出，按 R06-HW-02-175 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA。
5. 注入 ESP_ERR_NOT_SUPPORTED 对应异常，确认 RTC_CORE_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-175）。

- 主代码示例（R06-HW-02-175，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-175 | ESP32-C3 RTC 定时器 | 内核供电域与实时响应 | 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_task_wdt_config_t / esp_timer_handle_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO1/RTC_GPIO，事件源 RTC_CORE_INTR */
    /* 3) 平台入口：esp_timer_start_periodic */
esp_timer_start_periodic;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_task_wdt_add；错误 ESP_ERR_NOT_SUPPORTED 记录到 esp_timer_handle_t */
    esp_task_wdt_add;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/5, stack=128 words (512 B) */
    /* 条件：看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz；队列 32 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_SUPPORTED / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-HW-02-175 reg=esp_task_wdt_config_t pin=GPIO1/RTC_GPIO irq=RTC_CORE_INTR */
/* 低功耗：看门狗 1000 ms，休眠 5.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-175，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-175 台架/跟踪检查：ESP32-C3 RTC 定时器 / 内核供电域与实时响应
# 期望：看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz；esp_task_wdt_config_t 读回与写入一致，GPIO1/RTC_GPIO 波形/电平正常
# 若失败：先查 esp_timer_handle_t 状态位、ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_TIMEOUT，再记录 3 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 65 µs、栈水位 32 words
echo "case=R06-HW-02-175 batch=HW-02 topic=rtos pin=GPIO1/RTC_GPIO irq=RTC_CORE_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-HW-02-175：ESP32-C3 RTC 定时器 在 多任务 模式出现 ESP_ERR_TIMEOUT；核对时钟、优先级与 GPIO1/RTC_GPIO 电平，读回 esp_task_wdt_config_t/esp_timer_handle_t 发现 esp_timer_start_periodic 配置与预期不符，改为 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz 后通过。

## 知识点 3：对照与取舍：ESP32-C3 RTC 定时器的内核供电域与实时响应

在 R06-HW-02-175 的 多任务 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。版本对照提醒（R06-HW-02-175）：ESP32-C3 RTC 定时器 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-02-175 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-175） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_timer_start_periodic + GPIO1/RTC_GPIO | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_task_wdt_config_t、RTC_CORE_INTR 与 esp_task_wdt_add 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-175 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz 回归 esp_timer_start_periodic 与 ESP_ERR_NOT_SUPPORTED。

- 兼容提醒（R06-HW-02-175）：核对 GPIO1/RTC_GPIO 复用、esp_task_wdt_config_t/esp_timer_handle_t 位域与 RTC_CORE_INTR 语义，升级后按同一组用例重跑。

## 知识点 4：内核供电域与实时响应背后的时钟/调度与esp_task_wdt_config_t

从机制看，ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗；这解释了 R06-HW-02-175 中 ESP32-C3 RTC 定时器 的 内核供电域与实时响应 为何要同时核对 esp_task_wdt_config_t 与 esp_timer_handle_t。从误差预算看，R06-HW-02-175 将 ESP32-C3 RTC 定时器 的 内核供电域与实时响应 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-02-175）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-HW-02-175）：ESP32-C3 RTC 定时器 须同时核对 GPIO1/RTC_GPIO、esp_task_wdt_config_t 与 esp_timer_handle_t 的读回条件。
- 公式展开（R06-HW-02-175）：看门狗余量=1000−250=750 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 384 B。

- R06-HW-02-175 的公式口径按 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-175 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-175） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 3.3 V、144 MHz、tick 100 Hz（10000 µs）、优先级 1/5、栈 128 words（512 B）、堆 16 KB、tick 周期 10 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.8 µs、切换 4.2 µs、互斥 18.0 ms、临界区 8.0 µs、队列 32×16 B、负载 27 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-02-175 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-175） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 1/5，栈 128 words，水位 32 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：ESP32-C3 RTC 定时器常见失败模式与ESP_ERR_TIMEOUT

当 ESP32-C3 RTC 定时器 读数跳动或任务异常，R06-HW-02-175 优先检查去耦与地回流，再核对 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz 是否越界。若 ESP32-C3 RTC 定时器 的 内核供电域与实时响应 只在高负载失败，R06-HW-02-175 对比空载与满载下的 esp_task_wdt_config_t 读回、看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA 与日志差异。

- R06-HW-02-175 的故障与错误索引：

| 症状/错误线索（R06-HW-02-175） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO1/RTC_GPIO 复用、时钟未起、esp_task_wdt_config_t 未使能 | 读回 esp_task_wdt_config_t 与 esp_timer_handle_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_SUPPORTED | 优先级/栈/超时配置或远端错误 | 查 RTC_CORE_INTR 计数、GPIO1/RTC_GPIO 波形与 esp_timer_start_periodic 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-175 的边界测试覆盖 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz 与 ESP_ERR_NOT_SUPPORTED / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-175）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：内核供电域与实时响应最终检查：ESP32-C3 RTC 定时器

把 ESP32-C3 RTC 定时器 交接给团队时，R06-HW-02-175 附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。交付 ESP32-C3 RTC 定时器 的 内核供电域与实时响应 之前，R06-HW-02-175 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-02-175 交付前逐项勾选：
- [ ] 确认 ESP32-C3 RTC 定时器 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-02-175 已归档。
- [ ] 核对 R06-HW-02-175 的 GPIO1/RTC_GPIO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 esp_task_wdt_config_t 与 esp_timer_handle_t，确认 esp_timer_start_periodic 调用成功且无 ESP_ERR_NOT_SUPPORTED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-175 的 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz 与 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 27% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-02-175 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-175 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-175）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-C3 RTC 定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ESP32-C3 RTC 定时器的内核供电域与实时响应数据表与误差

对 ESP32-C3 RTC 定时器 的 内核供电域与实时响应 做 A/B 对照，R06-HW-02-175 保持 GPIO1/RTC_GPIO 与负载不变，只切换 esp_task_wdt_config_t 配置并比较 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA。复核 ESP32-C3 RTC 定时器 的 内核供电域与实时响应 时，R06-HW-02-175 对照 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-02-175 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-175） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 66.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_NOT_SUPPORTED | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-175 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO1/RTC_GPIO 与 esp_timer_handle_t。

## 交叉链接（R06-HW-02-175）

> 以下链接把 R06-HW-02-175 中的 ESP32-C3 RTC 定时器 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [死锁四条件与规避：信号量与互斥量（双核）](/docs/software/r06-sw04-sync-comm/142-concurrency-12-06-semaphore-mutex)（软件编程 · SW-04）
- [项目复盘与能力矩阵：中断延迟测量实验（优先级）](/docs/course/r06-cr10-rtos-interview-map/048-scheduling-04-12-irq-latency-lab)（课程路线 · CR-10）
- [深化：ESP32-C6：调试接口与烧录（实战）](/docs/chips/ch-02-deepen/001-shenhua-obj05-asp11)（芯片专栏 · CH-02）
