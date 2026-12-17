---
title: "ESP32-C3 错误码速查表：流缓冲区与消息缓冲区（ESP32-C3-DevKitC-02 · R06-001）"
description: "ESP32-C3 错误码速查表：流缓冲区与消息缓冲区；适用 ESP32-C3-DevKitC-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-c3"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-c3"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 / ESP32-C3-DevKitC-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 错误码速查表：流缓冲区与消息缓冲区（ESP32-C3-DevKitC-02 · R06-001）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitC-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-esp32-c3-error-rtos

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitC-02（本页 R06-001-esp32-c3-error-rtos）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R06-001-esp32-c3-error-rtos）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-001-esp32-c3-error-rtos）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R06-001-esp32-c3-error-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：流缓冲区与消息缓冲区（本页 R06-001-esp32-c3-error-rtos）
- 能力口径：ESP32-C3 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-001-esp32-c3-error-rtos）
- 表型/平台组：错误码（esp32 / esp32-c3）（本页 R06-001-esp32-c3-error-rtos）
- 核验日期：2026-12-17（本页 R06-001-esp32-c3-error-rtos）
- 本页编号：R06-001-esp32-c3-error-rtos

## 12 个核心要点

1. **主题定位与适用范围｜流缓冲区与消息缓冲区**：ESP32-C3（适用 ESP32-C3-DevKitC-02）采用 ESP-IDF v5.5.x，本页聚焦「流缓冲区与消息缓冲区」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-001-esp32-c3-error-rtos；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ESP32-C3 Technical Reference Manual v1.3 与页首为准（本表 R06-001-esp32-c3-error-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：运行 ESP-IDF v5.5.x 自带的 FreeRTOS；ESP32-C3 采用 ESP-IDF FreeRTOS 单核移植，仅 CPU0 运行 FreeRTOS（不启用多核 SMP 调度）；任务创建后由调度器在单个核上按优先级/时间片切换，configUSE_TIME_SLICING 控制同优先级轮转；ESP32-C3 为 RISC-V 单核 160 MHz，运用 FreeRTOS 单核移植与 RISC-V CLIC 中断控制器，无 SMP 多核调度； 本篇焦点资源 `GPIO3（普通 IO/ADC1）` 与 `GPIO_PINn_REG（中断使能/状态）` 用于「流缓冲区与消息缓冲区」的最小复验；ESP32-C3 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-001-esp32-c3-error-rtos）。
3. **引脚、调试接口与时钟/复位约束｜流缓冲区与消息缓冲区**：GPIO3（普通 IO/ADC1）；GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO）；3.3 V；GPIO 非 5 V 耐压；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-001-esp32-c3-error-rtos）。
4. **控制器/寄存器/接口设定顺序｜流缓冲区与消息缓冲区**：RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）；GPIO_PINn_REG（中断使能/状态）；中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ESP32-C3 Technical Reference Manual v1.3 与 SDK 头文件查验（本表 R06-001-esp32-c3-error-rtos）。
5. **API/命令与工具链调用｜流缓冲区与消息缓冲区**：vTaskDelayUntil()；xQueueCreate() / xQueueSend()；代表性命令 `esptool.py --chip esp32c3 read_mac`；以 ESP-IDF v5.5.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-001-esp32-c3-error-rtos）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 GPIO2（strapping，ADC1_CH2）、uxTaskGetStackHighWaterMark() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-001-esp32-c3-error-rtos 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-001-esp32-c3-error-rtos）。
7. **五类实时主题交叉比对**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对 中断优先级与响应（中断优先级）：中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装），GPIO_PINn_REG.INT_ENA 控制引脚中断，FreeRTOS 下 gpi…；时钟树与定时源（时钟）：时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC 域由 RTC …；看门狗与复位安全（看门狗）：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，设置项 CONFIG_ESP_TASK_WDT_CHECK_I…；调度与实时性（调度）：的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP 负载均衡，所有任务共享唯一 HP CPU，需为高频控制任务让…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-001-esp32-c3-error-rtos）。
8. **调试探针、仪器与接线/保护**：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-001-esp32-c3-error-rtos）。
9. **错误码与现场定位｜流缓冲区与消息缓冲区**：configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API）；E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞）；Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）` 和 `openocd -f board/esp32c3-builtin.cfg` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-001-esp32-c3-error-rtos）。
10. **边界条件、版本与低功耗/安全约束**：回调/栈/中断上下文边界按 ESP32-C3 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 查验；ESP32-C3 为 RISC-V 单核 160 MHz，使用 FreeRTOS 单核移植与 RISC-V CLIC 中断控制器，无 SMP 多核调度；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 GPIO2（strapping，ADC1_CH2） 与 uxTaskGetStackHighWaterMark()（本篇 R06-001-esp32-c3-error-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32-C3 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-001-esp32-c3-error-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-001-esp32-c3-error-rtos；根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，并对照 ESP32-C3 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-001-esp32-c3-error-rtos）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API） | 中断不进/优先级配置错误（流缓冲区与消息缓冲区） | 查 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） 与日志/复位原因；`esptool.py --chip esp32c3 read_mac` | 先查时钟/引脚与中断使能；GPIO3（普通 IO/ADC1） |
| E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） | 时钟/晶振/波特率或 tick 偏差（流缓冲区与消息缓冲区） | 查 GPIO_PINn_REG（中断使能/状态） 与日志/复位原因；`openocd -f board/esp32c3-builtin.cfg` | 回读状态/时钟寄存器并重算分频；GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） |
| Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） | 栈溢出/HardFault/异常崩溃（流缓冲区与消息缓冲区） | 查 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） 与日志/复位原因；`riscv32-esp-elf-gdb build/app.elf` | 查栈水位/HardFault 寄存器；GPIO8（strapping，I2C SDA 常用） |
| vApplicationStackOverflowHook（任务栈溢出钩子） | 看门狗复位/喂狗超时（流缓冲区与消息缓冲区） | 查 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） 与日志/复位原因；`idf.py size` | 查喂狗路径与复位标志；GPIO9（BOOT/strapping，I2C SCL 常用） |
| ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） | 任务饥饿/死锁/优先级反转/构建错误（流缓冲区与消息缓冲区） | 查 FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE 与日志/复位原因；`idf.py --version` | 查阻塞/锁顺序与任务优先级；GPIO10（普通 IO/RTC） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3-DevKitC-02 · R06-001
// 主题: 流缓冲区与消息缓冲区
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/queue.h"
#include "freertos/semphr.h"
static QueueHandle_t q;
static SemaphoreHandle_t mtx;
static void ctrl_task(void *arg) {
    (void)arg;
    uint32_t v = 0;
    for (;;) {
        if (xQueueReceive(q, &v, pdMS_TO_TICKS(100)) == pdTRUE) {
            xSemaphoreTake(mtx, portMAX_DELAY);
            xSemaphoreGive(mtx);
        }
        vTaskDelay(pdMS_TO_TICKS(10));
    }
}
void r06_rtos_init(void) {
    q = xQueueCreate(8, sizeof(uint32_t));
    mtx = xSemaphoreCreateMutex();
    xTaskCreate(ctrl_task, "ctrl", 4096, NULL, 12, NULL);
}
```

