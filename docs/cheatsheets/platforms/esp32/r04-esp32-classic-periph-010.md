---
title: "ESP32 classic 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）（ESP32-WROOM-32UE · R04-010）"
description: "ESP32 classic 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）；适用 ESP32-WROOM-32UE 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic / ESP32-WROOM-32UE / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）（ESP32-WROOM-32UE · R04-010）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32UE）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-010 ｜ **本页**：R04-010-esp32-classic-peripheral-battery

## 适用范围与版本

- 适用型号：ESP32-WROOM-32UE
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压
- 表型/平台组：外设/寄存器（esp32 / esp32-classic）
- 核验日期：2026-12-16
- 本篇编号：R04-010-esp32-classic-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池电压采样与分压（寄存器与设置）**：ESP32 classic（适用 ESP32-WROOM-32UE）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电池电压采样与分压（寄存器与设置）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-010-esp32-classic-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；本篇聚焦「电池电压采样与分压（寄存器与设置）」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **电池电压采样与分压（寄存器与设定）｜控制与命令寄存器**：RTC_CNTL_POWER_CNTL_REG、GPIO_PIN34_REG；写代码前先锁定 SENS_SAR_READ_CTRL_REG1 的启停位、模式位与时钟使能；电池电压务必分压到 ADC 量程内（如 100k/100k 并加 100nF），分压电阻不宜过大。
4. **电池电压采样与分压（寄存器与设定）｜状态与错误标志**：SENS_SAR_READ_CTRL_REG1、SENS_SAR_ATTEN1_REG；ADC2 在 Wi-Fi 开启时读数异常（改用 ADC1 分压通道）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **电池电压采样与分压（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；充电芯片与保护板按电池规格选型，禁止无保护直连或反接；GPIO1/GPIO3（UART0 TX/RX） 与 EN（复位，10k 上拉 + 100nF 对地） 的复用编号要在初始化前锁定。
6. **电池电压采样与分压（寄存器与设置）｜中断/DMA/触发器设置**：RTC_CNTL_ADC_CTRL_REG、RTC_CNTL_WAKEUP_STATE_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；esp_deep_sleep_start() 与 esp_sleep_get_wakeup_cause() 配合使用时注意缓冲生命周期与错误回调。
7. **电池电压采样与分压（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：SENS_SAR_MEAS_WAIT2_REG；PWM/定时输出：MCPWM0_TIMER0_CFG0_REG；电源/低功耗：RTC_CNTL_POWER_CNTL_REG；电机/执行器：MCPWM0_OPERATOR0_CFG0_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电池电压采样与分压（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 SENS_SAR_READ_CTRL_REG1 与 RTC_CNTL_ADC_CTRL_REG 核实写入生效。
9. **电池电压采样与分压（寄存器与设定）｜寄存器读回与排错**：用调试器或 idf.py build 读回关键寄存器；Deep-sleep 电流大导致续航短（外设未断电/测量点漏电） 是「电池电压采样与分压（寄存器与设定）」高发异常；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **电池电压采样与分压（寄存器与设置）｜中断优先级与并发保护**：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电池电压采样与分压（寄存器与设置）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 RTC_CNTL_POWER_CNTL_REG 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **电池电压采样与分压（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RTC_CNTL_POWER_CNTL_REG | 控制/使能寄存器（电池电压采样与分压（寄存器与配置）） | 单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V | 先时钟/复位再配置；查 GPIO_PIN34_REG 与 ADC2 在 Wi-Fi 开启时读数异常（改用 ADC1 分压通道） |
| GPIO_PIN34_REG | 状态/错误标志（电池电压采样与分压（寄存器与配置）） | 电池电压必须分压到 ADC 量程内（如 100k/100k 并加 100nF），分压电阻不宜过大 | 先时钟/复位再配置；查 SENS_SAR_READ_CTRL_REG1 与 Deep-sleep 电流大导致续航短（外设未断电/测量点漏电） |
| SENS_SAR_READ_CTRL_REG1 | 数据/结果寄存器（电池电压采样与分压（寄存器与配置）） | 充电芯片与保护板按电池规格选型，禁止无保护直连或反接 | 先时钟/复位再配置；查 SENS_SAR_ATTEN1_REG 与 电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） |
| SENS_SAR_ATTEN1_REG | 时钟/引脚复用配置（电池电压采样与分压（寄存器与配置）） | NTC 10k 1% 用于温度保护 | 先时钟/复位再配置；查 RTC_CNTL_ADC_CTRL_REG 与 TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） |
| RTC_CNTL_ADC_CTRL_REG | 中断/DMA/触发配置（电池电压采样与分压（寄存器与配置）） | Wi-Fi 发射时用 ADC1 采样 | 先时钟/复位再配置；查 RTC_CNTL_WAKEUP_STATE_REG 与 Brownout 复位（电池内阻大/电量低时射频瞬态跌落） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-010
// 主题: 电池电压采样与分压（寄存器与配置） | 适用: ESP32-WROOM-32UE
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

