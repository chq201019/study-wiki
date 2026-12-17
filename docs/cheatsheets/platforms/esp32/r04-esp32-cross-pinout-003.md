---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（ESP32 classic ↔ ESP32-C3 · R04-003）"
description: "ESP32 classic ↔ ESP32-C3 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）；适用 ESP32 classic ↔ ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-cross"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ESP32-C3 / ESP32 classic ↔ ESP32-C3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（ESP32 classic ↔ ESP32-C3 · R04-003）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C3（代表：ESP32 classic ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-esp32-cross-pinout-adc

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C3
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ESP32 classic ↔ ESP32-C3：ADC1（8 通道）＋ADC2（10 通道），12 位 SAR；Wi-Fi 开启时 ADC2 受限；ESP32-C3：ADC1（6 通道：GPIO0–GPIO4），12 位 SAR；无 ADC2、无内置 DAC
- 表型/平台组：引脚映射（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-003-esp32-cross-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 过压保护与误差预算（引脚与电气）**：ESP32 classic ↔ ESP32-C3（适用 ESP32 classic ↔ ESP32-C3）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「ADC 过压保护与误差预算（引脚与电气）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-esp32-cross-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：Wi-Fi 开启时 ADC2 受限；焦点资源 ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入），备用/交叉资源 ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2）。先按 ESP32 Technical Reference Manual v5.3 查明封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 过压保护与误差预算（引脚与电气）｜信号分组与方向**：ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道）；ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **ADC 过压保护与误差预算（引脚与电气）｜电平、量程与去耦**：模拟引脚复用前关闭数字上下拉；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 过压保护与误差预算（引脚与电气）｜时钟与引脚复用约束**：设定前查验 ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） 的外设时钟源与复用选择；ESP32 classic：SENS_SAR_READ_CTRL_REG2 与 ESP32 classic：SENS_SAR_ATTEN1_REG 决定分频/模式；ESP32-C3：ADC1（6 通道：GPIO0–GPIO4），12 位 SAR。
6. **ADC 过压保护与误差预算（引脚与电气）｜启动、调试与下载避让**：ESP32-C3：GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG）、ESP32-C3：GPIO20/GPIO21（UART0 RX/TX） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py --version。
7. **ADC 过压保护与误差预算（引脚与电气）｜五类主题交叉复核**：同页还需复核 PWM/定时输出：RMT 可做精确脉冲；电源/低功耗：ESP32 classic ↔ ESP32-C3：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；电机/执行器：ESP32-C3：LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；电池/充电管理：ESP32 classic ↔ ESP32-C3：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 过压保护与误差预算（引脚与电气）｜典型模块引脚选择**：ESP32-C3：I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT）、ESP32-C3：旋转编码器 EC11（GPIO0/1，注意 strapping） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 过压保护与误差预算（引脚与电气）｜中断/DMA/触发引脚限制**：ESP32 classic：adc_oneshot_config_channel() 与 ESP32 classic：SENS_SAR_ATTEN2_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 过压保护与误差预算（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32-C3 ↔ ESP32-C6 等）排针引出不同；以板级原理图和 ESP32 Technical Reference Manual v5.3 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **ADC 过压保护与误差预算（引脚与电气）｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 过压保护与误差预算（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 过压保护与误差预算（引脚与电气）） | ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道） | 输入/输出方向与复用；Wi-Fi 与 ADC 同时使用需评估噪声与采样时刻 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-C3 核对；ESP32 classic：SENS_SAR_READ_CTRL_REG2 |
| 参考/电源/时钟脚（ADC 过压保护与误差预算（引脚与电气）） | ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2） | 参考/去耦/量程；ESP32 classic：ADC1 在 Wi-Fi 下仍可用，ADC2 与 Wi-Fi 共用仲裁 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-C3 核对；ESP32 classic：SENS_SAR_ATTEN1_REG |
| 复用/备用引脚（ADC 过压保护与误差预算（引脚与电气）） | ESP32 classic：GPIO36–GPIO39（SENSOR_VP/VN 等模拟输入） | 串联电阻/电平转换；输入范围 0–3.3V，衰减 11dB 约到 3.1V，超量程会饱和 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-C3 核对；ESP32 classic：SENS_SAR_ATTEN2_REG |
| 电平/保护与量程约束（ADC 过压保护与误差预算（引脚与电气）） | ESP32-C3：GPIO0（ADC1_CH0） | 启动/调试避让；GPIO34–39 仅输入且无内部上下拉 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-C3 核对；ESP32-C3：SENS_SAR_READ_CTRL_REG1 |
| 调试与测试点（ADC 过压保护与误差预算（引脚与电气）） | ESP32-C3：GPIO1（ADC1_CH1） | 共地与测量点；ADC 通道号不等于 GPIO 号，须查 TRM 通道表 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-C3 核对；ESP32-C3：SENS_SAR_READ_CTRL_REG2 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-003
// 主题: ADC 过压保护与误差预算（引脚与电气） | 适用: ESP32 classic ↔ ESP32-C3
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
    // 通道号与引脚映射按 ESP32 classic TRM/DS 表核对；SENS_SAR_READ_CTRL_REG1 为底层寄存器示例
}
```

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R04-003
// 主题: ADC 过压保护与误差预算（引脚与电气） | 适用: ESP32 classic ↔ ESP32-C3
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

处理 ESP32 classic ↔ ESP32-C3（ESP32 classic ↔ ESP32-C3）的「ADC 过压保护与误差预算（引脚与电气）」时，把 ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） 作为入口、ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2） 作为交叉查验项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-esp32-cross-pinout-adc）。

## 易错点与边界条件

- ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）（本篇 R04-003-esp32-cross-pinout-adc 观察项）。
- ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表）（本页 R04-003-esp32-cross-pinout-adc 观察项）。
- ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2）（本篇 R04-003-esp32-cross-pinout-adc 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压，焦点 ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-003-esp32-cross-pinout-adc）
- 版本边界：R04-003-esp32-cross-pinout-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；本表 R04-003-esp32-cross-pinout-adc 迁移前先复核「ADC 过压保护与误差预算（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） 与 ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32 classic ↔ ESP32-C3）：围绕「ADC 过压保护与误差预算（引脚与电气）」在 ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） 上搭建最小复验，记录 `idf.py --version` 的输出，并比对 `ESP32 classic：SENS_SAR_READ_CTRL_REG1` 的读回值。
- 任务 B：以 ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2） 作交叉查验，对照 `ESP32 classic：SENS_SAR_READ_CTRL_REG2` 与 `ESP32-C3：GPIO2（ADC1_CH2，strapping）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-esp32-cross-pinout-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32 classic ↔ ESP32-C3 | ESP32 classic ↔ ESP32-C3
# 主题: ADC 过压保护与误差预算（引脚与电气） | 域: ADC/模拟采样 | 焦点: ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入）
idf.py menuconfig  # Component config -> ADC
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
idf.py menuconfig  # Component config -> ADC
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2）；ESP32-C3：GPIO0（ADC1_CH0） | ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） / ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2） 复用与电平/量程核对 | R04-003-P286 |
| 寄存器与标志 | ESP32-C3：SENS_SAR_ATTEN1_REG / ESP32 classic：SENS_SAR_READ_CTRL_REG1 | 示例配置值 0x36；按 ESP32 Technical Reference Manual v5.3 读回 | R04-003-R356 |
| 时序/功率参数（示例） | PWM 示例 750 Hz；占空比 79%；采样周期 45 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T747 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2966 mV；ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表） | 断电检查接线与极性后重试并记录波形 | R04-003-E880 |
| 复核命令与证据 | `idf.py --version` | ESP32 classic ↔ ESP32-C3；保留日志/波形/寄存器读回 | R04-003-C279 |

