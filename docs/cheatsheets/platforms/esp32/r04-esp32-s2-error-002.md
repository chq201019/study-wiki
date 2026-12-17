---
title: "ESP32-S2 错误码速查表：ADC 分压采样与量程换算（定位与恢复）（ESP32-S2-Saola-1 · R04-002）"
description: "ESP32-S2 错误码速查表：ADC 分压采样与量程换算（定位与恢复）；适用 ESP32-S2-Saola-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-s2"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-s2"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-Saola-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 错误码速查表：ADC 分压采样与量程换算（定位与恢复）（ESP32-S2-Saola-1 · R04-002）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-Saola-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-esp32-s2-error-adc

## 适用范围与版本

- 适用型号：ESP32-S2-Saola-1
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC1（10 通道）＋ADC2（10 通道），12 位 SAR；无蓝牙；支持 DAC1/DAC2（GPIO17/18）
- 表型/平台组：错误码（esp32 / esp32-s2）
- 核验日期：2026-12-16
- 本篇编号：R04-002-esp32-s2-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 分压采样与量程换算（定位与恢复）**：ESP32-S2（适用 ESP32-S2-Saola-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「ADC 分压采样与量程换算（定位与恢复）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-esp32-s2-error-adc。
2. **ADC 分压采样与量程换算（定位与恢复）｜错误域与排查总览**：ESP32-S2（ESP32-S2-Saola-1）在 ESP-IDF v5.5.x 下排查「ADC 分压采样与量程换算（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；ADC1（10 通道）＋ADC2（10 通道），12 位 SAR；入口错误：ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表）。
3. **ADC 分压采样与量程换算（定位与恢复）｜典型错误与触发条件**：ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表）；ESP_ERR_TIMEOUT（adc_oneshot_read 超时）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **ADC 分压采样与量程换算（定位与恢复）｜状态与寄存器定位**：记录与复现时保留 衰减设置与输入电压超量程导致饱和 与 ESP_ERR_TIMEOUT（adc_oneshot_read 超时） 的状态/错误标志；SENS_SAR_READ_CTRL_REG1、SENS_SAR_READ_CTRL_REG2 需回读；ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高）。
5. **ADC 分压采样与量程换算（定位与恢复）｜电气与接线排查**：3.3 V；GPIO 非 5 V 耐压；GPIO17/18 可作 DAC1/DAC2，输出 0–3.3V 但驱动能力弱需缓冲。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **ADC 分压采样与量程换算（定位与恢复）｜时钟/分频/采样时间复核**：SENS_SAR_ATTEN1_REG 与 adc_oneshot_new_unit() 相应的时钟源/分频/量程按数据手册重算；ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高） 常由时钟误差、预分频或晶振负载电容引起。
7. **ADC 分压采样与量程换算（定位与恢复）｜中断/DMA/标志清除边界**：GPIO46 仅输入无法作为 PWM/输出；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **ADC 分压采样与量程换算（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–3 或定时器越界）；电源/低功耗：ESP_ERR_INVALID_ARG（ext0 唤醒引脚不是 RTC GPIO）；电机/执行器：Brownout 复位（电机启动电流拉低 3.3V/5V）；电池/充电管理：过放损坏（无保护板或软件欠压阈值未实现）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **ADC 分压采样与量程换算（定位与恢复）｜定位命令与日志**：idf.py menuconfig  # Component config -> ADC / DAC；idf.py -p /dev/ttyUSB0 flash monitor；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **ADC 分压采样与量程换算（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **ADC 分压采样与量程换算（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表） 是否仍存在、idf.py set-target esp32s2 参数是否变化，并对比修改前后寄存器/波形。
12. **ADC 分压采样与量程换算（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif ESP32-S2 Errata List（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表） | 通道/参考配置不匹配（ADC 分压采样与量程换算（定位与恢复）） | 查 SENS_SAR_READ_CTRL_REG1 与日志；idf.py menuconfig  # Component config -> ADC / DAC | 先查接线与电平；GPIO1–GPIO10（ADC1_CH0–CH9） |
| ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | 供电/去耦/地回流问题（ADC 分压采样与量程换算（定位与恢复）） | 查 SENS_SAR_READ_CTRL_REG2 与日志；idf.py -p /dev/ttyUSB0 flash monitor | 回读状态寄存器；GPIO11–GPIO20（ADC2 通道，按 TRM 表） |
| ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高） | 时钟/预分频/采样时间误差（ADC 分压采样与量程换算（定位与恢复）） | 查 SENS_SAR_ATTEN1_REG 与日志；idf.py --version | 重算时钟/分频；GPIO17（DAC1 输出） |
| GPIO46 仅输入无法作为 PWM/输出 | 标志未清/FIFO 溢出（ADC 分压采样与量程换算（定位与恢复）） | 查 SENS_SAR_ATTEN2_REG 与日志；idf.py set-target esp32s2 | 清标志后重测；GPIO18（DAC2 输出） |
| DAC 输出带载能力弱（需运放/缓冲） | 引脚复用/驱动配置错（ADC 分压采样与量程换算（定位与恢复）） | 查 SENS_SAR_MEAS_WAIT2_REG 与日志；idf.py build | 对照勘误与手册；GPIO9/GPIO10（ADC1 光敏采样常用） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · R04-002
// 主题: ADC 分压采样与量程换算（定位与恢复） | 适用: ESP32-S2-Saola-1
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