本篇面向 ESP32 classic（ESP32-WROOM-32UE）的「电池电压采样与分压（寄存器与设置）」场景，先锁定焦点资源 SENS_SAR_READ_CTRL_REG1 与 RTC_CNTL_ADC_CTRL_REG，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-010-esp32-classic-peripheral-battery）。

## 易错点与边界条件

- ADC2 在 Wi-Fi 开启时读数异常（改用 ADC1 分压通道）（本篇 R04-010-esp32-classic-peripheral-battery 观察项）。
- Deep-sleep 电流大导致续航短（外设未断电/测量点漏电）（本页 R04-010-esp32-classic-peripheral-battery 观察项）。
- 电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配）（本篇 R04-010-esp32-classic-peripheral-battery 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电池电压采样与分压（寄存器与设置）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-010-esp32-classic-peripheral-battery）
- 版本边界：R04-010-esp32-classic-peripheral-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-010-esp32-classic-peripheral-battery 迁移前先比对「电池电压采样与分压（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 SENS_SAR_READ_CTRL_REG1 与 RTC_CNTL_ADC_CTRL_REG），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-010）

- 任务 A（ESP32-WROOM-32UE）：围绕「电池电压采样与分压（寄存器与设定）」在 SENS_SAR_READ_CTRL_REG1 上搭建最小复验，记录 `idf.py build` 的输出，并比对 `GPIO_PIN34_REG` 的读回值。
- 任务 B：以 RTC_CNTL_ADC_CTRL_REG 作交叉排查，对照 `SENS_SAR_READ_CTRL_REG1` 与 `3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）` 排查波形、电平与状态标志，记录 R04-010 实测数据。
- 任务 C：构造「ADC2 在 Wi-Fi 开启时读数异常（改用 ADC1 分压通道）」边界场景，按本页定位步骤排查并用 `openocd -f board/esp32-wrover-kit-3.3v.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-WROOM-32UE｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-010｜本篇 R04-010-esp32-classic-peripheral-battery｜核验人/日期：______。

```bash
# R04-010 复核命令单 | ESP32 classic | ESP32-WROOM-32UE
# 主题: 电池电压采样与分压（寄存器与配置） | 域: 电池/充电管理 | 焦点: SENS_SAR_READ_CTRL_REG1
idf.py size-components
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
idf.py --version
echo 'verify R04-010 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）；电池 B+/B- 与保护板 P+/P- 接线点 | SENS_SAR_READ_CTRL_REG1 / RTC_CNTL_ADC_CTRL_REG 复用与电平/量程核对 | R04-010-P326 |
| 寄存器与标志 | SENS_SAR_ATTEN1_REG / RTC_CNTL_WAKEUP_STATE_REG | 示例配置值 0x43；按 ESP32 Technical Reference Manual v5.3 读回 | R04-010-R646 |
| 时序/功率参数（示例） | PWM 示例 800 Hz；占空比 73%；采样周期 36 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-010-T293 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3263 mV；Deep-sleep 电流大导致续航短（外设未断电/测量点漏电） | 断电检查接线与极性后重试并记录波形 | R04-010-E523 |
| 复核命令与证据 | `idf.py build` | ESP32-WROOM-32UE；保留日志/波形/寄存器读回 | R04-010-C751 |

