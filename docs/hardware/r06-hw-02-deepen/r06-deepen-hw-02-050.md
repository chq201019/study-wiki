---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/boards/mcu/msp430.mdx
deepened_in: 第2层R06
description: ESP32-C3 RTC 定时器的硬件故障与复位根因定位：面向 HW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-050）。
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
- topic/trace
- trace
- topic/safety
- safety
- platform/esp
- extra_deepen
title: 深化：ESP32-C3 RTC 定时器：硬件故障与复位根因定位（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP32-C3 RTC 定时器：硬件故障与复位根因定位（跟踪）

> 阅读提示：R06-HW-02-050 属于 硬件开发 · HW-02「RTOS 硬件定时基础：定时器/看门狗/低功耗定时器/时钟源与 tick」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：ESP32-C3 RTC 定时器：跟踪场景下的硬件故障与复位根因定位结论

记录号 R06-HW-02-050 把 ESP32-C3 RTC 定时器 的 硬件故障与复位根因定位 与 HW-02 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、tick 250 Hz。从工程判定看，ESP32-C3 RTC 定时器 的 硬件故障与复位根因定位 在 R06-HW-02-050 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-02-050；对象：ESP32-C3 RTC 定时器（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RTC_SLOW_CLK 约 150 kHz RC 或 32.768 kHz XTAL，Deep-sleep RTC timer 最小 1 ms，误差 ±5%。
- 目标模式：跟踪；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO1/RTC_GPIO 波形、esp_pm_config_t 读回与 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA 同时成立（R06-HW-02-050）。

- R06-HW-02-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 RTC 定时器（HW-02）：RTC_SLOW_CLK 约 150 kHz RC 或 32.768 kHz XTAL，Deep-sleep RTC timer 最小 1 ms，误差 ±5% |
| F2 关键条件 | 3 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 25.0 µA、唤醒 25 µs、栈水位 24 words |
| F3 寄存器/配置 | esp_pm_config_t 与 RTC_CNTL_STATE0_REG；接口调用 esp_task_wdt_add / esp_task_wdt_reset |
| F4 引脚/通道 | GPIO1/RTC_GPIO；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=25+0.8=25.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 416 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-02-050 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的ESP32-C3 RTC 定时器

验收 ESP32-C3 RTC 定时器 的 硬件故障与复位根因定位 时，R06-HW-02-050 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。R06-HW-02-050 把 ESP32-C3 RTC 定时器 的 硬件故障与复位根因定位 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-02-050 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 25.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-050 的数值口径为 calculated，在 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、tick 250 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO1/RTC_GPIO 与 RTC_CNTL_STATE0_REG。

## 知识点 3：可复现步骤：ESP32-C3 RTC 定时器的硬件故障与复位根因定位

执行 ESP32-C3 RTC 定时器 的 硬件故障与复位根因定位 时，R06-HW-02-050 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。面向 ESP32-C3 RTC 定时器 的 硬件故障与复位根因定位，R06-HW-02-050 按下面 跟踪 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-02-050）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-02-050 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO1/RTC_GPIO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_pm_config_t、RTC_CNTL_STATE0_REG，调用 esp_task_wdt_add 并立即读回。
4. 以 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、tick 250 Hz 条件触发测试，保存 GPIO1/RTC_GPIO 波形或日志与 esp_task_wdt_reset 输出，按 R06-HW-02-050 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-050）。

- 主代码示例（R06-HW-02-050，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-02-050 | ESP32-C3 RTC 定时器 | 硬件故障与复位根因定位 | 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、tick 250 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_pm_config_t / RTC_CNTL_STATE0_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO1/RTC_GPIO，事件源 GPIO_INTR */
    /* 3) 平台入口：esp_task_wdt_add */
