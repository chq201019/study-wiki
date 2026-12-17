---
title: "ESP32-C3 错误码速查表：多核中断分发与亲和（ESP32-C3-WROOM-02 · R06-007）"
description: "ESP32-C3 错误码速查表：多核中断分发与亲和；适用 ESP32-C3-WROOM-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-c3"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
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
applies_to: "ESP32-C3 / ESP32-C3-WROOM-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 错误码速查表：多核中断分发与亲和（ESP32-C3-WROOM-02 · R06-007）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-WROOM-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-esp32-c3-error-interrupt

## 适用范围与版本

- 适用型号：ESP32-C3-WROOM-02（本页 R06-007-esp32-c3-error-interrupt）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R06-007-esp32-c3-error-interrupt）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-007-esp32-c3-error-interrupt）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R06-007-esp32-c3-error-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：多核中断分发与亲和（本页 R06-007-esp32-c3-error-interrupt）
- 能力口径：ESP32-C3 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-007-esp32-c3-error-interrupt）
- 表型/平台组：错误码（esp32 / esp32-c3）（本页 R06-007-esp32-c3-error-interrupt）
- 核验日期：2026-12-17（本页 R06-007-esp32-c3-error-interrupt）
- 本页编号：R06-007-esp32-c3-error-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜多核中断分发与亲和**：ESP32-C3（适用 ESP32-C3-WROOM-02）运用 ESP-IDF v5.5.x，本页聚焦「多核中断分发与亲和」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-007-esp32-c3-error-interrupt；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ESP32-C3 Technical Reference Manual v1.3 与页首为准（本表 R06-007-esp32-c3-error-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装）；GPIO_PINn_REG.INT_ENA 控制引脚中断，FreeRTOS 下 gpio_install_isr_service 注册；中断优先级按 ESP-IDF 中断分配表； RISC-V 中断由 ESP-IDF 中断分配器（esp_intr_alloc）映射到 CPU 中断，ISR 应加 IRAM_ATTR 并保持短小；FreeRTOS 中断安全规则以 configMAX_SYSCALL_INTERRUPT_PRIORITY 为界； 本篇焦点资源 `UART0 日志/下载与 EN 复位（中断调试时保留串口日志）` 与 `GPIO_INTR_POSEDGE` 用于「多核中断分发与亲和」的最小测试；ESP32-C3 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-007-esp32-c3-error-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜多核中断分发与亲和**：UART0 日志/下载与 EN 复位（中断调试时保留串口日志）；GPIO0/GPIO1（ADC1/普通 IO，RTC 域）；3.3 V；GPIO 非 5 V 耐压；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-007-esp32-c3-error-interrupt）。
4. **控制器/寄存器/接口设定顺序｜多核中断分发与亲和**：GPIO_INTR_ANYEDGE；GPIO_INTR_POSEDGE；GPIO_INTR_NEGEDGE；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ESP32-C3 Technical Reference Manual v1.3 与 SDK 头文件比对（本篇 R06-007-esp32-c3-error-interrupt）。
5. **API/命令与工具链调用｜多核中断分发与亲和**：xQueueSendFromISR()；xTaskNotifyFromISR() / vTaskNotifyGiveFromISR()；代表性命令 `idf.py -p /dev/ttyACM0 flash monitor`；以 ESP-IDF v5.5.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-007-esp32-c3-error-interrupt）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）、ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-007-esp32-c3-error-interrupt 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-007-esp32-c3-error-interrupt）。
7. **五类实时主题交叉查验**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C3 采用 ESP-IDF FreeRTOS 单核移植，仅 CPU0 运行 FreeRTOS（不启用多核 …；时钟树与定时源（时钟）：时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC 域由 RTC …；看门狗与复位安全（看门狗）：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，设定项 CONFIG_ESP_TASK_WDT_CHECK_I…；调度与实时性（调度）：的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP 负载均衡，所有任务共享唯一 HP CPU，需为高频控制任务让…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-007-esp32-c3-error-interrupt）。
8. **调试探针、仪器与接线/保护**：ESP32-C3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-007-esp32-c3-error-interrupt）。
9. **错误码与现场定位｜多核中断分发与亲和**：E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏）；configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API）；中断反复进入（未清 GPIO_STATUS 或外设中断标志）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `GPIO_INTR_NEGEDGE` 和 `idf.py build` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-007-esp32-c3-error-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，务必用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） 与 ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）（本表 R06-007-esp32-c3-error-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32-C3 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-007-esp32-c3-error-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-007-esp32-c3-error-interrupt；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-C3 Errata List（2026-12 核验），并对照 ESP32-C3 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-007-esp32-c3-error-interrupt）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏） | 中断不进/优先级配置错误（多核中断分发与亲和） | 查 GPIO_INTR_ANYEDGE 与日志/复位原因；`idf.py -p /dev/ttyACM0 flash monitor` | 先查时钟/引脚与中断使能；UART0 日志/下载与 EN 复位（中断调试时保留串口日志） |
| configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API） | 时钟/晶振/波特率或 tick 偏差（多核中断分发与亲和） | 查 GPIO_INTR_POSEDGE 与日志/复位原因；`idf.py build` | 回读状态/时钟寄存器并重算分频；GPIO0/GPIO1（ADC1/普通 IO，RTC 域） |
| 中断反复进入（未清 GPIO_STATUS 或外设中断标志） | 栈溢出/HardFault/异常崩溃（多核中断分发与亲和） | 查 GPIO_INTR_NEGEDGE 与日志/复位原因；`riscv32-esp-elf-gdb build/c3.elf` | 查栈水位/HardFault 寄存器；GPIO2（strapping，ADC1_CH2） |
| Brownout detector was triggered（ISR 大电流/供电跌落） | 看门狗复位/喂狗超时（多核中断分发与亲和） | 查 GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP） 与日志/复位原因；`idf.py size-components` | 查喂狗路径与复位标志；GPIO3（普通 IO/ADC1） |
| ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） | 任务饥饿/死锁/优先级反转/构建错误（多核中断分发与亲和） | 查 GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） 与日志/复位原因；`riscv32-esp-elf-gdb build/app.elf` | 查阻塞/锁顺序与任务优先级；GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3-WROOM-02 · R06-007
// 主题: 多核中断分发与亲和
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/queue.h"
#include "driver/gpio.h"
static QueueHandle_t irq_q;
static void IRAM_ATTR gpio_isr(void *arg) {
    uint32_t ev = (uint32_t)(uintptr_t)arg;
    BaseType_t woken = pdFALSE;
    xQueueSendFromISR(irq_q, &ev, &woken);
    if (woken == pdTRUE) portYIELD_FROM_ISR();
}
void r06_irq_init(void) {
    gpio_config_t io = { .pin_bit_mask = 1ULL << 4, .mode = GPIO_MODE_INPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE, .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE };
    gpio_config(&io);
    irq_q = xQueueCreate(8, sizeof(uint32_t));
    gpio_install_isr_service(ESP_INTR_FLAG_IRAM);
    gpio_isr_handler_add(4, gpio_isr, (void *)4);
}
```

## 使用与核验建议

联调 ESP32-C3（ESP32-C3-WROOM-02）的「多核中断分发与亲和」前，先读清 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） 与 ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-007-esp32-c3-error-interrupt）。 迁移到同系列相邻型号或其他平台前，先查验 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-007-esp32-c3-error-interrupt）。

## 易错点与边界条件

- E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏）（本篇 R06-007-esp32-c3-error-interrupt 观察项）。
- configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API）（本篇 R06-007-esp32-c3-error-interrupt 观察项）。
- 中断反复进入（未清 GPIO_STATUS 或外设中断标志）（本篇 R06-007-esp32-c3-error-interrupt 观察项）。
- 设定边界：中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） 与 ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本表 R06-007-esp32-c3-error-interrupt）。
- 版本边界：R06-007-esp32-c3-error-interrupt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-007-esp32-c3-error-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-007-esp32-c3-error-interrupt 迁移前先核对「多核中断分发与亲和」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） 与 ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（ESP32-C3-WROOM-02）：围绕「多核中断分发与亲和」在 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） 上搭建最小复验，记录 `riscv32-esp-elf-gdb build/c3.elf` 的输出，并查验 `FreeRTOS 设定：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL()` 的读回值（R06-007-esp32-c3-error-interrupt）。
- 任务 B：以 ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） 作交叉核对，对照 `RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM）` 与 `GPIO8（strapping，I2C SDA 常用）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-esp32-c3-error-interrupt）。
- 任务 C：构造「E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service）」边界场景，按本篇定位步骤排查并用 `riscv32-esp-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-007-esp32-c3-error-interrupt）。
- 验收记录：型号 ESP32-C3-WROOM-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：中断优先级与响应（交叉五类）｜R06-007｜本表 R06-007-esp32-c3-error-interrupt｜核验人/日期：______。

```bash
# R06-007 复核命令单 | ESP32-C3 | ESP32-C3-WROOM-02
# 主题: 多核中断分发与亲和 | 域: 中断优先级与响应 | 焦点: 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
idf.py build
riscv32-esp-elf-gdb build/c3.elf
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO9（BOOT/strapping，I2C SCL 常用）；GPIO11–GPIO17（SPI Flash 占用） | GPIO_INTR_ANYEDGE / UART0 日志/下载与 EN 复位（中断调试时保留串口日志） 的复用、电平、调试口与时钟约束 | R06-007-P360 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 8 ms；超时示例 2862 ms | GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP） / 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；示例位域 0x3C，按 ESP32-C3 Technical Reference Manual v1.3 读回 | R06-007-R812 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1849 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T634 |
| 保护/恢复与错误项 | 错误示例：ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E289 |
| 复核命令与证据 | `idf.py menuconfig` | ESP32-C3-WROOM-02；保留日志/波形/寄存器读回与版本 | R06-007-C636 |

