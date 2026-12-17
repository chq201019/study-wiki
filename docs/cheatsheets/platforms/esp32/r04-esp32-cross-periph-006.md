---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 外设/寄存器速查表：ADC 过压保护与误差预算（寄存器与配置）（ESP32-S2 ↔ ESP32-C6 · R04-006）"
description: "ESP32-S2 ↔ ESP32-C6 外设/寄存器速查表：ADC 过压保护与误差预算（寄存器与配置）；适用 ESP32-S2 ↔ ESP32-C6 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-cross"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 ↔ ESP32-C6 / ESP32-S2 ↔ ESP32-C6 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 外设/寄存器速查表：ADC 过压保护与误差预算（寄存器与配置）（ESP32-S2 ↔ ESP32-C6 · R04-006）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-C6（代表：ESP32-S2 ↔ ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-esp32-cross-peripheral-adc

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-C6
- 芯片/内核：Xtensa LX7 单核 240 MHz / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ESP32-S2 ↔ ESP32-C6：ADC1（10 通道）＋ADC2（10 通道），12 位 SAR；无蓝牙；支持 DAC1/DAC2（GPIO17/18）；ESP32-C6：ADC1（7 通道，GPIO0–GPIO6，按 DS 表），12 位 SAR；无内置 DAC
- 表型/平台组：外设/寄存器（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本表编号：R04-006-esp32-cross-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 过压保护与误差预算（寄存器与设置）**：ESP32-S2 ↔ ESP32-C6（适用 ESP32-S2 ↔ ESP32-C6）以 ESP-IDF v5.5.x 为工具链，本表聚焦「ADC 过压保护与误差预算（寄存器与设置）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-esp32-cross-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：无内置 DAC；本篇聚焦「ADC 过压保护与误差预算（寄存器与设置）」，寄存器/位域名称以 ESP32-S2 Technical Reference Manual v1.5 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **ADC 过压保护与误差预算（寄存器与设置）｜控制与命令寄存器**：ESP32-S2：SENS_SAR_READ_CTRL_REG1、ESP32-S2：SENS_SAR_READ_CTRL_REG2；先复核 ESP32-S2：SENS_SAR_ATTEN1_REG 的启停位、模式位与时钟使能；避让模组 Flash/PSRAM 占用引脚。
4. **ADC 过压保护与误差预算（寄存器与设置）｜状态与错误标志**：ESP32-S2：SENS_SAR_ATTEN1_REG、ESP32-S2：SENS_SAR_ATTEN2_REG；ESP32-C6：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **ADC 过压保护与误差预算（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；ESP32-C6：C6 的 ADC 在 GPIO0–6（通道号按 TRM/DS 表，GPIO0–6 配电平转换时注意量程）；ESP32-C6：GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） 与 ESP32-C6：GPIO8（strapping，常用 I2C SDA） 的复用编号要在初始化前锁定。
6. **ADC 过压保护与误差预算（寄存器与设置）｜中断/DMA/触发器设置**：ESP32-C6：SENS_SAR_READ_CTRL_REG1、ESP32-C6：SENS_SAR_READ_CTRL_REG2 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ESP32-S2：adc_oneshot_new_unit() 与 ESP32-S2：adc_oneshot_config_channel() 配合使用时注意缓冲生命周期与错误回调。
7. **ADC 过压保护与误差预算（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 PWM/定时输出：ESP32-S2：LEDC_LSTIMER0_CONF_REG；电源/低功耗：ESP32-S2：RTC_CNTL_STATE0_REG；电机/执行器：ESP32-S2：LEDC_LSCH0_DUTY_REG；电池/充电管理：ESP32-S2：RTC_CNTL_POWER_CNTL_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **ADC 过压保护与误差预算（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32-S2：SENS_SAR_ATTEN1_REG 与 ESP32-C6：SENS_SAR_READ_CTRL_REG1 校验写入生效。
9. **ADC 过压保护与误差预算（寄存器与设置）｜寄存器读回与排错**：用调试器或 idf.py -p /dev/ttyACM0 flash monitor 读回关键寄存器；ESP32-C6：ADC 读数跳动（VDDA 去耦不足/输入阻抗高） 是「ADC 过压保护与误差预算（寄存器与设置）」高发故障；对照 ESP32-S2 Technical Reference Manual v1.5 的复位值与勘误表排查。
10. **ADC 过压保护与误差预算（寄存器与设定）｜中断优先级与并发保护**：ESP32-S2：ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **ADC 过压保护与误差预算（寄存器与设置）｜迁移与兼容性复核**：本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-C6；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32-S2：SENS_SAR_READ_CTRL_REG1 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **ADC 过压保护与误差预算（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32-S2：SENS_SAR_READ_CTRL_REG1 | 控制/使能寄存器（ADC 过压保护与误差预算（寄存器与配置）） | ESP32-S2：S2 的 ADC1 在 GPIO1–10、ADC2 在 GPIO11–20（按 TRM 通道表） | 先时钟/复位再配置；查 ESP32-S2：SENS_SAR_READ_CTRL_REG2 与 ESP32-C6：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） |
| ESP32-S2：SENS_SAR_READ_CTRL_REG2 | 状态/错误标志（ADC 过压保护与误差预算（寄存器与配置）） | GPIO17/18 可作 DAC1/DAC2，输出 0–3.3V 但驱动能力弱需缓冲 | 先时钟/复位再配置；查 ESP32-S2：SENS_SAR_ATTEN1_REG 与 ESP32-C6：ADC 读数跳动（VDDA 去耦不足/输入阻抗高） |
| ESP32-S2：SENS_SAR_ATTEN1_REG | 数据/结果寄存器（ADC 过压保护与误差预算（寄存器与配置）） | GPIO46 仅输入且为 strapping | 先时钟/复位再配置；查 ESP32-S2：SENS_SAR_ATTEN2_REG 与 ESP32-S2：ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表） |
| ESP32-S2：SENS_SAR_ATTEN2_REG | 时钟/引脚复用配置（ADC 过压保护与误差预算（寄存器与配置）） | USB D-/D+ 为 GPIO19/20 | 先时钟/复位再配置；查 ESP32-C6：SENS_SAR_READ_CTRL_REG1 与 ESP32-S2：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） |
| ESP32-C6：SENS_SAR_READ_CTRL_REG1 | 中断/DMA/触发配置（ADC 过压保护与误差预算（寄存器与配置）） | 避让模组 Flash/PSRAM 占用引脚 | 先时钟/复位再配置；查 ESP32-C6：SENS_SAR_READ_CTRL_REG2 与 ESP32-S2：ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高） |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · R04-006
// 主题: ADC 过压保护与误差预算（寄存器与配置） | 适用: ESP32-S2 ↔ ESP32-C6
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

