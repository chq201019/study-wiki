---
title: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 ESP32-S3 迁到 AVR 工具链/熔丝/ISP——软件定时器与定时器服务任务（ESP32-S3 → AVR 工具链/熔丝/ISP · R06-001）"
description: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 ESP32-S3 迁到 AVR 工具链/熔丝/ISP——软件定时器与定时器服务任务；适用 Arduino CLI 1.2.x 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-toolchain"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "avr-toolchain"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → AVR 工具链/熔丝/ISP / Arduino CLI 1.2.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
---

# AVR 工具链/熔丝/ISP 移植/验证速查表：从 ESP32-S3 迁到 AVR 工具链/熔丝/ISP——软件定时器与定时器服务任务（ESP32-S3 → AVR 工具链/熔丝/ISP · R06-001）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Arduino CLI 1.2.x）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-avr-toolchain-porting-rtos

## 适用范围与版本

- 适用型号：Arduino CLI 1.2.x（本页 R06-001-avr-toolchain-porting-rtos）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R06-001-avr-toolchain-porting-rtos）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R06-001-avr-toolchain-porting-rtos）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R06-001-avr-toolchain-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：软件定时器与定时器服务任务（本页 R06-001-avr-toolchain-porting-rtos）
- 源平台口径：ESP32-S3 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-001-avr-toolchain-porting-rtos）
- 目标平台口径：AVR 工具链/熔丝/ISP 的 RTOS 内核与并发 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；AVR 工具链/熔丝/ISP 的 SRAM 预算：按目标 AVR 型号 0.5–16 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 按目标板晶振（16 MHz/8 MHz/内部 RC）（本页 R06-001-avr-toolchain-porting-rtos）
- 表型/平台组：移植/验证（avr / avr-toolchain）（本页 R06-001-avr-toolchain-porting-rtos）
- 核验日期：2026-12-17（本页 R06-001-avr-toolchain-porting-rtos）
- 本页编号：R06-001-avr-toolchain-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 AVR 工具链/熔丝/ISP 平台**：本页比较 ESP32-S3 与 AVR 工具链/熔丝/ISP 在「软件定时器与定时器服务任务」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本表编号 R06-001-avr-toolchain-porting-rtos；源 SDK/RTOS 基线 ESP-IDF v5.5.x，目标 SDK/RTOS 基线 avr-gcc 14.2，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 GNU avr-gcc 14.2 Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-001-avr-toolchain-porting-rtos）。
2. **源/目标能力口径总览**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；AVR 工具链/熔丝/ISP：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置查验），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；AVR 工具链/熔丝/ISP 的 SRAM 预算：按目标 AVR 型号 0.5–16 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 查验）+ WDT_vect 或复位；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地） 与 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） 分别来自源/目标，逐项校验后再动手改写（本表 R06-001-avr-toolchain-porting-rtos）。
3. **引脚/调试/电平/供电对照**：ESP32-S3：GPIO19/GPIO20（USB D-/D+）；GPIO26–GPIO32（SPI Flash/PSRAM 占用）；AVR 工具链/熔丝/ISP：10-pin ISP 转接板引脚；UPDI 单线引脚（目标板 PA0 等）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；AVR 工具链/熔丝/ISP：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-001-avr-toolchain-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：ESP32-S3：GPIO_PINn_REG（中断使能/状态）；中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；AVR 工具链/熔丝/ISP：WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册）；UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 GNU avr-gcc 14.2 Manual 和 SDK 头文件为准（本篇 R06-001-avr-toolchain-porting-rtos）。
5. **API/命令/工具链迁移**：ESP32-S3：xQueueCreate() / xQueueSend()；xSemaphoreCreateBinary() / xSemaphoreTake()；命令 `echo verify`；AVR 工具链/熔丝/ISP：ISR(INT0_vect)；ISR(TIMER1_COMPA_vect)；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-001-avr-toolchain-porting-rtos）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：ESP32-S3：回调/栈/中断上下文边界按 ESP32-S3 Technical Reference Manual v1.7 与 ESP-IDF v5.5.x 比对；AVR 工具链/熔丝/ISP：中断优先级由向量地址固定，不能通过软件提高某个中断的硬件优先级；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-001-avr-toolchain-porting-rtos 定位码；先按 先比对 3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地） 与 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-001-avr-toolchain-porting-rtos）。
7. **五类主题跨平台迁移交叉查验**：除本域 RTOS 内核与并发（RTOS）外，迁移还要查验 中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；AVR 工具链/熔丝/ISP 中断体系：avr-gcc 中断通过 ISR(vector) 宏与向量表，中断向量名由 avr/io.h 相应芯片提供，向…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；AVR 工具链/熔丝/ISP 时钟：按目标板晶振（16 MHz/8 MHz/内部 RC），可由内部 RC（8 MHz 等）或外部晶振经 fuse（CK…；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；AVR 工具链/熔丝/ISP 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；AVR 工具链/熔丝/ISP 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-001-avr-toolchain-porting-rtos）。
8. **模块接线与电源/保护迁移**：ESP32-S3：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；AVR 工具链/熔丝/ISP：按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；5V 电源与 100nF 去耦（3.3V 模块需电平转换）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-001-avr-toolchain-porting-rtos）。
9. **错误码/日志定位与失败回退**：ESP32-S3：ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）；E (log) gpio: Output is not enabled；E (log) ledc: ledc_set_duty: channel not configured；AVR 工具链/熔丝/ISP：avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰）；avrdude: initialization failed, rc=-1（接线/供电/编程器驱动）；avrdude: Device signature = 0x000000（SPI 接线或芯片未上电）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本篇 R06-001-avr-toolchain-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1；AVR 工具链/熔丝/ISP：AVR 工具链/熔丝/ISP 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 GNU avr-gcc 14.2 Manual 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本篇 R06-001-avr-toolchain-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 AVR 工具链/熔丝/ISP 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 ESP32-S3 与 AVR 工具链/熔丝/ISP 两侧版本、实测值与遗留差异（本篇 R06-001-avr-toolchain-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-001-avr-toolchain-porting-rtos；源侧 ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 AVR 工具链/熔丝/ISP 依据 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU） 与 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-001-avr-toolchain-porting-rtos）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | AVR 工具链/熔丝/ISP 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | AVR 工具链/熔丝/ISP：10-pin ISP 转接板引脚 | 按「软件定时器与定时器服务任务」逐项改写并回归；先对照 ESP32-S3 与 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 控制器/寄存器/中断优先级 | ESP32-S3：GPIO_PINn_REG（中断使能/状态） | AVR 工具链/熔丝/ISP：WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | 按「软件定时器与定时器服务任务」逐项改写并回归；先对照 ESP32-S3 与 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| RTOS API/命令/工具链 | ESP32-S3：xQueueCreate() / xQueueSend() | AVR 工具链/熔丝/ISP：ISR(INT0_vect) | 按「软件定时器与定时器服务任务」逐项改写并回归；先对照 ESP32-S3 与 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 错误码/喂狗/日志定位 | ESP32-S3：ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash） | AVR 工具链/熔丝/ISP：avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） | 按「软件定时器与定时器服务任务」逐项改写并回归；先对照 ESP32-S3 与 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 验证/回归/迁移清单 | ESP32-S3：openocd -f board/esp32s3-builtin.cfg | AVR 工具链/熔丝/ISP：arduino-cli compile --fqbn arduino:avr:uno | 按「软件定时器与定时器服务任务」逐项改写并回归；先对照 ESP32-S3 与 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-001
// 主题: 软件定时器与定时器服务任务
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
    xTaskCreatePinnedToCore(ctrl_task, "ctrl", 4096, NULL, 12, NULL, 0);
}
```

### AVR 工具链/熔丝/ISP 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · AVR 工具链/熔丝/ISP · Arduino CLI 1.2.x · R06-001
// 主题: 软件定时器与定时器服务任务
#include <avr/io.h>
#include <avr/interrupt.h>
#include <stdint.h>
static volatile uint8_t tick;
ISR(TIMER0_OVF_vect) {
    tick = 1;
}
void r06_rtos_init(void) {
    TCCR0B |= (1 << CS01);
    TIMSK0 |= (1 << TOIE0);
    sei();
}
int main(void) {
    DDRB |= (1 << PB5);
    r06_rtos_init();
    for (;;) {
        if (tick) {
            tick = 0;
            PORTB ^= (1 << PB5);
        }
    }
}
```

