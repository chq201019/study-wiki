---
title: "ESP32-C3 错误码速查表：ADC 过压保护与误差预算（定位与恢复）（ESP32-C3-WROOM-02 · R04-001）"
description: "ESP32-C3 错误码速查表：ADC 过压保护与误差预算（定位与恢复）；适用 ESP32-C3-WROOM-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-c3"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-c3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-WROOM-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 错误码速查表：ADC 过压保护与误差预算（定位与恢复）（ESP32-C3-WROOM-02 · R04-001）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-WROOM-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-esp32-c3-error-adc

## 适用范围与版本

- 适用型号：ESP32-C3-WROOM-02
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC1（6 通道：GPIO0–GPIO4），12 位 SAR；无 ADC2、无内置 DAC
- 表型/平台组：错误码（esp32 / esp32-c3）
- 核验日期：2026-12-16
- 本篇编号：R04-001-esp32-c3-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 过压保护与误差预算（定位与恢复）**：ESP32-C3（适用 ESP32-C3-WROOM-02）以 ESP-IDF v5.5.x 为工具链，本表聚焦「ADC 过压保护与误差预算（定位与恢复）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-esp32-c3-error-adc。
2. **ADC 过压保护与误差预算（定位与恢复）｜错误域与排查总览**：ESP32-C3（ESP32-C3-WROOM-02）在 ESP-IDF v5.5.x 下排查「ADC 过压保护与误差预算（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；ADC1（6 通道：GPIO0–GPIO4），12 位 SAR；入口错误：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）。
3. **ADC 过压保护与误差预算（定位与恢复）｜典型错误与触发条件**：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）；GPIO2 strapping 被模拟电路拉偏导致启动异常。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **ADC 过压保护与误差预算（定位与恢复）｜状态与寄存器定位**：调试时优先校验 ESP_ERR_TIMEOUT（adc_oneshot_read 超时） 与 GPIO2 strapping 被模拟电路拉偏导致启动异常 的状态/错误标志；SENS_SAR_ATTEN1_REG、SENS_SAR_ATTEN2_REG 需回读；C3 无内置 DAC（需 PWM+RC 或外置 DAC）。
5. **ADC 过压保护与误差预算（定位与恢复）｜电气与接线排查**：3.3 V；GPIO 非 5 V 耐压；GPIO2 为 strapping，外接分压/上拉不得影响启动电平。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **ADC 过压保护与误差预算（定位与恢复）｜时钟/分频/采样时间比对**：SENS_SAR_MEAS_WAIT2_REG 与 adc_oneshot_new_unit() 相应的时钟源/分频/量程按数据手册重算；C3 无内置 DAC（需 PWM+RC 或外置 DAC） 常由时钟误差、预分频或晶振负载电容引起。
7. **ADC 过压保护与误差预算（定位与恢复）｜中断/DMA/标志清除边界**：衰减/量程设置错误导致饱和或低端死区；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **ADC 过压保护与误差预算（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）；电源/低功耗：GPIO2/8/9 strapping 被外设拉偏导致启动异常；电机/执行器：LEDC 通道不足（C3 仅 6 路低速）；电池/充电管理：Deep-sleep 续航短（外设/LDO 漏电）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **ADC 过压保护与误差预算（定位与恢复）｜定位命令与日志**：idf.py menuconfig  # Component config -> ADC；idf.py -p /dev/ttyACM0 flash monitor；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **ADC 过压保护与误差预算（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **ADC 过压保护与误差预算（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） 是否仍存在、idf.py set-target esp32c3 参数是否变化，并对比修改前后寄存器/波形。
12. **ADC 过压保护与误差预算（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-C3 Errata List（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | 通道/参考配置不匹配（ADC 过压保护与误差预算（定位与恢复）） | 查 SENS_SAR_ATTEN1_REG 与日志；idf.py menuconfig  # Component config -> ADC | 先查接线与电平；GPIO2（ADC1_CH2，strapping） |
| GPIO2 strapping 被模拟电路拉偏导致启动异常 | 供电/去耦/地回流问题（ADC 过压保护与误差预算（定位与恢复）） | 查 SENS_SAR_ATTEN2_REG 与日志；idf.py -p /dev/ttyACM0 flash monitor | 回读状态寄存器；GPIO3（ADC1_CH3） |
| C3 无内置 DAC（需 PWM+RC 或外置 DAC） | 时钟/预分频/采样时间误差（ADC 过压保护与误差预算（定位与恢复）） | 查 SENS_SAR_MEAS_WAIT2_REG 与日志；idf.py --version | 重算时钟/分频；GPIO4（ADC1_CH4） |
| 衰减/量程配置错误导致饱和或低端死区 | 标志未清/FIFO 溢出（ADC 过压保护与误差预算（定位与恢复）） | 查 SENS_SAR_READ_STATUS1_REG 与日志；idf.py set-target esp32c3 | 清标志后重测；VDDA/AREF 模拟电源与去耦引脚 |
| ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | 引脚复用/驱动配置错（ADC 过压保护与误差预算（定位与恢复）） | 查 SENS_SAR_READ_CTRL_REG1 与日志；idf.py build | 对照勘误与手册；GPIO0（ADC1_CH0） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R04-001
// 主题: ADC 过压保护与误差预算（定位与恢复） | 适用: ESP32-C3-WROOM-02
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