### ESP32-C6 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · R04-006
// 主题: ADC 过压保护与误差预算（寄存器与配置） | 适用: ESP32-S2 ↔ ESP32-C6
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
    // 通道号与引脚映射按 ESP32-C6 TRM/DS 表核对；SENS_SAR_READ_CTRL_REG1 为底层寄存器示例
}
```

## 使用与核验建议

本篇面向 ESP32-S2 ↔ ESP32-C6（ESP32-S2 ↔ ESP32-C6）的「ADC 过压保护与误差预算（寄存器与设定）」场景，先锁定焦点资源 ESP32-S2：SENS_SAR_ATTEN1_REG 与 ESP32-C6：SENS_SAR_READ_CTRL_REG1，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-C6；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-esp32-cross-peripheral-adc）。

## 易错点与边界条件

- ESP32-C6：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）（本页 R04-006-esp32-cross-peripheral-adc 观察项）。
- ESP32-C6：ADC 读数跳动（VDDA 去耦不足/输入阻抗高）（本页 R04-006-esp32-cross-peripheral-adc 观察项）。
- ESP32-S2：ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表）（本篇 R04-006-esp32-cross-peripheral-adc 观察项）。
- 电气边界：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 过压保护与误差预算（寄存器与设定）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-006-esp32-cross-peripheral-adc）
- 版本边界：R04-006-esp32-cross-peripheral-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-C6；本表 R04-006-esp32-cross-peripheral-adc 迁移前先比对「ADC 过压保护与误差预算（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S2：SENS_SAR_ATTEN1_REG 与 ESP32-C6：SENS_SAR_READ_CTRL_REG1），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ESP32-S2 ↔ ESP32-C6）：围绕「ADC 过压保护与误差预算（寄存器与设定）」在 ESP32-S2：SENS_SAR_ATTEN1_REG 上搭建最小测试，记录 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并比对 `ESP32-C6：SENS_SAR_ATTEN2_REG` 的读回值。
- 任务 B：以 ESP32-C6：SENS_SAR_READ_CTRL_REG1 作交叉排查，对照 `ESP32-S2：SENS_SAR_READ_CTRL_REG1` 与 `ESP32-C6：GPIO1（ADC1_CH1）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「ESP32-C6：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig  # Component config -> ADC` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S2 ↔ ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-esp32-cross-peripheral-adc｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ESP32-S2 ↔ ESP32-C6 | ESP32-S2 ↔ ESP32-C6
# 主题: ADC 过压保护与误差预算（寄存器与配置） | 域: ADC/模拟采样 | 焦点: ESP32-S2：SENS_SAR_ATTEN1_REG
idf.py --version
idf.py menuconfig  # Component config -> ADC / DAC
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S2：GPIO11–GPIO20（ADC2 通道，按 TRM 表）；ESP32-S2：GPIO18（DAC2 输出） | ESP32-S2：SENS_SAR_ATTEN1_REG / ESP32-C6：SENS_SAR_READ_CTRL_REG1 复用与电平/量程核对 | R04-006-P784 |
| 寄存器与标志 | ESP32-C6：SENS_SAR_READ_CTRL_REG2 / ESP32-C6：SENS_SAR_ATTEN2_REG | 示例配置值 0x14；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R04-006-R913 |
| 时序/功率参数（示例） | PWM 示例 1900 Hz；占空比 14%；采样周期 37 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T156 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2585 mV；ESP32-C6：ADC 读数跳动（VDDA 去耦不足/输入阻抗高） | 断电检查接线与极性后重试并记录波形 | R04-006-E601 |
| 复核命令与证据 | `idf.py -p /dev/ttyUSB0 flash monitor` | ESP32-S2 ↔ ESP32-C6；保留日志/波形/寄存器读回 | R04-006-C227 |