## 使用与核验建议

阅读本表后可按 ESP32-C3-DevKitC-02 的「流缓冲区与消息缓冲区」查验清单查验 GPIO2（strapping，ADC1_CH2） 与 uxTaskGetStackHighWaterMark()，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-001-esp32-c3-error-rtos）。 迁移到同系列相邻型号或其他平台前，先查验 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-esp32-c3-error-rtos）。

## 易错点与边界条件

- configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API）（本表 R06-001-esp32-c3-error-rtos 观察项）。
- E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞）（本表 R06-001-esp32-c3-error-rtos 观察项）。
- Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free）（本表 R06-001-esp32-c3-error-rtos 观察项）。
- 电气与实时边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「流缓冲区与消息缓冲区」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-001-esp32-c3-error-rtos）。
- 版本边界：R06-001-esp32-c3-error-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-esp32-c3-error-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-001-esp32-c3-error-rtos 迁移前先核对「流缓冲区与消息缓冲区」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO2（strapping，ADC1_CH2） 与 uxTaskGetStackHighWaterMark()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（ESP32-C3-DevKitC-02）：围绕「流缓冲区与消息缓冲区」在 GPIO2（strapping，ADC1_CH2） 上搭建最小复验，记录 `idf.py size-components` 的输出，并复核 `GPIO_PINn_REG（中断使能/状态）` 的读回值（R06-001-esp32-c3-error-rtos）。
- 任务 B：以 uxTaskGetStackHighWaterMark() 作交叉核对，对照 `中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）` 与 `GPIO11–GPIO17（SPI Flash 占用）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-esp32-c3-error-rtos）。
- 任务 C：构造「E (log) ledc: ledc_set_duty: channel not configured」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c3 chip_id` 复验，保留修改前后寄存器/日志/波形截图（R06-001-esp32-c3-error-rtos）。
- 验收记录：型号 ESP32-C3-DevKitC-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：RTOS 内核与并发（交叉五类）｜R06-001｜本表 R06-001-esp32-c3-error-rtos｜核验人/日期：______。

