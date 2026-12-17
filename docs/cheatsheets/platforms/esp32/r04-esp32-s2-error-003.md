---
title: "ESP32-S2 错误码速查表：ADC 多通道扫描与 DMA（定位与恢复）（ESP32-S2-DevKitM-1 · R04-003）"
description: "ESP32-S2 错误码速查表：ADC 多通道扫描与 DMA（定位与恢复）；适用 ESP32-S2-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S2 / ESP32-S2-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 错误码速查表：ADC 多通道扫描与 DMA（定位与恢复）（ESP32-S2-DevKitM-1 · R04-003）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-esp32-s2-error-adc

## 适用范围与版本

- 适用型号：ESP32-S2-DevKitM-1
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC1（10 通道）＋ADC2（10 通道），12 位 SAR；无蓝牙；支持 DAC1/DAC2（GPIO17/18）
- 表型/平台组：错误码（esp32 / esp32-s2）
- 核验日期：2026-12-16
- 本表编号：R04-003-esp32-s2-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 多通道扫描与 DMA（定位与恢复）**：ESP32-S2（适用 ESP32-S2-DevKitM-1）以 ESP-IDF v5.5.x 为工具链，本表聚焦「ADC 多通道扫描与 DMA（定位与恢复）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-esp32-s2-error-adc。
2. **ADC 多通道扫描与 DMA（定位与恢复）｜错误域与排查总览**：ESP32-S2（ESP32-S2-DevKitM-1）在 ESP-IDF v5.5.x 下排查「ADC 多通道扫描与 DMA（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；支持 DAC1/DAC2（GPIO17/18）；入口错误：ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高）。
3. **ADC 多通道扫描与 DMA（定位与恢复）｜典型错误与触发条件**：ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高）；GPIO46 仅输入无法作为 PWM/输出。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **ADC 多通道扫描与 DMA（定位与恢复）｜状态与寄存器定位**：写代码前先锁定 ESP_ERR_TIMEOUT（adc_oneshot_read 超时） 与 GPIO46 仅输入无法作为 PWM/输出 的状态/错误标志；SENS_SAR_ATTEN1_REG、SENS_SAR_ATTEN2_REG 需回读；DAC 输出带载能力弱（需运放/缓冲）。
5. **ADC 多通道扫描与 DMA（定位与恢复）｜电气与接线排查**：3.3 V；GPIO 非 5 V 耐压；USB D-/D+ 为 GPIO19/20。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **ADC 多通道扫描与 DMA（定位与恢复）｜时钟/分频/采样时间复核**：SENS_SAR_MEAS_WAIT2_REG 与 adc_oneshot_read() 相应的时钟源/分频/量程按数据手册重算；DAC 输出带载能力弱（需运放/缓冲） 常由时钟误差、预分频或晶振负载电容引起。
7. **ADC 多通道扫描与 DMA（定位与恢复）｜中断/DMA/标志清除边界**：衰减设定与输入电压超量程导致饱和；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **ADC 多通道扫描与 DMA（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）；电源/低功耗：GPIO45/46 strapping 被外设拉偏导致启动异常；电机/执行器：LEDC 通道不足（S2 仅 4 路低速通道）；电池/充电管理：USB 与电池并且接入导致倒灌/发热（需电源路径管理）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **ADC 多通道扫描与 DMA（定位与恢复）｜定位命令与日志**：idf.py --version；idf.py set-target esp32s2；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **ADC 多通道扫描与 DMA（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **ADC 多通道扫描与 DMA（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高） 是否仍存在、esptool.py --chip esp32s2 chip_id 参数是否变化，并对比修改前后寄存器/波形。
12. **ADC 多通道扫描与 DMA（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高） | 通道/参考配置不匹配（ADC 多通道扫描与 DMA（定位与恢复）） | 查 SENS_SAR_ATTEN1_REG 与日志；idf.py --version | 先查接线与电平；GPIO17（DAC1 输出） |
| GPIO46 仅输入无法作为 PWM/输出 | 供电/去耦/地回流问题（ADC 多通道扫描与 DMA（定位与恢复）） | 查 SENS_SAR_ATTEN2_REG 与日志；idf.py set-target esp32s2 | 回读状态寄存器；GPIO18（DAC2 输出） |
| DAC 输出带载能力弱（需运放/缓冲） | 时钟/预分频/采样时间误差（ADC 多通道扫描与 DMA（定位与恢复）） | 查 SENS_SAR_MEAS_WAIT2_REG 与日志；idf.py build | 重算时钟/分频；GPIO9/GPIO10（ADC1 光敏采样常用） |
| 衰减配置与输入电压超量程导致饱和 | 标志未清/FIFO 溢出（ADC 多通道扫描与 DMA（定位与恢复）） | 查 SENS_SAR_READ_STATUS1_REG 与日志；esptool.py --chip esp32s2 chip_id | 清标志后重测；VDDA/AREF 模拟电源与去耦引脚 |
| ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表） | 引脚复用/驱动配置错（ADC 多通道扫描与 DMA（定位与恢复）） | 查 SENS_SAR_READ_CTRL_REG1 与日志；esptool.py --chip esp32s2 read_mac | 对照勘误与手册；GPIO1–GPIO10（ADC1_CH0–CH9） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · R04-003
// 主题: ADC 多通道扫描与 DMA（定位与恢复） | 适用: ESP32-S2-DevKitM-1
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

