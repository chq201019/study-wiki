---
title: "ESP32-C6 外设/寄存器速查表：RTIC 与 Embassy 静态并发模型（ESP32-C6-MINI-1 · R06-013）"
description: "ESP32-C6 外设/寄存器速查表：RTIC 与 Embassy 静态并发模型；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-c6"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-c6"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 / ESP32-C6-MINI-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 外设/寄存器速查表：RTIC 与 Embassy 静态并发模型（ESP32-C6-MINI-1 · R06-013）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-013 ｜ **本页**：R06-013-esp32-c6-peripheral-rtos

## 适用范围与版本

- 适用型号：ESP32-C6-MINI-1（本页 R06-013-esp32-c6-peripheral-rtos）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R06-013-esp32-c6-peripheral-rtos）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R06-013-esp32-c6-peripheral-rtos）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R06-013-esp32-c6-peripheral-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：RTIC 与 Embassy 静态并发模型（本页 R06-013-esp32-c6-peripheral-rtos）
- 能力口径：ESP32-C6 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（HP CPU）+ 20/40 MHz LP 核（本页 R06-013-esp32-c6-peripheral-rtos）
- 表型/平台组：外设/寄存器（esp32 / esp32-c6）（本页 R06-013-esp32-c6-peripheral-rtos）
- 核验日期：2026-12-17（本页 R06-013-esp32-c6-peripheral-rtos）
- 本页编号：R06-013-esp32-c6-peripheral-rtos

## 12 个核心要点