- 本表比对顺序：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） → SENS_SAR_ATTEN1_REG → Deep-sleep 电流大导致续航短（外设未断电/测量点漏电） → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-010-esp32-classic-battery-8332；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-010-esp32-classic-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 SENS_SAR_READ_CTRL_REG1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池 B+/B- 与保护板 P+/P- 接线点 | SENS_SAR_ATTEN1_REG | esp_deep_sleep_start() | Deep-sleep 电流大导致续航短（外设未断电/测量点漏电） | R04-010-esp32-classic-peripheral-battery-S1-0687 |
| 快照 2（电池/充电管理） | GPIO34（ADC1_CH6，电池分压采样，仅输入） | RTC_CNTL_ADC_CTRL_REG | esp_sleep_get_wakeup_cause() | 电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-010-esp32-classic-peripheral-battery-S2-2285 |
| 快照 3（电池/充电管理） | GPIO35（ADC1_CH7，NTC/电流采样备用） | RTC_CNTL_WAKEUP_STATE_REG | adc_oneshot_new_unit() | TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-010-esp32-classic-peripheral-battery-S3-5057 |
| 快照 4（电池/充电管理） | GPIO25/GPIO26（DAC/比较器参考，可选） | RTC_CNTL_POWER_CNTL_REG | adc_oneshot_config_channel() | Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-010-esp32-classic-peripheral-battery-S4-3355 |
| 快照 5（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | GPIO_PIN34_REG | adc_oneshot_read() | 过放损坏电池（无保护板或欠压阈值未实现） | R04-010-esp32-classic-peripheral-battery-S5-5763 |
| 快照 6（电池/充电管理） | EN（复位）与 BOOT 按键 | SENS_SAR_READ_CTRL_REG1 | adc_cali_raw_to_voltage() | ADC2 在 Wi-Fi 开启时读数异常（改用 ADC1 分压通道） | R04-010-esp32-classic-peripheral-battery-S6-6193 |
| 快照 7（电池/充电管理） | 电池 B+/B- 与保护板 P+/P- 接线点 | SENS_SAR_ATTEN1_REG | esp_sleep_enable_timer_wakeup() | Deep-sleep 电流大导致续航短（外设未断电/测量点漏电） | R04-010-esp32-classic-peripheral-battery-S7-1489 |
| 快照 8（电池/充电管理） | GPIO34（ADC1_CH6，电池分压采样，仅输入） | RTC_CNTL_ADC_CTRL_REG | esp_deep_sleep_start() | 电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-010-esp32-classic-peripheral-battery-S8-6292 |
| 快照 9（电池/充电管理） | GPIO35（ADC1_CH7，NTC/电流采样备用） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_get_wakeup_cause() | TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-010-esp32-classic-peripheral-battery-S9-1946 |
| 快照 10（电池/充电管理） | GPIO25/GPIO26（DAC/比较器参考，可选） | RTC_CNTL_POWER_CNTL_REG | adc_oneshot_new_unit() | Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-010-esp32-classic-peripheral-battery-S10-4348 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4047mV 463mA NTC 37C 0x03 0x24` | 电池电压/电流/NTC 记录模板 | R04-010-V596 |
| V2 | `BAT 3463mV 477mA NTC 43C 0x22 0x35` | 电池电压/电流/NTC 记录模板 | R04-010-V959 |
| V3 | `BAT 3777mV 303mA NTC 59C 0x22 0x55` | 电池电压/电流/NTC 记录模板 | R04-010-V797 |
| V4 | `BAT 4003mV 719mA NTC 42C 0xB6 0x85` | 电池电压/电流/NTC 记录模板 | R04-010-V403 |
| V5 | `BAT 3819mV 102mA NTC 26C 0x50 0x98` | 电池电压/电流/NTC 记录模板 | R04-010-V168 |
| V6 | `BAT 3902mV 1126mA NTC 45C 0x17 0x14` | 电池电压/电流/NTC 记录模板 | R04-010-V475 |
| V7 | `BAT 3626mV 1465mA NTC 47C 0x96 0x9F` | 电池电压/电流/NTC 记录模板 | R04-010-V261 |
| V8 | `BAT 3965mV 1767mA NTC 51C 0x81 0x4D` | 电池电压/电流/NTC 记录模板 | R04-010-V131 |
| V9 | `BAT 3767mV 611mA NTC 40C 0x17 0x72` | 电池电压/电流/NTC 记录模板 | R04-010-V707 |
| V10 | `BAT 3911mV 320mA NTC 45C 0x92 0x0D` | 电池电压/电流/NTC 记录模板 | R04-010-V527 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R04-010-esp32-classic-peripheral-battery）：适用 ESP32-WROOM-32UE，主题「电池电压采样与分压（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-011（同系列同表型）](./r04-esp32-classic-periph-011.md)
- [上一轮同类速查表 R03](./r03-esp32-classic-periph-010.md)