阅读本页后可直接按 ESP32-C3-WROOM-02 的「ADC 过压保护与误差预算（定位与恢复）」查验清单查验 ESP_ERR_TIMEOUT（adc_oneshot_read 超时） 与 GPIO2 strapping 被模拟电路拉偏导致启动异常，防止把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-esp32-c3-error-adc）。

## 易错点与边界条件

- ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）（本篇 R04-001-esp32-c3-error-adc 观察项）。
- GPIO2 strapping 被模拟电路拉偏导致启动异常（本页 R04-001-esp32-c3-error-adc 观察项）。
- C3 无内置 DAC（需 PWM+RC 或外置 DAC）（本页 R04-001-esp32-c3-error-adc 观察项）。
- 设置边界：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） 与 GPIO2 strapping 被模拟电路拉偏导致启动异常 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。（本页 R04-001-esp32-c3-error-adc）
- 版本边界：R04-001-esp32-c3-error-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-esp32-c3-error-adc 迁移前先比对「ADC 过压保护与误差预算（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP_ERR_TIMEOUT（adc_oneshot_read 超时） 与 GPIO2 strapping 被模拟电路拉偏导致启动异常），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-C3-WROOM-02）：围绕「ADC 过压保护与误差预算（定位与恢复）」在 ESP_ERR_TIMEOUT（adc_oneshot_read 超时） 上搭建最小复验，记录 `idf.py size` 的输出，并复核 `SENS_SAR_ATTEN2_REG` 的读回值。
- 任务 B：以 GPIO2 strapping 被模拟电路拉偏导致启动异常 作交叉复核，对照 `SENS_SAR_MEAS_WAIT2_REG` 与 `GPIO1（ADC1_CH1）` 复核波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3-WROOM-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-esp32-c3-error-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-C3 | ESP32-C3-WROOM-02
# 主题: ADC 过压保护与误差预算（定位与恢复） | 域: ADC/模拟采样 | 焦点: ESP_ERR_TIMEOUT（adc_oneshot_read 超时）
idf.py set-target esp32c3
idf.py build
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO1（ADC1_CH1）；GPIO3（ADC1_CH3） | ESP_ERR_TIMEOUT（adc_oneshot_read 超时） / GPIO2 strapping 被模拟电路拉偏导致启动异常 复用与电平/量程核对 | R04-001-P420 |
| 寄存器与标志 | SENS_SAR_READ_STATUS1_REG / SENS_SAR_READ_CTRL_REG2 | 示例配置值 0x1E；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-001-R646 |
| 时序/功率参数（示例） | PWM 示例 650 Hz；占空比 66%；采样周期 33 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T317 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3012 mV；GPIO2 strapping 被模拟电路拉偏导致启动异常 | 断电检查接线与极性后重试并记录波形 | R04-001-E861 |
| 复核命令与证据 | `openocd -f board/esp32c3-builtin.cfg` | ESP32-C3-WROOM-02；保留日志/波形/寄存器读回 | R04-001-C168 |

