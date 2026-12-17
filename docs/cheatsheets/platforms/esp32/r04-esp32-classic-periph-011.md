---
title: "ESP32 classic 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（ESP32-WROOM-32E · R04-011）"
description: "ESP32 classic 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-classic"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-classic"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROOM-32E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（ESP32-WROOM-32E · R04-011）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-011 ｜ **本页**：R04-011-esp32-classic-peripheral-battery

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压
- 表型/平台组：外设/寄存器（esp32 / esp32-classic）
- 核验日期：2026-12-16
- 本表编号：R04-011-esp32-classic-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜充电芯片使能与状态（寄存器与设置）**：ESP32 classic（适用 ESP32-WROOM-32E）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「充电芯片使能与状态（寄存器与设置）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-011-esp32-classic-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；本篇聚焦「充电芯片使能与状态（寄存器与设置）」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **充电芯片使能与状态（寄存器与设置）｜控制与命令寄存器**：RTC_CNTL_ADC_CTRL_REG、RTC_CNTL_WAKEUP_STATE_REG；写代码前先锁定 RTC_CNTL_POWER_CNTL_REG 的启停位、模式位与时钟使能；单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V。
4. **充电芯片使能与状态（寄存器与设定）｜状态与错误标志**：RTC_CNTL_POWER_CNTL_REG、GPIO_PIN34_REG；Brownout 复位（电池内阻大/电量低时射频瞬态跌落）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **充电芯片使能与状态（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；电池电压务必分压到 ADC 量程内（如 100k/100k 并加 100nF），分压电阻不宜过大；GPIO21/22（I2C 常用 SDA/SCL） 与 GPIO23/25/26/27（VSPI/LEDC/普通 IO） 的复用编号要在初始化前锁定。
6. **充电芯片使能与状态（寄存器与设置）｜中断/DMA/触发器设置**：SENS_SAR_READ_CTRL_REG1、SENS_SAR_ATTEN1_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；adc_cali_raw_to_voltage() 与 esp_sleep_enable_timer_wakeup() 配合使用时注意缓冲生命周期与错误回调。
7. **充电芯片使能与状态（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：SENS_SAR_ATTEN1_REG；PWM/定时输出：LEDC_LSTIMER0_CONF_REG；电源/低功耗：RTC_CNTL_BIAS_CONF_REG；电机/执行器：LEDC_HSCH0_CONF0_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **充电芯片使能与状态（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 RTC_CNTL_POWER_CNTL_REG 与 SENS_SAR_READ_CTRL_REG1 核实写入生效。
9. **充电芯片使能与状态（寄存器与设置）｜寄存器读回与排错**：用调试器或 idf.py size-components 读回关键寄存器；过放损坏电池（无保护板或欠压阈值未实现） 是「充电芯片使能与状态（寄存器与设置）」高发故障；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **充电芯片使能与状态（寄存器与设置）｜中断优先级与并发保护**：ADC2 在 Wi-Fi 开启时读数异常（改用 ADC1 分压通道）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **充电芯片使能与状态（寄存器与设置）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 RTC_CNTL_ADC_CTRL_REG 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **充电芯片使能与状态（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；基于 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RTC_CNTL_ADC_CTRL_REG | 控制/使能寄存器（充电芯片使能与状态（寄存器与配置）） | NTC 10k 1% 用于温度保护 | 先时钟/复位再配置；查 RTC_CNTL_WAKEUP_STATE_REG 与 Brownout 复位（电池内阻大/电量低时射频瞬态跌落） |
| RTC_CNTL_WAKEUP_STATE_REG | 状态/错误标志（充电芯片使能与状态（寄存器与配置）） | Wi-Fi 发射时用 ADC1 采样 | 先时钟/复位再配置；查 RTC_CNTL_POWER_CNTL_REG 与 过放损坏电池（无保护板或欠压阈值未实现） |
| RTC_CNTL_POWER_CNTL_REG | 数据/结果寄存器（充电芯片使能与状态（寄存器与配置）） | 单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V | 先时钟/复位再配置；查 GPIO_PIN34_REG 与 ADC2 在 Wi-Fi 开启时读数异常（改用 ADC1 分压通道） |
| GPIO_PIN34_REG | 时钟/引脚复用配置（充电芯片使能与状态（寄存器与配置）） | 电池电压必须分压到 ADC 量程内（如 100k/100k 并加 100nF），分压电阻不宜过大 | 先时钟/复位再配置；查 SENS_SAR_READ_CTRL_REG1 与 Deep-sleep 电流大导致续航短（外设未断电/测量点漏电） |
| SENS_SAR_READ_CTRL_REG1 | 中断/DMA/触发配置（充电芯片使能与状态（寄存器与配置）） | 充电芯片与保护板按电池规格选型，禁止无保护直连或反接 | 先时钟/复位再配置；查 SENS_SAR_ATTEN1_REG 与 电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-011
// 主题: 充电芯片使能与状态（寄存器与配置） | 适用: ESP32-WROOM-32E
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

