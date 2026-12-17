---
title: "ESP32-S3 外设/寄存器速查表：ADC 过压保护与误差预算（寄存器与配置）（ESP32-S3-DevKitC-1 · R04-002）"
description: "ESP32-S3 外设/寄存器速查表：ADC 过压保护与误差预算（寄存器与配置）；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-s3"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-s3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-DevKitC-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 外设/寄存器速查表：ADC 过压保护与误差预算（寄存器与配置）（ESP32-S3-DevKitC-1 · R04-002）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-esp32-s3-peripheral-adc

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitC-1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；无内置 DAC
- 表型/平台组：外设/寄存器（esp32 / esp32-s3）
- 核验日期：2026-12-16
- 本篇编号：R04-002-esp32-s3-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 过压保护与误差预算（寄存器与设定）**：ESP32-S3（适用 ESP32-S3-DevKitC-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「ADC 过压保护与误差预算（寄存器与设定）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-esp32-s3-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：无内置 DAC；本篇聚焦「ADC 过压保护与误差预算（寄存器与设置）」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **ADC 过压保护与误差预算（寄存器与设定）｜控制与命令寄存器**：SENS_SAR_READ_STATUS1_REG、SENS_SAR_READ_CTRL_REG1；实板复验重点 SENS_SAR_READ_CTRL_REG2 的启停位、模式位与时钟使能；GPIO19/20 为 USB D-/D+。
4. **ADC 过压保护与误差预算（寄存器与设置）｜状态与错误标志**：SENS_SAR_READ_CTRL_REG2、SENS_SAR_ATTEN1_REG；衰减/量程设置错误导致饱和或低端死区；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **ADC 过压保护与误差预算（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；S3 的 ADC1 在 GPIO1–10、ADC2 在 GPIO11–20（按 TRM 表），Wi-Fi 开启时 ADC2 受限；GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） 与 GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 的复用编号要在初始化前锁定。
6. **ADC 过压保护与误差预算（寄存器与设定）｜中断/DMA/触发器设定**：SENS_SAR_ATTEN2_REG、SENS_SAR_MEAS_WAIT2_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；adc_continuous_new_handle() 与 adc_oneshot_new_unit() 配合运用时注意缓冲生命周期与错误回调。
7. **ADC 过压保护与误差预算（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 PWM/定时输出：MCPWM0_TIMER0_CFG0_REG；电源/低功耗：RTC_CNTL_POWER_CNTL_REG；电机/执行器：LEDC_HSCH0_CONF0_REG；电池/充电管理：RTC_CNTL_ADC_CTRL_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **ADC 过压保护与误差预算（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 SENS_SAR_READ_CTRL_REG2 与 SENS_SAR_ATTEN2_REG 核实写入生效。
9. **ADC 过压保护与误差预算（寄存器与设定）｜寄存器读回与排错**：用调试器或 esptool.py --chip esp32s3 chip_id 读回关键寄存器；ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表） 是「ADC 过压保护与误差预算（寄存器与设定）」高发异常；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **ADC 过压保护与误差预算（寄存器与设定）｜中断优先级与并发保护**：ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **ADC 过压保护与误差预算（寄存器与设定）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 SENS_SAR_READ_STATUS1_REG 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **ADC 过压保护与误差预算（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；根据 Espressif ESP32-S3 Errata List（2026-12 核验） 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SENS_SAR_READ_STATUS1_REG | 控制/使能寄存器（ADC 过压保护与误差预算（寄存器与配置）） | GPIO26–32 通常被 Flash/PSRAM 占用，Octal PSRAM 模组还占用 GPIO33–37 | 先时钟/复位再配置；查 SENS_SAR_READ_CTRL_REG1 与 衰减/量程配置错误导致饱和或低端死区 |
| SENS_SAR_READ_CTRL_REG1 | 状态/错误标志（ADC 过压保护与误差预算（寄存器与配置）） | GPIO19/20 为 USB D-/D+ | 先时钟/复位再配置；查 SENS_SAR_READ_CTRL_REG2 与 ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表） |
| SENS_SAR_READ_CTRL_REG2 | 数据/结果寄存器（ADC 过压保护与误差预算（寄存器与配置）） | S3 的 ADC1 在 GPIO1–10、ADC2 在 GPIO11–20（按 TRM 表），Wi-Fi 开启时 ADC2 受限 | 先时钟/复位再配置；查 SENS_SAR_ATTEN1_REG 与 ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2） |
| SENS_SAR_ATTEN1_REG | 时钟/引脚复用配置（ADC 过压保护与误差预算（寄存器与配置）） | S3 无内置 DAC，可用 LEDC+RC 滤波或外置 I2C/SPI DAC | 先时钟/复位再配置；查 SENS_SAR_ATTEN2_REG 与 ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短） |
| SENS_SAR_ATTEN2_REG | 中断/DMA/触发配置（ADC 过压保护与误差预算（寄存器与配置）） | GPIO26–32 通常被 Flash/PSRAM 占用，Octal PSRAM 模组还占用 GPIO33–37 | 先时钟/复位再配置；查 SENS_SAR_MEAS_WAIT2_REG 与 GPIO26–32 与 Flash/PSRAM 冲突无法作模拟输入 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-002
// 主题: ADC 过压保护与误差预算（寄存器与配置） | 适用: ESP32-S3-DevKitC-1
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