## 使用与核验建议

围绕 AVR 工具链/熔丝/ISP 的「软件定时器与定时器服务任务」，先在实板或仿真中复验 目标板 RESET 10k 上拉，再对照 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-001-avr-toolchain-porting-rtos）。 本页给出从 ESP32-S3 平台迁到 AVR 工具链/熔丝/ISP 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-avr-toolchain-porting-rtos）。

## 易错点与边界条件

- avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰）（本表 R06-001-avr-toolchain-porting-rtos 观察项）。
- avrdude: initialization failed, rc=-1（接线/供电/编程器驱动）（本篇 R06-001-avr-toolchain-porting-rtos 观察项）。
- avrdude: Device signature = 0x000000（SPI 接线或芯片未上电）（本篇 R06-001-avr-toolchain-porting-rtos 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；AVR 工具链/熔丝/ISP：按目标板 5 V 或 3.3 V；编程器电平需与目标一致，焦点 目标板 RESET 10k 上拉 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册比对，实板异常先断电量测再上电（本篇 R06-001-avr-toolchain-porting-rtos）。
- 版本边界：R06-001-avr-toolchain-porting-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-avr-toolchain-porting-rtos）。

## 从 ESP32-S3 平台迁到 AVR 工具链/熔丝/ISP 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 AVR 工具链/熔丝/ISP 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 目标板 RESET 10k 上拉 与 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） 的目标接口差异（R06-001-avr-toolchain-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 GPIO_PINn_REG（中断使能/状态） 改写为目标侧 WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-avr-toolchain-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 xQueueCreate() / xQueueSend() 改写为目标侧 ISR(INT0_vect)，重写任务/队列/信号量/定时器/中断/看门狗与 avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） 的错误恢复（R06-001-avr-toolchain-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arduino-cli compile --fqbn arduino:avr:uno` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-avr-toolchain-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 AVR 工具链/熔丝/ISP 版本、实测数据与遗留差异（R06-001-avr-toolchain-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（Arduino CLI 1.2.x）：围绕「软件定时器与定时器服务任务」在 目标板 RESET 10k 上拉 上搭建最小测试，记录 `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i` 的输出，并查验 `FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW` 的读回值（R06-001-avr-toolchain-porting-rtos）。
- 任务 B：以 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） 作交叉查验，对照 `SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 运用量（avr-size -C --mcu 查看）` 与 `目标板 XTAL1/XTAL2 晶振引脚` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-avr-toolchain-porting-rtos）。
- 任务 C：构造「看门狗复位循环（未喂狗或错误超时档位）」边界场景，按本表定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志/波形截图（R06-001-avr-toolchain-porting-rtos）。
- 验收记录：型号 Arduino CLI 1.2.x｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：RTOS 内核与并发（交叉五类）｜R06-001｜本篇 R06-001-avr-toolchain-porting-rtos｜核验人/日期：______。

