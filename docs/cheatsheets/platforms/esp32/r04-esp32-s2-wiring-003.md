---
title: "ESP32-S2 模块接线速查表：ADC 多通道扫描与 DMA（接线与保护）（ESP32-S2-DevKitM-1 · R04-003）"
description: "ESP32-S2 模块接线速查表：ADC 多通道扫描与 DMA（接线与保护）；适用 ESP32-S2-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-s2"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-s2"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 模块接线速查表：ADC 多通道扫描与 DMA（接线与保护）（ESP32-S2-DevKitM-1 · R04-003）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-esp32-s2-wiring-adc

## 适用范围与版本

- 适用型号：ESP32-S2-DevKitM-1
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC1（10 通道）＋ADC2（10 通道），12 位 SAR；无蓝牙；支持 DAC1/DAC2（GPIO17/18）
- 表型/平台组：模块接线（esp32 / esp32-s2）
- 核验日期：2026-12-16
- 本篇编号：R04-003-esp32-s2-wiring-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 多通道扫描与 DMA（接线与保护）**：ESP32-S2（适用 ESP32-S2-DevKitM-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「ADC 多通道扫描与 DMA（接线与保护）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-esp32-s2-wiring-adc。
2. **ADC/模拟采样 模块与平台匹配**：ESP32-S2（ESP32-S2-DevKitM-1）接「ADC 多通道扫描与 DMA（接线与保护）」模块前，先核实模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；ADC1（10 通道）＋ADC2（10 通道），12 位 SAR；信号线以 VDDA/AREF 模拟电源与去耦引脚 与 GPIO11–GPIO20（ADC2 通道，按 TRM 表） 为候选。
3. **ADC 多通道扫描与 DMA（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 GPIO1–GPIO10（ADC1_CH0–CH9） 与 GPIO11–GPIO20（ADC2 通道，按 TRM 表） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **ADC 多通道扫描与 DMA（接线与保护）｜信号线与上拉/续流**：GPIO1–GPIO10（ADC1_CH0–CH9）；GPIO11–GPIO20（ADC2 通道，按 TRM 表）；USB D-/D+ 为 GPIO19/20。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **ADC 多通道扫描与 DMA（接线与保护）｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **ADC 多通道扫描与 DMA（接线与保护）｜五类主题接线交叉查验**：同页还需查验 PWM/定时输出：GPIO16（LEDC 调光常用）；电源/低功耗：3V3/VDD33（系统与传感器供电）；电机/执行器：GPIO33/GPIO34（编码器 A/B，需外部上拉）；电池/充电管理：5V/VIN（USB 或外部 5V 输入）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **ADC 多通道扫描与 DMA（接线与保护）｜典型模块接线示例**：按键（GPIO0 为 BOOT，推荐 GPIO4）、PWM 调光 LED（GPIO16，LEDC 低速通道）、舵机 SG90（GPIO17，LEDC 50 Hz）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **ADC 多通道扫描与 DMA（接线与保护）｜驱动设置与软件配合**：adc_oneshot_new_unit() 与 SENS_SAR_READ_CTRL_REG1 配合设置引脚方向/开漏/上下拉/分频/增益；ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表） 出现时先断线量电平，再查寄存器与日志。
9. **ADC 多通道扫描与 DMA（接线与保护）｜时钟/终端/走线约束**：避让模组 Flash/PSRAM 占用引脚；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **ADC 多通道扫描与 DMA（接线与保护）｜多模块冲突规划**：并运用 无源蜂鸣器（GPIO18，LEDC/RMT） 与 WS2812 灯带（GPIO21，RMT TX） 时列出各自占用引脚/地址/通道/电源；复核 SENS_SAR_READ_CTRL_REG2 冲突并分配独立 CS/中断/电源使能与去耦。
11. **ADC 多通道扫描与 DMA（接线与保护）｜测量、抓包与复用复核**：用 xtensa-esp32s2-elf-gdb build/app.elf 核实设定，用示波器/万用表/逻辑分析仪看 GPIO1–GPIO10（ADC1_CH0–CH9） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **ADC 多通道扫描与 DMA（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 按键（GPIO0 为 BOOT，建议 GPIO4） | 模块供电/共地：GPIO1–GPIO10（ADC1_CH0–CH9） | ADC1（10 通道）＋ADC2（10 通道），12 位 SAR；3.3V/5V 电平核对 | 先断电量线再上电；ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表） |
| PWM 调光 LED（GPIO16，LEDC 低速通道） | 主信号线：GPIO11–GPIO20（ADC2 通道，按 TRM 表） | 无蓝牙；100nF 去耦 | 先断电量线再上电；ESP_ERR_TIMEOUT（adc_oneshot_read 超时） |
| 舵机 SG90（GPIO17，LEDC 50 Hz） | 时钟/控制线：GPIO17（DAC1 输出） | 支持 DAC1/DAC2（GPIO17/18）；续流/ESD/限流 | 先断电量线再上电；ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高） |
| 无源蜂鸣器（GPIO18，LEDC/RMT） | 上拉/续流/保护：GPIO18（DAC2 输出） | ADC1（10 通道）＋ADC2（10 通道），12 位 SAR；独立供电共地 | 先断电量线再上电；GPIO46 仅输入无法作为 PWM/输出 |
| WS2812 灯带（GPIO21，RMT TX） | 测量与抓包点：GPIO9/GPIO10（ADC1 光敏采样常用） | 无蓝牙；单点接地/测量 | 先断电量线再上电；DAC 输出带载能力弱（需运放/缓冲） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · R04-003
// 主题: ADC 多通道扫描与 DMA（接线与保护） | 适用: ESP32-S2-DevKitM-1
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