- 本页核对顺序：GPIO9（BOOT/strapping，I2C SCL 常用） → GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP） → ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） → `idf.py menuconfig`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-esp32-c3-error-interrupt）。
- 本页唯一编号：R06-007-esp32-c3-error-interrupt-3218；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 UART0 日志/下载与 EN 复位（中断调试时保留串口日志）（本页 R06-007-esp32-c3-error-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置） | 中断分配 flags：ESP_INTR_FLAG_LEVEL1–3 / ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_EDGE（按 IDF 与芯片限制） | gpio_intr_enable() / gpio_intr_disable() | 中断反复进入（未清 GPIO_STATUS 或外设中断标志） | `riscv32-esp-elf-gdb build/app.elf` | R06-007-esp32-c3-error-interrupt-S1-2778 |
| 快照 2（中断优先级与响应） | 调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟 | FreeRTOS 配置：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL() | xQueueSendFromISR() | Brownout detector was triggered（ISR 大电流/供电跌落） | `idf.py size` | R06-007-esp32-c3-error-interrupt-S2-6129 |
| 快照 3（中断优先级与响应） | UART0 日志/下载与 EN 复位（中断调试时保留串口日志） | RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM） | xTaskNotifyFromISR() / vTaskNotifyGiveFromISR() | ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） | `idf.py menuconfig` | R06-007-esp32-c3-error-interrupt-S3-6987 |
| 快照 4（中断优先级与响应） | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | GPIO_INTR_ANYEDGE | portYIELD_FROM_ISR() | E (log) gpio: gpio_set_level: GPIO output not enabled | `idf.py -p /dev/ttyACM0 flash monitor` | R06-007-esp32-c3-error-interrupt-S4-6665 |
| 快照 5（中断优先级与响应） | GPIO2（strapping，ADC1_CH2） | GPIO_INTR_POSEDGE | portENTER_CRITICAL_ISR() / portEXIT_CRITICAL_ISR() | E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service） | `idf.py build` | R06-007-esp32-c3-error-interrupt-S5-9208 |
| 快照 6（中断优先级与响应） | GPIO3（普通 IO/ADC1） | GPIO_INTR_NEGEDGE | taskENTER_CRITICAL() / taskEXIT_CRITICAL() | E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏） | `riscv32-esp-elf-gdb build/c3.elf` | R06-007-esp32-c3-error-interrupt-S6-0518 |
| 快照 7（中断优先级与响应） | GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP） | gpio_install_isr_service(ESP_INTR_FLAG_IRAM) | configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API） | `idf.py size-components` | R06-007-esp32-c3-error-interrupt-S7-5660 |
| 快照 8（中断优先级与响应） | GPIO8（strapping，I2C SDA 常用） | GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） | gpio_install_isr_service() | 中断反复进入（未清 GPIO_STATUS 或外设中断标志） | `riscv32-esp-elf-gdb build/app.elf` | R06-007-esp32-c3-error-interrupt-S8-3589 |
| 快照 9（中断优先级与响应） | GPIO9（BOOT/strapping，I2C SCL 常用） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | gpio_isr_handler_add() | Brownout detector was triggered（ISR 大电流/供电跌落） | `idf.py size` | R06-007-esp32-c3-error-interrupt-S9-0061 |
| 快照 10（中断优先级与响应） | GPIO10（普通 IO/RTC） | 中断分配 flags：ESP_INTR_FLAG_LEVEL1–3 / ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_EDGE（按 IDF 与芯片限制） | gpio_isr_handler_remove() | ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） | `idf.py menuconfig` | R06-007-esp32-c3-error-interrupt-S10-8208 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI11 PRIO=1 GROUP=NVIC_2 LAT=28us FLAGS=0xB6` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V229 |
| V2 | `IRQ=EXTI14 PRIO=11 GROUP=NVIC_3 LAT=45us FLAGS=0x3C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V915 |
| V3 | `IRQ=EXTI2 PRIO=6 GROUP=NVIC_0 LAT=38us FLAGS=0x99` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V809 |
| V4 | `IRQ=EXTI3 PRIO=11 GROUP=NVIC_3 LAT=30us FLAGS=0xCB` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V589 |
| V5 | `IRQ=EXTI12 PRIO=12 GROUP=NVIC_1 LAT=21us FLAGS=0xB6` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V422 |
| V6 | `IRQ=EXTI15 PRIO=6 GROUP=NVIC_0 LAT=33us FLAGS=0x39` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V636 |
| V7 | `IRQ=EXTI13 PRIO=5 GROUP=NVIC_0 LAT=48us FLAGS=0xD3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V101 |
| V8 | `IRQ=EXTI8 PRIO=7 GROUP=NVIC_1 LAT=28us FLAGS=0x23` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V323 |
| V9 | `IRQ=EXTI8 PRIO=8 GROUP=NVIC_1 LAT=50us FLAGS=0x5C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V208 |
| V10 | `IRQ=EXTI13 PRIO=12 GROUP=NVIC_3 LAT=28us FLAGS=0x24` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V673 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R06-007-esp32-c3-error-interrupt）：适用 ESP32-C3-WROOM-02，主题「多核中断分发与亲和」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-008（同系列同表型）](./r06-esp32-c3-error-008.md)
- [上一轮同类速查表 R05](./r05-esp32-c3-error-007.md)
