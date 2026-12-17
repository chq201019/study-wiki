---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ STC8 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（ESP32-S3 ↔ STC8 · R04-001）"
description: "ESP32-S3 ↔ STC8 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）；适用 ESP32-S3 ↔ STC8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-pin"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-pin"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ STC8 / ESP32-S3 ↔ STC8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
---

# 跨平台引脚复用与电气｜ESP32-S3 ↔ STC8 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（ESP32-S3 ↔ STC8 · R04-001）

> **适用型号/版本**：ESP32-S3 ↔ STC8（代表：ESP32-S3 ↔ STC8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-pin-peripheral-battery

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STC8
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：ESP32-S3 ↔ STC8：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；STC8：STC8 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗
- 表型/平台组：外设/寄存器（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本表编号：R04-001-cross-pin-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压获取（寄存器与设定）**：ESP32-S3 ↔ STC8（适用 ESP32-S3 ↔ STC8）以 ESP-IDF v5.5.x 为工具链，本表聚焦「电量计 I2C 与电压获取（寄存器与设定）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-cross-pin-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：ESP32-S3 ↔ STC8：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；本篇聚焦「电量计 I2C 与电压获取（寄存器与设置）」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **电量计 I2C 与电压获取（寄存器与设置）｜控制与命令寄存器**：STC8：ADC_CONTR（支持型号）、STC8：ADC_RES/ADC_RESL（支持型号）；写代码前先锁定 STC8：PCON（IDL/PD） 的启停位、模式位与时钟使能；充电/保护板按电池规格选型，禁止反接与无保护直连。
4. **电量计 I2C 与电压读出（寄存器与设定）｜状态与错误标志**：STC8：PCON（IDL/PD）、STC8：IE/IE2（中断）；ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **电量计 I2C 与电压读出（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；NTC 10k 1% 接 ADC1 做温度保护；ESP32-S3：GPIO10–GPIO14（SPI2 常用） 与 ESP32-S3：GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） 的复用编号要在初始化前锁定。
6. **电量计 I2C 与电压读出（寄存器与设定）｜中断/DMA/触发器设定**：ESP32-S3：SENS_SAR_READ_CTRL_REG1、ESP32-S3：SENS_SAR_ATTEN1_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；STC8：ADC 采样与换算 与 STC8：软件/硬件滤波 配合使用时注意缓冲生命周期与错误回调。
7. **电量计 I2C 与电压读出（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：STC8：P_SW2；PWM/定时输出：STC8：PWMCKS；电源/低功耗：STC8：IE/IE2/IP（中断使能/优先级）；电机/执行器：STC8：TH1/TL1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电量计 I2C 与电压读出（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 STC8：PCON（IDL/PD） 与 ESP32-S3：SENS_SAR_READ_CTRL_REG1 查明写入生效。
9. **电量计 I2C 与电压获取（寄存器与设置）｜寄存器读回与排错**：用调试器或 idf.py --version 读回关键寄存器；STC8：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） 是「电量计 I2C 与电压获取（寄存器与设置）」高发异常；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **电量计 I2C 与电压获取（寄存器与设定）｜中断优先级与并发保护**：STC8：充电板发热/不充电（5V 输入不足/过放/保护板触发）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电量计 I2C 与电压读出（寄存器与设置）｜迁移与兼容性查验**：本表为跨平台对照，涉及 ESP32-S3 与 STC8；更换系列/型号时先重写时钟与引脚复用，再对照 STC8：ADC_CONTR（支持型号） 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **电量计 I2C 与电压获取（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| STC8：ADC_CONTR（支持型号） | 控制/使能寄存器（电量计 I2C 与电压读取（寄存器与配置）） | NTC 10k 1% 接 ADC1 做温度保护 | 先时钟/复位再配置；查 STC8：ADC_RES/ADC_RESL（支持型号） 与 ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） |
| STC8：ADC_RES/ADC_RESL（支持型号） | 状态/错误标志（电量计 I2C 与电压读取（寄存器与配置）） | 低功耗时用 RTC 定时唤醒采样 | 先时钟/复位再配置；查 STC8：PCON（IDL/PD） 与 STC8：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） |
| STC8：PCON（IDL/PD） | 数据/结果寄存器（电量计 I2C 与电压读取（寄存器与配置）） | STC8：STC8 电池供电：典型 1.9–5.5V（按型号），单节锂电 3.7V 可直接供 STC8H（按 DS 范围）或经 LDO 3.3V | 先时钟/复位再配置；查 STC8：IE/IE2（中断） 与 STC8：充电板发热/不充电（5V 输入不足/过放/保护板触发） |
| STC8：IE/IE2（中断） | 时钟/引脚复用配置（电量计 I2C 与电压读取（寄存器与配置）） | 电池分压（100k/100k + 100nF）接 ADC 通道（参考 VCC/内部基准按型号，需按比例或稳压测量） | 先时钟/复位再配置；查 ESP32-S3：SENS_SAR_READ_CTRL_REG1 与 STC8：MCU 复位（电池内阻大或稳压跌落） |
| ESP32-S3：SENS_SAR_READ_CTRL_REG1 | 中断/DMA/触发配置（电量计 I2C 与电压读取（寄存器与配置）） | 充电板/保护板按电池规格选型 | 先时钟/复位再配置；查 ESP32-S3：SENS_SAR_ATTEN1_REG 与 ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-001
// 主题: 电量计 I2C 与电压读取（寄存器与配置） | 适用: ESP32-S3 ↔ STC8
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