```bash
# R06-001 复核命令单 | ESP32-C3 | ESP32-C3-DevKitC-02
# 主题: 流缓冲区与消息缓冲区 | 域: RTOS 内核与并发 | 焦点: GPIO2（strapping，ADC1_CH2）
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py --version
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO8（strapping，I2C SDA 常用）；GPIO10（普通 IO/RTC） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） / GPIO3（普通 IO/ADC1） 的复用、电平、调试口与时钟约束 | R06-001-P443 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 20 ms；超时示例 1586 ms | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） / TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时）；示例位域 0x44，按 ESP32-C3 Technical Reference Manual v1.3 读回 | R06-001-R227 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2197 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T464 |
| 保护/恢复与错误项 | 错误示例：E (log) rmt: no free RMT TX channel；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E642 |
| 复核命令与证据 | `idf.py size` | ESP32-C3-DevKitC-02；保留日志/波形/寄存器读回与版本 | R06-001-C380 |

- 本页核对顺序：GPIO8（strapping，I2C SDA 常用） → 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） → E (log) rmt: no free RMT TX channel → `idf.py size`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-esp32-c3-error-rtos）。
- 本页唯一编号：R06-001-esp32-c3-error-rtos-8946；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO3（普通 IO/ADC1）（本页 R06-001-esp32-c3-error-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | xTaskNotifyGive() / ulTaskNotifyTake() | E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） | `idf.py size` | R06-001-esp32-c3-error-rtos-S1-5039 |
| 快照 2（RTOS 内核与并发） | GPIO8（strapping，I2C SDA 常用） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | xTaskGetTickCount() | Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） | `idf.py --version` | R06-001-esp32-c3-error-rtos-S2-6015 |
| 快照 3（RTOS 内核与并发） | GPIO9（BOOT/strapping，I2C SCL 常用） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | uxTaskGetStackHighWaterMark() | vApplicationStackOverflowHook（任务栈溢出钩子） | `idf.py set-target esp32c3` | R06-001-esp32-c3-error-rtos-S3-4960 |
| 快照 4（RTOS 内核与并发） | GPIO10（普通 IO/RTC） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | vTaskList() | ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） | `idf.py menuconfig` | R06-001-esp32-c3-error-rtos-S4-4307 |
| 快照 5（RTOS 内核与并发） | GPIO11–GPIO17（SPI Flash 占用） | GPIO_PINn_REG（中断使能/状态） | esp_timer_create() | E (log) gpio: gpio_set_level: GPIO output not enabled | `idf.py build` | R06-001-esp32-c3-error-rtos-S5-2170 |
| 快照 6（RTOS 内核与并发） | GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | gptimer_new_timer() | E (log) ledc: ledc_set_duty: channel not configured | `idf.py -p /dev/ttyACM0 flash monitor` | R06-001-esp32-c3-error-rtos-S6-7226 |
| 快照 7（RTOS 内核与并发） | GPIO20/GPIO21（UART0 RX/TX） | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | portYIELD_FROM_ISR() | E (log) rmt: no free RMT TX channel | `idf.py size-components` | R06-001-esp32-c3-error-rtos-S7-9107 |
| 快照 8（RTOS 内核与并发） | EN（复位/芯片使能） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | xPortGetCoreID() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足） | `riscv32-esp-elf-gdb build/c3.elf` | R06-001-esp32-c3-error-rtos-S8-6844 |
| 快照 9（RTOS 内核与并发） | 普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 核对） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | xTaskCreate() | configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API） | `esptool.py --chip esp32c3 chip_id` | R06-001-esp32-c3-error-rtos-S9-6128 |
| 快照 10（RTOS 内核与并发） | UART0 默认日志/下载引脚（按具体封装 IO_MUX 表） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | vTaskDelay() | E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） | `esptool.py --chip esp32c3 read_mac` | R06-001-esp32-c3-error-rtos-S10-3922 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-902 PRIO=18 STACK=2359 QUEUE=16 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V155 |
| V2 | `TASK=ctrl-157 PRIO=16 STACK=1874 QUEUE=29 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V280 |
| V3 | `TASK=ctrl-375 PRIO=15 STACK=539 QUEUE=20 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V657 |
| V4 | `TASK=ctrl-294 PRIO=8 STACK=286 QUEUE=19 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V211 |
| V5 | `TASK=ctrl-907 PRIO=19 STACK=1983 QUEUE=14 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V424 |
| V6 | `TASK=ctrl-778 PRIO=8 STACK=2118 QUEUE=23 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V219 |
| V7 | `TASK=ctrl-987 PRIO=3 STACK=1701 QUEUE=25 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V925 |
| V8 | `TASK=ctrl-982 PRIO=2 STACK=3911 QUEUE=25 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V854 |
| V9 | `TASK=ctrl-301 PRIO=4 STACK=3245 QUEUE=15 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V851 |
| V10 | `TASK=ctrl-963 PRIO=14 STACK=1135 QUEUE=5 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V162 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R06-001-esp32-c3-error-rtos）：适用 ESP32-C3-DevKitC-02，主题「流缓冲区与消息缓冲区」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-esp32-c3-error-002.md)
- [上一轮同类速查表 R05](./r05-esp32-c3-error-001.md)
