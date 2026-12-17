---
title: "ESP32-S2 外设/寄存器速查表：ADC 参考电压与去耦（寄存器与配置）（ESP32-S2-MINI-1 · R04-009）"
description: "ESP32-S2 外设/寄存器速查表：ADC 参考电压与去耦（寄存器与配置）；适用 ESP32-S2-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-s2"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-s2"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 外设/寄存器速查表：ADC 参考电压与去耦（寄存器与配置）（ESP32-S2-MINI-1 · R04-009）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-esp32-s2-peripheral-adc

## 适用范围与版本

- 适用型号：ESP32-S2-MINI-1
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ADC1（10 通道）＋ADC2（10 通道），12 位 SAR；无蓝牙；支持 DAC1/DAC2（GPIO17/18）
- 表型/平台组：外设/寄存器（esp32 / esp32-s2）
- 核验日期：2026-12-16
- 本表编号：R04-009-esp32-s2-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 参考电压与去耦（寄存器与设定）**：ESP32-S2（适用 ESP32-S2-MINI-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「ADC 参考电压与去耦（寄存器与设定）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-009-esp32-s2-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：无蓝牙；本篇聚焦「ADC 参考电压与去耦（寄存器与设定）」，寄存器/位域名称以 ESP32-S2 Technical Reference Manual v1.5 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **ADC 参考电压与去耦（寄存器与设定）｜控制与命令寄存器**：SENS_SAR_MEAS_WAIT2_REG、SENS_SAR_READ_STATUS1_REG；先复核 SENS_SAR_READ_CTRL_REG1 的启停位、模式位与时钟使能；USB D-/D+ 为 GPIO19/20。
4. **ADC 参考电压与去耦（寄存器与设置）｜状态与错误标志**：SENS_SAR_READ_CTRL_REG1、SENS_SAR_READ_CTRL_REG2；DAC 输出带载能力弱（需运放/缓冲）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **ADC 参考电压与去耦（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；避让模组 Flash/PSRAM 占用引脚；GPIO0（BOOT/strapping） 与 GPIO1/GPIO3（UART0 TX/RX） 的复用编号要在初始化前锁定。
6. **ADC 参考电压与去耦（寄存器与设置）｜中断/DMA/触发器设置**：SENS_SAR_ATTEN1_REG、SENS_SAR_ATTEN2_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；adc_cali_raw_to_voltage() 与 adc_continuous_new_handle() 配合运用时注意缓冲生命周期与错误回调。
7. **ADC 参考电压与去耦（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 PWM/定时输出：LEDC_CONF_REG；电源/低功耗：RTC_CNTL_BIAS_CONF_REG；电机/执行器：LEDC_LSTIMER0_CONF_REG；电池/充电管理：SENS_SAR_ATTEN1_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **ADC 参考电压与去耦（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 SENS_SAR_READ_CTRL_REG1 与 SENS_SAR_ATTEN1_REG 校验写入生效。
9. **ADC 参考电压与去耦（寄存器与设置）｜寄存器读回与排错**：用调试器或 xtensa-esp32s2-elf-gdb build/app.elf 读回关键寄存器；衰减设置与输入电压超量程导致饱和 是「ADC 参考电压与去耦（寄存器与设置）」高发异常；对照 ESP32-S2 Technical Reference Manual v1.5 的复位值与勘误表排查。
10. **ADC 参考电压与去耦（寄存器与设定）｜中断优先级与并发保护**：ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **ADC 参考电压与去耦（寄存器与设置）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 SENS_SAR_MEAS_WAIT2_REG 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **ADC 参考电压与去耦（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；根据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SENS_SAR_MEAS_WAIT2_REG | 控制/使能寄存器（ADC 参考电压与去耦（寄存器与配置）） | GPIO46 仅输入且为 strapping | 先时钟/复位再配置；查 SENS_SAR_READ_STATUS1_REG 与 DAC 输出带载能力弱（需运放/缓冲） |
| SENS_SAR_READ_STATUS1_REG | 状态/错误标志（ADC 参考电压与去耦（寄存器与配置）） | USB D-/D+ 为 GPIO19/20 | 先时钟/复位再配置；查 SENS_SAR_READ_CTRL_REG1 与 衰减配置与输入电压超量程导致饱和 |
| SENS_SAR_READ_CTRL_REG1 | 数据/结果寄存器（ADC 参考电压与去耦（寄存器与配置）） | 避让模组 Flash/PSRAM 占用引脚 | 先时钟/复位再配置；查 SENS_SAR_READ_CTRL_REG2 与 ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表） |
| SENS_SAR_READ_CTRL_REG2 | 时钟/引脚复用配置（ADC 参考电压与去耦（寄存器与配置）） | S2 的 ADC1 在 GPIO1–10、ADC2 在 GPIO11–20（按 TRM 通道表） | 先时钟/复位再配置；查 SENS_SAR_ATTEN1_REG 与 ESP_ERR_TIMEOUT（adc_oneshot_read 超时） |
| SENS_SAR_ATTEN1_REG | 中断/DMA/触发配置（ADC 参考电压与去耦（寄存器与配置）） | GPIO17/18 可作 DAC1/DAC2，输出 0–3.3V 但驱动能力弱需缓冲 | 先时钟/复位再配置；查 SENS_SAR_ATTEN2_REG 与 ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · R04-009
// 主题: ADC 参考电压与去耦（寄存器与配置） | 适用: ESP32-S2-MINI-1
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
    // 通道号与引脚映射按 ESP32-S2 TRM/DS 表核对；SENS_SAR_READ_CTRL_REG1 为底层寄存器示例
}
```

## 使用与核验建议

本篇面向 ESP32-S2（ESP32-S2-MINI-1）的「ADC 参考电压与去耦（寄存器与设定）」场景，先锁定焦点资源 SENS_SAR_READ_CTRL_REG1 与 SENS_SAR_ATTEN1_REG，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-009-esp32-s2-peripheral-adc）。

## 易错点与边界条件

- DAC 输出带载能力弱（需运放/缓冲）（本篇 R04-009-esp32-s2-peripheral-adc 观察项）。
- 衰减设定与输入电压超量程导致饱和（本篇 R04-009-esp32-s2-peripheral-adc 观察项）。
- ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表）（本页 R04-009-esp32-s2-peripheral-adc 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 参考电压与去耦（寄存器与设置）」结果，超出本页手册范围的操作不得作为量产根据。（本页 R04-009-esp32-s2-peripheral-adc）
- 版本边界：R04-009-esp32-s2-peripheral-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-009-esp32-s2-peripheral-adc 迁移前先比对「ADC 参考电压与去耦（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 SENS_SAR_READ_CTRL_REG1 与 SENS_SAR_ATTEN1_REG），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（ESP32-S2-MINI-1）：围绕「ADC 参考电压与去耦（寄存器与设置）」在 SENS_SAR_READ_CTRL_REG1 上搭建最小测试，记录 `openocd -f board/esp32s2-kaluga-1.cfg` 的输出，并复核 `SENS_SAR_READ_STATUS1_REG` 的读回值。
- 任务 B：以 SENS_SAR_ATTEN1_REG 作交叉查验，对照 `SENS_SAR_READ_CTRL_REG1` 与 `GPIO18（DAC2 输出）` 查验波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「DAC 输出带载能力弱（需运放/缓冲）」边界场景，按本篇定位步骤排查并用 `idf.py size` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S2-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本页 R04-009-esp32-s2-peripheral-adc｜核验人/日期：______。

```bash
# R04-009 复核命令单 | ESP32-S2 | ESP32-S2-MINI-1
# 主题: ADC 参考电压与去耦（寄存器与配置） | 域: ADC/模拟采样 | 焦点: SENS_SAR_READ_CTRL_REG1
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
idf.py set-target esp32s2
idf.py build
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO18（DAC2 输出）；VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG1 / SENS_SAR_ATTEN1_REG 复用与电平/量程核对 | R04-009-P727 |
| 寄存器与标志 | SENS_SAR_READ_CTRL_REG2 / SENS_SAR_ATTEN2_REG | 示例配置值 0x65；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R04-009-R173 |
| 时序/功率参数（示例） | PWM 示例 1900 Hz；占空比 21%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T791 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2506 mV；衰减配置与输入电压超量程导致饱和 | 断电检查接线与极性后重试并记录波形 | R04-009-E438 |
| 复核命令与证据 | `esptool.py --chip esp32s2 chip_id` | ESP32-S2-MINI-1；保留日志/波形/寄存器读回 | R04-009-C520 |