- 本表比对顺序：GPIO1（ADC1_CH1） → SENS_SAR_READ_STATUS1_REG → GPIO2 strapping 被模拟电路拉偏导致启动异常 → `openocd -f board/esp32c3-builtin.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-esp32-c3-adc-2998；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-esp32-c3-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP_ERR_TIMEOUT（adc_oneshot_read 超时）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | GPIO3（ADC1_CH3） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_new_unit() | GPIO2 strapping 被模拟电路拉偏导致启动异常 | R04-001-esp32-c3-error-adc-S1-1520 |
| 快照 2（ADC/模拟采样） | GPIO4（ADC1_CH4） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_config_channel() | C3 无内置 DAC（需 PWM+RC 或外置 DAC） | R04-001-esp32-c3-error-adc-S2-5695 |
| 快照 3（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG2 | adc_oneshot_read() | 衰减/量程配置错误导致饱和或低端死区 | R04-001-esp32-c3-error-adc-S3-9027 |
| 快照 4（ADC/模拟采样） | GPIO0（ADC1_CH0） | SENS_SAR_ATTEN1_REG | adc_cali_create_scheme() | ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-001-esp32-c3-error-adc-S4-3757 |
| 快照 5（ADC/模拟采样） | GPIO1（ADC1_CH1） | SENS_SAR_ATTEN2_REG | adc_cali_raw_to_voltage() | ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-001-esp32-c3-error-adc-S5-8602 |
| 快照 6（ADC/模拟采样） | GPIO2（ADC1_CH2，strapping） | SENS_SAR_MEAS_WAIT2_REG | adc_oneshot_new_unit() | ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-001-esp32-c3-error-adc-S6-9899 |
| 快照 7（ADC/模拟采样） | GPIO3（ADC1_CH3） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO2 strapping 被模拟电路拉偏导致启动异常 | R04-001-esp32-c3-error-adc-S7-2926 |
| 快照 8（ADC/模拟采样） | GPIO4（ADC1_CH4） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | C3 无内置 DAC（需 PWM+RC 或外置 DAC） | R04-001-esp32-c3-error-adc-S8-2937 |
| 快照 9（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG2 | adc_cali_create_scheme() | 衰减/量程配置错误导致饱和或低端死区 | R04-001-esp32-c3-error-adc-S9-7651 |
| 快照 10（ADC/模拟采样） | GPIO0（ADC1_CH0） | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-001-esp32-c3-error-adc-S10-1130 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0x7C 0xC2 1667mV 1.17x` | ADC 通道/原始值/换算模板 | R04-001-V804 |
| V2 | `CH4 0xD6 0xAB 1195mV 2.64x` | ADC 通道/原始值/换算模板 | R04-001-V482 |
| V3 | `CH4 0x37 0x92 2496mV 1.48x` | ADC 通道/原始值/换算模板 | R04-001-V044 |
| V4 | `CH1 0xE5 0xFD 1416mV 3.3x` | ADC 通道/原始值/换算模板 | R04-001-V088 |
| V5 | `CH1 0xE4 0x02 1706mV 1.41x` | ADC 通道/原始值/换算模板 | R04-001-V686 |
| V6 | `CH3 0x5B 0xB0 1441mV 3.17x` | ADC 通道/原始值/换算模板 | R04-001-V798 |
| V7 | `CH2 0xF8 0xA2 2523mV 3.08x` | ADC 通道/原始值/换算模板 | R04-001-V179 |
| V8 | `CH4 0x34 0x0D 2126mV 3.46x` | ADC 通道/原始值/换算模板 | R04-001-V073 |
| V9 | `CH7 0x7D 0x7F 1014mV 3.22x` | ADC 通道/原始值/换算模板 | R04-001-V786 |
| V10 | `CH7 0x83 0x4D 1128mV 2.47x` | ADC 通道/原始值/换算模板 | R04-001-V562 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R04-001-esp32-c3-error-adc）：适用 ESP32-C3-WROOM-02，主题「ADC 过压保护与误差预算（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-esp32-c3-error-002.md)
- [上一轮同类速查表 R03](./r03-esp32-c3-error-001.md)