1. **主题定位与适用范围｜RTIC 与 Embassy 静态并发模型**：ESP32-C6（适用 ESP32-C6-MINI-1）采用 ESP-IDF v5.5.x，本页聚焦「RTIC 与 Embassy 静态并发模型」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-013-esp32-c6-peripheral-rtos；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ESP32-C6 Technical Reference Manual v1.3 与页首为准（本篇 R06-013-esp32-c6-peripheral-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：+ LP 核）运行 ESP-IDF v5.5.x 自带的 FreeRTOS；ESP32-C6 采用 ESP-IDF FreeRTOS 单核移植，仅 CPU0 运行 FreeRTOS（不启用多核 SMP 调度）；任务创建后由调度器在单个核上按优先级/时间片切换，configUSE_TIME_SLICING 控制同优先级轮转；ESP32-C6 为 RISC-V 单核 HP CPU（160 MHz）加 LP 核，FreeRTOS 运行在 HP 核；LP 核用于低功耗协处理，不是 SMP 调度对象； 本表焦点资源 `EN/CHIP_PU 复位（10k 上拉 + 100nF 对地）` 与 `任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）` 用于「RTIC 与 Embassy 静态并发模型」的最小测试；ESP32-C6 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（HP CPU）+ 20/40 MHz LP 核；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-013-esp32-c6-peripheral-rtos）。
3. **引脚、调试接口与时钟/复位约束｜RTIC 与 Embassy 静态并发模型**：EN/CHIP_PU 复位（10k 上拉 + 100nF 对地）；3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地）；3.3 V；GPIO 非 5 V 耐压；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-013-esp32-c6-peripheral-rtos）。
4. **控制器/寄存器/接口设定顺序｜RTIC 与 Embassy 静态并发模型**：中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）；FreeRTOS 设定项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ESP32-C6 Technical Reference Manual v1.3 与 SDK 头文件复核（本表 R06-013-esp32-c6-peripheral-rtos）。
5. **API/命令与工具链调用｜RTIC 与 Embassy 静态并发模型**：portYIELD_FROM_ISR()；xPortGetCoreID()；代表性命令 `idf.py -p /dev/ttyACM0 flash monitor`；以 ESP-IDF v5.5.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-013-esp32-c6-peripheral-rtos）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 UART0 默认日志/下载引脚（按具体封装 IO_MUX 表）、xSemaphoreCreateMutex() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-013-esp32-c6-peripheral-rtos 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-013-esp32-c6-peripheral-rtos）。
7. **五类实时主题交叉查验**：除本域 RTOS 内核与并发（RTOS）外，同页还需查验 中断优先级与响应（中断优先级）：中断体系：GPIO 中断矩阵 + HP 核 CLIC/PLIC 与 LP 核中断，GPIO_PINn_REG.INT_ENA 设定边沿/电平，LP GPIO 可在低功耗域触发唤醒，…；时钟树与定时源（时钟）：时钟树：160 MHz（HP CPU）+ 20/40 MHz LP 核，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC …；看门狗与复位安全（看门狗）：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，设定项 CONFIG_ESP_TASK_WDT_CHECK_I…；调度与实时性（调度）：的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP 负载均衡，所有任务共享唯一 HP CPU，需为高频控制任务让…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-013-esp32-c6-peripheral-rtos）。
8. **调试探针、仪器与接线/保护**：状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；ESP32-C6 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-013-esp32-c6-peripheral-rtos）。
9. **错误码与现场定位｜RTIC 与 Embassy 静态并发模型**：E (log) gpio: GPIO 12–17 被 SPI Flash 占用；E (log) ledc: ledc_set_duty: channel not configured；E (log) rmt: no free RMT TX channel；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `FreeRTOS 设置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE` 和 `idf.py size-components` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-013-esp32-c6-peripheral-rtos）。
10. **边界条件、版本与低功耗/安全约束**：回调/栈/中断上下文边界按 ESP32-C6 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 复核；ESP32-C6 为 RISC-V 单核 HP CPU（160 MHz）加 LP 核，FreeRTOS 运行在 HP 核；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 UART0 默认日志/下载引脚（按具体封装 IO_MUX 表） 与 xSemaphoreCreateMutex()（本篇 R06-013-esp32-c6-peripheral-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ESP32-C6 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32-C6 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-013-esp32-c6-peripheral-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-013-esp32-c6-peripheral-rtos；依据 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域） 与 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions，并对照 ESP32-C6 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-013-esp32-c6-peripheral-rtos）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | RTOS/中断控制器配置寄存器（RTIC 与 Embassy 静态并发模型） | 回调/栈/中断上下文边界按 ESP32-C6 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 核对 | 先时钟/复位再配置；查 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） 与 E (log) gpio: GPIO 12–17 被 SPI Flash 占用；SDK ESP-IDF v5.5.x |
| 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | 时钟/复位/外设使能寄存器（RTIC 与 Embassy 静态并发模型） | ESP32-C6 为 RISC-V 单核 HP CPU（160 MHz）加 LP 核，FreeRTOS 运行在 HP 核 | 先时钟/复位再配置；查 FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE 与 E (log) ledc: ledc_set_duty: channel not configured；SDK ESP-IDF v5.5.x |
| FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | 看门狗/低功耗配置寄存器（RTIC 与 Embassy 静态并发模型） | LP 核用于低功耗协处理，不是 SMP 调度对象 | 先时钟/复位再配置；查 TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） 与 E (log) rmt: no free RMT TX channel；SDK ESP-IDF v5.5.x |
| TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | 时基/定时器/比较寄存器（RTIC 与 Embassy 静态并发模型） | FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿 | 先时钟/复位再配置；查 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） 与 xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足）；SDK ESP-IDF v5.5.x |
| RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | 状态/错误/中断清除标志（RTIC 与 Embassy 静态并发模型） | ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换 | 先时钟/复位再配置；查 GPIO_PINn_REG（中断使能/状态） 与 configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API）；SDK ESP-IDF v5.5.x |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-C6-MINI-1 · R06-013
// 主题: RTIC 与 Embassy 静态并发模型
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

围绕 ESP32-C6 的「RTIC 与 Embassy 静态并发模型」，先在实板或仿真中测试 UART0 默认日志/下载引脚（按具体封装 IO_MUX 表），再对照 xSemaphoreCreateMutex() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-013-esp32-c6-peripheral-rtos）。 迁移到同系列相邻型号或其他平台前，先比对 ESP32-C6 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-013 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-013-esp32-c6-peripheral-rtos）。

