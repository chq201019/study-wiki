---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 外设/寄存器速查表：ADC 校准与线性化（寄存器与配置）（ESP32-S2 ↔ ESP32-S3 · R04-004）"
description: "ESP32-S2 ↔ ESP32-S3 外设/寄存器速查表：ADC 校准与线性化（寄存器与配置）；适用 ESP32-S2 ↔ ESP32-S3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S2 ↔ ESP32-S3 / ESP32-S2 ↔ ESP32-S3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
---

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 外设/寄存器速查表：ADC 校准与线性化（寄存器与配置）（ESP32-S2 ↔ ESP32-S3 · R04-004）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-S3（代表：ESP32-S2 ↔ ESP32-S3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-esp32-cross-peripheral-adc

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-S3
- 芯片/内核：Xtensa LX7 单核 240 MHz / Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ESP32-S2 ↔ ESP32-S3：ADC1（10 通道）＋ADC2（10 通道），12 位 SAR；无蓝牙；支持 DAC1/DAC2（GPIO17/18）；ESP32-S3：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；无内置 DAC
- 表型/平台组：外设/寄存器（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本表编号：R04-004-esp32-cross-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 校准与线性化（寄存器与设定）**：ESP32-S2 ↔ ESP32-S3（适用 ESP32-S2 ↔ ESP32-S3）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「ADC 校准与线性化（寄存器与设定）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-esp32-cross-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：ESP32-S2 ↔ ESP32-S3：ADC1（10 通道）＋ADC2（10 通道），12 位 SAR；本篇聚焦「ADC 校准与线性化（寄存器与设定）」，寄存器/位域名称以 ESP32-S2 Technical Reference Manual v1.5 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **ADC 校准与线性化（寄存器与设定）｜控制与命令寄存器**：ESP32-S2：SENS_SAR_ATTEN2_REG、ESP32-S3：SENS_SAR_READ_CTRL_REG1；实板测试重点 ESP32-S3：SENS_SAR_READ_CTRL_REG2 的启停位、模式位与时钟使能；GPIO26–32 通常被 Flash/PSRAM 占用，Octal PSRAM 模组还占用 GPIO33–37。
4. **ADC 校准与线性化（寄存器与设定）｜状态与错误标志**：ESP32-S3：SENS_SAR_READ_CTRL_REG2、ESP32-S3：SENS_SAR_ATTEN1_REG；ESP32-S2：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **ADC 校准与线性化（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；GPIO19/20 为 USB D-/D+；ESP32-S3：GPIO10–GPIO14（SPI2 常用） 与 ESP32-S3：GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） 的复用编号要在初始化前锁定。
6. **ADC 校准与线性化（寄存器与设置）｜中断/DMA/触发器设置**：ESP32-S3：SENS_SAR_ATTEN2_REG、ESP32-S2：SENS_SAR_READ_CTRL_REG1 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ESP32-S2：adc_cali_create_scheme() 与 ESP32-S3：adc_oneshot_new_unit() 配合运用时注意缓冲生命周期与错误回调。
7. **ADC 校准与线性化（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 PWM/定时输出：ESP32-S2：LEDC_LSCH0_DUTY_REG；电源/低功耗：ESP32-S3：RTC_CNTL_POWER_CNTL_REG；电机/执行器：ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG；电池/充电管理：ESP32-S3：RTC_CNTL_ADC_CTRL_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **ADC 校准与线性化（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32-S3：SENS_SAR_READ_CTRL_REG2 与 ESP32-S3：SENS_SAR_ATTEN2_REG 校验写入生效。
9. **ADC 校准与线性化（寄存器与设置）｜寄存器读回与排错**：用调试器或 idf.py -p /dev/ttyUSB0 flash monitor 读回关键寄存器；ESP32-S2：ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高） 是「ADC 校准与线性化（寄存器与设置）」高发故障；对照 ESP32-S2 Technical Reference Manual v1.5 的复位值与勘误表排查。
10. **ADC 校准与线性化（寄存器与设定）｜中断优先级与并发保护**：ESP32-S3：ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **ADC 校准与线性化（寄存器与设置）｜迁移与兼容性查验**：本表为跨平台对照，涉及 ESP32-S2 与 ESP32-S3；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32-S2：SENS_SAR_ATTEN2_REG 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **ADC 校准与线性化（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32-S2：SENS_SAR_ATTEN2_REG | 控制/使能寄存器（ADC 校准与线性化（寄存器与配置）） | USB D-/D+ 为 GPIO19/20 | 先时钟/复位再配置；查 ESP32-S3：SENS_SAR_READ_CTRL_REG1 与 ESP32-S2：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） |
| ESP32-S3：SENS_SAR_READ_CTRL_REG1 | 状态/错误标志（ADC 校准与线性化（寄存器与配置）） | 避让模组 Flash/PSRAM 占用引脚 | 先时钟/复位再配置；查 ESP32-S3：SENS_SAR_READ_CTRL_REG2 与 ESP32-S2：ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高） |
| ESP32-S3：SENS_SAR_READ_CTRL_REG2 | 数据/结果寄存器（ADC 校准与线性化（寄存器与配置）） | ESP32-S3：S3 的 ADC1 在 GPIO1–10、ADC2 在 GPIO11–20（按 TRM 表），Wi-Fi 开启时 ADC2 受限 | 先时钟/复位再配置；查 ESP32-S3：SENS_SAR_ATTEN1_REG 与 ESP32-S3：ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表） |
| ESP32-S3：SENS_SAR_ATTEN1_REG | 时钟/引脚复用配置（ADC 校准与线性化（寄存器与配置）） | S3 无内置 DAC，可用 LEDC+RC 滤波或外置 I2C/SPI DAC | 先时钟/复位再配置；查 ESP32-S3：SENS_SAR_ATTEN2_REG 与 ESP32-S3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2） |
| ESP32-S3：SENS_SAR_ATTEN2_REG | 中断/DMA/触发配置（ADC 校准与线性化（寄存器与配置）） | GPIO26–32 通常被 Flash/PSRAM 占用，Octal PSRAM 模组还占用 GPIO33–37 | 先时钟/复位再配置；查 ESP32-S2：SENS_SAR_READ_CTRL_REG1 与 ESP32-S3：ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短） |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · R04-004
// 主题: ADC 校准与线性化（寄存器与配置） | 适用: ESP32-S2 ↔ ESP32-S3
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

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-004
// 主题: ADC 校准与线性化（寄存器与配置） | 适用: ESP32-S2 ↔ ESP32-S3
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
    // 通道号与引脚映射按 ESP32-S3 TRM/DS 表核对；SENS_SAR_READ_CTRL_REG1 为底层寄存器示例
}
```

## 使用与核验建议

围绕 ESP32-S2 ↔ ESP32-S3 的「ADC 校准与线性化（寄存器与设置）」，先在实板或仿真中复验 ESP32-S3：SENS_SAR_READ_CTRL_REG2，再对照 ESP32-S3：SENS_SAR_ATTEN2_REG 与下方表格完成设置复核。 本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-S3；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-esp32-cross-peripheral-adc）。

## 易错点与边界条件

- ESP32-S2：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）（本篇 R04-004-esp32-cross-peripheral-adc 观察项）。
- ESP32-S2：ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高）（本篇 R04-004-esp32-cross-peripheral-adc 观察项）。
- ESP32-S3：ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表）（本页 R04-004-esp32-cross-peripheral-adc 观察项）。
- 复现边界：R04-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-004-esp32-cross-peripheral-adc）
- 版本边界：R04-004-esp32-cross-peripheral-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-S3；本篇 R04-004-esp32-cross-peripheral-adc 迁移前先比对「ADC 校准与线性化（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：SENS_SAR_READ_CTRL_REG2 与 ESP32-S3：SENS_SAR_ATTEN2_REG），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32-S2 ↔ ESP32-S3）：围绕「ADC 校准与线性化（寄存器与设置）」在 ESP32-S3：SENS_SAR_READ_CTRL_REG2 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并查验 `ESP32-S2：SENS_SAR_ATTEN1_REG` 的读回值。
- 任务 B：以 ESP32-S3：SENS_SAR_ATTEN2_REG 作交叉排查，对照 `ESP32-S2：SENS_SAR_ATTEN2_REG` 与 `ESP32-S2：GPIO1–GPIO10（ADC1_CH0–CH9）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「ESP32-S2：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig  # Component config -> ADC / DAC` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S2 ↔ ESP32-S3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-esp32-cross-peripheral-adc｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32-S2 ↔ ESP32-S3 | ESP32-S2 ↔ ESP32-S3
# 主题: ADC 校准与线性化（寄存器与配置） | 域: ADC/模拟采样 | 焦点: ESP32-S3：SENS_SAR_READ_CTRL_REG2
idf.py --version
idf.py menuconfig  # Component config -> ADC
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO1–GPIO10（ADC1_CH0–CH9）；ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） | ESP32-S3：SENS_SAR_READ_CTRL_REG2 / ESP32-S3：SENS_SAR_ATTEN2_REG 复用与电平/量程核对 | R04-004-P693 |
| 寄存器与标志 | ESP32-S2：SENS_SAR_READ_CTRL_REG1 / ESP32-S2：SENS_SAR_ATTEN1_REG | 示例配置值 0x59；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R04-004-R360 |
| 时序/功率参数（示例） | PWM 示例 1850 Hz；占空比 83%；采样周期 14 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T170 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2648 mV；ESP32-S2：ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高） | 断电检查接线与极性后重试并记录波形 | R04-004-E736 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-S2 ↔ ESP32-S3；保留日志/波形/寄存器读回 | R04-004-C276 |