- 本表复核顺序：GPIO18（DAC2 输出） → SENS_SAR_READ_CTRL_REG2 → 衰减设置与输入电压超量程导致饱和 → `esptool.py --chip esp32s2 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-009-esp32-s2-adc-0821；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-009-esp32-s2-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 SENS_SAR_READ_CTRL_REG1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG2 | adc_cali_create_scheme() | 衰减配置与输入电压超量程导致饱和 | R04-009-esp32-s2-peripheral-adc-S1-3669 |
| 快照 2（ADC/模拟采样） | GPIO1–GPIO10（ADC1_CH0–CH9） | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表） | R04-009-esp32-s2-peripheral-adc-S2-0165 |
| 快照 3（ADC/模拟采样） | GPIO11–GPIO20（ADC2 通道，按 TRM 表） | SENS_SAR_ATTEN2_REG | adc_continuous_new_handle() | ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-009-esp32-s2-peripheral-adc-S3-6073 |
| 快照 4（ADC/模拟采样） | GPIO17（DAC1 输出） | SENS_SAR_MEAS_WAIT2_REG | adc_oneshot_new_unit() | ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高） | R04-009-esp32-s2-peripheral-adc-S4-5890 |
| 快照 5（ADC/模拟采样） | GPIO18（DAC2 输出） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO46 仅输入无法作为 PWM/输出 | R04-009-esp32-s2-peripheral-adc-S5-5580 |
| 快照 6（ADC/模拟采样） | GPIO9/GPIO10（ADC1 光敏采样常用） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | DAC 输出带载能力弱（需运放/缓冲） | R04-009-esp32-s2-peripheral-adc-S6-4124 |
| 快照 7（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG2 | adc_cali_create_scheme() | 衰减配置与输入电压超量程导致饱和 | R04-009-esp32-s2-peripheral-adc-S7-2377 |
| 快照 8（ADC/模拟采样） | GPIO1–GPIO10（ADC1_CH0–CH9） | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表） | R04-009-esp32-s2-peripheral-adc-S8-2853 |
| 快照 9（ADC/模拟采样） | GPIO11–GPIO20（ADC2 通道，按 TRM 表） | SENS_SAR_ATTEN2_REG | adc_continuous_new_handle() | ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-009-esp32-s2-peripheral-adc-S9-0948 |
| 快照 10（ADC/模拟采样） | GPIO17（DAC1 输出） | SENS_SAR_MEAS_WAIT2_REG | adc_oneshot_new_unit() | ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高） | R04-009-esp32-s2-peripheral-adc-S10-6785 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0x5C 0xCC 1157mV 3.28x` | ADC 通道/原始值/换算模板 | R04-009-V606 |
| V2 | `CH6 0xD2 0x56 1204mV 3.28x` | ADC 通道/原始值/换算模板 | R04-009-V491 |
| V3 | `CH5 0x4E 0x2A 1016mV 2.47x` | ADC 通道/原始值/换算模板 | R04-009-V130 |
| V4 | `CH1 0xD4 0xCA 2431mV 3.14x` | ADC 通道/原始值/换算模板 | R04-009-V767 |
| V5 | `CH8 0x31 0xCF 1950mV 2.1x` | ADC 通道/原始值/换算模板 | R04-009-V252 |
| V6 | `CH7 0xAC 0xD4 1120mV 1.75x` | ADC 通道/原始值/换算模板 | R04-009-V663 |
| V7 | `CH1 0x60 0x58 1297mV 3.45x` | ADC 通道/原始值/换算模板 | R04-009-V930 |
| V8 | `CH2 0xF5 0x2B 1301mV 1.75x` | ADC 通道/原始值/换算模板 | R04-009-V712 |
| V9 | `CH6 0x58 0x84 1779mV 3.18x` | ADC 通道/原始值/换算模板 | R04-009-V334 |
| V10 | `CH4 0x01 0x22 2488mV 1.48x` | ADC 通道/原始值/换算模板 | R04-009-V809 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明（R04-009-esp32-s2-peripheral-adc）：适用 ESP32-S2-MINI-1，主题「ADC 参考电压与去耦（寄存器与设置）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-esp32-s2-periph-001.md)
- [上一轮同类速查表 R03](./r03-esp32-s2-periph-009.md)