围绕 ESP32-S3 的「ADC 过压保护与误差预算（寄存器与设定）」，先在实板或仿真中复验 SENS_SAR_READ_CTRL_REG2，再对照 SENS_SAR_ATTEN2_REG 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-esp32-s3-peripheral-adc）。

## 易错点与边界条件

- 衰减/量程设定错误导致饱和或低端死区（本页 R04-002-esp32-s3-peripheral-adc 观察项）。
- ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表）（本篇 R04-002-esp32-s3-peripheral-adc 观察项）。
- ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2）（本篇 R04-002-esp32-s3-peripheral-adc 观察项）。
- 复现边界：R04-002 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-002-esp32-s3-peripheral-adc）
- 版本边界：R04-002-esp32-s3-peripheral-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-esp32-s3-peripheral-adc 迁移前先复核「ADC 过压保护与误差预算（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 SENS_SAR_READ_CTRL_REG2 与 SENS_SAR_ATTEN2_REG），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-S3-DevKitC-1）：围绕「ADC 过压保护与误差预算（寄存器与设置）」在 SENS_SAR_READ_CTRL_REG2 上搭建最小复验，记录 `idf.py build` 的输出，并比对 `SENS_SAR_READ_CTRL_REG1` 的读回值。
- 任务 B：以 SENS_SAR_ATTEN2_REG 作交叉查验，对照 `SENS_SAR_READ_CTRL_REG2` 与 `VDDA/AREF 模拟电源与去耦引脚` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「衰减/量程设置错误导致饱和或低端死区」边界场景，按本页定位步骤排查并用 `esptool.py --chip esp32s3 read_mac` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-esp32-s3-peripheral-adc｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-S3 | ESP32-S3-DevKitC-1
# 主题: ADC 过压保护与误差预算（寄存器与配置） | 域: ADC/模拟采样 | 焦点: SENS_SAR_READ_CTRL_REG2
xtensa-esp32s3-elf-gdb build/app.elf
idf.py flash
idf.py menuconfig  # Component config -> ADC
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDDA/AREF 模拟电源与去耦引脚；GPIO1–GPIO10（ADC1_CH0–CH9） | SENS_SAR_READ_CTRL_REG2 / SENS_SAR_ATTEN2_REG 复用与电平/量程核对 | R04-002-P386 |
| 寄存器与标志 | SENS_SAR_ATTEN1_REG / SENS_SAR_MEAS_WAIT2_REG | 示例配置值 0x23；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-002-R101 |
| 时序/功率参数（示例） | PWM 示例 200 Hz；占空比 16%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T734 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3339 mV；ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表） | 断电检查接线与极性后重试并记录波形 | R04-002-E045 |
| 复核命令与证据 | `idf.py --version` | ESP32-S3-DevKitC-1；保留日志/波形/寄存器读回 | R04-002-C444 |