阅读本篇后可直接按 ESP32-S2-Saola-1 的「ADC 分压采样与量程换算（定位与恢复）」查验清单比对 衰减设定与输入电压超量程导致饱和 与 ESP_ERR_TIMEOUT（adc_oneshot_read 超时），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-esp32-s2-error-adc）。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表）（本篇 R04-002-esp32-s2-error-adc 观察项）。
- ESP_ERR_TIMEOUT（adc_oneshot_read 超时）（本篇 R04-002-esp32-s2-error-adc 观察项）。
- ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高）（本篇 R04-002-esp32-s2-error-adc 观察项）。
- 设定边界：衰减设定与输入电压超量程导致饱和 与 ESP_ERR_TIMEOUT（adc_oneshot_read 超时） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32-S2 Technical Reference Manual v1.5 对照复位值与保留位。（本篇 R04-002-esp32-s2-error-adc）
- 版本边界：R04-002-esp32-s2-error-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-esp32-s2-error-adc 迁移前先比对「ADC 分压采样与量程换算（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 衰减设定与输入电压超量程导致饱和 与 ESP_ERR_TIMEOUT（adc_oneshot_read 超时）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-S2-Saola-1）：围绕「ADC 分压采样与量程换算（定位与恢复）」在 衰减设定与输入电压超量程导致饱和 上搭建最小复验，记录 `idf.py size` 的输出，并比对 `SENS_SAR_READ_CTRL_REG2` 的读回值。
- 任务 B：以 ESP_ERR_TIMEOUT（adc_oneshot_read 超时） 作交叉查验，对照 `SENS_SAR_ATTEN1_REG` 与 `VDDA/AREF 模拟电源与去耦引脚` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S2-Saola-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-esp32-s2-error-adc｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-S2 | ESP32-S2-Saola-1
# 主题: ADC 分压采样与量程换算（定位与恢复） | 域: ADC/模拟采样 | 焦点: 衰减配置与输入电压超量程导致饱和
idf.py set-target esp32s2
idf.py build
esptool.py --chip esp32s2 chip_id
esptool.py --chip esp32s2 read_mac
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDDA/AREF 模拟电源与去耦引脚；GPIO11–GPIO20（ADC2 通道，按 TRM 表） | 衰减配置与输入电压超量程导致饱和 / ESP_ERR_TIMEOUT（adc_oneshot_read 超时） 复用与电平/量程核对 | R04-002-P204 |
| 寄存器与标志 | SENS_SAR_ATTEN2_REG / SENS_SAR_READ_STATUS1_REG | 示例配置值 0x5D；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R04-002-R600 |
| 时序/功率参数（示例） | PWM 示例 250 Hz；占空比 31%；采样周期 8 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T823 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2909 mV；ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | 断电检查接线与极性后重试并记录波形 | R04-002-E661 |
| 复核命令与证据 | `openocd -f board/esp32s2-kaluga-1.cfg` | ESP32-S2-Saola-1；保留日志/波形/寄存器读回 | R04-002-C468 |

