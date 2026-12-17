---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/025-shenhua-obj18-asp10.md
deepened_in: 第2层R06
description: ESP-IDF Tickless 低功耗首例的串口/RTT 日志验证：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-003）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-01
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/interrupt
- interrupt
- platform/esp
- extra_deepen
title: 深化：ESP-IDF Tickless 低功耗首例：串口/RTT 日志验证（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP-IDF Tickless 低功耗首例：串口/RTT 日志验证（嵌套中断）

> 实测导向（R06-QS-01-003）：ESP-IDF Tickless 低功耗首例 的 串口/RTT 日志验证 采用 calculated 口径，数值条件为 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz，禁止把计算值当实测。

## 知识点 1：ESP-IDF Tickless 低功耗首例 · 串口/RTT 日志验证：嵌套中断结论与边界（R06-QS-01-003）

对 ESP-IDF Tickless 低功耗首例 做 串口/RTT 日志验证 时，R06-QS-01-003 要求记录对象型号、esp_timer_handle_t 复位值、GPIO1/RTC_GPIO 外围电路与 嵌套中断 条件。ESP-IDF Tickless 低功耗首例 的 串口/RTT 日志验证 常见误区是把典型值当保证值；R06-QS-01-003 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-QS-01-003；对象：ESP-IDF Tickless 低功耗首例（QS-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：esp_pm_configure 动态调频 80/240 MHz，light-sleep 0.8 mA，唤醒源 GPIO。
- 目标模式：嵌套中断；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO1/RTC_GPIO 波形、esp_timer_handle_t 读回与 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA 同时成立（R06-QS-01-003）。

- R06-QS-01-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF Tickless 低功耗首例（QS-01）：esp_pm_configure 动态调频 80/240 MHz，light-sleep 0.8 mA，唤醒源 GPIO |
| F2 关键条件 | 3 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 12.0 µA、唤醒 40 µs、栈水位 24 words |
| F3 寄存器/配置 | esp_timer_handle_t 与 esp_task_wdt_config_t；接口调用 esp_task_wdt_reset / esp_timer_start_periodic |
| F4 引脚/通道 | GPIO1/RTC_GPIO；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_NOT_SUPPORTED；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=40+2.4=42.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1440 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-003 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF Tickless 低功耗首例的嵌套中断证据链与复盘（R06-QS-01-003）

在 R06-QS-01-003 的交付清单中，ESP-IDF Tickless 低功耗首例 的 串口/RTT 日志验证 需注明测试温度、供电电压与固件/SDK 精确版本号。如果 ESP-IDF Tickless 低功耗首例 涉及低功耗或故障安全，R06-QS-01-003 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-QS-01-003 交付前逐项勾选：
- [ ] 确认 ESP-IDF Tickless 低功耗首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-003 已归档。
- [ ] 核对 R06-QS-01-003 的 GPIO1/RTC_GPIO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 esp_timer_handle_t 与 esp_task_wdt_config_t，确认 esp_task_wdt_reset 调用成功且无 ESP_ERR_NOT_SUPPORTED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-003 的 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz 与 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA。
- [ ] 完成 嵌套中断 边界测试：1.8 V 拉偏、负载 27% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-QS-01-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-003 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-003）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF Tickless 低功耗首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ESP-IDF Tickless 低功耗首例的串口/RTT 日志验证：手册口径

对 ESP-IDF Tickless 低功耗首例，R06-QS-01-003 提醒量程与调度参数是两回事：esp_task_wdt_reset 的参数须与 GPIO1/RTC_GPIO 电平及 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz 匹配。从误差预算看，R06-QS-01-003 将 ESP-IDF Tickless 低功耗首例 的 串口/RTT 日志验证 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-QS-01-003）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-QS-01-003）：ESP-IDF Tickless 低功耗首例 须同时核对 GPIO1/RTC_GPIO、esp_timer_handle_t 与 esp_task_wdt_config_t 的读回条件。
- 公式展开（R06-QS-01-003）：看门狗余量=2000−500=1500 ms；唤醒到任务=40+2.4=42.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1440 B。

- R06-QS-01-003 的公式口径按 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-003 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-003） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 1.8 V、144 MHz、tick 100 Hz（10000 µs）、优先级 9/15、栈 384 words（1536 B）、堆 8 KB、tick 周期 10 ms、周期 50 ms、WCET 420 µs、抖动 12.5 µs、ISR 2.4 µs、切换 10.2 µs、互斥 1.2 ms、临界区 12.0 µs、队列 8×16 B、负载 27 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-QS-01-003 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-003） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 9/15，栈 384 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 4：串口/RTT 日志验证实操：ESP-IDF Tickless 低功耗首例接线与初始化

在 R06-QS-01-003 的复现实验中，先断开负载只留 GPIO1/RTC_GPIO 与参考地，确认 esp_timer_handle_t 复位值后再接入外设或任务负载。面向 ESP-IDF Tickless 低功耗首例 的 串口/RTT 日志验证，R06-QS-01-003 按下面 嵌套中断 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-QS-01-003）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-003 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO1/RTC_GPIO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_timer_handle_t、esp_task_wdt_config_t，调用 esp_task_wdt_reset 并立即读回。
4. 以 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz 条件触发测试，保存 GPIO1/RTC_GPIO 波形或日志与 esp_timer_start_periodic 输出，按 R06-QS-01-003 记录 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA。
5. 注入 ESP_ERR_NOT_SUPPORTED 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-003）。