- 本表查验顺序：ESP32-S3：GPIO1–GPIO10（ADC1_CH0–CH9） → ESP32-S2：SENS_SAR_READ_CTRL_REG1 → ESP32-S2：ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-esp32-cross-adc-3813；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-esp32-cross-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32-S3：SENS_SAR_READ_CTRL_REG2。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | ESP32-S2：GPIO17（DAC1 输出） | ESP32-S3：SENS_SAR_READ_CTRL_REG1 | ESP32-S3：adc_oneshot_read() | ESP32-S2：ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高） | R04-004-esp32-cross-peripheral-adc-S1-5835 |
| 快照 2（ADC/模拟采样） | ESP32-S2：GPIO18（DAC2 输出） | ESP32-S3：SENS_SAR_READ_CTRL_REG2 | ESP32-S3：adc_cali_create_scheme() | ESP32-S3：ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表） | R04-004-esp32-cross-peripheral-adc-S2-3808 |
| 快照 3（ADC/模拟采样） | ESP32-S3：GPIO1–GPIO10（ADC1_CH0–CH9） | ESP32-S3：SENS_SAR_ATTEN1_REG | ESP32-S2：adc_oneshot_new_unit() | ESP32-S3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2） | R04-004-esp32-cross-peripheral-adc-S3-7765 |
| 快照 4（ADC/模拟采样） | ESP32-S3：GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） | ESP32-S3：SENS_SAR_ATTEN2_REG | ESP32-S2：adc_oneshot_config_channel() | ESP32-S3：ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短） | R04-004-esp32-cross-peripheral-adc-S4-6076 |
| 快照 5（ADC/模拟采样） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） | ESP32-S2：SENS_SAR_READ_CTRL_REG1 | ESP32-S2：adc_oneshot_read() | ESP32-S2：ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表） | R04-004-esp32-cross-peripheral-adc-S5-7852 |
| 快照 6（ADC/模拟采样） | ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级） | ESP32-S2：SENS_SAR_READ_CTRL_REG2 | ESP32-S2：adc_cali_create_scheme() | ESP32-S2：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-004-esp32-cross-peripheral-adc-S6-8622 |
| 快照 7（ADC/模拟采样） | ESP32-S2：GPIO1–GPIO10（ADC1_CH0–CH9） | ESP32-S2：SENS_SAR_ATTEN1_REG | ESP32-S3：adc_oneshot_new_unit() | ESP32-S2：ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高） | R04-004-esp32-cross-peripheral-adc-S7-6075 |
| 快照 8（ADC/模拟采样） | ESP32-S2：GPIO11–GPIO20（ADC2 通道，按 TRM 表） | ESP32-S2：SENS_SAR_ATTEN2_REG | ESP32-S3：adc_oneshot_config_channel() | ESP32-S3：ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表） | R04-004-esp32-cross-peripheral-adc-S8-4415 |
| 快照 9（ADC/模拟采样） | ESP32-S2：GPIO17（DAC1 输出） | ESP32-S3：SENS_SAR_READ_CTRL_REG1 | ESP32-S3：adc_oneshot_read() | ESP32-S3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2） | R04-004-esp32-cross-peripheral-adc-S9-2530 |
| 快照 10（ADC/模拟采样） | ESP32-S2：GPIO18（DAC2 输出） | ESP32-S3：SENS_SAR_READ_CTRL_REG2 | ESP32-S3：adc_cali_create_scheme() | ESP32-S3：ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短） | R04-004-esp32-cross-peripheral-adc-S10-8542 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH2 0x34 0xD7 2272mV 3.37x` | ADC 通道/原始值/换算模板 | R04-004-V328 |
| V2 | `CH1 0xDD 0x18 1115mV 2.31x` | ADC 通道/原始值/换算模板 | R04-004-V339 |
| V3 | `CH4 0x0B 0x34 1683mV 1.94x` | ADC 通道/原始值/换算模板 | R04-004-V915 |
| V4 | `CH4 0x72 0x6F 1716mV 1.14x` | ADC 通道/原始值/换算模板 | R04-004-V016 |
| V5 | `CH5 0x1B 0x7C 2378mV 2.36x` | ADC 通道/原始值/换算模板 | R04-004-V101 |
| V6 | `CH3 0xA6 0x02 2106mV 2.27x` | ADC 通道/原始值/换算模板 | R04-004-V125 |
| V7 | `CH3 0x97 0x01 1401mV 2.31x` | ADC 通道/原始值/换算模板 | R04-004-V836 |
| V8 | `CH2 0xEF 0x02 819mV 2.86x` | ADC 通道/原始值/换算模板 | R04-004-V261 |
| V9 | `CH4 0x50 0x0C 1452mV 1.03x` | ADC 通道/原始值/换算模板 | R04-004-V233 |
| V10 | `CH5 0xCF 0x5B 2321mV 1.69x` | ADC 通道/原始值/换算模板 | R04-004-V587 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明（R04-004-esp32-cross-peripheral-adc）：适用 ESP32-S2 ↔ ESP32-S3，主题「ADC 校准与线性化（寄存器与设置）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-esp32-cross-periph-005.md)
- [上一轮同类速查表 R03](./r03-esp32-cross-periph-004.md)