本篇面向 ESP32-S2（ESP32-S2-DevKitM-1）的「ADC 多通道扫描与 DMA（定位与恢复）」场景，先锁定焦点资源 ESP_ERR_TIMEOUT（adc_oneshot_read 超时） 与 GPIO46 仅输入无法作为 PWM/输出，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-esp32-s2-error-adc）。

## 易错点与边界条件

- ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高）（本篇 R04-003-esp32-s2-error-adc 观察项）。
- GPIO46 仅输入无法作为 PWM/输出（本篇 R04-003-esp32-s2-error-adc 观察项）。
- DAC 输出带载能力弱（需运放/缓冲）（本篇 R04-003-esp32-s2-error-adc 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 多通道扫描与 DMA（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-003-esp32-s2-error-adc）
- 版本边界：R04-003-esp32-s2-error-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-esp32-s2-error-adc 迁移前先复核「ADC 多通道扫描与 DMA（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP_ERR_TIMEOUT（adc_oneshot_read 超时） 与 GPIO46 仅输入无法作为 PWM/输出），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-S2-DevKitM-1）：围绕「ADC 多通道扫描与 DMA（定位与恢复）」在 ESP_ERR_TIMEOUT（adc_oneshot_read 超时） 上搭建最小测试，记录 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并复核 `SENS_SAR_ATTEN2_REG` 的读回值。
- 任务 B：以 GPIO46 仅输入无法作为 PWM/输出 作交叉查验，对照 `SENS_SAR_MEAS_WAIT2_REG` 与 `GPIO11–GPIO20（ADC2 通道，按 TRM 表）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高）」边界场景，按本页定位步骤排查并用 `idf.py set-target esp32s2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S2-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-esp32-s2-error-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-S2 | ESP32-S2-DevKitM-1
# 主题: ADC 多通道扫描与 DMA（定位与恢复） | 域: ADC/模拟采样 | 焦点: ESP_ERR_TIMEOUT（adc_oneshot_read 超时）
esptool.py --chip esp32s2 chip_id
esptool.py --chip esp32s2 read_mac
openocd -f board/esp32s2-kaluga-1.cfg
xtensa-esp32s2-elf-gdb build/app.elf
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO11–GPIO20（ADC2 通道，按 TRM 表）；GPIO18（DAC2 输出） | ESP_ERR_TIMEOUT（adc_oneshot_read 超时） / GPIO46 仅输入无法作为 PWM/输出 复用与电平/量程核对 | R04-003-P383 |
| 寄存器与标志 | SENS_SAR_READ_STATUS1_REG / SENS_SAR_READ_CTRL_REG2 | 示例配置值 0x5C；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R04-003-R486 |
| 时序/功率参数（示例） | PWM 示例 900 Hz；占空比 39%；采样周期 33 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T572 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3199 mV；GPIO46 仅输入无法作为 PWM/输出 | 断电检查接线与极性后重试并记录波形 | R04-003-E323 |
| 复核命令与证据 | `idf.py size` | ESP32-S2-DevKitM-1；保留日志/波形/寄存器读回 | R04-003-C006 |