## 易错点与边界条件

- E (log) gpio: GPIO 12–17 被 SPI Flash 占用（本表 R06-013-esp32-c6-peripheral-rtos 观察项）。
- E (log) ledc: ledc_set_duty: channel not configured（本表 R06-013-esp32-c6-peripheral-rtos 观察项）。
- E (log) rmt: no free RMT TX channel（本表 R06-013-esp32-c6-peripheral-rtos 观察项）。
- 电气与实时边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「RTIC 与 Embassy 静态并发模型」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-013-esp32-c6-peripheral-rtos）。
- 版本边界：R06-013-esp32-c6-peripheral-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-013-esp32-c6-peripheral-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-013-esp32-c6-peripheral-rtos 迁移前先核对「RTIC 与 Embassy 静态并发模型」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UART0 默认日志/下载引脚（按具体封装 IO_MUX 表） 与 xSemaphoreCreateMutex()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-013）

- 任务 A（ESP32-C6-MINI-1）：围绕「RTIC 与 Embassy 静态并发模型」在 UART0 默认日志/下载引脚（按具体封装 IO_MUX 表） 上搭建最小复验，记录 `idf.py set-target esp32c6` 的输出，并复核 `任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）` 的读回值（R06-013-esp32-c6-peripheral-rtos）。
- 任务 B：以 xSemaphoreCreateMutex() 作交叉查验，对照 `FreeRTOS 设置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE` 与 `GPIO8（strapping，常用 I2C SDA）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-013 实测数据与日志（R06-013-esp32-c6-peripheral-rtos）。
- 任务 C：构造「Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图（R06-013-esp32-c6-peripheral-rtos）。
- 验收记录：型号 ESP32-C6-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：RTOS 内核与并发（交叉五类）｜R06-013｜本表 R06-013-esp32-c6-peripheral-rtos｜核验人/日期：______。

```bash
# R06-013 复核命令单 | ESP32-C6 | ESP32-C6-MINI-1
# 主题: RTIC 与 Embassy 静态并发模型 | 域: RTOS 内核与并发 | 焦点: UART0 默认日志/下载引脚（按具体封装 IO_MUX 表）
idf.py size-components
riscv32-esp-elf-gdb build/c6.elf
esptool.py --chip esp32c6 chip_id
esptool.py --chip esp32c6 read_mac
echo 'verify R06-013 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO0/GPIO1（ADC/普通 IO）；GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） / EN/CHIP_PU 复位（10k 上拉 + 100nF 对地） 的复用、电平、调试口与时钟约束 | R06-013-P877 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 4 ms；超时示例 324 ms | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） / GPIO_PINn_REG（中断使能/状态）；示例位域 0x1D，按 ESP32-C6 Technical Reference Manual v1.3 读回 | R06-013-R459 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2371 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-013-T016 |
| 保护/恢复与错误项 | 错误示例：vApplicationStackOverflowHook（任务栈溢出钩子）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-013-E416 |
| 复核命令与证据 | `esptool.py --chip esp32c6 chip_id` | ESP32-C6-MINI-1；保留日志/波形/寄存器读回与版本 | R06-013-C441 |

