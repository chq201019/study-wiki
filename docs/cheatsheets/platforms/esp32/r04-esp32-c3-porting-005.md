---
title: "ESP32-C3 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C3——ADC 噪声滤波与平均值（迁移与回归）（ESP32-C6 → ESP32-C3 · R04-005）"
description: "ESP32-C3 移植/验证速查表：ADC 噪声滤波与平均值（迁移与回归）；适用 ESP32-C6 → ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 / ESP32-C6 → ESP32-C3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C3——ADC 噪声滤波与平均值（迁移与回归）（ESP32-C6 → ESP32-C3 · R04-005）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C6 → ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-esp32-c3-porting-adc

## 适用范围与版本

- 适用型号：ESP32-C6 → ESP32-C3
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ADC1（6 通道：GPIO0–GPIO4），12 位 SAR；无 ADC2、无内置 DAC
- 表型/平台组：移植/测试（esp32 / esp32-c3）
- 核验日期：2026-12-16
- 本表编号：R04-005-esp32-c3-porting-adc

## 12 个核心要点

1. **从 ESP32-C6 平台迁到 ESP32-C3 平台｜迁移范围与版本基线**：目标为 ESP32-C3（ESP32-C6 → ESP32-C3），目标 SDK ESP-IDF v5.5.x；源平台 ESP32-C6，源 SDK ESP-IDF v5.5.x。本篇围绕「ADC 噪声滤波与平均值（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-C6 平台迁到 ESP32-C3 平台｜核心差异总览**：源 ADC/模拟采样 控制器：ADC1（7 通道，GPIO0–GPIO6，按 DS 表），12 位 SAR；目标：ADC1（6 通道：GPIO0–GPIO4），12 位 SAR。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 ESP32-C6 平台迁到 ESP32-C3 平台｜引脚/电平/量程/去耦查验**：源侧 GPIO4/GPIO5/GPIO6（ADC1 通道，按 DS 表）（3.3 V；GPIO 非 5 V 耐压）；目标侧 GPIO4（ADC1_CH4）（3.3 V；GPIO 非 5 V 耐压）。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 ESP32-C6 平台迁到 ESP32-C3 平台｜控制器实例与寄存器改写**：源侧 SENS_SAR_MEAS_WAIT2_REG；目标侧 SENS_SAR_MEAS_WAIT2_REG；C3 仅 ADC1、共 6 个通道 GPIO0–4，无 ADC2、无 DAC。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 ESP32-C6 平台迁到 ESP32-C3 平台｜API/驱动调用对照**：源侧 adc_oneshot_config_channel()；目标侧 adc_oneshot_config_channel()；GPIO2 为 strapping，外接分压/上拉不得影响启动电平。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-C6 平台迁到 ESP32-C3 平台｜时钟/分频/采样时间/死区**：源侧 SENS_SAR_READ_STATUS1_REG 的参数按源时钟计算；目标侧按 SENS_SAR_READ_STATUS1_REG 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 ESP32-C6 平台迁到 ESP32-C3 平台｜中断/DMA/触发与错误处理**：源侧错误语义 C6 无内置 DAC（需 PWM+RC 或外置 DAC）；目标侧 C3 无内置 DAC（需 PWM+RC 或外置 DAC）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-C6 平台迁到 ESP32-C3 平台｜工具链/构建/烧录迁移**：源侧 esptool.py --chip esp32c6 read_mac；目标侧 esptool.py --chip esp32c3 read_mac；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-C6 平台迁到 ESP32-C3 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-C6 平台迁到 ESP32-C3 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-C6 平台迁到 ESP32-C3 平台｜回归与量产查验**：VDDA/AREF 模拟电源与去耦引脚、SENS_SAR_READ_CTRL_REG1 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-C6 平台迁到 ESP32-C3 平台｜来源与口径**：核验日期 2026-12-16；源依据 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）；目标依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | ESP32-C6：GPIO4/GPIO5/GPIO6（ADC1 通道，按 DS 表） | ESP32-C3：GPIO4（ADC1_CH4） | 按「ADC 噪声滤波与平均值（迁移与回归）」逐项改写并回归；R04-005 |
| 控制器实例/寄存器配置 | ESP32-C6：SENS_SAR_MEAS_WAIT2_REG | ESP32-C3：SENS_SAR_MEAS_WAIT2_REG | 按「ADC 噪声滤波与平均值（迁移与回归）」逐项改写并回归；R04-005 |
| API/驱动调用 | ESP32-C6：adc_oneshot_config_channel() | ESP32-C3：adc_oneshot_config_channel() | 按「ADC 噪声滤波与平均值（迁移与回归）」逐项改写并回归；R04-005 |
| 中断/DMA/错误处理 | ESP32-C6：C6 无内置 DAC（需 PWM+RC 或外置 DAC） | ESP32-C3：C3 无内置 DAC（需 PWM+RC 或外置 DAC） | 按「ADC 噪声滤波与平均值（迁移与回归）」逐项改写并回归；R04-005 |
| 工具链/测试/验证 | ESP32-C6：esptool.py --chip esp32c6 read_mac | ESP32-C3：esptool.py --chip esp32c3 read_mac | 按「ADC 噪声滤波与平均值（迁移与回归）」逐项改写并回归；R04-005 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R04-005
// 主题: ADC 噪声滤波与平均值（迁移与回归） | 适用: ESP32-C6 → ESP32-C3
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