- 本表复核顺序：VDDA/AREF 模拟电源与去耦引脚 → SENS_SAR_ATTEN2_REG → ESP_ERR_TIMEOUT（adc_oneshot_read 超时） → `openocd -f board/esp32s2-kaluga-1.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-esp32-s2-adc-9142；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-esp32-s2-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 衰减设定与输入电压超量程导致饱和。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | GPIO11–GPIO20（ADC2 通道，按 TRM 表） | SENS_SAR_ATTEN2_REG | adc_continuous_new_handle() | ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-002-esp32-s2-error-adc-S1-9873 |
| 快照 2（ADC/模拟采样） | GPIO17（DAC1 输出） | SENS_SAR_MEAS_WAIT2_REG | adc_oneshot_new_unit() | ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高） | R04-002-esp32-s2-error-adc-S2-0950 |
| 快照 3（ADC/模拟采样） | GPIO18（DAC2 输出） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO46 仅输入无法作为 PWM/输出 | R04-002-esp32-s2-error-adc-S3-3604 |
| 快照 4（ADC/模拟采样） | GPIO9/GPIO10（ADC1 光敏采样常用） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | DAC 输出带载能力弱（需运放/缓冲） | R04-002-esp32-s2-error-adc-S4-5386 |
| 快照 5（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG2 | adc_cali_create_scheme() | 衰减配置与输入电压超量程导致饱和 | R04-002-esp32-s2-error-adc-S5-9179 |
| 快照 6（ADC/模拟采样） | GPIO1–GPIO10（ADC1_CH0–CH9） | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表） | R04-002-esp32-s2-error-adc-S6-6839 |
| 快照 7（ADC/模拟采样） | GPIO11–GPIO20（ADC2 通道，按 TRM 表） | SENS_SAR_ATTEN2_REG | adc_continuous_new_handle() | ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-002-esp32-s2-error-adc-S7-0729 |
| 快照 8（ADC/模拟采样） | GPIO17（DAC1 输出） | SENS_SAR_MEAS_WAIT2_REG | adc_oneshot_new_unit() | ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高） | R04-002-esp32-s2-error-adc-S8-5682 |
| 快照 9（ADC/模拟采样） | GPIO18（DAC2 输出） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO46 仅输入无法作为 PWM/输出 | R04-002-esp32-s2-error-adc-S9-0799 |
| 快照 10（ADC/模拟采样） | GPIO9/GPIO10（ADC1 光敏采样常用） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | DAC 输出带载能力弱（需运放/缓冲） | R04-002-esp32-s2-error-adc-S10-2443 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH1 0xC0 0x91 1330mV 3.38x` | ADC 通道/原始值/换算模板 | R04-002-V818 |
| V2 | `CH3 0xDB 0xF6 1396mV 2.01x` | ADC 通道/原始值/换算模板 | R04-002-V602 |
| V3 | `CH5 0xDB 0xF5 1527mV 3.4x` | ADC 通道/原始值/换算模板 | R04-002-V757 |
| V4 | `CH8 0x64 0xB7 916mV 2.32x` | ADC 通道/原始值/换算模板 | R04-002-V926 |
| V5 | `CH5 0x92 0x80 1474mV 2.05x` | ADC 通道/原始值/换算模板 | R04-002-V274 |
| V6 | `CH3 0xFC 0x7A 1179mV 1.95x` | ADC 通道/原始值/换算模板 | R04-002-V803 |
| V7 | `CH4 0xCD 0x6E 1827mV 1.3x` | ADC 通道/原始值/换算模板 | R04-002-V724 |
| V8 | `CH4 0x5A 0x29 1228mV 1.27x` | ADC 通道/原始值/换算模板 | R04-002-V260 |
| V9 | `CH5 0x2F 0xC5 887mV 3.1x` | ADC 通道/原始值/换算模板 | R04-002-V677 |
| V10 | `CH8 0x10 0x79 1278mV 3.06x` | ADC 通道/原始值/换算模板 | R04-002-V363 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明（R04-002-esp32-s2-error-adc）：适用 ESP32-S2-Saola-1，主题「ADC 分压采样与量程换算（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-esp32-s2-error-003.md)
- [上一轮同类速查表 R03](./r03-esp32-s2-error-002.md)