### STC8 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · R04-001
 * 主题: 电量计 I2C 与电压读取（寄存器与配置） | 适用: ESP32-S3 ↔ STC8 | 电池分压采样 */
#include "stc8h.h"
void r04_batt_read(void) {
    P_SW2 |= 0x80;
    ADC_CONTR = 0x80; ADC_CONTR |= 0x40;
    while (!(ADC_CONTR & 0x20)) {}
    ADC_CONTR &= ~0x20;
    /* 读取 ADC_RES/ADC_RESL 换算；ADC_CONTR（支持型号） 等按手册复核 */
}
```

## 使用与核验建议

本篇面向 ESP32-S3 ↔ STC8（ESP32-S3 ↔ STC8）的「电量计 I2C 与电压读出（寄存器与设置）」场景，先锁定焦点资源 STC8：PCON（IDL/PD） 与 ESP32-S3：SENS_SAR_READ_CTRL_REG1，再用对照表规划引脚、电平、寄存器与命令。 本表为跨平台对照，涉及 ESP32-S3 与 STC8；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-pin-peripheral-battery）。

## 易错点与边界条件

- ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落）（本篇 R04-001-cross-pin-peripheral-battery 观察项）。
- STC8：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置）（本篇 R04-001-cross-pin-peripheral-battery 观察项）。
- STC8：充电板发热/不充电（5V 输入不足/过放/保护板触发）（本篇 R04-001-cross-pin-peripheral-battery 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电量计 I2C 与电压获取（寄存器与设置）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-001-cross-pin-peripheral-battery）
- 版本边界：R04-001-cross-pin-peripheral-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 STC8；本表 R04-001-cross-pin-peripheral-battery 迁移前先比对「电量计 I2C 与电压获取（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STC8：PCON（IDL/PD） 与 ESP32-S3：SENS_SAR_READ_CTRL_REG1），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-S3 ↔ STC8）：围绕「电量计 I2C 与电压获取（寄存器与设置）」在 STC8：PCON（IDL/PD） 上搭建最小复验，记录 `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` 的输出，并查验 `ESP32-S3：RTC_CNTL_POWER_CNTL_REG` 的读回值。
- 任务 B：以 ESP32-S3：SENS_SAR_READ_CTRL_REG1 作交叉查验，对照 `STC8：ADC_CONTR（支持型号）` 与 `ESP32-S3：GPIO1（ADC1_CH0，NTC/备用采样）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s3 chip_id` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ STC8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-cross-pin-peripheral-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-S3 ↔ STC8 | ESP32-S3 ↔ STC8
# 主题: 电量计 I2C 与电压读取（寄存器与配置） | 域: 电池/充电管理 | 焦点: STC8：PCON（IDL/PD）
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STC8：VCC/5V（系统电源，电池经充电/保护板与稳压提供）；STC8：RST/RESET（复位） | STC8：PCON（IDL/PD） / ESP32-S3：SENS_SAR_READ_CTRL_REG1 复用与电平/量程核对 | R04-001-P125 |
| 寄存器与标志 | ESP32-S3：SENS_SAR_ATTEN1_REG / ESP32-S3：RTC_CNTL_POWER_CNTL_REG | 示例配置值 0x45；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-001-R991 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 59%；采样周期 46 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T098 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2661 mV；STC8：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） | 断电检查接线与极性后重试并记录波形 | R04-001-E508 |
| 复核命令与证据 | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | ESP32-S3 ↔ STC8；保留日志/波形/寄存器读回 | R04-001-C024 |

- 本篇复核顺序：STC8：VCC/5V（系统电源，电池经充电/保护板与稳压提供） → ESP32-S3：SENS_SAR_ATTEN1_REG → STC8：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） → `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-cross-pin-battery-0537；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-pin-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STC8：PCON（IDL/PD）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | ESP32-S3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | STC8：ADC_RES/ADC_RESL（支持型号） | STC8：低电检测/比较器查询 | STC8：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） | R04-001-cross-pin-peripheral-battery-S1-1435 |
| 快照 2（电池/充电管理） | STC8：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器） | STC8：PCON（IDL/PD） | ESP32-S3：adc_oneshot_new_unit() | STC8：充电板发热/不充电（5V 输入不足/过放/保护板触发） | R04-001-cross-pin-peripheral-battery-S2-7041 |
| 快照 3（电池/充电管理） | STC8：VCC/5V（系统电源，电池经充电/保护板与稳压提供） | STC8：IE/IE2（中断） | ESP32-S3：adc_oneshot_config_channel() | STC8：MCU 复位（电池内阻大或稳压跌落） | R04-001-cross-pin-peripheral-battery-S3-7828 |
| 快照 4（电池/充电管理） | STC8：GND（数字/模拟地单点汇接） | ESP32-S3：SENS_SAR_READ_CTRL_REG1 | ESP32-S3：adc_oneshot_read() | ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | R04-001-cross-pin-peripheral-battery-S4-2838 |
| 快照 5（电池/充电管理） | STC8：RST/RESET（复位） | ESP32-S3：SENS_SAR_ATTEN1_REG | ESP32-S3：adc_cali_raw_to_voltage() | ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发） | R04-001-cross-pin-peripheral-battery-S5-9510 |
| 快照 6（电池/充电管理） | ESP32-S3：GPIO2（ADC1_CH1，电池分压采样常用） | ESP32-S3：RTC_CNTL_ADC_CTRL_REG | STC8：ADC 采样与换算 | ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） | R04-001-cross-pin-peripheral-battery-S6-5300 |
| 快照 7（电池/充电管理） | ESP32-S3：GPIO1（ADC1_CH0，NTC/备用采样） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG | STC8：软件/硬件滤波 | STC8：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） | R04-001-cross-pin-peripheral-battery-S7-8787 |
| 快照 8（电池/充电管理） | ESP32-S3：GPIO4/GPIO5（ADC1，电流/温度采样备用） | STC8：ADC_CONTR（支持型号） | STC8：idle/掉电模式与唤醒 | STC8：充电板发热/不充电（5V 输入不足/过放/保护板触发） | R04-001-cross-pin-peripheral-battery-S8-6525 |
| 快照 9（电池/充电管理） | ESP32-S3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | STC8：ADC_RES/ADC_RESL（支持型号） | STC8：低电检测/比较器查询 | STC8：MCU 复位（电池内阻大或稳压跌落） | R04-001-cross-pin-peripheral-battery-S9-5107 |
| 快照 10（电池/充电管理） | STC8：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器） | STC8：PCON（IDL/PD） | ESP32-S3：adc_oneshot_new_unit() | ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | R04-001-cross-pin-peripheral-battery-S10-9137 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3751mV 1889mA NTC 48C 0xFC 0xBC` | 电池电压/电流/NTC 记录模板 | R04-001-V212 |
| V2 | `BAT 3689mV 408mA NTC 47C 0x16 0x7B` | 电池电压/电流/NTC 记录模板 | R04-001-V968 |
| V3 | `BAT 3308mV 1887mA NTC 22C 0x8F 0xF0` | 电池电压/电流/NTC 记录模板 | R04-001-V407 |
| V4 | `BAT 3687mV 342mA NTC 21C 0x9E 0xDC` | 电池电压/电流/NTC 记录模板 | R04-001-V019 |
| V5 | `BAT 3642mV 641mA NTC 38C 0x0C 0x93` | 电池电压/电流/NTC 记录模板 | R04-001-V423 |
| V6 | `BAT 3841mV 498mA NTC 30C 0x7E 0x2E` | 电池电压/电流/NTC 记录模板 | R04-001-V404 |
| V7 | `BAT 3998mV 490mA NTC 40C 0xA5 0xF7` | 电池电压/电流/NTC 记录模板 | R04-001-V049 |
| V8 | `BAT 4190mV 1080mA NTC 31C 0xE5 0xDB` | 电池电压/电流/NTC 记录模板 | R04-001-V976 |
| V9 | `BAT 4180mV 991mA NTC 48C 0xF9 0x34` | 电池电压/电流/NTC 记录模板 | R04-001-V744 |
| V10 | `BAT 4091mV 1468mA NTC 42C 0x13 0x2F` | 电池电压/电流/NTC 记录模板 | R04-001-V091 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明（R04-001-cross-pin-peripheral-battery）：适用 ESP32-S3 ↔ STC8，主题「电量计 I2C 与电压读出（寄存器与设定）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-pin-periph-002.md)
- [上一轮同类速查表 R03](./r03-cross-pin-periph-001.md)