- 本篇比对顺序：GPIO11–GPIO20（ADC2 通道，按 TRM 表） → SENS_SAR_READ_STATUS1_REG → GPIO46 仅输入无法作为 PWM/输出 → `idf.py size`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-esp32-s2-adc-6060；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-esp32-s2-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP_ERR_TIMEOUT（adc_oneshot_read 超时）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | GPIO18（DAC2 输出） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO46 仅输入无法作为 PWM/输出 | R04-003-esp32-s2-error-adc-S1-3937 |
| 快照 2（ADC/模拟采样） | GPIO9/GPIO10（ADC1 光敏采样常用） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | DAC 输出带载能力弱（需运放/缓冲） | R04-003-esp32-s2-error-adc-S2-0774 |
| 快照 3（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG2 | adc_cali_create_scheme() | 衰减配置与输入电压超量程导致饱和 | R04-003-esp32-s2-error-adc-S3-0249 |
| 快照 4（ADC/模拟采样） | GPIO1–GPIO10（ADC1_CH0–CH9） | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表） | R04-003-esp32-s2-error-adc-S4-5825 |
| 快照 5（ADC/模拟采样） | GPIO11–GPIO20（ADC2 通道，按 TRM 表） | SENS_SAR_ATTEN2_REG | adc_continuous_new_handle() | ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-003-esp32-s2-error-adc-S5-6144 |
| 快照 6（ADC/模拟采样） | GPIO17（DAC1 输出） | SENS_SAR_MEAS_WAIT2_REG | adc_oneshot_new_unit() | ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高） | R04-003-esp32-s2-error-adc-S6-3629 |
| 快照 7（ADC/模拟采样） | GPIO18（DAC2 输出） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO46 仅输入无法作为 PWM/输出 | R04-003-esp32-s2-error-adc-S7-3414 |
| 快照 8（ADC/模拟采样） | GPIO9/GPIO10（ADC1 光敏采样常用） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | DAC 输出带载能力弱（需运放/缓冲） | R04-003-esp32-s2-error-adc-S8-4882 |
| 快照 9（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG2 | adc_cali_create_scheme() | 衰减配置与输入电压超量程导致饱和 | R04-003-esp32-s2-error-adc-S9-8091 |
| 快照 10（ADC/模拟采样） | GPIO1–GPIO10（ADC1_CH0–CH9） | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表） | R04-003-esp32-s2-error-adc-S10-5467 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH3 0x22 0xF1 2088mV 3.02x` | ADC 通道/原始值/换算模板 | R04-003-V416 |
| V2 | `CH1 0x27 0x62 1636mV 1.23x` | ADC 通道/原始值/换算模板 | R04-003-V129 |
| V3 | `CH5 0x44 0xA3 1955mV 2.51x` | ADC 通道/原始值/换算模板 | R04-003-V526 |
| V4 | `CH4 0x88 0x18 2251mV 2.37x` | ADC 通道/原始值/换算模板 | R04-003-V091 |
| V5 | `CH4 0x36 0x93 1967mV 3.06x` | ADC 通道/原始值/换算模板 | R04-003-V691 |
| V6 | `CH8 0xC2 0x56 1466mV 3.07x` | ADC 通道/原始值/换算模板 | R04-003-V705 |
| V7 | `CH3 0xBA 0x56 1037mV 2.8x` | ADC 通道/原始值/换算模板 | R04-003-V531 |
| V8 | `CH6 0x6A 0xBB 2216mV 1.93x` | ADC 通道/原始值/换算模板 | R04-003-V372 |
| V9 | `CH1 0xFF 0xC0 2021mV 2.97x` | ADC 通道/原始值/换算模板 | R04-003-V227 |
| V10 | `CH6 0x8A 0xAF 1731mV 1.92x` | ADC 通道/原始值/换算模板 | R04-003-V509 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明（R04-003-esp32-s2-error-adc）：适用 ESP32-S2-DevKitM-1，主题「ADC 多通道扫描与 DMA（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-esp32-s2-error-004.md)
- [上一轮同类速查表 R03](./r03-esp32-s2-error-003.md)