本篇面向 ESP32-S2（ESP32-S2-DevKitM-1）的「ADC 多通道扫描与 DMA（接线与保护）」场景，先锁定焦点资源 VDDA/AREF 模拟电源与去耦引脚 与 GPIO11–GPIO20（ADC2 通道，按 TRM 表），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-esp32-s2-wiring-adc）。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表）（本篇 R04-003-esp32-s2-wiring-adc 观察项）。
- ESP_ERR_TIMEOUT（adc_oneshot_read 超时）（本篇 R04-003-esp32-s2-wiring-adc 观察项）。
- ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高）（本篇 R04-003-esp32-s2-wiring-adc 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 多通道扫描与 DMA（接线与保护）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-003-esp32-s2-wiring-adc）
- 版本边界：R04-003-esp32-s2-wiring-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-esp32-s2-wiring-adc 迁移前先比对「ADC 多通道扫描与 DMA（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 VDDA/AREF 模拟电源与去耦引脚 与 GPIO11–GPIO20（ADC2 通道，按 TRM 表）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-S2-DevKitM-1）：围绕「ADC 多通道扫描与 DMA（接线与保护）」在 VDDA/AREF 模拟电源与去耦引脚 上搭建最小复验，记录 `openocd -f board/esp32s2-kaluga-1.cfg` 的输出，并复核 `SENS_SAR_READ_CTRL_REG2` 的读回值。
- 任务 B：以 GPIO11–GPIO20（ADC2 通道，按 TRM 表） 作交叉复核，对照 `SENS_SAR_ATTEN1_REG` 与 `VDDA/AREF 模拟电源与去耦引脚` 复核波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表）」边界场景，按本页定位步骤排查并用 `idf.py size` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S2-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-esp32-s2-wiring-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-S2 | ESP32-S2-DevKitM-1
# 主题: ADC 多通道扫描与 DMA（接线与保护） | 域: ADC/模拟采样 | 焦点: VDDA/AREF 模拟电源与去耦引脚
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
idf.py set-target esp32s2
idf.py build
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDDA/AREF 模拟电源与去耦引脚；GPIO11–GPIO20（ADC2 通道，按 TRM 表） | VDDA/AREF 模拟电源与去耦引脚 / GPIO11–GPIO20（ADC2 通道，按 TRM 表） 复用与电平/量程核对 | R04-003-P646 |
| 寄存器与标志 | SENS_SAR_ATTEN2_REG / SENS_SAR_READ_STATUS1_REG | 示例配置值 0x15；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R04-003-R233 |
| 时序/功率参数（示例） | PWM 示例 1100 Hz；占空比 82%；采样周期 22 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T466 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3125 mV；ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | 断电检查接线与极性后重试并记录波形 | R04-003-E813 |
| 复核命令与证据 | `esptool.py --chip esp32s2 chip_id` | ESP32-S2-DevKitM-1；保留日志/波形/寄存器读回 | R04-003-C795 |

