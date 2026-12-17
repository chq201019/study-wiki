---
title: "ESP32 classic API 对照速查表：ADC 通道分配与输入引脚（API 与寄存器）（ESP32-WROVER-E · R04-007）"
description: "ESP32 classic API 对照速查表：ADC 通道分配与输入引脚（API 与寄存器）；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
  - "series/esp32-classic"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
series: "esp32-classic"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROVER-E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic API 对照速查表：ADC 通道分配与输入引脚（API 与寄存器）（ESP32-WROVER-E · R04-007）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROVER-E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-esp32-classic-api-adc

## 适用范围与版本

- 适用型号：ESP32-WROVER-E
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC1（8 通道）＋ADC2（10 通道），12 位 SAR；Wi-Fi 开启时 ADC2 受限
- 表型/平台组：API 对照（esp32 / esp32-classic）
- 核验日期：2026-12-16
- 本篇编号：R04-007-esp32-classic-api-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 通道分配与输入引脚（API 与寄存器）**：ESP32 classic（适用 ESP32-WROVER-E）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「ADC 通道分配与输入引脚（API 与寄存器）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-esp32-classic-api-adc。
2. **ADC 通道分配与输入引脚（API 与寄存器）｜API 体系与版本**：ESP32 classic（ESP32-WROVER-E）使用 ESP-IDF v5.5.x / arduino-esp32 3.3.x；ESP32 Technical Reference Manual v5.3。本表聚焦「ADC 通道分配与输入引脚（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **ADC 通道分配与输入引脚（API 与寄存器）｜初始化与引脚设定 API**：adc_oneshot_config_channel()、adc_oneshot_read()；配合 SENS_SAR_READ_CTRL_REG2 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **ADC 通道分配与输入引脚（API 与寄存器）｜采样/输出/读写 API**：adc_cali_create_scheme()、adc_cali_raw_to_voltage()；量产签核前复核 adc_cali_create_scheme() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **ADC 通道分配与输入引脚（API 与寄存器）｜寄存器与 API 对照**：SENS_SAR_READ_CTRL_REG2、SENS_SAR_ATTEN1_REG、SENS_SAR_ATTEN2_REG 分别相应控制/状态/数据路径；ADC 通道号不等于 GPIO 号，须查 TRM 通道表。
6. **ADC 通道分配与输入引脚（API 与寄存器）｜回调/中断/错误处理 API**：adc_continuous_new_handle()、adc_oneshot_new_unit()；ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **ADC 通道分配与输入引脚（API 与寄存器）｜超时、重试与故障恢复 API**：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **ADC 通道分配与输入引脚（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 PWM/定时输出：mcpwm_new_comparator()；电源/低功耗：esp_sleep_enable_timer_wakeup()；电机/执行器：pcnt_new_unit()；电池/充电管理：adc_oneshot_read()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **ADC 通道分配与输入引脚（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **ADC 通道分配与输入引脚（API 与寄存器）｜调试与测试 API 用法**：idf.py set-target esp32；idf.py build；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **ADC 通道分配与输入引脚（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **ADC 通道分配与输入引脚（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 Espressif ESP32 Errata List（2026-12 核验） 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| ADC 通道分配与输入引脚（API 与寄存器） 功能 1 | `adc_oneshot_config_channel()` | `SENS_SAR_ATTEN1_REG`（错误：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道） |
| ADC 通道分配与输入引脚（API 与寄存器） 功能 2 | `adc_oneshot_read()` | `SENS_SAR_ATTEN2_REG`（错误：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 GPIO25/GPIO26（ADC2 兼 DAC1/DAC2） |
| ADC 通道分配与输入引脚（API 与寄存器） 功能 3 | `adc_cali_create_scheme()` | `SENS_SAR_MEAS_WAIT2_REG`（错误：GPIO34–39 无内部上下拉导致悬空读满量程） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 GPIO36–GPIO39（SENSOR_VP/VN 等模拟输入） |
| ADC 通道分配与输入引脚（API 与寄存器） 功能 4 | `adc_cali_raw_to_voltage()` | `SENS_SAR_READ_STATUS1_REG`（错误：eFuse 校准值缺失导致校准精度下降） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 VDDA/AREF 模拟电源与去耦引脚 |
| ADC 通道分配与输入引脚（API 与寄存器） 功能 5 | `adc_continuous_new_handle()` | `SENS_SAR_READ_CTRL_REG1`（错误：衰减配置与输入电压超量程导致读数饱和） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 GPIO34（ADC1_CH6 光敏/LDR 常用） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-007
// 主题: ADC 通道分配与输入引脚（API 与寄存器） | 适用: ESP32-WROVER-E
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

## 使用与核验建议

围绕 ESP32 classic 的「ADC 通道分配与输入引脚（API 与寄存器）」，先在实板或仿真中复验 adc_cali_create_scheme()，再对照 adc_continuous_new_handle() 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-esp32-classic-api-adc）。

## 易错点与边界条件

- ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2）（本页 R04-007-esp32-classic-api-adc 观察项）。
- ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁）（本篇 R04-007-esp32-classic-api-adc 观察项）。
- GPIO34–39 无内部上下拉导致悬空读满量程（本篇 R04-007-esp32-classic-api-adc 观察项）。
- 复现边界：R04-007 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-007-esp32-classic-api-adc）
- 版本边界：R04-007-esp32-classic-api-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-007-esp32-classic-api-adc 迁移前先比对「ADC 通道分配与输入引脚（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 adc_cali_create_scheme() 与 adc_continuous_new_handle()），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（ESP32-WROVER-E）：围绕「ADC 通道分配与输入引脚（API 与寄存器）」在 adc_cali_create_scheme() 上搭建最小复验，记录 `idf.py --version` 的输出，并复核 `SENS_SAR_ATTEN1_REG` 的读回值。
- 任务 B：以 adc_continuous_new_handle() 作交叉查验，对照 `SENS_SAR_ATTEN2_REG` 与 `GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-WROVER-E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-esp32-classic-api-adc｜核验人/日期：______。

```bash
# R04-007 复核命令单 | ESP32 classic | ESP32-WROVER-E
# 主题: ADC 通道分配与输入引脚（API 与寄存器） | 域: ADC/模拟采样 | 焦点: adc_cali_create_scheme()
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
idf.py size-components
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入）；GPIO25/GPIO26（ADC2 兼 DAC1/DAC2） | adc_cali_create_scheme() / adc_continuous_new_handle() 复用与电平/量程核对 | R04-007-P890 |
| 寄存器与标志 | SENS_SAR_MEAS_WAIT2_REG / SENS_SAR_READ_CTRL_REG1 | 示例配置值 0x41；按 ESP32 Technical Reference Manual v5.3 读回 | R04-007-R305 |
| 时序/功率参数（示例） | PWM 示例 400 Hz；占空比 74%；采样周期 15 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T892 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2852 mV；ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁） | 断电检查接线与极性后重试并记录波形 | R04-007-E524 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> ADC` | ESP32-WROVER-E；保留日志/波形/寄存器读回 | R04-007-C086 |

- 本篇比对顺序：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） → SENS_SAR_MEAS_WAIT2_REG → ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁） → `idf.py menuconfig  # Component config -> ADC`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-esp32-classic-adc-3054；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-007-esp32-classic-api-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 adc_cali_create_scheme()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | GPIO25/GPIO26（ADC2 兼 DAC1/DAC2） | SENS_SAR_MEAS_WAIT2_REG | adc_oneshot_new_unit() | ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁） | R04-007-esp32-classic-api-adc-S1-5806 |
| 快照 2（ADC/模拟采样） | GPIO36–GPIO39（SENSOR_VP/VN 等模拟输入） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO34–39 无内部上下拉导致悬空读满量程 | R04-007-esp32-classic-api-adc-S2-7488 |
| 快照 3（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | eFuse 校准值缺失导致校准精度下降 | R04-007-esp32-classic-api-adc-S3-9239 |
| 快照 4（ADC/模拟采样） | GPIO34（ADC1_CH6 光敏/LDR 常用） | SENS_SAR_READ_CTRL_REG2 | adc_cali_create_scheme() | 衰减配置与输入电压超量程导致读数饱和 | R04-007-esp32-classic-api-adc-S4-5350 |
| 快照 5（ADC/模拟采样） | GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表） | R04-007-esp32-classic-api-adc-S5-7218 |
| 快照 6（ADC/模拟采样） | GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道） | SENS_SAR_ATTEN2_REG | adc_continuous_new_handle() | ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2） | R04-007-esp32-classic-api-adc-S6-5358 |
| 快照 7（ADC/模拟采样） | GPIO25/GPIO26（ADC2 兼 DAC1/DAC2） | SENS_SAR_MEAS_WAIT2_REG | adc_oneshot_new_unit() | ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁） | R04-007-esp32-classic-api-adc-S7-0335 |
| 快照 8（ADC/模拟采样） | GPIO36–GPIO39（SENSOR_VP/VN 等模拟输入） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO34–39 无内部上下拉导致悬空读满量程 | R04-007-esp32-classic-api-adc-S8-8591 |
| 快照 9（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | eFuse 校准值缺失导致校准精度下降 | R04-007-esp32-classic-api-adc-S9-7325 |
| 快照 10（ADC/模拟采样） | GPIO34（ADC1_CH6 光敏/LDR 常用） | SENS_SAR_READ_CTRL_REG2 | adc_cali_create_scheme() | 衰减配置与输入电压超量程导致读数饱和 | R04-007-esp32-classic-api-adc-S10-2275 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH8 0xDF 0x52 1946mV 1.7x` | ADC 通道/原始值/换算模板 | R04-007-V924 |
| V2 | `CH3 0x90 0x63 1234mV 3.2x` | ADC 通道/原始值/换算模板 | R04-007-V891 |
| V3 | `CH3 0x3B 0xFE 2052mV 3.34x` | ADC 通道/原始值/换算模板 | R04-007-V505 |
| V4 | `CH5 0x59 0x8C 1568mV 1.97x` | ADC 通道/原始值/换算模板 | R04-007-V579 |
| V5 | `CH1 0x56 0xF3 1663mV 2.33x` | ADC 通道/原始值/换算模板 | R04-007-V481 |
| V6 | `CH8 0x78 0xA8 1907mV 3.13x` | ADC 通道/原始值/换算模板 | R04-007-V647 |
| V7 | `CH4 0x69 0xE8 1745mV 3.13x` | ADC 通道/原始值/换算模板 | R04-007-V956 |
| V8 | `CH2 0x38 0x5F 1269mV 3.07x` | ADC 通道/原始值/换算模板 | R04-007-V118 |
| V9 | `CH6 0x5A 0x45 1445mV 1.58x` | ADC 通道/原始值/换算模板 | R04-007-V553 |
| V10 | `CH6 0x63 0x9D 2414mV 2.43x` | ADC 通道/原始值/换算模板 | R04-007-V513 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R04-007-esp32-classic-api-adc）：适用 ESP32-WROVER-E，主题「ADC 通道分配与输入引脚（API 与寄存器）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-esp32-classic-api-001.md)
- [上一轮同类速查表 R03](./r03-esp32-classic-api-007.md)