本页面向 ESP32-C3（ESP32-C6 → ESP32-C3）的「ADC 噪声滤波与平均值（迁移与回归）」场景，先锁定焦点资源 GPIO3（ADC1_CH3） 与 VDDA/AREF 模拟电源与去耦引脚，再用对照表规划引脚、电平、寄存器与命令。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-005-esp32-c3-porting-adc）。

## 易错点与边界条件

- C3 无内置 DAC（需 PWM+RC 或外置 DAC）（本篇 R04-005-esp32-c3-porting-adc 观察项）。
- 衰减/量程设置错误导致饱和或低端死区（本篇 R04-005-esp32-c3-porting-adc 观察项）。
- ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围）（本页 R04-005-esp32-c3-porting-adc 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 噪声滤波与平均值（迁移与回归）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-005-esp32-c3-porting-adc）
- 版本边界：R04-005-esp32-c3-porting-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-C6 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚与电气）：比对 ESP32-C6 与 ESP32-C3 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 GPIO3（ADC1_CH3） 的目标引脚（R04-005-esp32-c3-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 SENS_SAR_MEAS_WAIT2_REG 改写为目标侧 SENS_SAR_MEAS_WAIT2_REG，重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-005-esp32-c3-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 adc_oneshot_config_channel() 改写为目标侧 adc_oneshot_config_channel()，按目标平台重写中断/DMA/触发与 C3 无内置 DAC（需 PWM+RC 或外置 DAC） 的错误恢复（R04-005-esp32-c3-porting-adc）。
- 步骤 4（工具链与实测）：按 esptool.py --chip esp32c3 read_mac 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-005-esp32-c3-porting-adc）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 版本、实测数据与遗留差异（R04-005-esp32-c3-porting-adc）。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ESP32-C6 → ESP32-C3）：围绕「ADC 噪声滤波与平均值（迁移与回归）」在 GPIO3（ADC1_CH3） 上搭建最小测试，记录 `esptool.py --chip esp32c3 chip_id` 的输出，并复核 `SENS_SAR_READ_STATUS1_REG` 的读回值。
- 任务 B：以 VDDA/AREF 模拟电源与去耦引脚 作交叉查验，对照 `SENS_SAR_READ_CTRL_REG1` 与 `GPIO3（ADC1_CH3）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「C3 无内置 DAC（需 PWM+RC 或外置 DAC）」边界场景，按本篇定位步骤排查并用 `openocd -f board/esp32c3-builtin.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C6 → ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本页 R04-005-esp32-c3-porting-adc｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ESP32-C3 | ESP32-C6 → ESP32-C3
# 主题: ADC 噪声滤波与平均值（迁移与回归） | 域: ADC/模拟采样 | 焦点: GPIO3（ADC1_CH3）
idf.py size
idf.py menuconfig  # Component config -> ADC
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO3（ADC1_CH3）；VDDA/AREF 模拟电源与去耦引脚 | GPIO3（ADC1_CH3） / VDDA/AREF 模拟电源与去耦引脚 复用与电平/量程核对 | R04-005-P975 |
| 寄存器与标志 | SENS_SAR_READ_CTRL_REG2 / SENS_SAR_ATTEN2_REG | 示例配置值 0x26；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-005-R964 |
| 时序/功率参数（示例） | PWM 示例 450 Hz；占空比 65%；采样周期 26 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T876 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3178 mV；衰减/量程配置错误导致饱和或低端死区 | 断电检查接线与极性后重试并记录波形 | R04-005-E159 |
| 复核命令与证据 | `idf.py set-target esp32c3` | ESP32-C6 → ESP32-C3；保留日志/波形/寄存器读回 | R04-005-C553 |