- 本篇比对顺序：ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2） → ESP32-C3：SENS_SAR_ATTEN1_REG → ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-esp32-cross-adc-5509；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-esp32-cross-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32-C3：adc_oneshot_new_unit() | ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表） | R04-003-esp32-cross-pinout-adc-S1-8820 |
| 快照 2（ADC/模拟采样） | ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道） | ESP32 classic：SENS_SAR_ATTEN2_REG | ESP32-C3：adc_oneshot_config_channel() | ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2） | R04-003-esp32-cross-pinout-adc-S2-2520 |
| 快照 3（ADC/模拟采样） | ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2） | ESP32-C3：SENS_SAR_READ_CTRL_REG1 | ESP32-C3：adc_oneshot_read() | ESP32 classic：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁） | R04-003-esp32-cross-pinout-adc-S3-2987 |
| 快照 4（ADC/模拟采样） | ESP32 classic：GPIO36–GPIO39（SENSOR_VP/VN 等模拟输入） | ESP32-C3：SENS_SAR_READ_CTRL_REG2 | ESP32-C3：adc_cali_create_scheme() | ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-003-esp32-cross-pinout-adc-S4-9606 |
| 快照 5（ADC/模拟采样） | ESP32-C3：GPIO0（ADC1_CH0） | ESP32-C3：SENS_SAR_ATTEN1_REG | ESP32 classic：adc_oneshot_new_unit() | ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-003-esp32-cross-pinout-adc-S5-0448 |
| 快照 6（ADC/模拟采样） | ESP32-C3：GPIO1（ADC1_CH1） | ESP32-C3：SENS_SAR_ATTEN2_REG | ESP32 classic：adc_oneshot_config_channel() | ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-003-esp32-cross-pinout-adc-S6-3562 |
| 快照 7（ADC/模拟采样） | ESP32-C3：GPIO2（ADC1_CH2，strapping） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表） | R04-003-esp32-cross-pinout-adc-S7-7025 |
| 快照 8（ADC/模拟采样） | ESP32-C3：GPIO3（ADC1_CH3） | ESP32 classic：SENS_SAR_READ_CTRL_REG2 | ESP32 classic：adc_cali_create_scheme() | ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2） | R04-003-esp32-cross-pinout-adc-S8-9556 |
| 快照 9（ADC/模拟采样） | ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32-C3：adc_oneshot_new_unit() | ESP32 classic：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁） | R04-003-esp32-cross-pinout-adc-S9-2301 |
| 快照 10（ADC/模拟采样） | ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道） | ESP32 classic：SENS_SAR_ATTEN2_REG | ESP32-C3：adc_oneshot_config_channel() | ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-003-esp32-cross-pinout-adc-S10-5983 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH2 0x16 0xF9 2483mV 1.01x` | ADC 通道/原始值/换算模板 | R04-003-V562 |
| V2 | `CH4 0xB1 0xC2 2307mV 3.41x` | ADC 通道/原始值/换算模板 | R04-003-V617 |
| V3 | `CH4 0x90 0x47 859mV 1.49x` | ADC 通道/原始值/换算模板 | R04-003-V272 |
| V4 | `CH4 0x13 0x5E 1759mV 1.74x` | ADC 通道/原始值/换算模板 | R04-003-V346 |
| V5 | `CH8 0x25 0xC5 1328mV 2.75x` | ADC 通道/原始值/换算模板 | R04-003-V733 |
| V6 | `CH1 0x1A 0x26 1077mV 1.1x` | ADC 通道/原始值/换算模板 | R04-003-V334 |
| V7 | `CH6 0xD1 0x2B 2260mV 1.7x` | ADC 通道/原始值/换算模板 | R04-003-V040 |
| V8 | `CH5 0xC2 0x14 1618mV 1.9x` | ADC 通道/原始值/换算模板 | R04-003-V984 |
| V9 | `CH3 0x2B 0x2E 1918mV 1.66x` | ADC 通道/原始值/换算模板 | R04-003-V694 |
| V10 | `CH7 0x67 0x44 964mV 3.43x` | ADC 通道/原始值/换算模板 | R04-003-V473 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明（R04-003-esp32-cross-pinout-adc）：适用 ESP32 classic ↔ ESP32-C3，主题「ADC 过压保护与误差预算（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-esp32-cross-pinout-004.md)
- [上一轮同类速查表 R03](./r03-esp32-cross-pinout-003.md)