- 主代码示例（R06-QS-01-003，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-003 | ESP-IDF Tickless 低功耗首例 | 串口/RTT 日志验证 | 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_timer_handle_t / esp_task_wdt_config_t 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO1/RTC_GPIO，事件源 GPIO_INTR */
    /* 3) 平台入口：esp_task_wdt_reset */
esp_task_wdt_reset;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_timer_start_periodic；错误 ESP_ERR_NOT_SUPPORTED 记录到 esp_task_wdt_config_t */
    esp_timer_start_periodic;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=9/15, stack=384 words (1536 B) */
    /* 条件：看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz；队列 8 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_SUPPORTED / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-003 reg=esp_timer_handle_t pin=GPIO1/RTC_GPIO irq=GPIO_INTR */
/* 低功耗：看门狗 2000 ms，休眠 12.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-QS-01-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-003 台架/跟踪检查：ESP-IDF Tickless 低功耗首例 / 串口/RTT 日志验证
# 期望：看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz；esp_timer_handle_t 读回与写入一致，GPIO1/RTC_GPIO 波形/电平正常
# 若失败：先查 esp_task_wdt_config_t 状态位、ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_TIMEOUT，再记录 3 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 12.0 µA、唤醒 40 µs、栈水位 24 words
echo "case=R06-QS-01-003 batch=QS-01 topic=rtos pin=GPIO1/RTC_GPIO irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-QS-01-003：嵌套中断 验证中 ESP-IDF Tickless 低功耗首例 触发“ESP_ERR_NOT_SUPPORTED”；现场先量 1.8 V 与 GPIO1/RTC_GPIO，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 GPIO_INTR 与日志，读回 esp_timer_handle_t 发现配置位未生效，修正后恢复 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz。

## 知识点 5：异常定位：ESP-IDF Tickless 低功耗首例的ESP_ERR_NOT_SUPPORTED

排查 ESP-IDF Tickless 低功耗首例 的 串口/RTT 日志验证 时，R06-QS-01-003 先核对 ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_TIMEOUT 的出现条件，不直接换芯片或模块。R06-QS-01-003 提醒：错误码 ESP_ERR_NOT_SUPPORTED 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-QS-01-003 的故障与错误索引：

| 症状/错误线索（R06-QS-01-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO1/RTC_GPIO 复用、时钟未起、esp_timer_handle_t 未使能 | 读回 esp_timer_handle_t 与 esp_task_wdt_config_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_SUPPORTED | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO1/RTC_GPIO 波形与 esp_task_wdt_reset 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-003 的边界测试覆盖 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz 与 ESP_ERR_NOT_SUPPORTED / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-003）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：台架复核：ESP-IDF Tickless 低功耗首例的串口/RTT 日志验证

在 R06-QS-01-003 中，ESP-IDF Tickless 低功耗首例 的 串口/RTT 日志验证 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz。验收 ESP-IDF Tickless 低功耗首例 的 串口/RTT 日志验证 时，R06-QS-01-003 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-QS-01-003 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-01-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 42.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_NOT_SUPPORTED | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-01-003 的数值口径为 calculated，在 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO1/RTC_GPIO 与 esp_task_wdt_config_t。

## 知识点 7：ESP-IDF Tickless 低功耗首例与相邻方案对照

把 ESP-IDF Tickless 低功耗首例 的 串口/RTT 日志验证 与其他方案对照时，R06-QS-01-003 比较 esp_timer_handle_t、esp_task_wdt_reset、延迟、功耗与物料成本，而非只看引脚数。若把 ESP-IDF Tickless 低功耗首例 迁移到其他平台，R06-QS-01-003 要求复用同一组 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz 用例，比较 GPIO1/RTC_GPIO 时序与 ESP_ERR_NOT_SUPPORTED 处理差异。

- R06-QS-01-003 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_task_wdt_reset + GPIO1/RTC_GPIO | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_timer_handle_t、GPIO_INTR 与 esp_timer_start_periodic 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-003 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、tick 100 Hz 回归 esp_task_wdt_reset 与 ESP_ERR_NOT_SUPPORTED。

- 兼容提醒（R06-QS-01-003）：核对 GPIO1/RTC_GPIO 复用、esp_timer_handle_t/esp_task_wdt_config_t 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-01-003）

> 以下链接把 R06-QS-01-003 中的 ESP-IDF Tickless 低功耗首例 与 串口/RTT 日志验证 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32L4 低功耗 Tickless：任务上下文切换实现（低功耗）](/docs/chips/r06-ch01-stm32-rtos/015-rtos-03-10-ctxswitch-implementation)（芯片专栏 · CH-01）
- [nRF52840 PWM 与 PPI：硬件故障与复位根因定位（嵌套中断）](/docs/hardware/r06-hw07-realtime-pin-irq/037-rtos-05-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [FreeRTOS-rust 绑定：死锁检测与锁顺序（栈分析）](/docs/software/r06-sw02-rust-concurrency-rtos/141-rtos-kernel-12-14-deadlock-lockorder)（软件编程 · SW-02）
- 原页互链：[深化：常见烧录错误：网络首例与联调](/docs/quickstart/qs-01-deepen/025-shenhua-obj18-asp10)（同栏目基础页，R06 独立深化对应原页）