- 本篇比对顺序：VDDA/AREF 模拟电源与去耦引脚 → SENS_SAR_ATTEN2_REG → ESP_ERR_TIMEOUT（adc_oneshot_read 超时） → `esptool.py --chip esp32s2 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-esp32-s2-adc-2871；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-esp32-s2-wiring-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 VDDA/AREF 模拟电源与去耦引脚。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | GPIO11–GPIO20（ADC2 通道，按 TRM 表） | SENS_SAR_ATTEN2_REG | adc_continuous_new_handle() | ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-003-esp32-s2-wiring-adc-S1-9144 |
| 快照 2（ADC/模拟采样） | GPIO17（DAC1 输出） | SENS_SAR_MEAS_WAIT2_REG | adc_oneshot_new_unit() | ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高） | R04-003-esp32-s2-wiring-adc-S2-4224 |
| 快照 3（ADC/模拟采样） | GPIO18（DAC2 输出） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO46 仅输入无法作为 PWM/输出 | R04-003-esp32-s2-wiring-adc-S3-1304 |
| 快照 4（ADC/模拟采样） | GPIO9/GPIO10（ADC1 光敏采样常用） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | DAC 输出带载能力弱（需运放/缓冲） | R04-003-esp32-s2-wiring-adc-S4-6775 |
| 快照 5（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG2 | adc_cali_create_scheme() | 衰减配置与输入电压超量程导致饱和 | R04-003-esp32-s2-wiring-adc-S5-0066 |
| 快照 6（ADC/模拟采样） | GPIO1–GPIO10（ADC1_CH0–CH9） | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表） | R04-003-esp32-s2-wiring-adc-S6-5909 |
| 快照 7（ADC/模拟采样） | GPIO11–GPIO20（ADC2 通道，按 TRM 表） | SENS_SAR_ATTEN2_REG | adc_continuous_new_handle() | ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-003-esp32-s2-wiring-adc-S7-5532 |
| 快照 8（ADC/模拟采样） | GPIO17（DAC1 输出） | SENS_SAR_MEAS_WAIT2_REG | adc_oneshot_new_unit() | ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高） | R04-003-esp32-s2-wiring-adc-S8-9947 |
| 快照 9（ADC/模拟采样） | GPIO18（DAC2 输出） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO46 仅输入无法作为 PWM/输出 | R04-003-esp32-s2-wiring-adc-S9-1894 |
| 快照 10（ADC/模拟采样） | GPIO9/GPIO10（ADC1 光敏采样常用） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | DAC 输出带载能力弱（需运放/缓冲） | R04-003-esp32-s2-wiring-adc-S10-7518 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH7 0x01 0xFE 2485mV 3.11x` | ADC 通道/原始值/换算模板 | R04-003-V543 |
| V2 | `CH6 0xCD 0x95 2331mV 1.73x` | ADC 通道/原始值/换算模板 | R04-003-V558 |
| V3 | `CH4 0x4C 0xEA 1031mV 2.54x` | ADC 通道/原始值/换算模板 | R04-003-V512 |
| V4 | `CH8 0x11 0x5A 2302mV 2.03x` | ADC 通道/原始值/换算模板 | R04-003-V496 |
| V5 | `CH7 0xFE 0x71 1351mV 1.08x` | ADC 通道/原始值/换算模板 | R04-003-V615 |
| V6 | `CH8 0xBE 0x44 1946mV 1.6x` | ADC 通道/原始值/换算模板 | R04-003-V307 |
| V7 | `CH3 0x40 0xDE 1734mV 3.32x` | ADC 通道/原始值/换算模板 | R04-003-V134 |
| V8 | `CH7 0xCC 0x8D 1886mV 2.22x` | ADC 通道/原始值/换算模板 | R04-003-V486 |
| V9 | `CH7 0x9E 0xC4 1886mV 1.27x` | ADC 通道/原始值/换算模板 | R04-003-V855 |
| V10 | `CH7 0x5F 0x5A 2413mV 2.88x` | ADC 通道/原始值/换算模板 | R04-003-V602 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明（R04-003-esp32-s2-wiring-adc）：适用 ESP32-S2-DevKitM-1，主题「ADC 多通道扫描与 DMA（接线与保护）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-esp32-s2-wiring-004.md)
- [上一轮同类速查表 R03](./r03-esp32-s2-wiring-003.md)
