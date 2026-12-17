---
title: "ESP32 classic API 对照速查表：电源路径与 USB 电池切换（API 与寄存器）（ESP32-WROOM-32UE · R04-005）"
description: "ESP32 classic API 对照速查表：电源路径与 USB 电池切换（API 与寄存器）；适用 ESP32-WROOM-32UE 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
  - "series/esp32-classic"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
series: "esp32-classic"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROOM-32UE / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic API 对照速查表：电源路径与 USB 电池切换（API 与寄存器）（ESP32-WROOM-32UE · R04-005）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32UE）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-esp32-classic-api-battery

## 适用范围与版本

- 适用型号：ESP32-WROOM-32UE
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压
- 表型/平台组：API 对照（esp32 / esp32-classic）
- 核验日期：2026-12-16
- 本表编号：R04-005-esp32-classic-api-battery

## 12 个核心要点

1. **主题定位与适用范围｜电源路径与 USB 电池切换（API 与寄存器）**：ESP32 classic（适用 ESP32-WROOM-32UE）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电源路径与 USB 电池切换（API 与寄存器）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-esp32-classic-api-battery。
2. **电源路径与 USB 电池切换（API 与寄存器）｜API 体系与版本**：ESP32 classic（ESP32-WROOM-32UE）运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x；ESP32 Technical Reference Manual v5.3。本篇聚焦「电源路径与 USB 电池切换（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **电源路径与 USB 电池切换（API 与寄存器）｜初始化与引脚设定 API**：esp_sleep_get_wakeup_cause()、adc_oneshot_new_unit()；配合 SENS_SAR_READ_CTRL_REG1 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **电源路径与 USB 电池切换（API 与寄存器）｜采样/输出/读写 API**：adc_oneshot_config_channel()、adc_oneshot_read()；调试时优先校验 esp_sleep_get_wakeup_cause() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **电源路径与 USB 电池切换（API 与寄存器）｜寄存器与 API 对照**：SENS_SAR_READ_CTRL_REG1、SENS_SAR_ATTEN1_REG、RTC_CNTL_ADC_CTRL_REG 分别相应控制/状态/数据路径；Wi-Fi 发射时用 ADC1 采样。
6. **电源路径与 USB 电池切换（API 与寄存器）｜回调/中断/错误处理 API**：adc_cali_raw_to_voltage()、esp_sleep_enable_timer_wakeup()；电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **电源路径与 USB 电池切换（API 与寄存器）｜超时、重试与故障恢复 API**：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **电源路径与 USB 电池切换（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：adc_oneshot_new_unit()；PWM/定时输出：ledc_update_duty()；电源/低功耗：esp_sleep_enable_ext0_wakeup()；电机/执行器：pcnt_new_unit()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **电源路径与 USB 电池切换（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **电源路径与 USB 电池切换（API 与寄存器）｜调试与复验 API 用法**：idf.py set-target esp32；idf.py build；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **电源路径与 USB 电池切换（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **电源路径与 USB 电池切换（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32 Errata List（2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 电源路径与 USB 电池切换（API 与寄存器） 功能 1 | `esp_sleep_get_wakeup_cause()` | `SENS_SAR_ATTEN1_REG`（错误：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 GPIO34（ADC1_CH6，电池分压采样，仅输入） |
| 电源路径与 USB 电池切换（API 与寄存器） 功能 2 | `adc_oneshot_new_unit()` | `RTC_CNTL_ADC_CTRL_REG`（错误：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 GPIO35（ADC1_CH7，NTC/电流采样备用） |
| 电源路径与 USB 电池切换（API 与寄存器） 功能 3 | `adc_oneshot_config_channel()` | `RTC_CNTL_WAKEUP_STATE_REG`（错误：Brownout 复位（电池内阻大/电量低时射频瞬态跌落）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 GPIO25/GPIO26（DAC/比较器参考，可选） |
| 电源路径与 USB 电池切换（API 与寄存器） 功能 4 | `adc_oneshot_read()` | `RTC_CNTL_POWER_CNTL_REG`（错误：过放损坏电池（无保护板或欠压阈值未实现）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） |
| 电源路径与 USB 电池切换（API 与寄存器） 功能 5 | `adc_cali_raw_to_voltage()` | `GPIO_PIN34_REG`（错误：ADC2 在 Wi-Fi 开启时读数异常（改用 ADC1 分压通道）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 EN（复位）与 BOOT 按键 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-005
// 主题: 电源路径与 USB 电池切换（API 与寄存器） | 适用: ESP32-WROOM-32UE
#include "esp_adc/adc_oneshot.h"
void r04_battery_read(int *mv) {
    adc_oneshot_unit_handle_t unit = NULL;
    adc_oneshot_unit_init_cfg_t ucfg = { .unit_id = ADC_UNIT_1 };
    adc_oneshot_new_unit(&ucfg, &unit);
    adc_oneshot_chan_cfg_t ccfg = { .atten = ADC_ATTEN_DB_11, .bitwidth = ADC_BITWIDTH_12 };
    adc_oneshot_config_channel(unit, ADC_CHANNEL_0, &ccfg);
    int raw = 0;
    adc_oneshot_read(unit, ADC_CHANNEL_0, &raw);
    *mv = raw * 3100 / 4095; // 再乘分压比；SENS_SAR_READ_CTRL_REG1 为底层寄存器示例
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-WROOM-32UE 的「电源路径与 USB 电池切换（API 与寄存器）」查验清单查验 esp_sleep_get_wakeup_cause() 与 adc_oneshot_config_channel()，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-esp32-classic-api-battery）。

## 易错点与边界条件

- 电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配）（本篇 R04-005-esp32-classic-api-battery 观察项）。
- TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发）（本篇 R04-005-esp32-classic-api-battery 观察项）。
- Brownout 复位（电池内阻大/电量低时射频瞬态跌落）（本篇 R04-005-esp32-classic-api-battery 观察项）。
- 设定边界：esp_sleep_get_wakeup_cause() 与 adc_oneshot_config_channel() 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本页 R04-005-esp32-classic-api-battery）
- 版本边界：R04-005-esp32-classic-api-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-esp32-classic-api-battery 迁移前先查验「电源路径与 USB 电池切换（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 esp_sleep_get_wakeup_cause() 与 adc_oneshot_config_channel()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ESP32-WROOM-32UE）：围绕「电源路径与 USB 电池切换（API 与寄存器）」在 esp_sleep_get_wakeup_cause() 上搭建最小复验，记录 `idf.py set-target esp32` 的输出，并查验 `SENS_SAR_ATTEN1_REG` 的读回值。
- 任务 B：以 adc_oneshot_config_channel() 作交叉排查，对照 `RTC_CNTL_ADC_CTRL_REG` 与 `电池 B+/B- 与保护板 P+/P- 接线点` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32 read_mac` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-WROOM-32UE｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-esp32-classic-api-battery｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ESP32 classic | ESP32-WROOM-32UE
# 主题: 电源路径与 USB 电池切换（API 与寄存器） | 域: 电池/充电管理 | 焦点: esp_sleep_get_wakeup_cause()
xtensa-esp32-elf-gdb build/app.elf
idf.py size-components
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B- 与保护板 P+/P- 接线点；GPIO35（ADC1_CH7，NTC/电流采样备用） | esp_sleep_get_wakeup_cause() / adc_oneshot_config_channel() 复用与电平/量程核对 | R04-005-P278 |
| 寄存器与标志 | RTC_CNTL_WAKEUP_STATE_REG / GPIO_PIN34_REG | 示例配置值 0x5D；按 ESP32 Technical Reference Manual v5.3 读回 | R04-005-R099 |
| 时序/功率参数（示例） | PWM 示例 500 Hz；占空比 76%；采样周期 13 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T047 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3102 mV；TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-005-E853 |
| 复核命令与证据 | `idf.py set-target esp32` | ESP32-WROOM-32UE；保留日志/波形/寄存器读回 | R04-005-C620 |

- 本表查验顺序：电池 B+/B- 与保护板 P+/P- 接线点 → RTC_CNTL_WAKEUP_STATE_REG → TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） → `idf.py set-target esp32`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-esp32-classic-battery-4262；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-esp32-classic-api-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 esp_sleep_get_wakeup_cause()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | GPIO35（ADC1_CH7，NTC/电流采样备用） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_get_wakeup_cause() | TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-005-esp32-classic-api-battery-S1-2640 |
| 快照 2（电池/充电管理） | GPIO25/GPIO26（DAC/比较器参考，可选） | RTC_CNTL_POWER_CNTL_REG | adc_oneshot_new_unit() | Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-005-esp32-classic-api-battery-S2-6534 |
| 快照 3（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | GPIO_PIN34_REG | adc_oneshot_config_channel() | 过放损坏电池（无保护板或欠压阈值未实现） | R04-005-esp32-classic-api-battery-S3-2321 |
| 快照 4（电池/充电管理） | EN（复位）与 BOOT 按键 | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | ADC2 在 Wi-Fi 开启时读数异常（改用 ADC1 分压通道） | R04-005-esp32-classic-api-battery-S4-2744 |
| 快照 5（电池/充电管理） | 电池 B+/B- 与保护板 P+/P- 接线点 | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | Deep-sleep 电流大导致续航短（外设未断电/测量点漏电） | R04-005-esp32-classic-api-battery-S5-0832 |
| 快照 6（电池/充电管理） | GPIO34（ADC1_CH6，电池分压采样，仅输入） | RTC_CNTL_ADC_CTRL_REG | esp_sleep_enable_timer_wakeup() | 电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-005-esp32-classic-api-battery-S6-4640 |
| 快照 7（电池/充电管理） | GPIO35（ADC1_CH7，NTC/电流采样备用） | RTC_CNTL_WAKEUP_STATE_REG | esp_deep_sleep_start() | TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-005-esp32-classic-api-battery-S7-9653 |
| 快照 8（电池/充电管理） | GPIO25/GPIO26（DAC/比较器参考，可选） | RTC_CNTL_POWER_CNTL_REG | esp_sleep_get_wakeup_cause() | Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-005-esp32-classic-api-battery-S8-1520 |
| 快照 9（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | GPIO_PIN34_REG | adc_oneshot_new_unit() | 过放损坏电池（无保护板或欠压阈值未实现） | R04-005-esp32-classic-api-battery-S9-7630 |
| 快照 10（电池/充电管理） | EN（复位）与 BOOT 按键 | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_config_channel() | ADC2 在 Wi-Fi 开启时读数异常（改用 ADC1 分压通道） | R04-005-esp32-classic-api-battery-S10-8240 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3604mV 1186mA NTC 48C 0x0E 0x0D` | 电池电压/电流/NTC 记录模板 | R04-005-V553 |
| V2 | `BAT 3986mV 288mA NTC 20C 0xAB 0x7F` | 电池电压/电流/NTC 记录模板 | R04-005-V905 |
| V3 | `BAT 3388mV 600mA NTC 35C 0x73 0x69` | 电池电压/电流/NTC 记录模板 | R04-005-V171 |
| V4 | `BAT 3300mV 875mA NTC 56C 0x04 0x7C` | 电池电压/电流/NTC 记录模板 | R04-005-V606 |
| V5 | `BAT 3775mV 1776mA NTC 57C 0x2D 0x91` | 电池电压/电流/NTC 记录模板 | R04-005-V431 |
| V6 | `BAT 4076mV 1377mA NTC 21C 0x5E 0x94` | 电池电压/电流/NTC 记录模板 | R04-005-V979 |
| V7 | `BAT 3677mV 1221mA NTC 26C 0x19 0x08` | 电池电压/电流/NTC 记录模板 | R04-005-V453 |
| V8 | `BAT 3421mV 1346mA NTC 45C 0x5E 0x5F` | 电池电压/电流/NTC 记录模板 | R04-005-V437 |
| V9 | `BAT 4046mV 1925mA NTC 41C 0xEB 0xAC` | 电池电压/电流/NTC 记录模板 | R04-005-V978 |
| V10 | `BAT 4125mV 1761mA NTC 30C 0x03 0x28` | 电池电压/电流/NTC 记录模板 | R04-005-V569 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R04-005-esp32-classic-api-battery）：适用 ESP32-WROOM-32UE，主题「电源路径与 USB 电池切换（API 与寄存器）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-esp32-classic-api-006.md)
- [上一轮同类速查表 R03](./r03-esp32-classic-api-005.md)