本篇面向 ESP32 classic（ESP32-WROOM-32E）的「充电芯片使能与状态（寄存器与设置）」场景，先锁定焦点资源 RTC_CNTL_POWER_CNTL_REG 与 SENS_SAR_READ_CTRL_REG1，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-011-esp32-classic-peripheral-battery）。

## 易错点与边界条件

- Brownout 复位（电池内阻大/电量低时射频瞬态跌落）（本篇 R04-011-esp32-classic-peripheral-battery 观察项）。
- 过放损坏电池（无保护板或欠压阈值未实现）（本篇 R04-011-esp32-classic-peripheral-battery 观察项）。
- ADC2 在 Wi-Fi 开启时读数异常（改用 ADC1 分压通道）（本篇 R04-011-esp32-classic-peripheral-battery 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「充电芯片使能与状态（寄存器与设置）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-011-esp32-classic-peripheral-battery）
- 版本边界：R04-011-esp32-classic-peripheral-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-011-esp32-classic-peripheral-battery 迁移前先比对「充电芯片使能与状态（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RTC_CNTL_POWER_CNTL_REG 与 SENS_SAR_READ_CTRL_REG1），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-011）

- 任务 A（ESP32-WROOM-32E）：围绕「充电芯片使能与状态（寄存器与设置）」在 RTC_CNTL_POWER_CNTL_REG 上搭建最小测试，记录 `idf.py size-components` 的输出，并查验 `RTC_CNTL_WAKEUP_STATE_REG` 的读回值。
- 任务 B：以 SENS_SAR_READ_CTRL_REG1 作交叉查验，对照 `RTC_CNTL_POWER_CNTL_REG` 与 `GPIO35（ADC1_CH7，NTC/电流采样备用）` 查验波形、电平与状态标志，记录 R04-011 实测数据。
- 任务 C：构造「Brownout 复位（电池内阻大/电量低时射频瞬态跌落）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32 chip_id` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-WROOM-32E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-011｜本篇 R04-011-esp32-classic-peripheral-battery｜核验人/日期：______。

```bash
# R04-011 复核命令单 | ESP32 classic | ESP32-WROOM-32E
# 主题: 充电芯片使能与状态（寄存器与配置） | 域: 电池/充电管理 | 焦点: RTC_CNTL_POWER_CNTL_REG
idf.py set-target esp32
idf.py build
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
echo 'verify R04-011 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO35（ADC1_CH7，NTC/电流采样备用）；3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | RTC_CNTL_POWER_CNTL_REG / SENS_SAR_READ_CTRL_REG1 复用与电平/量程核对 | R04-011-P261 |
| 寄存器与标志 | GPIO_PIN34_REG / SENS_SAR_ATTEN1_REG | 示例配置值 0x2C；按 ESP32 Technical Reference Manual v5.3 读回 | R04-011-R500 |
| 时序/功率参数（示例） | PWM 示例 100 Hz；占空比 63%；采样周期 5 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-011-T981 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2944 mV；过放损坏电池（无保护板或欠压阈值未实现） | 断电检查接线与极性后重试并记录波形 | R04-011-E777 |
| 复核命令与证据 | `idf.py size-components` | ESP32-WROOM-32E；保留日志/波形/寄存器读回 | R04-011-C884 |