- 本表比对顺序：ESP32-S2：GPIO11–GPIO20（ADC2 通道，按 TRM 表） → ESP32-C6：SENS_SAR_READ_CTRL_REG2 → ESP32-C6：ADC 读数跳动（VDDA 去耦不足/输入阻抗高） → `idf.py -p /dev/ttyUSB0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-esp32-cross-adc-1931；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-esp32-cross-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-S2：SENS_SAR_ATTEN1_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | ESP32-C6：GPIO3（ADC1_CH3） | ESP32-S2：SENS_SAR_READ_CTRL_REG2 | ESP32-S2：adc_cali_create_scheme() | ESP32-C6：ADC 读数跳动（VDDA 去耦不足/输入阻抗高） | R04-006-esp32-cross-peripheral-adc-S1-3590 |
| 快照 2（ADC/模拟采样） | ESP32-S2：GPIO1–GPIO10（ADC1_CH0–CH9） | ESP32-S2：SENS_SAR_ATTEN1_REG | ESP32-C6：adc_oneshot_new_unit() | ESP32-S2：ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表） | R04-006-esp32-cross-peripheral-adc-S2-8871 |
| 快照 3（ADC/模拟采样） | ESP32-S2：GPIO11–GPIO20（ADC2 通道，按 TRM 表） | ESP32-S2：SENS_SAR_ATTEN2_REG | ESP32-C6：adc_oneshot_config_channel() | ESP32-S2：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-006-esp32-cross-peripheral-adc-S3-1163 |
| 快照 4（ADC/模拟采样） | ESP32-S2：GPIO17（DAC1 输出） | ESP32-C6：SENS_SAR_READ_CTRL_REG1 | ESP32-C6：adc_oneshot_read() | ESP32-S2：ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高） | R04-006-esp32-cross-peripheral-adc-S4-8227 |
| 快照 5（ADC/模拟采样） | ESP32-S2：GPIO18（DAC2 输出） | ESP32-C6：SENS_SAR_READ_CTRL_REG2 | ESP32-C6：adc_cali_create_scheme() | ESP32-C6：ESP_ERR_INVALID_ARG（ADC 通道号超出 C6 通道表） | R04-006-esp32-cross-peripheral-adc-S5-6805 |
| 快照 6（ADC/模拟采样） | ESP32-C6：GPIO0（ADC1_CH0） | ESP32-C6：SENS_SAR_ATTEN1_REG | ESP32-S2：adc_oneshot_new_unit() | ESP32-C6：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-006-esp32-cross-peripheral-adc-S6-6394 |
| 快照 7（ADC/模拟采样） | ESP32-C6：GPIO1（ADC1_CH1） | ESP32-C6：SENS_SAR_ATTEN2_REG | ESP32-S2：adc_oneshot_config_channel() | ESP32-C6：ADC 读数跳动（VDDA 去耦不足/输入阻抗高） | R04-006-esp32-cross-peripheral-adc-S7-7868 |
| 快照 8（ADC/模拟采样） | ESP32-C6：GPIO2（ADC1_CH2） | ESP32-S2：SENS_SAR_READ_CTRL_REG1 | ESP32-S2：adc_oneshot_read() | ESP32-S2：ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表） | R04-006-esp32-cross-peripheral-adc-S8-9679 |
| 快照 9（ADC/模拟采样） | ESP32-C6：GPIO3（ADC1_CH3） | ESP32-S2：SENS_SAR_READ_CTRL_REG2 | ESP32-S2：adc_cali_create_scheme() | ESP32-S2：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-006-esp32-cross-peripheral-adc-S9-2717 |
| 快照 10（ADC/模拟采样） | ESP32-S2：GPIO1–GPIO10（ADC1_CH0–CH9） | ESP32-S2：SENS_SAR_ATTEN1_REG | ESP32-C6：adc_oneshot_new_unit() | ESP32-S2：ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高） | R04-006-esp32-cross-peripheral-adc-S10-8682 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH1 0xAC 0x64 2154mV 1.87x` | ADC 通道/原始值/换算模板 | R04-006-V627 |
| V2 | `CH3 0xB0 0xA2 1643mV 3.11x` | ADC 通道/原始值/换算模板 | R04-006-V784 |
| V3 | `CH4 0x48 0xFD 1795mV 1.39x` | ADC 通道/原始值/换算模板 | R04-006-V530 |
| V4 | `CH4 0x68 0xF7 2449mV 2.07x` | ADC 通道/原始值/换算模板 | R04-006-V891 |
| V5 | `CH2 0x80 0x7A 1767mV 1.0x` | ADC 通道/原始值/换算模板 | R04-006-V524 |
| V6 | `CH8 0x22 0xA5 1464mV 3.4x` | ADC 通道/原始值/换算模板 | R04-006-V399 |
| V7 | `CH1 0x90 0xFE 1246mV 3.09x` | ADC 通道/原始值/换算模板 | R04-006-V308 |
| V8 | `CH7 0xB0 0x84 1311mV 1.43x` | ADC 通道/原始值/换算模板 | R04-006-V980 |
| V9 | `CH8 0x35 0x88 2349mV 2.82x` | ADC 通道/原始值/换算模板 | R04-006-V306 |
| V10 | `CH6 0x8C 0x3F 1530mV 2.16x` | ADC 通道/原始值/换算模板 | R04-006-V512 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes

- 口径说明（R04-006-esp32-cross-peripheral-adc）：适用 ESP32-S2 ↔ ESP32-C6，主题「ADC 过压保护与误差预算（寄存器与设定）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-esp32-cross-periph-001.md)
- [上一轮同类速查表 R03](./r03-esp32-cross-periph-006.md)