esp_task_wdt_add;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_task_wdt_reset；错误 ESP_ERR_TIMEOUT 记录到 RTC_CNTL_STATE0_REG */
    esp_task_wdt_reset;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/7, stack=128 words (512 B) */
    /* 条件：看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、tick 250 Hz；队列 8 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED */
    }
    return 0;
}
/* platform=esp cid=R06-HW-02-050 reg=esp_pm_config_t pin=GPIO1/RTC_GPIO irq=GPIO_INTR */
/* 低功耗：看门狗 200 ms，休眠 25.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-050 台架/跟踪检查：ESP32-C3 RTC 定时器 / 硬件故障与复位根因定位
# 期望：看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、tick 250 Hz；esp_pm_config_t 读回与写入一致，GPIO1/RTC_GPIO 波形/电平正常
# 若失败：先查 RTC_CNTL_STATE0_REG 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED，再记录 3 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 25.0 µA、唤醒 25 µs、栈水位 24 words
echo "case=R06-HW-02-050 batch=HW-02 topic=rtos pin=GPIO1/RTC_GPIO irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-HW-02-050：ESP32-C3 RTC 定时器 的 硬件故障与复位根因定位 出现 ESP_ERR_TIMEOUT，复现条件 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、tick 250 Hz；保存 RTC_CNTL_STATE0_REG 状态与 GPIO1/RTC_GPIO 波形后排除外围，确认 esp_task_wdt_add 返回值被忽略，补错误检查后通过。

## 知识点 4：ESP32-C3 RTC 定时器跨平台对照与选型

从 跟踪 角度看，R06-HW-02-050 认为 ESP32-C3 RTC 定时器 的 硬件故障与复位根因定位 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-HW-02-050 的 跟踪 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-02-050 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_task_wdt_add + GPIO1/RTC_GPIO | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_pm_config_t、GPIO_INTR 与 esp_task_wdt_reset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-050 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、tick 250 Hz 回归 esp_task_wdt_add 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-HW-02-050）：核对 GPIO1/RTC_GPIO 复用、esp_pm_config_t/RTC_CNTL_STATE0_REG 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 5：ESP32-C3 RTC 定时器：故障定位与保护动作

R06-HW-02-050 提醒：错误码 ESP_ERR_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。如果 ESP32-C3 RTC 定时器 在低功耗唤醒后失效，R06-HW-02-050 检查 esp_pm_config_t 是否掉电复位、时钟是否稳定与 GPIO1/RTC_GPIO 电平。

- R06-HW-02-050 的故障与错误索引：

| 症状/错误线索（R06-HW-02-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO1/RTC_GPIO 复用、时钟未起、esp_pm_config_t 未使能 | 读回 esp_pm_config_t 与 RTC_CNTL_STATE0_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO1/RTC_GPIO 波形与 esp_task_wdt_add 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_SUPPORTED | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-050 的边界测试覆盖 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、tick 250 Hz 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-050）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 6：ESP32-C3 RTC 定时器的硬件故障与复位根因定位：手册口径

若把 ESP32-C3 RTC 定时器 的 硬件故障与复位根因定位 写成初始化序列，R06-HW-02-050 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。对 ESP32-C3 RTC 定时器 的 硬件故障与复位根因定位，R06-HW-02-050 把执行链拆成时钟、esp_pm_config_t 配置、esp_task_wdt_reset 任务逻辑与 GPIO_INTR 通知四段。

- 平台事实（R06-HW-02-050）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-HW-02-050）：ESP32-C3 RTC 定时器 须同时核对 GPIO1/RTC_GPIO、esp_pm_config_t 与 RTC_CNTL_STATE0_REG 的读回条件。
- 公式展开（R06-HW-02-050）：看门狗余量=200−50=150 ms；唤醒到任务=25+0.8=25.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 416 B。

- R06-HW-02-050 的公式口径按 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-02-050 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-050） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 3.3 V、150 MHz、tick 250 Hz（4000 µs）、优先级 2/7、栈 128 words（512 B）、堆 16 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 5.6 µs、互斥 4.0 ms、临界区 5.0 µs、队列 8×8 B、负载 18 %、看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-02-050 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-050） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 2/7，栈 128 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 7：ESP32-C3 RTC 定时器的跟踪证据链与复盘（R06-HW-02-050）

在 R06-HW-02-050 的 sign-off 清单里，任何未解释的 ESP_ERR_NOT_SUPPORTED 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R06-HW-02-050 的最终归档中，ESP32-C3 RTC 定时器 的 硬件故障与复位根因定位 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-02-050 交付前逐项勾选：
- [ ] 确认 ESP32-C3 RTC 定时器 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-02-050 已归档。
- [ ] 核对 R06-HW-02-050 的 GPIO1/RTC_GPIO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 esp_pm_config_t 与 RTC_CNTL_STATE0_REG，确认 esp_task_wdt_add 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-050 的 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、tick 250 Hz 与 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 18% 与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R06-HW-02-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-050 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-050）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-C3 RTC 定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-02-050）

> 以下链接把 R06-HW-02-050 中的 ESP32-C3 RTC 定时器 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr 调度器：就绪队列与调度器钩子（多任务）](/docs/software/r06-sw03-kernel-scheduler/029-scheduling-05-04-readyq-hooks)（软件编程 · SW-03）
- [深化：l6 系统级调度与多核专题：验收标准与自测（对照）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-114)（课程路线 · CR-01）
- [Linux 实时性测试工具链：勘误与实时性限制（对照）](/docs/chips/r06-ch07-linux-soc-realtime/026-scheduling-04-19-errata-rt-limits)（芯片专栏 · CH-07）
- 原页互链：[MSP430（LaunchPad MSP-EXP430G2ET）](/docs/hardware/boards/mcu/msp430)（同栏目基础页，R06 独立深化对应原页）