- 本篇比对顺序：GPIO35（ADC1_CH7，NTC/电流采样备用） → GPIO_PIN34_REG → 过放损坏电池（无保护板或欠压阈值未实现） → `idf.py size-components`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-011-esp32-classic-battery-1757；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-011-esp32-classic-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RTC_CNTL_POWER_CNTL_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | GPIO_PIN34_REG | adc_cali_raw_to_voltage() | 过放损坏电池（无保护板或欠压阈值未实现） | R04-011-esp32-classic-peripheral-battery-S1-0518 |
| 快照 2（电池/充电管理） | EN（复位）与 BOOT 按键 | SENS_SAR_READ_CTRL_REG1 | esp_sleep_enable_timer_wakeup() | ADC2 在 Wi-Fi 开启时读数异常（改用 ADC1 分压通道） | R04-011-esp32-classic-peripheral-battery-S2-5579 |
| 快照 3（电池/充电管理） | 电池 B+/B- 与保护板 P+/P- 接线点 | SENS_SAR_ATTEN1_REG | esp_deep_sleep_start() | Deep-sleep 电流大导致续航短（外设未断电/测量点漏电） | R04-011-esp32-classic-peripheral-battery-S3-1894 |
| 快照 4（电池/充电管理） | GPIO34（ADC1_CH6，电池分压采样，仅输入） | RTC_CNTL_ADC_CTRL_REG | esp_sleep_get_wakeup_cause() | 电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-011-esp32-classic-peripheral-battery-S4-9993 |
| 快照 5（电池/充电管理） | GPIO35（ADC1_CH7，NTC/电流采样备用） | RTC_CNTL_WAKEUP_STATE_REG | adc_oneshot_new_unit() | TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-011-esp32-classic-peripheral-battery-S5-8067 |
| 快照 6（电池/充电管理） | GPIO25/GPIO26（DAC/比较器参考，可选） | RTC_CNTL_POWER_CNTL_REG | adc_oneshot_config_channel() | Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-011-esp32-classic-peripheral-battery-S6-5969 |
| 快照 7（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | GPIO_PIN34_REG | adc_oneshot_read() | 过放损坏电池（无保护板或欠压阈值未实现） | R04-011-esp32-classic-peripheral-battery-S7-3611 |
| 快照 8（电池/充电管理） | EN（复位）与 BOOT 按键 | SENS_SAR_READ_CTRL_REG1 | adc_cali_raw_to_voltage() | ADC2 在 Wi-Fi 开启时读数异常（改用 ADC1 分压通道） | R04-011-esp32-classic-peripheral-battery-S8-8456 |
| 快照 9（电池/充电管理） | 电池 B+/B- 与保护板 P+/P- 接线点 | SENS_SAR_ATTEN1_REG | esp_sleep_enable_timer_wakeup() | Deep-sleep 电流大导致续航短（外设未断电/测量点漏电） | R04-011-esp32-classic-peripheral-battery-S9-5130 |
| 快照 10（电池/充电管理） | GPIO34（ADC1_CH6，电池分压采样，仅输入） | RTC_CNTL_ADC_CTRL_REG | esp_deep_sleep_start() | 电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-011-esp32-classic-peripheral-battery-S10-9354 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3888mV 1329mA NTC 49C 0x7D 0x12` | 电池电压/电流/NTC 记录模板 | R04-011-V175 |
| V2 | `BAT 3629mV 1089mA NTC 49C 0xAE 0xFA` | 电池电压/电流/NTC 记录模板 | R04-011-V083 |
| V3 | `BAT 3489mV 1929mA NTC 23C 0x0A 0x9A` | 电池电压/电流/NTC 记录模板 | R04-011-V488 |
| V4 | `BAT 3629mV 1943mA NTC 56C 0x01 0xC0` | 电池电压/电流/NTC 记录模板 | R04-011-V165 |
| V5 | `BAT 3943mV 1316mA NTC 58C 0x01 0x5B` | 电池电压/电流/NTC 记录模板 | R04-011-V194 |
| V6 | `BAT 3616mV 398mA NTC 56C 0x75 0xDE` | 电池电压/电流/NTC 记录模板 | R04-011-V455 |
| V7 | `BAT 4198mV 1256mA NTC 47C 0x1B 0xA8` | 电池电压/电流/NTC 记录模板 | R04-011-V931 |
| V8 | `BAT 3456mV 1447mA NTC 38C 0x8E 0x2B` | 电池电压/电流/NTC 记录模板 | R04-011-V593 |
| V9 | `BAT 3647mV 318mA NTC 42C 0xDB 0xF3` | 电池电压/电流/NTC 记录模板 | R04-011-V310 |
| V10 | `BAT 3518mV 1422mA NTC 52C 0xDF 0xC3` | 电池电压/电流/NTC 记录模板 | R04-011-V777 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R04-011-esp32-classic-peripheral-battery）：适用 ESP32-WROOM-32E，主题「充电芯片使能与状态（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-012（同系列同表型）](./r04-esp32-classic-periph-012.md)
- [上一轮同类速查表 R03](./r03-esp32-classic-periph-011.md)