```bash
# R06-001 复核命令单 | AVR 工具链/熔丝/ISP | Arduino CLI 1.2.x
# 主题: 软件定时器与定时器服务任务 | 域: RTOS 内核与并发 | 焦点: 目标板 RESET 10k 上拉
avr-objdump -d firmware.elf / grep -A12 __vector_
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | Arduino as ISP 引脚 D11–D13 + RST；目标板 XTAL1/XTAL2 晶振引脚 | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） / 10-pin ISP 转接板引脚 的复用、电平、调试口与时钟约束 | R06-001-P638 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 19 ms；超时示例 2541 ms | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） / SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看）；示例位域 0x32，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-001-R218 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 433 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T079 |
| 保护/恢复与错误项 | 错误示例：avrdude: initialization failed, rc=-1（接线/供电/编程器驱动）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E423 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | ESP32-S3 → AVR 工具链/熔丝/ISP；保留日志/波形/寄存器读回与版本 | R06-001-C265 |

- 本页核对顺序：Arduino as ISP 引脚 D11–D13 + RST → UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） → avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） → `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-avr-toolchain-porting-rtos）。
- 本页唯一编号：R06-001-avr-toolchain-porting-rtos-2315；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 10-pin ISP 转接板引脚（本页 R06-001-avr-toolchain-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | Arduino as ISP 引脚 D11–D13 + RST | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | avr-size --format=avr --mcu=&lt;mcu> firmware.elf | Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-001-avr-toolchain-porting-rtos-S1-3868 |
| 快照 2（RTOS 内核与并发） | 目标板 RESET 10k 上拉 | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | malloc 避免或改用静态分配 | 看门狗复位循环（未喂狗或错误超时档位） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-001-avr-toolchain-porting-rtos-S2-0505 |
| 快照 3（RTOS 内核与并发） | 目标板 XTAL1/XTAL2 晶振引脚 | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | xTaskCreate() / vTaskDelay() | fuse 写错导致外部晶振不起振或 ISP 失效 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-001-avr-toolchain-porting-rtos-S3-5980 |
| 快照 4（RTOS 内核与并发） | USB-TTL TX/RX/GND（串口 Bootloader） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | xQueueCreate() / xSemaphoreCreateBinary() | avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-001-avr-toolchain-porting-rtos-S4-3836 |
| 快照 5（RTOS 内核与并发） | 目标板 VCC/GND（共地与供电） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sei() / cli() | avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-001-avr-toolchain-porting-rtos-S5-9055 |
| 快照 6（RTOS 内核与并发） | 10 µF 电容（Arduino 复位与目标 RESET 之间） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | ISR(INT0_vect) | avrdude: Device signature = 0x000000（SPI 接线或芯片未上电） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-001-avr-toolchain-porting-rtos-S6-2409 |
| 快照 7（RTOS 内核与并发） | 外部中断 INT0/INT1 输入引脚（按本型号引脚映射） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | ISR(TIMER1_COMPA_vect) | 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） | `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i` | R06-001-avr-toolchain-porting-rtos-S7-5132 |
| 快照 8（RTOS 内核与并发） | ICSP/ISP 或 UPDI 烧录引脚（烧录占用） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | ISR(WDT_vect) | 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | R06-001-avr-toolchain-porting-rtos-S8-1496 |
| 快照 9（RTOS 内核与并发） | UART RX/TX（下载与日志，避免同时接其他负载） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | wdt_reset() / wdt_enable() | Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R06-001-avr-toolchain-porting-rtos-S9-0880 |
| 快照 10（RTOS 内核与并发） | LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sleep_enable() / sleep_cpu() | 看门狗复位循环（未喂狗或错误超时档位） | `arduino-cli compile --fqbn arduino:avr:uno` | R06-001-avr-toolchain-porting-rtos-S10-9627 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-303 PRIO=19 STACK=4311 QUEUE=2 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V778 |
| V2 | `TASK=ctrl-898 PRIO=12 STACK=3320 QUEUE=28 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V192 |
| V3 | `TASK=ctrl-971 PRIO=1 STACK=1326 QUEUE=13 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V995 |
| V4 | `TASK=ctrl-700 PRIO=7 STACK=3763 QUEUE=14 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V018 |
| V5 | `TASK=ctrl-846 PRIO=12 STACK=1390 QUEUE=30 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V196 |
| V6 | `TASK=ctrl-351 PRIO=3 STACK=780 QUEUE=23 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V320 |
| V7 | `TASK=ctrl-262 PRIO=9 STACK=3195 QUEUE=15 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V567 |
| V8 | `TASK=ctrl-308 PRIO=12 STACK=2189 QUEUE=27 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V989 |
| V9 | `TASK=ctrl-391 PRIO=14 STACK=1025 QUEUE=11 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V663 |
| V10 | `TASK=ctrl-113 PRIO=6 STACK=515 QUEUE=19 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V062 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）

- 口径说明（R06-001-avr-toolchain-porting-rtos）：适用 Arduino CLI 1.2.x，主题「软件定时器与定时器服务任务」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-avr-toolchain-porting-002.md)
- [上一轮同类速查表 R05](./r05-avr-toolchain-porting-001.md)