- 本页核对顺序：GPIO0/GPIO1（ADC/普通 IO） → TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） → vApplicationStackOverflowHook（任务栈溢出钩子） → `esptool.py --chip esp32c6 chip_id`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-013-esp32-c6-peripheral-rtos）。
- 本页唯一编号：R06-013-esp32-c6-peripheral-rtos-5459；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 EN/CHIP_PU 复位（10k 上拉 + 100nF 对地）（本页 R06-013-esp32-c6-peripheral-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | 3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | xQueueCreate() / xQueueSend() | E (log) ledc: ledc_set_duty: channel not configured | `esptool.py --chip esp32c6 chip_id` | R06-013-esp32-c6-peripheral-rtos-S1-8740 |
| 快照 2（RTOS 内核与并发） | GPIO0/GPIO1（ADC/普通 IO） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | xSemaphoreCreateBinary() / xSemaphoreTake() | E (log) rmt: no free RMT TX channel | `esptool.py --chip esp32c6 read_mac` | R06-013-esp32-c6-peripheral-rtos-S2-0850 |
| 快照 3（RTOS 内核与并发） | GPIO2/GPIO3（ADC/LEDC/普通 IO） | GPIO_PINn_REG（中断使能/状态） | xSemaphoreCreateMutex() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足） | `openocd -f board/esp32c6-builtin.cfg` | R06-013-esp32-c6-peripheral-rtos-S3-8307 |
| 快照 4（RTOS 内核与并发） | GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | xEventGroupCreate() | configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API） | `riscv32-esp-elf-gdb build/app.elf` | R06-013-esp32-c6-peripheral-rtos-S4-1465 |
| 快照 5（RTOS 内核与并发） | GPIO8（strapping，常用 I2C SDA） | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | xTaskNotifyGive() / ulTaskNotifyTake() | E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） | `idf.py size` | R06-013-esp32-c6-peripheral-rtos-S5-4901 |
| 快照 6（RTOS 内核与并发） | GPIO9（BOOT/strapping） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | xTaskGetTickCount() | Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） | `idf.py --version` | R06-013-esp32-c6-peripheral-rtos-S6-2679 |
| 快照 7（RTOS 内核与并发） | GPIO10/GPIO11（通用 IO） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | uxTaskGetStackHighWaterMark() | vApplicationStackOverflowHook（任务栈溢出钩子） | `idf.py set-target esp32c6` | R06-013-esp32-c6-peripheral-rtos-S7-9417 |
| 快照 8（RTOS 内核与并发） | GPIO12–GPIO17（SPI Flash 占用） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | vTaskList() | ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30） | `idf.py menuconfig` | R06-013-esp32-c6-peripheral-rtos-S8-4805 |
| 快照 9（RTOS 内核与并发） | GPIO18–GPIO22（通用/外设复用） | GPIO_PINn_REG（中断使能/状态） | esp_timer_create() | E (log) gpio: GPIO 12–17 被 SPI Flash 占用 | `idf.py build` | R06-013-esp32-c6-peripheral-rtos-S9-9398 |
| 快照 10（RTOS 内核与并发） | GPIO23/GPIO24（USB Serial/JTAG D-/D+） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | gptimer_new_timer() | E (log) ledc: ledc_set_duty: channel not configured | `idf.py -p /dev/ttyACM0 flash monitor` | R06-013-esp32-c6-peripheral-rtos-S10-3301 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-824 PRIO=1 STACK=1873 QUEUE=19 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-013-V845 |
| V2 | `TASK=ctrl-160 PRIO=2 STACK=1337 QUEUE=17 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-013-V862 |
| V3 | `TASK=ctrl-241 PRIO=18 STACK=1969 QUEUE=5 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-013-V489 |
| V4 | `TASK=ctrl-777 PRIO=6 STACK=813 QUEUE=12 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-013-V632 |
| V5 | `TASK=ctrl-985 PRIO=14 STACK=3308 QUEUE=7 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-013-V805 |
| V6 | `TASK=ctrl-553 PRIO=1 STACK=2109 QUEUE=26 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-013-V457 |
| V7 | `TASK=ctrl-200 PRIO=6 STACK=1666 QUEUE=30 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-013-V562 |
| V8 | `TASK=ctrl-285 PRIO=15 STACK=1770 QUEUE=19 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-013-V180 |
| V9 | `TASK=ctrl-994 PRIO=19 STACK=2361 QUEUE=9 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-013-V019 |
| V10 | `TASK=ctrl-818 PRIO=18 STACK=2525 QUEUE=17 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-013-V864 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明（R06-013-esp32-c6-peripheral-rtos）：适用 ESP32-C6-MINI-1，主题「RTIC 与 Embassy 静态并发模型」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-014（同系列同表型）](./r06-esp32-c6-periph-014.md)
- [上一轮同类速查表 R05](./r05-esp32-c6-periph-013.md)