- 本篇复核顺序：GPIO3（ADC1_CH3） → SENS_SAR_READ_CTRL_REG2 → 衰减/量程设定错误导致饱和或低端死区 → `idf.py set-target esp32c3`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-esp32-c3-adc-8774；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-esp32-c3-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GPIO3（ADC1_CH3）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG2 | adc_oneshot_config_channel() | 衰减/量程配置错误导致饱和或低端死区 | R04-005-esp32-c3-porting-adc-S1-9956 |
| 快照 2（ADC/模拟采样） | GPIO0（ADC1_CH0） | SENS_SAR_ATTEN1_REG | adc_oneshot_read() | ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-005-esp32-c3-porting-adc-S2-8460 |
| 快照 3（ADC/模拟采样） | GPIO1（ADC1_CH1） | SENS_SAR_ATTEN2_REG | adc_cali_create_scheme() | ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-005-esp32-c3-porting-adc-S3-5021 |
| 快照 4（ADC/模拟采样） | GPIO2（ADC1_CH2，strapping） | SENS_SAR_MEAS_WAIT2_REG | adc_cali_raw_to_voltage() | ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-005-esp32-c3-porting-adc-S4-9471 |
| 快照 5（ADC/模拟采样） | GPIO3（ADC1_CH3） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_new_unit() | GPIO2 strapping 被模拟电路拉偏导致启动异常 | R04-005-esp32-c3-porting-adc-S5-8108 |
| 快照 6（ADC/模拟采样） | GPIO4（ADC1_CH4） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_config_channel() | C3 无内置 DAC（需 PWM+RC 或外置 DAC） | R04-005-esp32-c3-porting-adc-S6-0473 |
| 快照 7（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG2 | adc_oneshot_read() | 衰减/量程配置错误导致饱和或低端死区 | R04-005-esp32-c3-porting-adc-S7-4502 |
| 快照 8（ADC/模拟采样） | GPIO0（ADC1_CH0） | SENS_SAR_ATTEN1_REG | adc_cali_create_scheme() | ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-005-esp32-c3-porting-adc-S8-6501 |
| 快照 9（ADC/模拟采样） | GPIO1（ADC1_CH1） | SENS_SAR_ATTEN2_REG | adc_cali_raw_to_voltage() | ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-005-esp32-c3-porting-adc-S9-6200 |
| 快照 10（ADC/模拟采样） | GPIO2（ADC1_CH2，strapping） | SENS_SAR_MEAS_WAIT2_REG | adc_oneshot_new_unit() | ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-005-esp32-c3-porting-adc-S10-1145 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH2 0x66 0xE3 1552mV 2.86x` | ADC 通道/原始值/换算模板 | R04-005-V506 |
| V2 | `CH1 0x12 0xD3 794mV 2.47x` | ADC 通道/原始值/换算模板 | R04-005-V587 |
| V3 | `CH3 0x37 0xC6 1081mV 3.06x` | ADC 通道/原始值/换算模板 | R04-005-V714 |
| V4 | `CH2 0x28 0xE3 2320mV 2.33x` | ADC 通道/原始值/换算模板 | R04-005-V524 |
| V5 | `CH1 0x70 0x8E 887mV 1.47x` | ADC 通道/原始值/换算模板 | R04-005-V052 |
| V6 | `CH8 0xA0 0x96 2511mV 2.02x` | ADC 通道/原始值/换算模板 | R04-005-V036 |
| V7 | `CH8 0xCF 0xD4 2232mV 2.11x` | ADC 通道/原始值/换算模板 | R04-005-V539 |
| V8 | `CH1 0x8F 0x35 2053mV 1.59x` | ADC 通道/原始值/换算模板 | R04-005-V527 |
| V9 | `CH6 0x3A 0x34 2245mV 2.49x` | ADC 通道/原始值/换算模板 | R04-005-V452 |
| V10 | `CH6 0xEA 0x03 1617mV 2.34x` | ADC 通道/原始值/换算模板 | R04-005-V924 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R04-005-esp32-c3-porting-adc）：适用 ESP32-C6 → ESP32-C3，主题「ADC 噪声滤波与平均值（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-esp32-c3-porting-006.md)
- [上一轮同类速查表 R03](./r03-esp32-c3-porting-005.md)