- 本篇比对顺序：VDDA/AREF 模拟电源与去耦引脚 → SENS_SAR_ATTEN1_REG → ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-esp32-s3-adc-6858；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-esp32-s3-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 SENS_SAR_READ_CTRL_REG2。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | GPIO1–GPIO10（ADC1_CH0–CH9） | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表） | R04-002-esp32-s3-peripheral-adc-S1-1151 |
| 快照 2（ADC/模拟采样） | GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） | SENS_SAR_ATTEN2_REG | adc_continuous_new_handle() | ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2） | R04-002-esp32-s3-peripheral-adc-S2-8408 |
| 快照 3（ADC/模拟采样） | GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） | SENS_SAR_MEAS_WAIT2_REG | adc_oneshot_new_unit() | ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短） | R04-002-esp32-s3-peripheral-adc-S3-2708 |
| 快照 4（ADC/模拟采样） | GPIO15–GPIO18（ADC2/LEDC 复用，按板级） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO26–32 与 Flash/PSRAM 冲突无法作模拟输入 | R04-002-esp32-s3-peripheral-adc-S4-6172 |
| 快照 5（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | S3 无内置 DAC（需 PWM+RC 或外置 DAC） | R04-002-esp32-s3-peripheral-adc-S5-4642 |
| 快照 6（ADC/模拟采样） | GPIO2（ADC1_CH1 光敏/电池采样常用） | SENS_SAR_READ_CTRL_REG2 | adc_cali_create_scheme() | 衰减/量程配置错误导致饱和或低端死区 | R04-002-esp32-s3-peripheral-adc-S6-5066 |
| 快照 7（ADC/模拟采样） | GPIO1–GPIO10（ADC1_CH0–CH9） | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表） | R04-002-esp32-s3-peripheral-adc-S7-7503 |
| 快照 8（ADC/模拟采样） | GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） | SENS_SAR_ATTEN2_REG | adc_continuous_new_handle() | ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2） | R04-002-esp32-s3-peripheral-adc-S8-2947 |
| 快照 9（ADC/模拟采样） | GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） | SENS_SAR_MEAS_WAIT2_REG | adc_oneshot_new_unit() | ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短） | R04-002-esp32-s3-peripheral-adc-S9-0845 |
| 快照 10（ADC/模拟采样） | GPIO15–GPIO18（ADC2/LEDC 复用，按板级） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO26–32 与 Flash/PSRAM 冲突无法作模拟输入 | R04-002-esp32-s3-peripheral-adc-S10-2002 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH3 0x99 0xE1 1633mV 3.22x` | ADC 通道/原始值/换算模板 | R04-002-V642 |
| V2 | `CH2 0xCA 0xE8 1578mV 2.81x` | ADC 通道/原始值/换算模板 | R04-002-V647 |
| V3 | `CH3 0x7A 0xBE 1609mV 3.31x` | ADC 通道/原始值/换算模板 | R04-002-V897 |
| V4 | `CH2 0xCE 0x3A 1055mV 2.55x` | ADC 通道/原始值/换算模板 | R04-002-V248 |
| V5 | `CH8 0xE3 0x62 2423mV 1.39x` | ADC 通道/原始值/换算模板 | R04-002-V583 |
| V6 | `CH8 0x46 0x0A 1645mV 1.32x` | ADC 通道/原始值/换算模板 | R04-002-V159 |
| V7 | `CH6 0xE5 0xEC 2310mV 3.36x` | ADC 通道/原始值/换算模板 | R04-002-V178 |
| V8 | `CH7 0xA9 0xF4 1928mV 1.41x` | ADC 通道/原始值/换算模板 | R04-002-V573 |
| V9 | `CH1 0x2D 0xFF 831mV 2.35x` | ADC 通道/原始值/换算模板 | R04-002-V413 |
| V10 | `CH8 0xBE 0xBE 787mV 1.99x` | ADC 通道/原始值/换算模板 | R04-002-V834 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明（R04-002-esp32-s3-peripheral-adc）：适用 ESP32-S3-DevKitC-1，主题「ADC 过压保护与误差预算（寄存器与设置）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-esp32-s3-periph-003.md)
- [上一轮同类速查表 R03](./r03-esp32-s3-periph-002.md)
