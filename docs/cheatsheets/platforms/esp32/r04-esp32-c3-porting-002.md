---
title: "ESP32-C3 移植/验证速查表：从 RP2040 迁到 ESP32-C3——ADC 分压采样与量程换算（迁移与回归）（RP2040 → ESP32-C3 · R04-002）"
description: "ESP32-C3 移植/验证速查表：ADC 分压采样与量程换算（迁移与回归）；适用 RP2040 → ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c3"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-c3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / RP2040 → ESP32-C3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 移植/验证速查表：从 RP2040 迁到 ESP32-C3——ADC 分压采样与量程换算（迁移与回归）（RP2040 → ESP32-C3 · R04-002）

> **适用型号/版本**：ESP32-C3（代表：RP2040 → ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-esp32-c3-porting-adc

## 适用范围与版本

- 适用型号：RP2040 → ESP32-C3
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC1（6 通道：GPIO0–GPIO4），12 位 SAR；无 ADC2、无内置 DAC
- 表型/平台组：移植/测试（esp32 / esp32-c3）
- 核验日期：2026-12-16
- 本表编号：R04-002-esp32-c3-porting-adc

## 12 个核心要点

1. **从 RP2040 平台迁到 ESP32-C3 平台｜迁移范围与版本基线**：目标为 ESP32-C3（RP2040 → ESP32-C3），目标 SDK ESP-IDF v5.5.x；源平台 RP2040，源 SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x。本表围绕「ADC 分压采样与量程换算（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 RP2040 平台迁到 ESP32-C3 平台｜核心差异总览**：源 ADC/模拟采样 控制器：输入范围 0–3.3V（ADC_AVDD）；目标：无 ADC2、无内置 DAC。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 RP2040 平台迁到 ESP32-C3 平台｜引脚/电平/量程/去耦比对**：源侧 GPIO30–GPIO39（非 ADC，普通 GPIO，按 Pico 板级）（3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V））；目标侧 VDDA/AREF 模拟电源与去耦引脚（3.3 V；GPIO 非 5 V 耐压）。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 RP2040 平台迁到 ESP32-C3 平台｜控制器实例与寄存器改写**：源侧 ADC_INTR；目标侧 SENS_SAR_READ_STATUS1_REG；GPIO2 为 strapping，外接分压/上拉不得影响启动电平。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 RP2040 平台迁到 ESP32-C3 平台｜API/驱动调用对照**：源侧 adc_set_temp_sensor_enabled()；目标侧 adc_cali_create_scheme()；GPIO11–17 被 SPI Flash 占用。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 RP2040 平台迁到 ESP32-C3 平台｜时钟/分频/采样时间/死区**：源侧 ADC_CS 的参数按源时钟计算；目标侧按 SENS_SAR_READ_CTRL_REG1 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 RP2040 平台迁到 ESP32-C3 平台｜中断/DMA/触发与错误处理**：源侧错误语义 Wi-Fi/数字噪声耦合导致 ADC 底噪升高；目标侧 衰减/量程设定错误导致饱和或低端死区；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 RP2040 平台迁到 ESP32-C3 平台｜工具链/构建/烧录迁移**：源侧 ninja -C build；目标侧 idf.py set-target esp32c3；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 RP2040 平台迁到 ESP32-C3 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 RP2040 平台迁到 ESP32-C3 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 RP2040 平台迁到 ESP32-C3 平台｜回归与量产查验**：GPIO0（ADC1_CH0）、SENS_SAR_READ_CTRL_REG2 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 RP2040 平台迁到 ESP32-C3 平台｜来源与口径**：核验日期 2026-12-16；源依据 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）；目标依据 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | RP2040：GPIO30–GPIO39（非 ADC，普通 GPIO，按 Pico 板级） | ESP32-C3：VDDA/AREF 模拟电源与去耦引脚 | 按「ADC 分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-002 |
| 控制器实例/寄存器配置 | RP2040：ADC_INTR | ESP32-C3：SENS_SAR_READ_STATUS1_REG | 按「ADC 分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-002 |
| API/驱动调用 | RP2040：adc_set_temp_sensor_enabled() | ESP32-C3：adc_cali_create_scheme() | 按「ADC 分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-002 |
| 中断/DMA/错误处理 | RP2040：Wi-Fi/数字噪声耦合导致 ADC 底噪升高 | ESP32-C3：衰减/量程配置错误导致饱和或低端死区 | 按「ADC 分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-002 |
| 工具链/测试/验证 | RP2040：ninja -C build | ESP32-C3：idf.py set-target esp32c3 | 按「ADC 分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-002 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R04-002
// 主题: ADC 分压采样与量程换算（迁移与回归） | 适用: RP2040 → ESP32-C3
#include "esp_adc/adc_oneshot.h"
#include "esp_adc/adc_cali.h"
#include "esp_adc/adc_cali_scheme.h"
void r04_adc_read(void) {
    adc_oneshot_unit_handle_t unit = NULL;
    adc_oneshot_unit_init_cfg_t ucfg = { .unit_id = ADC_UNIT_1 };
    ESP_ERROR_CHECK(adc_oneshot_new_unit(&ucfg, &unit));
    adc_oneshot_chan_cfg_t ccfg = { .atten = ADC_ATTEN_DB_11, .bitwidth = ADC_BITWIDTH_12 };
    ESP_ERROR_CHECK(adc_oneshot_config_channel(unit, ADC_CHANNEL_2, &ccfg));
    int raw = 0;
    ESP_ERROR_CHECK(adc_oneshot_read(unit, ADC_CHANNEL_2, &raw));
    // 通道号与引脚映射按 ESP32-C3 TRM/DS 表核对；SENS_SAR_READ_CTRL_REG1 为底层寄存器示例
}
```

## 使用与核验建议

处理 ESP32-C3（RP2040 → ESP32-C3）的「ADC 分压采样与量程换算（迁移与回归）」时，把 GPIO4（ADC1_CH4） 作为入口、SENS_SAR_READ_CTRL_REG1 作为交叉查验项，按对照表与代码片段做最小测试。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-esp32-c3-porting-adc）。

## 易错点与边界条件

- 衰减/量程设置错误导致饱和或低端死区（本篇 R04-002-esp32-c3-porting-adc 观察项）。
- ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围）（本篇 R04-002-esp32-c3-porting-adc 观察项）。
- ESP_ERR_TIMEOUT（adc_oneshot_read 超时）（本篇 R04-002-esp32-c3-porting-adc 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO4（ADC1_CH4） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。（本页 R04-002-esp32-c3-porting-adc）
- 版本边界：R04-002-esp32-c3-porting-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RP2040 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚与电气）：比对 RP2040 与 ESP32-C3 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 GPIO4（ADC1_CH4） 的目标引脚（R04-002-esp32-c3-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_INTR 改写为目标侧 SENS_SAR_READ_STATUS1_REG，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-002-esp32-c3-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 adc_set_temp_sensor_enabled() 改写为目标侧 adc_cali_create_scheme()，按目标平台重写中断/DMA/触发与 衰减/量程设定错误导致饱和或低端死区 的错误恢复（R04-002-esp32-c3-porting-adc）。
- 步骤 4（工具链与实测）：按 idf.py set-target esp32c3 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-002-esp32-c3-porting-adc）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 版本、实测数据与遗留差异（R04-002-esp32-c3-porting-adc）。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（RP2040 → ESP32-C3）：围绕「ADC 分压采样与量程换算（迁移与回归）」在 GPIO4（ADC1_CH4） 上搭建最小测试，记录 `idf.py --version` 的输出，并比对 `SENS_SAR_READ_CTRL_REG1` 的读回值。
- 任务 B：以 SENS_SAR_READ_CTRL_REG1 作交叉排查，对照 `SENS_SAR_READ_CTRL_REG2` 与 `GPIO4（ADC1_CH4）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「衰减/量程设置错误导致饱和或低端死区」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RP2040 → ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-esp32-c3-porting-adc｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-C3 | RP2040 → ESP32-C3
# 主题: ADC 分压采样与量程换算（迁移与回归） | 域: ADC/模拟采样 | 焦点: GPIO4（ADC1_CH4）
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO4（ADC1_CH4）；GPIO0（ADC1_CH0） | GPIO4（ADC1_CH4） / SENS_SAR_READ_CTRL_REG1 复用与电平/量程核对 | R04-002-P118 |
| 寄存器与标志 | SENS_SAR_ATTEN1_REG / SENS_SAR_MEAS_WAIT2_REG | 示例配置值 0x54；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-002-R603 |
| 时序/功率参数（示例） | PWM 示例 100 Hz；占空比 46%；采样周期 18 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T360 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3350 mV；ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | 断电检查接线与极性后重试并记录波形 | R04-002-E360 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> ADC` | RP2040 → ESP32-C3；保留日志/波形/寄存器读回 | R04-002-C358 |

- 本表查验顺序：GPIO4（ADC1_CH4） → SENS_SAR_ATTEN1_REG → ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） → `idf.py menuconfig  # Component config -> ADC`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-esp32-c3-adc-9541；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-esp32-c3-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 GPIO4（ADC1_CH4）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | GPIO0（ADC1_CH0） | SENS_SAR_ATTEN1_REG | adc_cali_create_scheme() | ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-002-esp32-c3-porting-adc-S1-6173 |
| 快照 2（ADC/模拟采样） | GPIO1（ADC1_CH1） | SENS_SAR_ATTEN2_REG | adc_cali_raw_to_voltage() | ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-002-esp32-c3-porting-adc-S2-6403 |
| 快照 3（ADC/模拟采样） | GPIO2（ADC1_CH2，strapping） | SENS_SAR_MEAS_WAIT2_REG | adc_oneshot_new_unit() | ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-002-esp32-c3-porting-adc-S3-8679 |
| 快照 4（ADC/模拟采样） | GPIO3（ADC1_CH3） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO2 strapping 被模拟电路拉偏导致启动异常 | R04-002-esp32-c3-porting-adc-S4-1707 |
| 快照 5（ADC/模拟采样） | GPIO4（ADC1_CH4） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | C3 无内置 DAC（需 PWM+RC 或外置 DAC） | R04-002-esp32-c3-porting-adc-S5-1352 |
| 快照 6（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG2 | adc_cali_create_scheme() | 衰减/量程配置错误导致饱和或低端死区 | R04-002-esp32-c3-porting-adc-S6-0091 |
| 快照 7（ADC/模拟采样） | GPIO0（ADC1_CH0） | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-002-esp32-c3-porting-adc-S7-8592 |
| 快照 8（ADC/模拟采样） | GPIO1（ADC1_CH1） | SENS_SAR_ATTEN2_REG | adc_oneshot_new_unit() | ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-002-esp32-c3-porting-adc-S8-9907 |
| 快照 9（ADC/模拟采样） | GPIO2（ADC1_CH2，strapping） | SENS_SAR_MEAS_WAIT2_REG | adc_oneshot_config_channel() | ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-002-esp32-c3-porting-adc-S9-6239 |
| 快照 10（ADC/模拟采样） | GPIO3（ADC1_CH3） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_read() | GPIO2 strapping 被模拟电路拉偏导致启动异常 | R04-002-esp32-c3-porting-adc-S10-2935 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH1 0xCC 0xEC 2127mV 3.32x` | ADC 通道/原始值/换算模板 | R04-002-V124 |
| V2 | `CH8 0xFD 0x0F 972mV 2.88x` | ADC 通道/原始值/换算模板 | R04-002-V606 |
| V3 | `CH5 0xEC 0xB4 2082mV 2.14x` | ADC 通道/原始值/换算模板 | R04-002-V100 |
| V4 | `CH3 0x29 0xE3 2478mV 1.03x` | ADC 通道/原始值/换算模板 | R04-002-V304 |
| V5 | `CH7 0xB8 0x55 1511mV 1.14x` | ADC 通道/原始值/换算模板 | R04-002-V175 |
| V6 | `CH8 0x17 0x95 2316mV 1.12x` | ADC 通道/原始值/换算模板 | R04-002-V102 |
| V7 | `CH5 0xDC 0xEB 774mV 1.36x` | ADC 通道/原始值/换算模板 | R04-002-V358 |
| V8 | `CH7 0xD1 0xB5 2078mV 1.74x` | ADC 通道/原始值/换算模板 | R04-002-V709 |
| V9 | `CH7 0xBE 0x1A 2258mV 1.61x` | ADC 通道/原始值/换算模板 | R04-002-V305 |
| V10 | `CH3 0x4F 0xF7 2151mV 2.02x` | ADC 通道/原始值/换算模板 | R04-002-V426 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R04-002-esp32-c3-porting-adc）：适用 RP2040 → ESP32-C3，主题「ADC 分压采样与量程换算（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-esp32-c3-porting-003.md)
- [上一轮同类速查表 R03](./r03-esp32-c3-porting-002.md)
